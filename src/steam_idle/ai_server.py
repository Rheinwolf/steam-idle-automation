"""AI assistants: the MCP endpoint ``http://127.0.0.1:<port>/mcp`` (Streamable HTTP).

Separate from the phone remote on purpose:

* It listens on ``127.0.0.1`` only, so nothing on the network can reach it –
  AI apps run on the same PC (Claude Desktop, Claude Code, Cursor, LM Studio,
  Gemini CLI, Codex …). Plain HTTP is fine there: the traffic never leaves the PC.
* It needs its own key (``Authorization: Bearer <ai key>``), not the phone's
  pairing code. *New key* in the settings locks out every AI app at once.
* It answers only MCP; it never hands out the phone pairing code, its secret,
  the Steam Web API key or login cookies (see ``mcp_core``).
* Browsers cannot misuse it from a web page (DNS rebinding): requests with a
  foreign ``Host`` or ``Origin`` header are refused, as the MCP spec asks.
"""
from __future__ import annotations

import json
import re
import secrets
import socket
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable, Optional

from . import mcp_core, remote_server

DEFAULT_PORT = 8766
MAX_BODY = 1_000_000
LOCAL_HOSTS = ("127.0.0.1", "localhost", "[::1]", "::1")


def generate_key() -> str:
    """32 characters, URL-safe: long enough that guessing is pointless."""
    return "sia_" + secrets.token_urlsafe(24)


def mask_key(key: str) -> str:
    return (key[:6] + "•" * 10 + key[-4:]) if len(key) > 12 else "•" * 8


def endpoint_url(port: int) -> str:
    return f"http://127.0.0.1:{int(port)}/mcp"


def host_allowed(host_header: str) -> bool:
    host = (host_header or "").strip().lower()
    if not host:
        return True  # HTTP/1.0 clients; the socket is loopback-only anyway
    if host.startswith("["):
        name = host.split("]")[0] + "]"
    else:
        name = host.rsplit(":", 1)[0] if host.count(":") == 1 else host
    return name in LOCAL_HOSTS


def origin_allowed(origin: str) -> bool:
    """No Origin (desktop apps, curl) is fine; a web page must come from this PC itself."""
    if not origin or origin == "null":
        return not origin  # "null" (sandboxed page/file) is refused
    m = re.match(r"^(https?)://(\[[^\]]+\]|[^:/]+)(:\d+)?/?$", origin.strip().lower())
    return bool(m) and m.group(2) in LOCAL_HOSTS


SELF_TEST = "self-test"


def self_test(port: int, key: str, timeout: float = 5.0) -> tuple[bool, str]:
    """Knocks at the own door like an AI app would. (ok, number of tools or the reason)."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode()
    req = urllib.request.Request(endpoint_url(port), data=body, method="POST", headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {key}", "X-Sia-Client": SELF_TEST})
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=timeout) as res:
            return True, str(len(json.loads(res.read().decode("utf-8"))["result"]["tools"]))
    except urllib.error.HTTPError as err:
        return False, f"HTTP {err.code}"
    except (OSError, ValueError, KeyError) as exc:
        return False, exc.__class__.__name__


class LocalServer:
    """A background HTTP server for programs on this PC, with its own key and a lock against guessing.

    The AI endpoint below and the browser extension's (``browser_link``) are both one of these.
    """

    thread_name = "local-server"

    def __init__(self, max_failures: int = 10, lockout_seconds: float = 60.0) -> None:
        self.key = ""
        self.max_failures = max_failures
        self.lockout_seconds = lockout_seconds
        self._failures = 0
        self._locked_until = 0.0
        self._lock = threading.Lock()
        self._httpd: Optional[ThreadingHTTPServer] = None

    def handler(self) -> type[BaseHTTPRequestHandler]:
        raise NotImplementedError

    @property
    def running(self) -> bool:
        return self._httpd is not None

    @property
    def port(self) -> int:
        return self._httpd.server_address[1] if self._httpd else 0

    def start(self, port: int, key: str, host: str = "127.0.0.1") -> None:
        """Starts (or restarts). Raises OSError when the port is taken."""
        self.stop()
        self.key = key
        self._failures = 0
        self._locked_until = 0.0
        httpd = _AiHTTPServer((host, port), self.handler())
        httpd.daemon_threads = True
        self._httpd = httpd
        threading.Thread(target=httpd.serve_forever, name=self.thread_name, daemon=True).start()

    def stop(self) -> None:
        httpd, self._httpd = self._httpd, None
        if httpd is not None:
            httpd.shutdown()
            httpd.server_close()

    def check_auth(self, header: str) -> int:
        """200 ok, 401 wrong key, 429 locked (too many wrong keys). Loopback only, so one counter."""
        now = time.monotonic()
        with self._lock:
            if now < self._locked_until:
                return 429
            given = header[7:].strip() if header.lower().startswith("bearer ") else ""
            if self.key and secrets.compare_digest(given.encode(), self.key.encode()):
                self._failures = 0
                return 200
            self._failures += 1
            if self._failures >= self.max_failures:
                self._locked_until = now + self.lockout_seconds
                self._failures = 0
            return 401


class AiServer(LocalServer):
    """Background HTTP server for MCP. ``bridge`` methods run on the UI thread (``UiThreadBridge``)."""

    thread_name = "ai-server"

    def __init__(self, bridge: Any, *, version: str, control_allowed: Callable[[], bool],
                 max_failures: int = 10, lockout_seconds: float = 60.0,
                 blocked: Callable[[], Any] = lambda: (),
                 max_page: Callable[[], int] = lambda: mcp_core.MAX_PAGE,
                 language: Callable[[], str] = lambda: "en") -> None:
        super().__init__(max_failures, lockout_seconds)
        self.bridge = bridge
        self.version = version
        self.feed = remote_server.EventFeed()
        self.core = mcp_core.McpCore(bridge, version=version, control_allowed=control_allowed,
                                     events=self.feed.since, blocked=blocked, max_page=max_page,
                                     language=language)
        self._watch_stop = threading.Event()
        self.last_client = ""     # "Claude Desktop 1.2" – shown in the settings
        self.last_seen = 0.0
        self.last_bridge = ""     # "claude-plugin/1.0.0" when the Claude plugin/extension was here
        self.bridge_seen = 0.0

    def handler(self) -> type[BaseHTTPRequestHandler]:
        return _make_handler(self)

    def start(self, port: int, key: str, host: str = "127.0.0.1") -> None:
        super().start(port, key, host)
        self._watch_stop = threading.Event()
        threading.Thread(target=self._watch, args=(self._watch_stop,), name="ai-events", daemon=True).start()

    def stop(self) -> None:
        self._watch_stop.set()
        super().stop()

    def _watch(self, stop: threading.Event) -> None:
        while not stop.wait(remote_server.EVENT_POLL_SECONDS):
            try:
                self.feed.observe(self.bridge.remote_status())
            except Exception:  # noqa: BLE001 - UI busy: next tick
                pass


class _AiHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = sys.platform != "win32"

    def handle_error(self, request: Any, client_address: Any) -> None:
        return

    def server_bind(self) -> None:
        if sys.platform == "win32" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


class JsonHandler(BaseHTTPRequestHandler):
    """Silent, answers in JSON, never cached."""

    protocol_version = "HTTP/1.1"
    timeout = 60

    def log_message(self, *_args: Any) -> None:
        return

    def _send(self, status: int, body: bytes = b"", ctype: str = "application/json; charset=utf-8",
              extra: Optional[dict] = None) -> None:
        self.send_response(status)
        if body or status not in (202, 204):
            self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, status: int, obj: Any) -> None:
        self._send(status, json.dumps(obj, ensure_ascii=False).encode("utf-8"))


def _make_handler(server: AiServer) -> type[BaseHTTPRequestHandler]:
    class Handler(JsonHandler):
        server_version = "SteamIdleMCP"

        def _guard(self) -> bool:
            if not host_allowed(self.headers.get("Host", "")) or not origin_allowed(self.headers.get("Origin", "")):
                self._json(403, {"error": "forbidden origin"})
                return False
            return True

        def do_GET(self) -> None:  # noqa: N802
            if not self._guard():
                return
            path = self.path.split("?", 1)[0]
            if path == "/mcp":
                # No server-to-client stream: every answer comes with its request.
                self._send(405, b"", extra={"Allow": "POST"})
            elif path in ("/", "/health"):
                self._json(200, {"name": mcp_core.SERVER_NAME, "version": server.version, "mcp": "/mcp"})
            else:
                self._json(404, {"error": "not found"})

        def do_DELETE(self) -> None:  # noqa: N802 - no sessions to end
            if self._guard():
                self._send(405, b"", extra={"Allow": "POST"})

        def do_POST(self) -> None:  # noqa: N802
            try:
                if not self._guard():
                    return
                if self.path.split("?", 1)[0] != "/mcp":
                    self._json(404, {"error": "not found"})
                    return
                status = server.check_auth(self.headers.get("Authorization", ""))
                if status == 429:
                    self._json(429, {"error": "too many wrong keys, wait a minute"})
                    return
                if status != 200:
                    self._send(401, json.dumps({"error": "wrong or missing key"}).encode(),
                               extra={"WWW-Authenticate": 'Bearer realm="steam-idle"'})
                    return
                try:
                    length = int(self.headers.get("Content-Length", "0"))
                except ValueError:
                    length = 0
                if length <= 0 or length > MAX_BODY:
                    self._json(413 if length > MAX_BODY else 400, {"error": "bad body"})
                    return
                try:
                    payload = json.loads(self.rfile.read(length).decode("utf-8"))
                except (ValueError, UnicodeDecodeError):
                    self._json(400, {"jsonrpc": "2.0", "id": None,
                                     "error": {"code": -32700, "message": "parse error"}})
                    return
                wrong = mcp_core.header_problem(payload, self.headers.get)
                if wrong is not None:
                    self._json(400, wrong)
                    return
                _remember_client(server, payload, self.headers.get("X-Sia-Client", ""))
                answer = server.core.handle_payload(payload)
                if answer is None:
                    self._send(202)
                else:
                    self._json(mcp_core.http_status(payload, answer), answer)
            except Exception:  # noqa: BLE001 - never kill the thread, never leak details
                try:
                    self._json(500, {"error": "internal error"})
                except Exception:  # noqa: BLE001
                    pass

    return Handler


def _remember_client(server: AiServer, payload: Any, bridge: str = "") -> None:
    if bridge == SELF_TEST:
        return  # the program asking itself is no AI app
    server.last_seen = time.time()
    if re.fullmatch(r"claude-plugin/[0-9.]{1,20}", bridge):
        server.last_bridge = bridge
        server.bridge_seen = server.last_seen
    params = payload.get("params") if isinstance(payload, dict) else None
    if not isinstance(params, dict):
        return
    info = None
    if payload.get("method") == "initialize":
        info = params.get("clientInfo")
    elif mcp_core.modern_version(payload) is not None:  # 2026-07-28: every request says who it is
        info = params["_meta"].get(mcp_core.META_CLIENT)
    if isinstance(info, dict):
        name = str(info.get("title") or info.get("name") or "")[:60]
        ver = str(info.get("version") or "")[:20]
        server.last_client = (name + (" " + ver if ver else "")).strip()
