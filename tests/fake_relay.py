"""A stand-in for relay_worker.js on 127.0.0.1, for the tests of the PC program and the phone apps.

``python tests/fake_relay.py --port 18790 --access <key of the PC>`` runs it alone.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import struct
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from steam_idle import remote_relay as rr  # noqa: E402


class FakeRelay(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, access: str, port: int = 0) -> None:
        super().__init__(("127.0.0.1", port), _Handler)
        self.pc_key, self.phone_key = access, rr.phone_access(access)
        self.line = None
        self.phones: list = []
        self.live: dict = {}                # name of the line -> phone that is being looked at (v3.7.1)
        self.count = {"call": 0, "phone": 0, "live": 0, "message": 0}     # what Cloudflare would count
        self.known: dict = {}               # the list of the PC: ok, out (v2.5.7)
        self.rings: list[str] = []
        self.lock = threading.Lock()
        self.waiting: dict[bytes, tuple[threading.Event, list[bytes]]] = {}
        self.letters: list[bytes] = []      # what Cloudflare would see
        self.wait = 5.0
        self.version = rr.RELAY_VERSION      # 1 = the box before v2.3.7, 2 = before v2.5.7, 3 = before v3.7.1
        self.url = f"http://127.0.0.1:{self.server_port}"
        threading.Thread(target=self.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()

    def who(self, header: str) -> str:
        """"pc", "legacy", the name of a phone or "" = a stranger; the same as in the worker."""
        key = header.removeprefix("Bearer ")
        if key in (self.pc_key, self.phone_key):
            return "pc" if key == self.pc_key else "legacy"
        try:
            raw = base64.urlsafe_b64decode(key + "=")
        except ValueError:
            return ""
        proof = hmac.new(self.pc_key.encode(), b"sia-relay-phone-v2|" + raw[:8], hashlib.sha256).digest()[:24]
        return raw[:8].hex() if self.version > 2 and hmac.compare_digest(raw[8:], proof) else ""

    def tell(self, word: bytes, to=None) -> None:
        for phone in [*self.phones, *(self.live.values() if word != b"ring" else ())]:
            if to is not None and phone.who not in to:
                continue
            try:
                self.send(phone, word, 0x1)
            except OSError:
                pass

    def send(self, handler, data: bytes, opcode: int) -> None:
        size = len(data)
        head = bytes([0x80 | opcode, size]) if size < 126 else struct.pack("!BBH", 0x80 | opcode, 126, size) \
            if size < 65536 else struct.pack("!BBQ", 0x80 | opcode, 127, size)
        with self.lock:
            handler.connection.sendall(head + data)

    def shut(self, handler, code: int, why: bytes) -> None:
        """Say goodbye to a line that may be gone already; that must not take the line of the PC down with it."""
        try:
            self.send(handler, code.to_bytes(2, "big") + why, 0x8)
        except OSError:
            pass

    def stop(self) -> None:
        line, self.line = self.line, None
        for line in [line, *self.phones, *self.live.values()]:
            if line is None:
                continue
            try:
                line.connection.shutdown(2)
            except OSError:
                pass
        self.shutdown()
        self.server_close()


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: FakeRelay

    def log_message(self, *_args) -> None:
        pass

    def _say(self, status: int, data: bytes = b"") -> None:
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _may(self, pc: bool = False) -> bool:
        """False = the answer has been given."""
        who, known = self.server.who(self.headers.get("Authorization") or ""), self.server.known
        fine = who == "pc" or bool(who and not pc and (not known or who in known["ok"]))
        if not fine:
            self._say(410 if known and not pc and who in known["out"] else 404)
        self.who = who
        return fine

    def do_GET(self) -> None:
        box = self.server
        if self.path not in ("/health", "/pc", "/phone", "/live") or box.version < {"/phone": 2, "/live": 4}.get(self.path, 1):
            self._say(404)
        elif not self._may(self.path == "/pc"):
            pass
        elif self.path == "/health":
            self._say(200, json.dumps({"relay": 1, "version": box.version, "pc": box.line is not None}).encode())
        elif self.path == "/pc":
            self._line()
        elif self.path == "/live":
            self._live()
        else:
            self._phone()

    def do_POST(self) -> None:
        box = self.server
        letter = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if self.path != "/call":
            return self._say(404)
        if not self._may():
            return None
        box.letters.append(letter)
        box.count["call"] += 1
        line, name, got = box.line, os.urandom(16), []
        if line is None:
            return self._say(503, b'{"error":"pc_offline"}')
        event = threading.Event()
        box.waiting[name] = (event, got)
        box.send(line, name + letter, 0x2)
        event.wait(box.wait)
        del box.waiting[name]
        if not got:
            return self._say(504, b'{"error":"pc_silent"}')
        return self._say(409, b'{"error":"wrong_key"}') if got[0][0] else self._say(200, got[0][1:])

    def _shake(self) -> None:
        key = self.headers["Sec-WebSocket-Key"]
        proof = base64.b64encode(hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
        self.wfile.write(f"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                         f"Sec-WebSocket-Accept: {proof}\r\n\r\n".encode())
        self.close_connection = True

    def _frames(self):
        try:
            while True:
                first, second = self.rfile.read(2)
                size = second & 0x7F
                if size == 126:
                    size = int.from_bytes(self.rfile.read(2), "big")
                elif size == 127:
                    size = int.from_bytes(self.rfile.read(8), "big")
                mask = self.rfile.read(4)
                data = self.rfile.read(size)
                data = (int.from_bytes(data, "big") ^ int.from_bytes((mask * (size // 4 + 1))[:size], "big")).to_bytes(size, "big")
                if first & 0x0F == 0x8:
                    return
                if data == b"ping":
                    self.server.send(self, b"pong", 0x1)
                else:
                    yield data
        except (OSError, ValueError):
            pass

    def _live(self) -> None:
        """Letters over an open line, the same as ``carry`` in the worker."""
        box, name = self.server, os.urandom(8)
        self._shake()
        box.live[name] = self
        box.count["live"] += 1
        try:
            box.send(self, b"pc:1" if box.line else b"pc:0", 0x1)
            for data in self._frames():
                if len(data) < 9:
                    continue
                box.letters.append(data[8:])
                box.count["message"] += 1
                if box.line is None:
                    box.send(self, data[:8] + b"\x02", 0x2)
                else:
                    box.send(box.line, name + data, 0x2)
        except OSError:
            pass
        finally:
            box.live.pop(name, None)

    def _phone(self) -> None:
        box = self.server
        box.count["phone"] += 1
        self._shake()
        box.phones.append(self)
        try:
            box.send(self, b"pc:1" if box.line else b"pc:0", 0x1)
            for _data in self._frames():
                pass
        except OSError:
            pass
        finally:
            if self in box.phones:
                box.phones.remove(self)

    def _line(self) -> None:
        box = self.server
        self._shake()
        old, box.line = box.line, self
        if old is not None:
            box.shut(old, 4001, b"replaced")
        if box.version > 1:
            box.send(self, b"v%d" % box.version, 0x1)
        box.tell(b"pc:1")
        for data in self._frames():
            box.count["message"] += 1
            if data.split(b" ")[0] == b"ring":
                box.rings.append(data.decode())
                if box.version > 1:
                    words = data.decode().split(" ")
                    box.tell(b"ring", words[3].split(",") if len(words) > 3 else None)
            elif data.startswith(b"phones "):
                box.known = json.loads(data[7:])
                for phone in list(box.phones):
                    if phone.who not in (*box.known["ok"], "pc"):
                        box.shut(phone, 4003, b"signed out")
                        if phone in box.phones:
                            box.phones.remove(phone)
                for phone in list(box.live.values()):
                    if phone.who not in (*box.known["ok"], "pc"):
                        box.shut(phone, 4003, b"signed out")
            elif data[:8] in box.live:
                try:
                    box.send(box.live[data[:8]], data[8:], 0x2)
                except (KeyError, OSError):
                    pass
            elif data[:16] in box.waiting:
                event, got = box.waiting[data[:16]]
                got.append(data[16:])
                event.set()
        if box.line is self:
            box.line = None
            box.tell(b"pc:0")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=18790)
    ap.add_argument("--access", required=True)
    args = ap.parse_args()
    print(FakeRelay(args.access, args.port).url, flush=True)
    threading.Event().wait()
