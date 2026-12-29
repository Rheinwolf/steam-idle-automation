"""The browser extension's door into the program (v2.7.8): ``http://127.0.0.1:<port>/browser/…``.

The extension (``integrations/browser-extension``) shows on Steam's pages what this program knows about a
game and may start or stop it. Same rules as for the AI endpoint, and stricter where a browser is involved:

* ``127.0.0.1`` only, its own key, a lock after too many wrong keys. The key is not the phone's or the AI's.
* Web pages are refused: only requests of a browser extension (or without ``Origin``) get as far as the key.
* The answers hold games, hours, achievements, store prices and market values (v3.6.4), never the log, keys, cookies or the Steam sign-in.
* It can start and stop playtime. Unlocking achievements is not possible from here at all.

Contract: ``docs/BROWSER_API.md``. The second half of this file puts the extension's files into a folder the
browser can load them from, and keeps that folder as new as the program.
"""
from __future__ import annotations

import json
import os
import re
import secrets
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any, Callable, Optional

from . import hidden_games, key_vault
from .ai_server import JsonHandler, LocalServer, host_allowed

DEFAULT_PORT = 8767
MAX_BODY = 16_384
MAX_GAMES = 300             # AppIDs one question may hold
ALL_ROWS = 100_000
KEEP_SECONDS = 4.0          # a page asks several times in a row; the list is read once
MODES = {"playtime_start", "playtime_stop", "library_reload"}
_EXTENSION = re.compile(r"(chrome-extension|moz-extension)://[a-z0-9-]{8,64}")
_CLIENT = re.compile(r"(chrome|firefox)/(\d{1,3}(?:\.\d{1,3}){2})")
_ROW = ("name", "state", "hours", "target_hours", "progress", "ach_unlocked", "ach_total")


def generate_key() -> str:
    return "siab_" + secrets.token_urlsafe(24)


def connection_code(port: int, key: str) -> str:
    """What the person copies from the program into the extension."""
    return f"{int(port)}:{key}"


def origin_allowed(origin: str) -> bool:
    """A web page always names itself in ``Origin``; only extensions may go on (they still need the key)."""
    return not origin or bool(_EXTENSION.fullmatch(origin.strip().lower()))


def _pick(source: Any, *keys: str) -> dict:
    return {k: source[k] for k in keys if k in source} if isinstance(source, dict) else {}


def _appid(body: dict) -> int:
    appid = body.get("appid")
    if not isinstance(appid, int) or isinstance(appid, bool) or not 0 < appid < 2 ** 32:
        raise ValueError("appid")
    return appid


class BrowserServer(LocalServer):
    thread_name = "browser-link"

    def __init__(self, bridge: Any, *, version: str, control_allowed: Callable[[], bool],
                 language: Callable[[], str] = lambda: "en",
                 prices: Callable[[int], Optional[dict]] = lambda _appid: None, market: Any = None) -> None:
        super().__init__()
        self.bridge = bridge
        self.version = version
        self.control_allowed = control_allowed
        self.language = language
        self.prices = prices      # v3.2.3, see price_lookup.py
        self.market = market      # v3.6.4, see market_lookup.py; None = there is none
        self.last_client = ""     # "chrome/2.7.8", shown in the settings
        self.last_seen = 0.0
        self._rows: dict[int, dict] = {}
        self._rows_at = 0.0
        self._rows_lock = threading.Lock()

    def handler(self) -> type[BaseHTTPRequestHandler]:
        return _make_handler(self)

    def seen(self, client: str) -> None:
        self.last_seen = time.time()
        if _CLIENT.fullmatch(client):
            self.last_client = client

    # -- answers ---------------------------------------------------------------------------
    def dispatch(self, what: str, body: dict) -> dict:
        """One question, one answer. ``ValueError`` = the question makes no sense."""
        if what == "hello":
            return {"ok": True, "name": "steam-idle-automation", "version": self.version,
                    "control": bool(self.control_allowed()), "language": self.language()}
        if what == "status":
            return {"ok": True, "version": self.version, "control": bool(self.control_allowed()), **self._status()}
        if what == "games":
            return {"ok": True, "control": bool(self.control_allowed()), "games": self._games(body.get("appids"))}
        if what == "price":
            return {"ok": True, "price": self.prices(_appid(body))}
        if what in ("market", "thing", "cards"):
            return {"ok": True, what: None if self.market is None else self._worth(what, body)}
        if what == "action":
            return self._action(str(body.get("action") or ""), body)
        raise ValueError("unknown question")

    def _worth(self, what: str, body: dict) -> Optional[dict]:
        if what == "market":
            return self.market.things(body.get("things", []), body.get("assets", []), body.get("inventory") is True)
        if what == "thing":
            return self.market.thing(body.get("app"), body.get("name"))
        return self.market.cards(_appid(body), body.get("foil") is True, str(body.get("do") or ""))

    def _status(self) -> dict:
        st = self.bridge.remote_status()
        library = st.get("library")
        return {
            "library": _pick(library, "total", "loading"),
            "playtime": _pick(st.get("playtime"), "running", "standby", "paused", "active", "slots", "done", "total",
                              "progress", "eta"),
            "achievements": _pick(st.get("achievements"), "running", "active", "unlocked", "total"),
            "free": _pick(st.get("free"), "running", "waiting", "claimed_session"),
            "active": [{"appid": row.get("appid"), "mode": row.get("mode"), **_pick(row, *_ROW)}
                       for row in st.get("active") or []],
        }

    def _all(self, fresh: bool = False) -> dict[int, dict]:
        """AppID -> what the program says about it."""
        with self._rows_lock:
            if fresh or not self._rows_at or time.monotonic() - self._rows_at > KEEP_SECONDS:
                rows: dict[int, dict] = {}
                for row in self.bridge.remote_list("free", "all", "", 0, ALL_ROWS).get("items") or []:
                    if row.get("appid"):
                        rows[int(row["appid"])] = {"free": str(row.get("state") or ""), "owned": False}
                for row in self.bridge.remote_list("playtime", hidden_games.EVERY, "", 0, ALL_ROWS).get("items") or []:
                    rows[int(row["appid"])] = {"owned": True, **_pick(row, *_ROW)}
                self._rows, self._rows_at = rows, time.monotonic()
            return self._rows

    def _games(self, asked: Any) -> dict[str, dict]:
        if not isinstance(asked, list) or len(asked) > MAX_GAMES:
            raise ValueError("appids")
        ids = {n for n in asked if isinstance(n, int) and not isinstance(n, bool) and n > 0}
        rows = self._all()
        return {str(n): rows[n] for n in sorted(ids) if n in rows}

    def _action(self, action: str, body: dict) -> dict:
        if action not in MODES and action not in ("game_start", "game_stop"):
            raise ValueError("unknown action")
        if not self.control_allowed():
            return {"ok": False, "error": "control_off"}
        if action in MODES:
            answer = self.bridge.remote_action(action, {"action": action})
        else:
            appid = _appid(body)
            state = self._all(fresh=True).get(appid, {}).get("state")
            if state is None:
                return {"ok": False, "error": "unknown_game"}
            if state == "excluded":
                return {"ok": False, "error": "excluded"}    # the program leaves it alone, a web page does not overrule that
            if (state == "running") == (action == "game_start"):
                return {"ok": True, "message": ""}           # somebody else was quicker: a toggle would undo it
            answer = self.bridge.remote_action("game_toggle", {"action": "game_toggle", "appid": appid})
        with self._rows_lock:
            self._rows_at = 0.0
        if answer.get("ok") is False:
            return {"ok": False, "error": "failed", "message": str(answer.get("error") or "")[:300]}
        return {"ok": True, "message": str(answer.get("message") or "")[:300]}


def _make_handler(server: BrowserServer) -> type[BaseHTTPRequestHandler]:
    class Handler(JsonHandler):
        server_version = "SteamIdleBrowser"

        def _refuse(self, status: int, error: str) -> None:
            self.close_connection = True        # the rest of the question was not read
            self._send(status, json.dumps({"ok": False, "error": error}).encode(), extra={"Connection": "close"})

        def do_GET(self) -> None:  # noqa: N802
            self._refuse(405, "POST only")

        do_OPTIONS = do_HEAD = do_GET           # no CORS: a web page is not told that it may ask

        def do_POST(self) -> None:  # noqa: N802
            try:
                self._answer()
            except TimeoutError:
                self._refuse(503, "busy")
            except (ConnectionError, BrokenPipeError):
                self.close_connection = True
            except Exception:  # noqa: BLE001 - never kill the thread, never leak details
                self._refuse(500, "internal")

        def _answer(self) -> None:
            if not host_allowed(self.headers.get("Host", "")) or not origin_allowed(self.headers.get("Origin", "")):
                self._refuse(403, "origin")
                return
            what = self.path.split("?", 1)[0].removeprefix("/browser/")
            if what == self.path:
                self._refuse(404, "not found")
                return
            status = server.check_auth(self.headers.get("Authorization", ""))
            if status != 200:
                self._refuse(status, "locked" if status == 429 else "key")
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                if not 0 <= length <= MAX_BODY:
                    raise ValueError("size")
                raw = self.rfile.read(length)
                body = json.loads(raw.decode("utf-8")) if raw else {}
                if not isinstance(body, dict):
                    raise ValueError("an object is expected")
                answer = server.dispatch(what, body)
            except (ValueError, TypeError):
                self._refuse(400, "bad question")
                return
            server.seen(self.headers.get("X-Sia-Client", ""))
            self._json(200, answer)

    return Handler


# -- the extension's files ----------------------------------------------------------------------
KINDS = ("chrome", "firefox")           # chrome = also Edge, Brave, Opera, Vivaldi
SKIP = {"README.md", "tests"}


class FilesMissing(OSError):
    """This copy of the program came without the extension."""


def source_dir() -> Path:
    base = getattr(sys, "_MEIPASS", None)
    roots = [Path(base) / "browser-extension"] if base else []
    roots.append(Path(__file__).resolve().parent.parent.parent / "integrations" / "browser-extension")
    found = next((r for r in roots if (r / "manifest.json").is_file()), None)
    if found is None:
        raise FilesMissing("browser-extension is missing")
    return found


def manifest(raw: str, kind: str, version: str) -> bytes:
    """The one manifest of the source, as each browser wants it."""
    data = json.loads(raw)
    data["version"] = version
    if kind == "firefox":
        data["background"] = {"scripts": [data["background"]["service_worker"]], "type": "module"}
        del data["minimum_chrome_version"]
    else:
        del data["browser_specific_settings"]
    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def files(kind: str, version: str, source: Optional[Path] = None) -> dict[str, bytes]:
    """Path inside the extension -> content. The release ZIP and the folder on the PC are made of the same."""
    root = source or source_dir()
    out = {}
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_file() and name.split("/")[0] not in SKIP and not name.startswith("."):
            raw = path.read_bytes()
            out[name] = raw if path.suffix == ".png" else raw.replace(b"\r\n", b"\n")
    out["manifest.json"] = manifest(out["manifest.json"].decode("utf-8"), kind, version)
    return out


def folder(kind: str) -> Path:
    """Next to the program's own small files, so it is there for good: the browser reads it at every start."""
    if kind not in KINDS:
        raise ValueError(kind)
    return Path(key_vault._inside(key_vault.key_dir(), os.path.join("browser-extension", kind)))


def write_folder(kind: str, version: str) -> Path:
    """Makes the folder, or brings it up to date. ``manifest.json`` comes last: a new number = all files are there."""
    target, wanted = folder(kind), files(kind, version)
    target.mkdir(parents=True, exist_ok=True)
    for name in sorted(wanted, key=lambda n: n == "manifest.json"):
        path = target / name
        if path.is_file() and path.read_bytes() == wanted[name]:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(wanted[name])
        os.replace(tmp, path)
    for path in sorted(target.rglob("*"), reverse=True):        # what an older version had and this one has not
        if path.is_file() and path.relative_to(target).as_posix() not in wanted:
            path.unlink(missing_ok=True)
    return target


def refresh_folders(version: str) -> None:
    """After an update of the program: the folders that somebody has set up get the new files."""
    for kind in KINDS:
        try:
            note = folder(kind) / "manifest.json"
            if note.is_file() and json.loads(note.read_text(encoding="utf-8")).get("version") != version:
                write_folder(kind, version)
        except (OSError, ValueError):
            pass                        # the old files go on working
