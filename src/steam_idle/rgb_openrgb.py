"""A small client for the SDK server of OpenRGB (v4.5.3), written after its public protocol description.

OpenRGB knows most keyboards, mice, fans, mainboards and memory sticks. Its server listens on port
6742 of this PC once "SDK Server" is started there. We speak protocol 3: every server since 0.7
understands it and leaves out what newer versions added.

Only devices with a "Direct" mode are used. That mode shows colours at once and never writes them
into the memory of the device, which would wear out with thirty pictures a second.
"""
from __future__ import annotations

import select
import socket
import struct
from dataclasses import dataclass, field

PORT = 6742
PROTOCOL = 3
MAX_PACKET = 16 * 1024 * 1024

COUNT, DATA, VERSION, NAME, LIST_CHANGED = 0, 1, 40, 50, 100
UPDATE_LEDS, UPDATE_MODE = 1050, 1101
PER_LED = 1                # colour mode "every LED has its own colour"

KINDS = ("mainboard", "memory", "graphics card", "cooler", "LED strip", "keyboard", "mouse", "mouse pad", "headset",
         "headset stand", "gamepad", "light", "speaker", "virtual", "storage", "case", "microphone", "accessory", "keypad")


class RgbError(Exception):
    """The lighting cannot be reached (any more)."""


class DevicesChanged(RgbError):
    """OpenRGB has found or lost a device: read the list again."""


@dataclass
class Device:
    key: str                      # stays the same when the program is started again
    name: str
    leds: int
    kind: str = ""
    index: int = 0
    mode: int = 0                 # active mode when we asked
    modes: list[tuple[str, int, bytes]] = field(default_factory=list)   # name, colour mode, raw description
    colors: bytes = b""           # R G B 0 for every LED

    @property
    def direct(self) -> int:
        return next((i for i, (name, _color, _raw) in enumerate(self.modes) if name.strip().lower() == "direct"), -1)


class _Reader:
    def __init__(self, data: bytes) -> None:
        self.data, self.at = data, 0

    def take(self, count: int) -> bytes:
        if count < 0 or self.at + count > len(self.data):
            raise RgbError("OpenRGB sent an incomplete answer")
        self.at += count
        return self.data[self.at - count:self.at]

    def num(self, fmt: str) -> int:
        return struct.unpack("<" + fmt, self.take(struct.calcsize("<" + fmt)))[0]

    def text(self) -> str:
        return self.take(self.num("H")).split(b"\0")[0].decode("utf-8", "replace")


def parse_device(data: bytes, index: int, protocol: int) -> Device:
    r = _Reader(data)
    r.num("I")                                        # size of the whole block
    kind, name = r.num("i"), r.text()
    if protocol >= 1:
        r.text()                                      # maker
    r.text(), r.text()                                # description, firmware
    serial, place = r.text(), r.text()
    count, active = r.num("H"), r.num("i")
    modes = []
    for _ in range(count):
        start, title = r.at, r.text()
        r.take(4 * (11 if protocol >= 3 else 8))      # value, flags, limits, speed, brightness, direction
        color_mode = r.num("I")
        r.take(4 * r.num("H"))
        modes.append((title, color_mode, data[start:r.at]))
    for _ in range(r.num("H")):                       # zones
        r.text()
        r.take(16)
        r.take(r.num("H"))
    for _ in range(r.num("H")):                       # LEDs
        r.text()
        r.take(4)
    leds = r.num("H")
    return Device(f"{name}|{serial}|{place}", name, leds, KINDS[kind] if 0 <= kind < len(KINDS) else "", index,
                  active, modes, r.take(4 * leds))


class OpenRgb:
    """Used by one thread only (:class:`rgb_sync.RgbSync`)."""
    name = "OpenRGB"
    remembers = True          # the server keeps our last picture, so the old one has to be put back

    def __init__(self, host: str = "127.0.0.1", port: int = PORT, timeout: float = 1.0) -> None:
        self.host, self.port, self.timeout = host, port, timeout
        self.sock: socket.socket | None = None
        self.protocol = 0
        self.devices: list[Device] = []

    # -- connection ---------------------------------------------------------------
    def open(self) -> None:
        try:
            self.sock = socket.create_connection((self.host, self.port), self.timeout)
            self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            self._send(0, VERSION, struct.pack("<I", PROTOCOL))
            try:
                self.protocol = min(PROTOCOL, struct.unpack("<I", self._answer(VERSION)[:4])[0])
            except TimeoutError:                      # version 0 does not know the question
                self.protocol = 0
            self.sock.settimeout(5.0)
            self._send(0, NAME, b"Steam Idle Automation\0")
            self.read_devices()
        except (OSError, struct.error) as exc:
            self.close()
            raise RgbError(str(exc)) from exc
        except RgbError:
            self.close()
            raise

    def close(self) -> None:
        if self.sock is not None:
            try:
                self.sock.close()
            except OSError:
                pass
        self.sock = None

    def read_devices(self) -> None:
        for _attempt in range(5):
            try:
                self._send(0, COUNT)
                found: list[Device] = []
                for i in range(struct.unpack("<I", self._answer(COUNT)[:4])[0]):
                    self._send(i, DATA, struct.pack("<I", self.protocol) if self.protocol else b"")
                    device = parse_device(self._answer(DATA), i, self.protocol)
                    twins = sum(1 for d in found if d.key.split("#")[0] == device.key)
                    if twins:                         # two equal memory sticks
                        device.key += f"#{twins + 1}"
                    found.append(device)
                self.devices = found
                return
            except DevicesChanged:                    # it is still looking for devices
                continue
        raise RgbError("OpenRGB is still looking for devices")

    # -- light --------------------------------------------------------------------
    def usable(self) -> list[Device]:
        return [d for d in self.devices if d.leds > 0 and d.direct >= 0]

    def snapshot(self, device: Device) -> dict:
        """What :meth:`restore` needs, ready for a JSON file."""
        if not 0 <= device.mode < len(device.modes):
            return {}
        name, color_mode, raw = device.modes[device.mode]
        return {"mode": device.mode, "name": name, "per_led": color_mode == PER_LED, "raw": raw.hex(),
                "protocol": self.protocol, "colors": device.colors.hex()}

    def take(self, device: Device) -> None:
        self._set_mode(device, device.direct, device.modes[device.direct][2])

    def paint(self, device: Device, colors: bytes) -> None:
        """``colors``: R G B 0 for every LED."""
        self._watch()
        self._leds(device, colors)

    def _leds(self, device: Device, colors: bytes) -> None:
        self._send(device.index, UPDATE_LEDS, struct.pack("<IH", 6 + len(colors), len(colors) // 4) + colors)

    def restore(self, device: Device, old: dict) -> None:
        index = int(old.get("mode", -1))
        if not 0 <= index < len(device.modes) or device.modes[index][0] != old.get("name"):
            return                                    # another version of OpenRGB: do not guess
        raw = bytes.fromhex(old.get("raw", "")) if old.get("protocol") == self.protocol else device.modes[index][2]
        self._set_mode(device, index, raw)
        colors = bytes.fromhex(old.get("colors", ""))
        if old.get("per_led") and len(colors) == 4 * device.leds:
            self._leds(device, colors)

    def settle(self) -> bool:
        """Read the list again if it has changed. True = it has."""
        try:
            self._watch()
            return False
        except DevicesChanged:
            self.read_devices()
            return True

    def flush(self) -> None:
        """Wait until the server has worked through everything sent so far."""
        self._send(0, COUNT)
        try:
            self._answer(COUNT)
        except DevicesChanged:
            pass

    def _set_mode(self, device: Device, index: int, raw: bytes) -> None:
        self._send(device.index, UPDATE_MODE, struct.pack("<Ii", 8 + len(raw), index) + raw)

    # -- packets --------------------------------------------------------------------
    def _send(self, device: int, kind: int, data: bytes = b"") -> None:
        if self.sock is None:
            raise RgbError("not connected")
        try:
            self.sock.sendall(struct.pack("<4sIII", b"ORGB", device, kind, len(data)) + data)
        except OSError as exc:
            raise RgbError(str(exc)) from exc

    def _exactly(self, count: int) -> bytes:
        out = bytearray()
        while len(out) < count:
            part = self.sock.recv(min(65536, count - len(out))) if self.sock else b""
            if not part:
                raise RgbError("OpenRGB has closed the connection")
            out += part
        return bytes(out)

    def _packet(self) -> tuple[int, bytes]:
        magic, _device, kind, size = struct.unpack("<4sIII", self._exactly(16))
        if magic != b"ORGB" or size > MAX_PACKET:
            raise RgbError("this is not an OpenRGB server")
        return kind, self._exactly(size)

    def _answer(self, wanted: int) -> bytes:
        while True:
            try:
                kind, data = self._packet()
            except TimeoutError:
                if wanted == VERSION:
                    raise
                raise RgbError("OpenRGB does not answer") from None
            except OSError as exc:
                raise RgbError(str(exc)) from exc
            if kind == wanted:
                return data
            if kind == LIST_CHANGED and wanted != VERSION:
                raise DevicesChanged()

    def _watch(self) -> None:
        """News from the server that came in between, without waiting for any."""
        try:
            while self.sock is not None and select.select([self.sock], [], [], 0)[0]:
                if self._packet()[0] == LIST_CHANGED:
                    raise DevicesChanged()
        except (OSError, ValueError) as exc:
            raise RgbError(str(exc)) from exc
