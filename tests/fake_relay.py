"""A stand-in for relay_worker.js on 127.0.0.1, for the tests of the PC program and the phone apps.

``python tests/fake_relay.py --port 18790 --access <key of the PC>`` runs it alone.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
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
        self.rings: list[str] = []
        self.lock = threading.Lock()
        self.waiting: dict[bytes, tuple[threading.Event, list[bytes]]] = {}
        self.letters: list[bytes] = []      # what Cloudflare would see
        self.wait = 5.0
        self.version = rr.RELAY_VERSION      # 1 = the box before v4.7.5
        self.url = f"http://127.0.0.1:{self.server_port}"
        threading.Thread(target=self.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()

    def tell(self, word: bytes) -> None:
        for phone in list(self.phones):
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

    def stop(self) -> None:
        line, self.line = self.line, None
        for line in [line, *self.phones]:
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

    def _may(self, *keys: str) -> bool:
        return self.headers.get("Authorization") in ["Bearer " + k for k in keys]

    def do_GET(self) -> None:
        box = self.server
        if self.path == "/health" and self._may(box.pc_key, box.phone_key):
            self._say(200, json.dumps({"relay": 1, "version": box.version, "pc": box.line is not None}).encode())
        elif self.path == "/pc" and self._may(box.pc_key):
            self._line()
        elif self.path == "/phone" and box.version > 1 and self._may(box.pc_key, box.phone_key):
            self._phone()
        else:
            self._say(404)

    def do_POST(self) -> None:
        box = self.server
        letter = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if self.path != "/call" or not self._may(box.pc_key, box.phone_key):
            return self._say(404)
        box.letters.append(letter)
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

    def _phone(self) -> None:
        box = self.server
        self._shake()
        box.phones.append(self)
        try:
            box.send(self, b"pc:1" if box.line else b"pc:0", 0x1)
            for _data in self._frames():
                pass
        except OSError:
            pass
        finally:
            box.phones.remove(self)

    def _line(self) -> None:
        box = self.server
        self._shake()
        old, box.line = box.line, self
        if old is not None:
            box.send(old, (4001).to_bytes(2, "big") + b"replaced", 0x8)
        if box.version > 1:
            box.send(self, b"v%d" % box.version, 0x1)
        box.tell(b"pc:1")
        for data in self._frames():
            if data.split(b" ")[0] == b"ring":
                box.rings.append(data.decode())
                if box.version > 1:
                    box.tell(b"ring")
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
