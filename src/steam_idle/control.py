"""The local control line between the command line and the running program (v3.9.8).

The window and the server mode (``steam-idle serve``) both open a tiny HTTP
server on ``127.0.0.1`` at a random free port. Its address and a random key that
is new at every start are written to a small file in the user's *local* settings
folder (never in the data folder, which may be synced to a cloud). The command
line reads that file and talks to the running program.

Security: only this computer can connect, every call needs the key, and the file
is readable for the user only (0600 on Linux/macOS, the user profile on Windows).
A web page cannot use it: there are no CORS headers, no cookies, and requests
with a foreign ``Host`` are refused.

Analogy: the phone remote is the front door with a code; this is the light
switch inside the flat – it only works if you are already in.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import socket
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Optional

from . import __version__, config as cfg, key_vault
from .phones import PhoneError
from .remote_relay import RelayError

KIND_WINDOW = "window"
KIND_SERVER = "server"
MAX_BODY = 65536


def _inside(path: str, base: str) -> Optional[str]:
    """The real path of ``path`` if it lies inside ``base`` (after resolving links), else None."""
    real = os.path.realpath(path)
    root = os.path.realpath(base).rstrip(os.sep)
    return real if real.startswith(root + os.sep) else None


def control_file(data_dir: Optional[Path] = None, folder: Optional[Path] = None) -> Path:
    """One file per data folder, so two installations with separate data do not mix."""
    base = Path(folder) if folder is not None else Path(key_vault.key_dir())  # local, private, never synced
    tag = hashlib.sha256(os.path.normcase(os.path.realpath(str(data_dir or cfg.DATA_DIR))).encode("utf-8", "replace"))
    name = f"control_{tag.hexdigest()[:12]}.json"
    safe = _inside(os.path.join(str(base), name), str(base))
    if safe is None:
        raise OSError("the control file points outside its folder")
    return Path(safe)


def _write_private(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    os.replace(tmp, path)


class ControlServer:
    """Serves one bridge (window or server mode) to the command line of the same user."""

    def __init__(self, bridge: Any, *, kind: str, on_quit: Optional[Callable[[], None]] = None,
                 on_reload: Optional[Callable[[], None]] = None, file: Optional[Path] = None,
                 allow_achievements: Callable[[], bool] = lambda: True, phones: Any = None, relay: Any = None) -> None:
        self.bridge = bridge
        self.kind = kind
        self.on_quit = on_quit
        self.on_reload = on_reload
        self.allow_achievements = allow_achievements
        self.phones, self.relay = phones, relay
        self.token = ""
        self.started = time.time()
        self._file = file
        self._httpd: Optional[ThreadingHTTPServer] = None

    @property
    def port(self) -> int:
        return self._httpd.server_address[1] if self._httpd else 0

    @property
    def running(self) -> bool:
        return self._httpd is not None

    def start(self) -> None:
        """Raises OSError when no port is free or the file cannot be written."""
        self.stop()
        self.token = secrets.token_urlsafe(32)
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), _handler(self))
        httpd.daemon_threads = True
        self._httpd = httpd
        self._path = self._file or control_file()
        try:
            _write_private(self._path, {
                "port": self.port, "token": self.token, "pid": os.getpid(), "kind": self.kind,
                "version": __version__, "data_dir": str(cfg.DATA_DIR), "started": int(self.started)})
        except OSError:
            httpd.server_close()
            self._httpd = None
            raise
        threading.Thread(target=httpd.serve_forever, name="control", daemon=True).start()

    def stop(self) -> None:
        httpd, self._httpd = self._httpd, None
        if httpd is None:
            return
        httpd.shutdown()
        httpd.server_close()
        try:  # only our own note; a newer program may have replaced it
            if json.loads(self._path.read_text(encoding="utf-8")).get("token") == self.token:
                self._path.unlink()
        except (OSError, ValueError, AttributeError):
            pass

    def info(self) -> dict:
        return {"kind": self.kind, "version": __version__, "pid": os.getpid(), "started": int(self.started),
                "data_dir": str(cfg.DATA_DIR)}

    # one call = one dict; ValueError -> 400
    def dispatch(self, cmd: str, body: dict) -> dict:
        if cmd == "ping":
            return {"ok": True, **self.info()}
        if cmd == "status":
            return {"ok": True, "app": self.info(), "status": self.bridge.remote_status()}
        if cmd == "list":
            return {"ok": True, **self.bridge.remote_list(
                str(body.get("list") or "playtime"), str(body.get("filter") or "all"), str(body.get("query") or ""),
                max(0, int(body.get("offset") or 0)), max(1, min(int(body.get("limit") or 100), 10000)))}
        if cmd == "log":
            return {"ok": True, "lines": self.bridge.remote_log(max(1, min(int(body.get("lines") or 50), 1000)))}
        if cmd == "action":
            action = str(body.get("action") or "")
            if action == "achievements_start" and not self.allow_achievements():
                return {"ok": False, "error": "achievements are switched off for the command line "
                                              "(setting cli_achievements)"}
            args = body.get("args")
            return self.bridge.remote_action(action, args if isinstance(args, dict) else {})
        if cmd == "phones" and self.phones is not None:
            if body.get("do"):
                try:
                    self.phones.manage(str(body["do"]), str(body.get("id") or ""), body)
                except PhoneError as exc:
                    return {"ok": False, "error": exc.code}
            return {"ok": True, "phones": self.phones.rows(), "shared": self.phones.shared_row()}
        if cmd == "relay_pair" and self.relay is not None:      # v5.1.0
            try:
                link = self.relay.invite()
            except RelayError as exc:
                return {"ok": False, "error": exc.detail}
            found = self.phones.invited()
            return {"ok": True, "link": link, "until": found.until, "phones": found.left}
        if cmd == "reload":
            if self.on_reload is None:
                return {"ok": False, "error": "the window reads its settings only when it starts"}
            self.on_reload()
            return {"ok": True}
        if cmd == "quit":
            if self.on_quit is None:
                return {"ok": False, "error": "this is the window – close it there"}
            self.on_quit()
            return {"ok": True}
        raise ValueError("unknown command")


def _handler(server: ControlServer):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *_args) -> None:  # noqa: D401 - silent
            pass

        def _send(self, code: int, data: dict) -> None:
            raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:  # noqa: N802
            self._send(405, {"ok": False, "error": "POST only"})

        def do_POST(self) -> None:  # noqa: N802
            host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
            given = (self.headers.get("Authorization") or "").removeprefix("Bearer ").strip()
            if host not in ("127.0.0.1", "localhost") or not hmac.compare_digest(given.encode(), server.token.encode()):
                self._send(403, {"ok": False, "error": "forbidden"})
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                if not 0 <= length <= MAX_BODY:
                    raise ValueError("body too large")
                raw = self.rfile.read(length)
                body = json.loads(raw.decode("utf-8")) if raw else {}
                if not isinstance(body, dict):
                    raise ValueError("an object is expected")
                answer = server.dispatch(self.path.strip("/"), body)
            except (ValueError, TypeError):
                self._send(400, {"ok": False, "error": "bad request"})
                return
            except TimeoutError:
                self._send(503, {"ok": False, "error": "the program is busy, try again"})
                return
            except Exception as exc:  # noqa: BLE001 - report, never hang the command line
                self._send(500, {"ok": False, "error": exc.__class__.__name__})
                return
            self._send(200, answer)

    return Handler


class NotRunning(Exception):
    """No window and no server mode answers on this computer (for this user and data folder)."""


class ControlClient:
    def __init__(self, file: Optional[Path] = None, timeout: float = 20.0) -> None:
        self.timeout = timeout
        try:
            data = json.loads((file or control_file()).read_text(encoding="utf-8"))
            self.port, self.token = int(data["port"]), str(data["token"])
            self.pid, self.kind = int(data.get("pid") or 0), str(data.get("kind") or "")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise NotRunning() from exc
        if not 0 < self.port < 65536:
            raise NotRunning()

    def call(self, cmd: str, body: Optional[dict] = None, timeout: Optional[float] = None) -> dict:
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/{cmd}", data=json.dumps(body or {}).encode("utf-8"), method="POST",
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.token}"})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # never via a proxy
        try:
            with opener.open(req, timeout=timeout or self.timeout) as res:
                return json.loads(res.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code == 403:  # another program got the port of a crashed one
                raise NotRunning() from err
            try:
                return json.loads(err.read().decode("utf-8"))
            except ValueError:
                return {"ok": False, "error": f"HTTP {err.code}"}
        except (urllib.error.URLError, socket.timeout, OSError, ValueError) as exc:
            if isinstance(exc, (socket.timeout, TimeoutError)):
                return {"ok": False, "error": "the program does not answer in time"}
            raise NotRunning() from exc


def find_running(file: Optional[Path] = None) -> Optional[ControlClient]:
    """The running window or server, or None (a leftover file of a crashed program does not count)."""
    try:
        client = ControlClient(file)
        return client if client.call("ping", timeout=5.0).get("ok") else None
    except NotRunning:
        return None
