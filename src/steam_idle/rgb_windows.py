"""Windows Dynamic Lighting (v4.5.3): devices that Windows 11 lights itself (Settings, Personalisation).

Windows hands the light to the program in front and takes it back by itself afterwards, so nothing has
to be put back here. In the background it only listens to programs from an MSIX package, which this one is not.
Needs the ``winrt-*`` packages of requirements-qt.txt. Used by one thread only.
"""
from __future__ import annotations

import sys
import time
from typing import Any

from .rgb_openrgb import Device, RgbError

KINDS = ("", "keyboard", "mouse", "gamepad", "accessory", "light", "", "case", "accessory", "light", "light", "headset",
         "microphone", "speaker")


def lamp_colors(colors: bytes) -> tuple[Any, Any]:
    """R G B 0 for every lamp -> the two arrays Windows wants: colours and lamp numbers."""
    from winrt.system import Array, Int32
    from winrt.windows.ui import Color
    count = len(colors) // 4
    return Array(Color, [Color(255, *colors[4 * i:4 * i + 3]) for i in range(count)]), Array(Int32, range(count))


class WindowsLights:
    name = "Windows Dynamic Lighting"
    remembers = False

    def __init__(self) -> None:
        self.devices: list[Device] = []
        self._lamps: dict[str, Any] = {}
        self._pause: dict[str, float] = {}
        self._next: dict[str, float] = {}
        self._apartment = False

    def open(self) -> None:
        if sys.platform != "win32":
            raise RgbError("only on Windows")
        try:
            from winrt.runtime import MTA, init_apartment
            from winrt.windows.devices.enumeration import DeviceInformation
            from winrt.windows.devices.lights import LampArray
            if not self._apartment:
                init_apartment(MTA)
                self._apartment = True
            found = DeviceInformation.find_all_async_aqs_filter(LampArray.get_device_selector()).get()
            for info in found:
                lamps = LampArray.from_id_async(info.id).get()
                if lamps is None or lamps.lamp_count < 1:
                    continue
                kind = int(lamps.lamp_array_kind)
                self.devices.append(Device(info.id, info.name or "LampArray", lamps.lamp_count,
                                           KINDS[kind] if 0 <= kind < len(KINDS) else "", len(self.devices)))
                self._lamps[info.id] = lamps
                self._pause[info.id] = lamps.min_update_interval.total_seconds()
        except ImportError as exc:
            raise RgbError(f"winrt is missing: {exc}") from exc
        except (OSError, RuntimeError) as exc:
            self.close()
            raise RgbError(str(exc)) from exc

    def close(self) -> None:
        """Letting go of the devices gives them back to Windows."""
        self._lamps.clear()
        self.devices = []
        if self._apartment:
            from winrt.runtime import uninit_apartment
            uninit_apartment()
            self._apartment = False

    def usable(self) -> list[Device]:
        return list(self.devices)

    def snapshot(self, device: Device) -> dict:
        return {}

    def take(self, device: Device) -> None:
        pass

    def restore(self, device: Device, old: dict) -> None:
        pass

    def paint(self, device: Device, colors: bytes) -> None:
        now = time.monotonic()
        if now < self._next.get(device.key, 0.0):     # faster than the device can
            return
        self._next[device.key] = now + self._pause.get(device.key, 0.0)
        lamps = self._lamps[device.key]
        try:
            if colors[:4] * device.leds == colors:
                lamps.set_color((255, *colors[:3]))
            else:                                     # all lamps in one message
                lamps.set_colors_for_indices(*lamp_colors(colors))
        except (OSError, RuntimeError) as exc:
            raise RgbError(str(exc)) from exc
