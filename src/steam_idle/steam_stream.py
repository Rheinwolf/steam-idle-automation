"""Steam's own list of changes, read without an account.

Every change to an app or a package gets the next number in Steam's product database. A Steam client
asks "what changed since number N?" and gets the ids; the details of a package follow in a second
question. Steam answers both to an *anonymous* sign-in, so no name, password or cookie is involved.

The talk goes over an encrypted WebSocket to one of the servers Steam's public directory names. A
message is ``uint32 kind | uint32 length of the header | header | body``; header and body are in
protobuf's wire format. Only the few fields needed here are read and written, so no extra library is
necessary.
"""
from __future__ import annotations

import base64
import json
import os
import random
import re
import socket
import ssl
import struct
import time
import urllib.parse
import urllib.request
import zlib
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Iterator, Optional

from .steam_login import encode_ws_frame

DIRECTORY_URL = "https://api.steampowered.com/ISteamDirectory/GetCMListForConnect/v1/"
SERVER_SUFFIX = ".steamserver.net"      # nothing else is ever talked to
PROTOCOL = 65580
ANONYMOUS = 0x01A0000000000000          # universe 1, account type 10 (anonymous user), number 0
OS_TYPE = 16                            # Windows 10
PROTO_BIT = 0x80000000
MAX_MESSAGE = 64 * 1024 * 1024
BATCH = 250                             # packages per question
APP_BATCH = 50                          # apps per question: their records are far longer
HEARTBEAT = 8.0                         # Steam wants a sign of life every nine seconds

E_MULTI, E_HEARTBEAT, E_LOGON_ANSWER, E_LOGGED_OFF = 1, 703, 751, 757
E_LOGON, E_HELLO = 5514, 9805
E_CHANGES, E_CHANGES_ANSWER, E_PRODUCTS, E_PRODUCTS_ANSWER = 8901, 8902, 8903, 8904


class StreamError(RuntimeError):
    """Steam's servers cannot be reached or answered something unexpected."""


# -- protobuf wire format ----------------------------------------------------------------------------
def varint(n: int) -> bytes:
    out = bytearray()
    while True:
        low, n = n & 0x7F, n >> 7
        out.append(low | (0x80 if n else 0))
        if not n:
            return bytes(out)


def number(tag: int, value: int) -> bytes:
    return varint(tag << 3) + varint(value)


def block(tag: int, value: bytes) -> bytes:
    return varint(tag << 3 | 2) + varint(len(value)) + value


def fixed64(tag: int, value: int) -> bytes:
    return varint(tag << 3 | 1) + struct.pack("<Q", value)


def _read_varint(data: bytes, pos: int) -> tuple[int, int]:
    value = shift = 0
    while True:
        if pos >= len(data) or shift > 63:
            raise StreamError("broken message")
        byte = data[pos]
        pos += 1
        value |= (byte & 0x7F) << shift
        shift += 7
        if byte < 0x80:
            return value, pos


def read_fields(data: bytes) -> dict[int, list[Any]]:
    """``{field number: [values]}``; numbers as ``int``, everything with a length as ``bytes``."""
    out: dict[int, list[Any]] = {}
    pos = 0
    while pos < len(data):
        key, pos = _read_varint(data, pos)
        kind = key & 7
        if kind == 0:
            value, pos = _read_varint(data, pos)
        else:
            if kind == 2:
                size, pos = _read_varint(data, pos)
            elif kind in (1, 5):
                size = 8 if kind == 1 else 4
            else:
                raise StreamError("broken message")
            raw = data[pos:pos + size]
            if len(raw) != size:
                raise StreamError("broken message")
            pos += size
            value = raw if kind == 2 else int.from_bytes(raw, "little")
        out.setdefault(key >> 3, []).append(value)
    return out


def _first(fields: dict[int, list[Any]], tag: int, default: Any = 0) -> Any:
    return fields[tag][0] if fields.get(tag) else default


# -- the package record --------------------------------------------------------------------------------
def read_package(data: bytes) -> dict[str, Any]:
    """Steam's binary key/value text of one package (four bytes with its number come first)."""
    def text(pos: int) -> tuple[str, int]:
        end = data.find(b"\0", pos)
        if end < 0:
            raise StreamError("broken package")
        return data[pos:end].decode("utf-8", "replace"), end + 1

    def level(pos: int, depth: int) -> tuple[dict[str, Any], int]:
        out: dict[str, Any] = {}
        while True:
            if pos >= len(data) or depth > 16:
                raise StreamError("broken package")
            kind, pos = data[pos], pos + 1
            if kind in (8, 11):
                return out, pos
            name, pos = text(pos)
            if kind == 0:
                value, pos = level(pos, depth + 1)
            elif kind == 1:
                value, pos = text(pos)
            else:
                form = {2: "<i", 3: "<f", 4: "<i", 6: "<i", 7: "<Q", 10: "<q"}.get(kind)
                if form is None or pos + struct.calcsize(form) > len(data):
                    raise StreamError("broken package")
                value = struct.unpack_from(form, data, pos)[0]
                pos += struct.calcsize(form)
            out[name] = value

    root = level(4, 0)[0]
    body = next(iter(root.values()), {})
    return body if isinstance(body, dict) else {}


_TEXT_PART = re.compile(r'"((?:[^"\\]|\\.)*)"|([{}])')


def read_app(text: str) -> dict[str, str]:
    """``type``, ``name`` and ``parent`` from Steam's text record of one app; empty: it says nothing to strangers."""
    path: list[str] = []
    key: Optional[str] = None
    out: dict[str, str] = {}
    for part in _TEXT_PART.finditer(text):
        word, brace = part.group(1), part.group(2)
        if brace == "{":
            path.append((key or "").lower())
            key = None
        elif brace == "}":
            if path[-2:] == ["appinfo", "common"] or not path:
                break                                   # everything asked for stands in this part
            path.pop()
        elif key is None:
            key = word
        else:
            if path[-2:] == ["appinfo", "common"] and key.lower() in ("type", "name", "parent"):
                out[key.lower()] = word
            key = None
    return out


# -- the line to Steam -----------------------------------------------------------------------------------
class WebSocketLine:
    """One encrypted WebSocket; goes through the system's HTTPS proxy when there is one."""

    def __init__(self, host: str, port: int, timeout: float, *, path: str = "/cmsocket/", headers: str = "",
                 tls: bool = True) -> None:
        self._buffer = b""
        proxy = None if urllib.request.proxy_bypass(host) else urllib.request.getproxies().get("https")
        way = urllib.parse.urlsplit(proxy if "://" in proxy else f"http://{proxy}") if proxy else None
        raw = socket.create_connection((way.hostname, way.port or 8080) if way else (host, port), timeout)
        try:
            self._sock: Any = raw
            if way:
                login = ""
                if way.username:
                    pair = f"{urllib.parse.unquote(way.username)}:{urllib.parse.unquote(way.password or '')}"
                    login = f"Proxy-Authorization: Basic {base64.b64encode(pair.encode()).decode()}\r\n"
                self._request(f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n{login}\r\n", 200)
            if tls:
                context = ssl.create_default_context()
                context.minimum_version = ssl.TLSVersion.TLSv1_2
                self._sock = context.wrap_socket(raw, server_hostname=host)
            key = base64.b64encode(os.urandom(16)).decode()
            self._request(f"GET {path} HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                          f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n{headers}\r\n", 101)
        except BaseException:
            self.close()
            raise

    def _request(self, text: str, wanted: int) -> None:
        self._sock.sendall(text.encode("ascii"))
        while b"\r\n\r\n" not in self._buffer:
            if len(self._buffer) > 65536:
                raise StreamError("no answer")
            self._more()
        head, self._buffer = self._buffer.split(b"\r\n\r\n", 1)
        words = head.split(None, 2)
        if len(words) < 2 or words[1] != str(wanted).encode():
            raise StreamError(f"HTTP {words[1].decode('ascii', 'replace') if len(words) > 1 else '?'}")

    def _more(self) -> None:
        chunk = self._sock.recv(65536)
        if not chunk:
            raise StreamError("connection closed")
        self._buffer += chunk

    def _take(self, size: int) -> bytes:
        parts, have = [self._buffer], len(self._buffer)
        while have < size:
            chunk = self._sock.recv(65536)
            if not chunk:
                raise StreamError("connection closed")
            parts.append(chunk)
            have += len(chunk)
        data = b"".join(parts)
        self._buffer = data[size:]
        return data[:size]

    def send(self, message: bytes) -> None:
        self._sock.sendall(encode_ws_frame(message, opcode=0x2))

    def receive(self, timeout: float) -> bytes:
        self._sock.settimeout(max(0.1, timeout))
        out = b""
        while True:
            first, data = self._frame(len(out))
            code = first & 0x0F
            if code == 0x8:
                raise StreamError("connection closed")
            if code == 0x9:
                self._sock.sendall(encode_ws_frame(data, opcode=0xA))
            elif code in (0x0, 0x2):
                out += data
                if first & 0x80:
                    return out

    def _frame(self, have: int = 0) -> tuple[int, bytes]:
        """First byte (last part? kind?) and content of the next frame."""
        first, second = self._take(2)
        size = second & 0x7F
        if size == 126:
            size = int.from_bytes(self._take(2), "big")
        elif size == 127:
            size = int.from_bytes(self._take(8), "big")
        if size + have > MAX_MESSAGE or second & 0x80:
            raise StreamError("broken message")
        return first, self._take(size)

    def close(self) -> None:
        try:
            self._sock.close()
        except OSError:
            pass


def find_servers(opener: Callable[..., Any] = urllib.request.urlopen, limit: int = 12) -> list[tuple[str, int]]:
    """Servers near you, least busy first. Port 443 comes first: firewalls let it through."""
    query = urllib.parse.urlencode({"cellid": 0, "cmtype": "websockets", "format": "json"})
    try:
        with opener(urllib.request.Request(f"{DIRECTORY_URL}?{query}"), timeout=15) as answer:
            rows = json.loads(answer.read().decode("utf-8", "replace"))["response"]["serverlist"]
        found = []
        for row in rows:
            host, _, port = str(row.get("endpoint", "")).rpartition(":")
            if row.get("type") == "websockets" and host.endswith(SERVER_SUFFIX) and port.isdigit():
                found.append((port != "443", float(row.get("wtd_load") or 0), host, int(port)))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise StreamError(f"Steam's server list: {exc}") from exc
    if not found:
        raise StreamError("Steam's server list is empty")
    return [(host, port) for _far, _load, host, port in sorted(found)[:limit]]


@dataclass(frozen=True)
class Changes:
    number: int = 0                                     # Steam's newest number
    packages: list[int] = field(default_factory=list)
    apps: list[int] = field(default_factory=list)
    packages_lost: bool = False                         # too long ago: Steam no longer knows what changed
    apps_lost: bool = False


class SteamStream:
    """One anonymous visit. Use it as a context manager; every method may raise :class:`StreamError`."""

    def __init__(self, line: Any, timeout: float = 25.0, clock: Callable[[], float] = time.monotonic) -> None:
        self.line, self.timeout, self._clock = line, timeout, clock
        self._steam_id, self._session, self._job = ANONYMOUS, 0, 0
        self._waiting: list[tuple[int, bytes]] = []
        self._beat_at = clock() + HEARTBEAT

    @classmethod
    def open(cls, timeout: float = 25.0, tries: int = 3,
             connect: Callable[[str, int, float], Any] = WebSocketLine,
             servers: Callable[[], list[tuple[str, int]]] = find_servers) -> "SteamStream":
        """Sign in at one of the near servers; another one is tried when a server does not answer."""
        near, last = servers()[:6], None
        random.shuffle(near)
        for host, port in near[:tries]:
            line = None
            try:
                line = connect(host, port, min(timeout, 12.0))
                stream = cls(line, timeout)
                stream.sign_in()
                return stream
            except (OSError, StreamError) as exc:
                last = exc
                if line is not None:
                    line.close()
        raise StreamError(str(last) or last.__class__.__name__)

    def __enter__(self) -> "SteamStream":
        return self

    def __exit__(self, *_exc: Any) -> None:
        self.line.close()

    # -- messages ----------------------------------------------------------------------------------------
    def _send(self, kind: int, body: bytes = b"", job: int = 0) -> None:
        head = fixed64(1, self._steam_id) + number(2, self._session) + (fixed64(10, job) if job else b"")
        try:
            self.line.send(struct.pack("<II", kind | PROTO_BIT, len(head)) + head + body)
        except OSError as exc:
            raise StreamError(str(exc) or exc.__class__.__name__) from exc

    def _unpack(self, message: bytes, depth: int = 0) -> Iterator[tuple[int, bytes]]:
        if len(message) < 8:
            return
        kind, size = struct.unpack_from("<II", message)
        if not kind & PROTO_BIT or 8 + size > len(message):
            return                                       # an old-style message: nothing we asked for
        kind, body = kind & ~PROTO_BIT, message[8 + size:]
        if kind != E_MULTI:
            if kind == E_LOGON_ANSWER:
                head = read_fields(message[8:8 + size])
                self._steam_id, self._session = _first(head, 1, ANONYMOUS), _first(head, 2)
            yield kind, body
            return
        if depth > 3:
            raise StreamError("broken message")
        fields = read_fields(body)
        inner = _first(fields, 2, b"")
        if _first(fields, 1):
            unzip = zlib.decompressobj(31)
            try:
                inner = unzip.decompress(inner, MAX_MESSAGE)
            except zlib.error as exc:
                raise StreamError("broken message") from exc
            if unzip.unconsumed_tail:
                raise StreamError("message too long")
        pos = 0
        while pos + 4 <= len(inner):
            size = struct.unpack_from("<I", inner, pos)[0]
            yield from self._unpack(inner[pos + 4:pos + 4 + size], depth + 1)
            pos += 4 + size

    def _wait(self, wanted: int) -> dict[int, list[Any]]:
        until = self._clock() + self.timeout
        while True:
            while self._waiting:
                kind, body = self._waiting.pop(0)
                if kind == wanted:
                    return read_fields(body)
                if kind == E_LOGGED_OFF:
                    raise StreamError("signed out by Steam")
            left = until - self._clock()
            if left <= 0:
                raise StreamError("no answer")
            try:
                self._waiting += self._unpack(self.line.receive(left))
            except OSError as exc:
                raise StreamError(str(exc) or exc.__class__.__name__) from exc

    def _ask(self, kind: int, body: bytes, answer: int) -> dict[int, list[Any]]:
        if self._clock() >= self._beat_at:
            self._send(E_HEARTBEAT)
            self._beat_at = self._clock() + HEARTBEAT
        self._job += 1
        self._send(kind, body, self._job)
        return self._wait(answer)

    # -- questions -----------------------------------------------------------------------------------------
    def sign_in(self) -> None:
        self._send(E_HELLO, number(1, PROTOCOL))
        self._send(E_LOGON, number(1, PROTOCOL) + block(6, b"english") + number(7, OS_TYPE))
        result = _first(self._wait(E_LOGON_ANSWER), 1, 2)
        if result != 1:
            raise StreamError(f"Steam refuses the anonymous sign-in (code {result})")

    def changes(self, since: int) -> Changes:
        answer = self._ask(E_CHANGES, number(1, max(1, since)) + number(2, 1) + number(3, 1), E_CHANGES_ANSWER)

        def ids(tag: int) -> list[int]:
            return sorted({_first(read_fields(row), 1) for row in answer.get(tag, [])} - {0})

        everything = bool(_first(answer, 3))
        return Changes(_first(answer, 1), ids(4), ids(5), everything or bool(_first(answer, 7)),
                       everything or bool(_first(answer, 6)))

    def packages(self, ids: Iterable[int], keep_on: Callable[[], bool] = lambda: True
                 ) -> Iterator[tuple[list[dict[str, Any]], int]]:
        """Per question: the packages Steam tells everybody about, and how many of the ids exist at all.

        Packages that cost money keep their details to themselves, free ones do not.
        """
        todo = list(ids)
        for start in range(0, len(todo), BATCH):
            if not keep_on():
                return
            part = todo[start:start + BATCH]
            body = b"".join(block(1, number(1, i)) for i in part) + number(3, 0)
            answer = self._ask(E_PRODUCTS, body, E_PRODUCTS_ANSWER)
            found: list[dict[str, Any]] = []
            unknown = 0
            while True:
                unknown += len(answer.get(4, []))
                for row in answer.get(3, []):
                    raw = _first(read_fields(row), 5, b"")
                    if raw:
                        try:
                            found.append(read_package(raw))
                        except StreamError:
                            pass                          # one odd package must not hide the others
                if not _first(answer, 6):
                    break
                answer = self._wait(E_PRODUCTS_ANSWER)
            yield found, len(part) - unknown

    def app_facts(self, ids: Iterable[int], keep_on: Callable[[], bool] = lambda: True) -> dict[int, dict[str, str]]:
        """v4.0.6: what Steam's product database itself calls these apps, also those the Store no longer shows."""
        todo, out = list(ids), {}
        for start in range(0, len(todo), APP_BATCH):
            if not keep_on():
                break
            body = b"".join(block(2, number(1, i)) for i in todo[start:start + APP_BATCH]) + number(3, 0)
            answer = self._ask(E_PRODUCTS, body, E_PRODUCTS_ANSWER)
            while True:
                for row in answer.get(1, []):
                    fields = read_fields(row)
                    facts = read_app(_first(fields, 5, b"").decode("utf-8", "replace"))
                    if facts:
                        out[_first(fields, 1)] = facts
                if not _first(answer, 6):
                    break
                answer = self._wait(E_PRODUCTS_ANSWER)
        return out
