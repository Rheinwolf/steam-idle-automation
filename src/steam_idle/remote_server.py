"""Phone remote: a tiny web server that serves the remote page and a JSON API.

The API is documented in ``docs/REMOTE_API.md``.

Security: every API call needs the 8-character pairing code (``Authorization:
Bearer <code>``) or, from v3.6.5, a one-time code made from the pairing secret
(``Authorization: SIA-OTP <8 digits>``, TOTP/RFC 6238, see ``remote_tls``). After ``max_failures`` wrong codes an address is locked out
for ``lockout_seconds``. With encryption on (the default) the server speaks
HTTPS with a certificate the PC made itself (``remote_tls``); the phone pins its
fingerprint from the QR code. Without it the server speaks plain HTTP.
"""
from __future__ import annotations

import hmac
import json
import re
import secrets
import socket
import ssl
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Collection, Optional, Protocol
from urllib.parse import parse_qs, quote, urlsplit

from . import os_name, ping_history, remote_details, remote_tls

API_VERSION = 1
APP_NAME = "Desktop app"
# What a client (the web page today, a native app later) may rely on. Bump
# API_VERSION only for breaking changes; new features go into CAPABILITIES.
CAPABILITIES = (
    "status", "games", "log", "events",
    "action:playtime_start", "action:playtime_stop", "action:achievements_start", "action:achievements_stop",
    "action:free_start", "action:free_stop", "action:library_reload", "action:set_playtime_slots",
    "action:game_toggle", "otp", "discover",
    "push", "action:push_on", "action:push_off", "action:push_test",
    "game", "achievements", "details",
    "steam_login", "action:steam_login_start", "action:steam_login_cancel",
    "relay",
    "events_wait", "action:notify_test",
    "pings",
    "log_page",
)
EVENT_POLL_SECONDS = 5.0
EVENT_WAIT_MAX = 300                    # seconds a phone may wait for news in one request (v4.7.5)
EVENT_WAITERS = 16                      # requests that wait at the same time; one more is answered at once
EVENT_WAIT_STEP = 30.0
DEFAULT_PORT = 8765
DISCOVER_MAGIC = b"SIA-DISCOVER/1"
DISCOVER_MIN_BYTES = 64     # a request must be at least as big as the answer (no amplification)
DISCOVER_MAX_PER_SECOND = 5
MAX_TRACKED_ADDRESSES = 4096  # wrong-code bookkeeping is capped at this many addresses
TOKEN_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # no 0/O, 1/I/L
LISTS = ("playtime", "achievements", "free")


def _find_asset(name: str) -> Optional[Path]:
    """The page lives next to this module; the icon in ``assets/`` (source tree or PyInstaller bundle)."""
    import sys
    here = Path(__file__).resolve().parent
    candidates = [here / "remote_web" / name, here.parent.parent / "assets" / name]
    base = getattr(sys, "_MEIPASS", None)
    if base:
        candidates += [Path(base) / "steam_idle" / "remote_web" / name, Path(base) / "assets" / name]
    for c in candidates:
        if c.is_file():
            return c
    return None


def generate_token() -> str:
    return "".join(secrets.choice(TOKEN_ALPHABET) for _ in range(8))


def normalize_token(raw: str) -> str:
    """'abcd-efgh ' -> 'ABCDEFGH': the phone may type the code any way."""
    return re.sub(r"[^A-Z0-9]", "", (raw or "").upper())


def pretty_token(token: str) -> str:
    t = normalize_token(token)
    return f"{t[:4]}-{t[4:]}" if len(t) == 8 else t


def token_matches(given: str, expected: str) -> bool:
    exp = normalize_token(expected)
    if not exp:
        return False
    return hmac.compare_digest(normalize_token(given).encode(), exp.encode())


def address_kind(ip: str) -> str:
    """'home' (private LAN), 'tailscale' (100.64.0.0/10) or 'other'."""
    try:
        p = [int(x) for x in ip.split(".")]
    except ValueError:
        return "other"
    if len(p) != 4:
        return "other"
    if p[0] == 100 and 64 <= p[1] <= 127:
        return "tailscale"
    if p[0] == 192 and p[1] == 168 or p[0] == 10 or (p[0] == 172 and 16 <= p[1] <= 31):
        return "home"
    return "other"


def local_addresses() -> list[tuple[str, str]]:
    """The PC's IPv4 addresses a phone can use as (ip, kind), home network first."""
    found: list[str] = []
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip not in found:
                found.append(ip)
    except OSError:
        pass
    # The address of the default route (works even when the host name resolves to 127.0.0.1).
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # TEST-NET, nothing is sent
            ip = s.getsockname()[0]
            if ip not in found:
                found.insert(0, ip)
    except OSError:
        pass
    order = {"home": 0, "tailscale": 1, "other": 2}
    out = [(ip, address_kind(ip)) for ip in found if not ip.startswith("127.") and not ip.startswith("169.254.")]
    out.sort(key=lambda x: order[x[1]])
    return out


def used_address(addresses: list[tuple[str, str]], wanted: str) -> int:
    """Index of the address for the QR code: the chosen one; while it is gone, one of the same kind,
    else the first. -1 = there is none."""
    kinds = [kind for _ip, kind in addresses]
    for i, (ip, _kind) in enumerate(addresses):
        if ip == wanted:
            return i
    if wanted and address_kind(wanted) in kinds:
        return kinds.index(address_kind(wanted))
    return 0 if addresses else -1


def remote_url(ip: str, port: int, token: str = "", fingerprint: str = "", secret: str = "") -> str:
    """Link for the QR code. With a certificate fingerprint it is ``https`` and carries
    the fingerprint (``fp``, base64url) and the pairing secret (``s``) for pinning."""
    scheme = "https" if fingerprint else "http"
    params = []
    if token:
        params.append(f"t={normalize_token(token)}")
    if fingerprint:
        params.append(f"fp={remote_tls.fingerprint_b64(fingerprint)}")
        if secret:
            params.append(f"s={quote(secret, safe='')}")  # own passwords may hold & = # …
    return f"{scheme}://{ip}:{port}/" + ("?" + "&".join(params) if params else "")


def page(rows: list[dict], offset: int, limit: int) -> dict:
    total = len(rows)
    start = min(max(0, offset), total)
    return {"total": total, "offset": start, "items": rows[start:start + limit]}


def pause_reason(mode: str, *, own_play: bool, other: Collection[str], schedule: Collection[str],
                 steam_down: bool = False) -> str:
    """``paused`` of a mode in the status (v4.3.5): why its games wait, "" when they do not."""
    if steam_down:
        return "steam"
    if own_play:
        return "own_play"
    if mode in other:
        return "other_device"
    return "schedule" if mode in schedule else ""


def app_label() -> str:
    """The name for the status answer. Phone apps up to v4.7.8 show it as it is (they only turn "python"
    into "Python/Tkinter"), newer ones make their own from ``os``. The ping keeps "python": programs look for it."""
    system = os_name.os_name()
    return f"{APP_NAME} ({system})" if system else APP_NAME


def ping_info(app_kind: str, version: str, tls: bool = False) -> dict:
    """Unauthenticated hello: lets a client recognise the PC before pairing.
    ``time`` lets a phone correct its clock for the one-time codes."""
    caps = list(CAPABILITIES) + (["tls"] if tls else [])
    return {"app": app_kind, "version": version, "api": API_VERSION, "name": socket.gethostname(),
            "tls": tls, "capabilities": caps, "time": int(time.time())}


def discover_answer(request: bytes, port: int, pair_secret: str, tls: bool) -> Optional[bytes]:
    """Answer to a UDP broadcast of the phone app looking for its PC at a new address.
    Only the port and a secret-derived ID (``remote_tls.pc_id``) – no name, no code."""
    if not pair_secret or len(request) < DISCOVER_MIN_BYTES or not request.startswith(DISCOVER_MAGIC):
        return None
    body = json.dumps({"sia": 1, "port": int(port), "id": remote_tls.pc_id(pair_secret), "tls": bool(tls)},
                      separators=(",", ":")).encode("ascii")
    return body if len(body) <= len(request) else None


class DiscoveryResponder:
    """Listens for the phone's broadcast on UDP ``port`` (the same number as the web server)."""

    def __init__(self, server: "RemoteServer") -> None:
        self.server = server
        self._sock: Optional[socket.socket] = None
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def start(self, port: int, host: str = "0.0.0.0") -> bool:
        self.stop()
        sock = None
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            if sys.platform == "win32" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            sock.bind((host, port))
            sock.settimeout(1.0)
        except OSError:
            if sock is not None:
                sock.close()
            return False  # the phone then simply cannot find a moved PC by itself
        self._sock = sock
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._loop, args=(sock, self._stop), name="remote-discover",
                                        daemon=True)
        self._thread.start()
        return True

    def _loop(self, sock: socket.socket, stop: threading.Event) -> None:
        window, count = 0, 0
        while not stop.is_set():
            try:
                data, addr = sock.recvfrom(512)
            except socket.timeout:
                continue
            except OSError:
                if stop.is_set():
                    return
                continue
            now = int(time.monotonic())
            if now != window:
                window, count = now, 0
            count += 1
            if count > DISCOVER_MAX_PER_SECOND:
                continue
            srv = self.server
            answer = discover_answer(data, srv.port, srv.pair_secret, srv.encrypted)
            if answer is not None:
                try:
                    sock.sendto(answer, addr)
                except OSError:
                    pass

    def stop(self) -> None:
        self._stop.set()
        sock, self._sock = self._sock, None
        if sock is not None:
            try:
                sock.close()
            except OSError:
                pass
        self._thread = None


def manifest() -> dict:
    return {
        "name": "Steam Idle Remote",
        "short_name": "Steam Idle",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0e141b",
        "theme_color": "#0e141b",
        "icons": [{"src": "/icon.png", "sizes": "256x256", "type": "image/png"}],
    }


class EventFeed:
    """Turns successive status snapshots into events (run started/finished/stopped,
    game finished, packages added). Clients fetch them with ``GET /api/v1/events?since=N``
    and can show them as notifications. Kinds and fields are language-neutral."""

    MODES = ("playtime", "achievements", "free")

    def __init__(self, maxlen: int = 500) -> None:
        self.maxlen = maxlen
        self.events: list[dict] = []
        self.seq = 0
        self._last: Optional[dict] = None
        self._lock = threading.Condition()
        self._round, self._waiting = 0, 0

    def emit(self, kind: str, **data: Any) -> dict:
        with self._lock:
            self.seq += 1
            ev = {"seq": self.seq, "time": int(time.time()), "kind": kind, **data}
            self.events.append(ev)
            if len(self.events) > self.maxlen:
                del self.events[: len(self.events) - self.maxlen]
            self._lock.notify_all()
            return ev

    def wait(self, seq: int, seconds: float, still_here: Callable[[], None] = lambda: None) -> bool:
        """Until there is something else than ``seq``, at most ``seconds``. False = did not wait, too many do already.
        ``still_here`` is called every now and then meanwhile."""
        end = time.monotonic() + seconds
        with self._lock:
            if self._waiting >= EVENT_WAITERS:
                return False
            self._waiting += 1
            begun = self._round
            try:
                while self.seq == seq and self._round == begun:
                    left = end - time.monotonic()
                    if left <= 0:
                        break
                    self._lock.wait(min(left, EVENT_WAIT_STEP))
                    still_here()
            finally:
                self._waiting -= 1
        return True

    def release(self) -> None:
        """Everybody who waits gets an answer now."""
        with self._lock:
            self._round += 1
            self._lock.notify_all()

    def since(self, seq: int) -> dict:
        with self._lock:
            return {"seq": self.seq, "events": [e for e in self.events if e["seq"] > seq]}

    def observe(self, status: dict) -> list[dict]:
        """Compares with the previous snapshot and records what changed."""
        out: list[dict] = []
        prev = self._last
        self._last = status
        if prev is None:
            return out
        for mode in self.MODES:
            was = bool((prev.get(mode) or {}).get("running"))
            now = bool((status.get(mode) or {}).get("running"))
            if now and not was:
                out.append(self.emit(f"{mode}_started"))
            elif was and not now:
                left = (status.get(mode) or {}).get("open_games" if mode == "achievements" else "open", 1)
                if mode == "free":
                    left = (status.get(mode) or {}).get("waiting", 1)
                out.append(self.emit(f"{mode}_finished" if not left else f"{mode}_stopped"))
            if mode != "free":
                was_sb = bool((prev.get(mode) or {}).get("standby"))
                now_sb = bool((status.get(mode) or {}).get("standby"))
                if now_sb and not was_sb:
                    out.append(self.emit(f"{mode}_standby"))
        before = {(g.get("mode"), g.get("appid")): g for g in prev.get("active") or []}
        after = {(g.get("mode"), g.get("appid")) for g in status.get("active") or []}
        for key, g in before.items():
            if key not in after and key[0] == "playtime" and float(g.get("progress") or 0) >= 0.98:
                out.append(self.emit("game_finished", appid=g.get("appid"), name=g.get("name"), mode=key[0]))
        c0 = int((prev.get("free") or {}).get("claimed_session") or 0)
        c1 = int((status.get("free") or {}).get("claimed_session") or 0)
        if c1 > c0:
            out.append(self.emit("free_claimed", count=c1 - c0, total=c1))
        return out


class RemoteBridge(Protocol):
    def remote_status(self) -> dict: ...
    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict: ...
    def remote_log(self, n: int) -> list[str]: ...
    def remote_action(self, action: str, body: dict) -> dict: ...


class RemoteServer:
    """Runs the HTTP server in a background thread. ``bridge`` methods are called
    from that thread: the Tk app wraps them so they run on the UI thread."""

    def __init__(self, bridge: RemoteBridge, *, version: str, app_kind: str = "python",
                 max_failures: int = 10, lockout_seconds: float = 60.0) -> None:
        self.bridge = bridge
        self.version = version
        self.app_kind = app_kind
        self.max_failures = max_failures
        self.lockout_seconds = lockout_seconds
        self.token = ""
        self._httpd: Optional[ThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._failures: dict[str, int] = {}
        self._locked_until: dict[str, float] = {}
        self.feed = EventFeed()
        self._watch_stop = threading.Event()
        self._watch_thread: Optional[threading.Thread] = None
        self.tls: Optional[remote_tls.CertInfo] = None
        self.pair_secret = ""
        self._ssl: Optional[ssl.SSLContext] = None
        self.discovery = DiscoveryResponder(self)
        self.seen: dict[str, float] = {}        # kind of address -> when a phone with the right code asked last

    @property
    def running(self) -> bool:
        return self._httpd is not None

    @property
    def port(self) -> int:
        return self._httpd.server_address[1] if self._httpd else 0

    def start(self, port: int, token: str, host: str = "0.0.0.0",
              tls: Optional[remote_tls.CertInfo] = None, pair_secret: str = "") -> None:
        """Starts listening (restarts when running). Raises OSError when the port is taken,
        ``ssl.SSLError`` when the certificate files cannot be used."""
        self.stop()
        self.token = token
        self.pair_secret = pair_secret
        self._failures.clear()
        self._locked_until.clear()
        self.tls = tls
        self._ssl = None
        if tls is not None:
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.minimum_version = ssl.TLSVersion.TLSv1_2
            ctx.load_cert_chain(str(tls.cert_file), str(tls.key_file))
            self._ssl = ctx
        handler = _make_handler(self)
        httpd = _RemoteHTTPServer((host, port), handler)
        httpd.ssl_context = self._ssl
        httpd.daemon_threads = True
        self._httpd = httpd
        self._thread = threading.Thread(target=httpd.serve_forever, name="remote-server", daemon=True)
        self._thread.start()
        self._watch_stop = threading.Event()
        self._watch_thread = threading.Thread(target=self._watch, args=(self._watch_stop,),
                                              name="remote-events", daemon=True)
        self._watch_thread.start()
        self.discovery.start(self.port, host)

    @property
    def encrypted(self) -> bool:
        return self._ssl is not None

    def reload_tls(self, tls: remote_tls.CertInfo) -> None:
        """Switches to a renewed certificate; new connections use it right away."""
        if self._ssl is not None:
            self._ssl.load_cert_chain(str(tls.cert_file), str(tls.key_file))
            self.tls = tls

    def _watch(self, stop: threading.Event) -> None:
        """Feeds the event list from a status snapshot every few seconds."""
        last_logged = 0.0
        while not stop.wait(EVENT_POLL_SECONDS):
            try:
                self.feed.observe(self.bridge.remote_status())
            except Exception as exc:  # noqa: BLE001 - next tick tries again (e.g. UI busy)
                if time.monotonic() - last_logged > 60:
                    last_logged = time.monotonic()
                    try:
                        from .debug_log import dlog_debug
                        dlog_debug("remote", f"event feed status failed: {exc.__class__.__name__}")
                    except Exception:  # noqa: BLE001
                        pass

    def stop(self) -> None:
        self._watch_stop.set()
        self.feed.release()
        self.discovery.stop()
        httpd, self._httpd = self._httpd, None
        if httpd is not None:
            httpd.shutdown()
            httpd.server_close()
        self._thread = None

    def note_phone(self, ip: str) -> None:
        """Letters from the road come from this PC itself; the letter box counts those."""
        if not ip.startswith("127."):
            self.seen[address_kind(ip)] = time.time()

    # -- auth -----------------------------------------------------------------
    def check_auth(self, ip: str, header: str) -> int:
        """200 = ok, 401 = wrong code, 429 = locked out."""
        now = time.monotonic()
        with self._lock:
            until = self._locked_until.get(ip)
            if until is not None:
                if now < until:
                    return 429
                self._locked_until.pop(ip, None)
                self._failures.pop(ip, None)
            low = header.lower()
            if low.startswith("sia-otp "):
                ok = remote_tls.otp_matches(header[8:], self.pair_secret)
            else:
                ok = token_matches(header[7:] if low.startswith("bearer ") else "", self.token)
            if ok:
                self._failures.pop(ip, None)
                return 200
            n = self._failures.get(ip, 0) + 1
            self._failures[ip] = n
            if n >= self.max_failures:
                self._locked_until[ip] = now + self.lockout_seconds
            # Bounded memory: many addresses guessing cannot grow these tables forever.
            for table in (self._failures, self._locked_until):
                while len(table) > MAX_TRACKED_ADDRESSES:
                    table.pop(next(iter(table)))
            return 401


class _RemoteHTTPServer(ThreadingHTTPServer):
    """On Windows SO_REUSEADDR lets a second program bind the same port and steal
    requests, so a taken port must fail there: exclusive use instead."""

    allow_reuse_address = sys.platform != "win32"
    ssl_context: Optional[ssl.SSLContext] = None

    def get_request(self):  # type: ignore[override]
        sock, addr = super().get_request()
        ctx = self.ssl_context
        if ctx is not None:
            # The handshake runs in the request thread (first read), so one slow
            # or broken client cannot block the others.
            sock = ctx.wrap_socket(sock, server_side=True, do_handshake_on_connect=False)
        return sock, addr

    def handle_error(self, request: Any, client_address: Any) -> None:
        return  # a phone that drops the connection or rejects the certificate is not an error

    def server_bind(self) -> None:
        if sys.platform == "win32" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def _make_handler(server: RemoteServer) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        server_version = "SteamIdleRemote"
        timeout = 30  # also bounds the TLS handshake

        def log_message(self, *_args: Any) -> None:  # keep the console quiet
            return

        def _send(self, status: int, body: bytes, ctype: str, cache: str = "no-store") -> None:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", cache)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            if self.path.startswith("/api/"):
                # A future native app built on web technology calls from its own origin.
                # Safe: there are no cookies, every call needs the pairing code.
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
                self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _json(self, status: int, obj: Any) -> None:
            self._send(status, json.dumps(obj).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self) -> None:  # noqa: N802
            self._dispatch("GET")

        def do_POST(self) -> None:  # noqa: N802
            self._dispatch("POST")

        def do_OPTIONS(self) -> None:  # noqa: N802
            self._dispatch("OPTIONS")

        def _dispatch(self, method: str) -> None:
            try:
                url = urlsplit(self.path)
                path = url.path
                if method == "GET" and path in ("/", "/index.html"):
                    f = _find_asset("index.html")
                    if f is None:
                        self._json(500, {"error": "remote page missing"})
                    else:
                        self._send(200, f.read_bytes(), "text/html; charset=utf-8")
                elif method == "GET" and path in ("/icon.png", "/apple-touch-icon.png"):
                    f = _find_asset("icon.png")
                    if f is None:
                        self._json(404, {"error": "not found"})
                    else:
                        self._send(200, f.read_bytes(), "image/png", cache="max-age=86400")
                elif method == "GET" and path == "/manifest.webmanifest":
                    self._send(200, json.dumps(manifest()).encode(), "application/manifest+json; charset=utf-8")
                elif method == "OPTIONS" and path.startswith("/api/"):
                    self._send(204, b"", "text/plain")
                elif method == "GET" and path == "/api/v1/ping":
                    self._json(200, ping_info(server.app_kind, server.version, server.encrypted))
                elif method == "GET" and path == "/api/v1/cert":
                    # No code needed: the phone checks the proof before it sends its code.
                    if server.tls is None or not server.pair_secret:
                        self._json(404, {"error": "not encrypted"})
                    else:
                        fp = server.tls.fingerprint
                        self._json(200, {"fingerprint": fp, "proof": remote_tls.cert_proof(server.pair_secret, fp)})
                elif path.startswith("/api/v1/"):
                    self._api(method, path[len("/api/v1/"):], parse_qs(url.query))
                else:
                    self._json(404, {"error": "not found"})
            except Exception:  # never kill the server thread
                try:
                    # No exception text: it can name files and folders on the PC.
                    self._json(500, {"error": "internal error"})
                except Exception:
                    pass

        def _body(self, length: int) -> dict:
            """The JSON object a phone sent, ``{}`` for anything else."""
            raw = self.rfile.read(length) if length > 0 else b""
            try:
                body = json.loads(raw.decode("utf-8") or "{}")
            except (ValueError, UnicodeDecodeError):
                return {}
            return body if isinstance(body, dict) else {}

        def _api(self, method: str, endpoint: str, query: dict) -> None:
            def q(name: str, default: str = "") -> str:
                return (query.get(name) or [default])[0]

            status = server.check_auth(self.client_address[0], self.headers.get("Authorization", ""))
            if status == 429:
                self._json(429, {"error": "too many wrong codes, wait a minute"})
                return
            if status != 200:
                # Server time: a phone whose clock is off can correct its one-time codes.
                self._json(401, {"error": "wrong code", "time": int(time.time()), "otp": bool(server.pair_secret)})
                return
            server.note_phone(self.client_address[0])
            bridge = server.bridge
            if method == "GET" and endpoint == "status":
                s = dict(bridge.remote_status())
                s.update({"api": API_VERSION, "app": app_label(), "os": os_name.os_name(), "version": server.version,
                          "host": socket.gethostname(), "time": int(time.time())})
                self._json(200, s)
            elif method == "GET" and endpoint == "games":
                name = q("list", "playtime")
                if name not in LISTS:
                    self._json(400, {"error": "unknown list"})
                    return
                offset = max(0, _int(q("offset"), 0))
                limit = min(200, max(1, _int(q("limit"), 50)))
                self._json(200, bridge.remote_list(name, q("filter", "all") or "all", q("q"), offset, limit))
            elif method == "GET" and endpoint == "pairing":
                # Lets a phone that was paired by typing learn the secret for later renewals.
                self._json(200, {"fingerprint": server.tls.fingerprint if server.tls else "",
                                 "secret": server.pair_secret if server.tls else ""})
            elif method == "GET" and endpoint == "push" and hasattr(bridge, "remote_push"):
                # v4.3.1: the channel name of the push messages is a secret, so it needs the encrypted line.
                self._json(200, bridge.remote_push(server.encrypted))
            elif method == "GET" and endpoint == "relay" and hasattr(bridge, "remote_relay"):
                # v4.5.9: the way on the road, with its keys: encrypted line only
                self._json(200, bridge.remote_relay(server.encrypted))
            elif method == "GET" and endpoint == "details" and hasattr(bridge, "remote_details"):
                self._json(200, bridge.remote_details())
            elif method == "GET" and endpoint in ("game", "achievements") and hasattr(bridge, "remote_details"):
                # v4.4.8: what the phone shows when a game is tapped
                appid = _int(q("appid"), 0)
                found = bridge.remote_game(appid) if endpoint == "game" else bridge.remote_achievements(appid)
                self._json(200 if found is not None else 404, found or {"error": "unknown game"})
            elif method == "GET" and endpoint == "steam_login" and hasattr(bridge, "remote_steam_login"):
                # v4.4.6: whoever has this address could offer their own login to the PC, so encrypted only.
                self._json(200, bridge.remote_steam_login(server.encrypted))
            elif method == "GET" and endpoint == "events":
                # v4.7.5: with "wait" the answer comes as soon as there is news, so the phone hears it at once.
                since, wait = max(0, _int(q("since"), 0)), min(EVENT_WAIT_MAX, max(0, _int(q("wait"), 0)))
                ip = self.client_address[0]
                waited = bool(wait) and server.feed.wait(since, wait, lambda: server.note_phone(ip))
                self._json(200, {**server.feed.since(since), "wait": wait if waited else 0})
            elif method == "GET" and endpoint == "log":
                n = min(1000, max(1, _int(q("n"), 100)))
                if q("page") == "1" and hasattr(bridge, "remote_log_page"):
                    # v4.8.6: numbered, so a phone can load it in pieces and then only ask for what is new
                    self._json(200, bridge.remote_log_page(n, max(0, _int(q("after"), 0)) if q("after") else None))
                    return
                self._json(200, {"lines": bridge.remote_log(n)})
            elif endpoint == "pings" and method in ("GET", "POST") and hasattr(bridge, "remote_pings"):
                # v4.7.2: straight to the history, the window's thread would only add its own waiting time
                if method == "GET":
                    self._json(200, bridge.remote_pings().read(phone=q("phone"), since=max(0, _int(q("since"), 0)),
                                                               limit=_int(q("limit"), 200)))
                    return
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 4096:
                    self._json(413, {"error": "too large"})
                    return
                res = bridge.remote_pings().post(self._body(length))
                self._json(200 if res["ok"] else 400, res)
            elif method == "POST" and endpoint == "action":
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 4096:
                    self._json(413, {"error": "too large"})
                    return
                body = self._body(length)
                action = str(body.get("action") or "")
                if not action:
                    self._json(400, {"ok": False, "error": "missing action"})
                    return
                if action.startswith("steam_login"):
                    body = {**body, "encrypted": server.encrypted}      # ours to say, not the phone's
                res = bridge.remote_action(action, body)
                self._json(400 if res.get("ok") is False else 200, res)
            else:
                self._json(404, {"error": "not found"})

    return Handler


def _int(raw: Any, default: int) -> int:
    try:
        return int(str(raw).strip())
    except (TypeError, ValueError):
        return default


class UiThreadBridge:
    """Wraps a bridge so its methods run on the Tk thread (via ``schedule``) and
    the server thread waits for the answer."""

    def __init__(self, inner: RemoteBridge, schedule: Callable[[Callable[[], None]], None],
                 timeout: float = 8.0) -> None:
        self.inner = inner
        self.schedule = schedule
        self.timeout = timeout

    def _call(self, fn: Callable[[], Any]) -> Any:
        done = threading.Event()
        box: dict[str, Any] = {}

        def run() -> None:
            try:
                box["value"] = fn()
            except Exception as exc:  # report, never hang the phone
                box["error"] = exc
            finally:
                done.set()

        self.schedule(run)
        if not done.wait(self.timeout):
            raise TimeoutError("the app is busy, try again")
        if "error" in box:
            raise box["error"]
        return box.get("value")

    def remote_status(self) -> dict:
        return self._call(self.inner.remote_status)

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        return self._call(lambda: self.inner.remote_list(list_name, flt, query, offset, limit))

    def remote_log(self, n: int) -> list[str]:
        return self._call(lambda: self.inner.remote_log(n))

    def remote_log_page(self, n: int, after: Optional[int] = None) -> dict:
        return self.inner.remote_log_page(n, after)  # type: ignore[attr-defined]    # it has its own lock

    def remote_action(self, action: str, body: dict) -> dict:
        return self._call(lambda: self.inner.remote_action(action, body))

    def remote_push(self, encrypted: bool) -> dict:
        return self._call(lambda: self.inner.remote_push(encrypted))

    def remote_relay(self, encrypted: bool) -> dict:
        return self._call(lambda: self.inner.remote_relay(encrypted))  # type: ignore[attr-defined]

    def remote_pings(self) -> ping_history.PingHistory:
        return self.inner.remote_pings()  # type: ignore[attr-defined]    # it has its own lock

    # v4.4.8: the window's thread only copies what it knows, the reading happens here
    def _snapshot(self, appid: int = 0) -> remote_details.Snapshot:
        return self._call(lambda: self.inner.remote_snapshot(appid))  # type: ignore[attr-defined]

    def remote_details(self) -> dict:
        return remote_details.overview(self._snapshot())

    def remote_game(self, appid: int) -> Optional[dict]:
        return remote_details.game(self._snapshot(appid), appid)

    def remote_achievements(self, appid: int) -> Optional[dict]:
        return remote_details.achievements(self._snapshot(appid), appid)

    def remote_steam_login(self, encrypted: bool) -> dict:
        return self._call(lambda: self.inner.remote_steam_login(encrypted))
