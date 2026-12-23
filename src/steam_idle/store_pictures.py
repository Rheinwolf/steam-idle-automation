"""The picture database: every game picture of every window, in one file.

The lists put each picture they fetch in here (:meth:`Archive.keep`, v4.5.7; before, they had a folder
of their own, ``cover_cache``, and the same picture could be loaded twice). Whoever has room to spare
can let the app collect the pictures of all games, DLC, demos ... in the background as well (v4.1.7,
off by default): some 290,000 of them, about 12 GB in the normal size.

They live in **one** database file (``store_pictures.db``) and not in a folder: hundreds of thousands
of tiny files make Explorer, backups and virus scanners crawl. Both apps use the same file, format and
options (``flutter_preview/lib/core/store_pictures.dart``); a small note in it ("this app is at work")
keeps them from loading the same pictures twice.

Analogy: this is the archive in the basement. The lists drop off single photos at the counter; the
archivist (:class:`Worker`) carries boxes of 100 down, puts the ledger straight after every box and
goes home whenever asked. Next time work goes on with the first gap in the ledger.

Good manners: Steam's public store details name the addresses (no key), pictures come from Steam's own
picture server, with a limit per second. When Steam says "too much", the app waits, longer each time.
SteamGridDB is never asked here: its rules forbid heavy load.
"""

from __future__ import annotations

import http.client
import json
import os
import random
import re
import secrets
import shutil
import sqlite3
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional

from . import config as cfg, safe_store
from .pictures import (FOLDER, MAX_APPID, MAX_BYTES, NOTES_FILE, SRC_NONE, SRC_SGDB, STEAM_ASSETS, STEAM_ITEMS,
                       USER_AGENT, Store, is_picture)

FILE_NAME = "store_pictures.db"
SIZES = ("small", "normal", "large")
SCOPES = ("store", "library", "wishlist")
WHEN = ("always", "idle", "window")
KIND_KEYS = ("spic_games", "spic_dlc", "spic_demos", "spic_software", "spic_other")
# setting -> default; the same keys and values in the Flutter app
DEFAULTS: dict[str, Any] = {
    "spic_on": False,
    "spic_paused": False,
    "spic_scope": "store",
    "spic_size": "normal",
    "spic_games": True,
    "spic_dlc": True,
    "spic_demos": True,
    "spic_software": True,
    "spic_other": True,              # soundtracks, videos, series, mods, hardware
    "spic_soon": True,               # also what is not released yet
    "spic_min_reviews": 0,           # only games with at least this many reviews
    "spic_folder": "",               # "" = the cache folder
    "spic_cap_gb": 0,                # 0 = no limit
    "spic_min_free_gb": 5,           # always leave this much room on the drive
    "spic_parallel": 6,
    "spic_per_second": 20,           # pictures per second at most
    "spic_mbit": 0,                  # 0 = no limit
    "spic_when": "always",
    "spic_from_hour": 22,
    "spic_to_hour": 7,
    "spic_pause_playing": True,
    "spic_refresh_days": 90,         # look for changed pictures again, 0 = never
}
LIMITS = {"spic_min_reviews": (0, 100_000), "spic_cap_gb": (0, 100_000), "spic_min_free_gb": (1, 10_000),
          "spic_parallel": (1, 16), "spic_per_second": (1, 200), "spic_mbit": (0, 10_000),
          "spic_from_hour": (0, 23), "spic_to_hour": (0, 23), "spic_refresh_days": (0, 3650)}
CHOICES = {"spic_scope": SCOPES, "spic_size": SIZES, "spic_when": WHEN}
PLAN_KEYS = {"spic_scope", "spic_size", *KIND_KEYS, "spic_soon", "spic_min_reviews", "spic_refresh_days"}

# assets of the store details, best first
ASSETS = {"small": ("small_capsule", "header"), "normal": ("header", "main_capsule"),
          "large": ("header_2x", "main_capsule", "header")}
KIND_KEY = {0: "spic_games", 1: "spic_demos", 4: "spic_dlc", 6: "spic_software"}     # EStoreAppType

GB = 1024 ** 3
BATCH = 100
SAMPLE = 40                          # pictures loaded to estimate size and duration
LEASE_SECONDS = 120.0
WAIT_FIRST, WAIT_MAX = 60.0, 1800.0  # after "too many requests"
REPLAN_SECONDS, REPLAN_SOON = 6 * 3600.0, 600.0
NORMAL = SIZES.index("normal")       # the size the lists fetch
OLD_PICTURE = re.compile(r"[1-9]\d{0,9}\.jpg", re.ASCII)
OLD_PART = re.compile(r"\d{1,10}\.jpg\.[0-9A-Za-z_-]{1,40}\.tmp", re.ASCII)
OLD_BATCH = 50                       # single files from before v4.5.7 taken over at once
NONE_DAYS = 14                       # ask again for apps without a picture

# states of the archive; texts: "spic_st_<state>"
OFF, PAUSED, RUNNING, PLANNING, DONE = "off", "paused", "running", "planning", "done"
W_CATALOG_OFF, W_CATALOG, W_BUSY, W_HOURS, W_PLAYING = "catalog_off", "catalog", "idle", "hours", "playing"
W_STEAM, W_OFFLINE, W_DISK, W_CAP, W_OTHER, W_MOVING, W_ERROR = ("steam", "offline", "disk", "cap", "other",
                                                                 "moving", "error")


class Refused(Exception):
    """Steam asks for a break; ``after`` = seconds it named itself (0 = none)."""

    def __init__(self, code: int, after: float = 0.0) -> None:
        super().__init__(f"HTTP {code}")
        self.code, self.after = code, after


class Offline(Exception):
    """No (usable) answer."""


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        elif key in CHOICES:
            value = value if value in CHOICES[key] else default
        elif key in LIMITS:
            low, high = LIMITS[key]
            try:
                value = max(low, min(high, int(float(value))))
            except (TypeError, ValueError, OverflowError):
                value = default
        else:
            value = value.strip() if isinstance(value, str) else default
        out[key] = value
    return out


def in_hours(start: int, end: int, hour: int) -> bool:
    """22 to 7 goes over midnight; the same hour twice = the whole day."""
    return start == end or (start <= hour < end if start < end else hour >= start or hour < end)


def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when ``name`` would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base.rstrip(os.sep) + os.sep):
        raise ValueError(f"not a file name: {name!r}")
    return full


def _real(folder: Path) -> Path:
    return Path(os.path.dirname(_inside(folder, FILE_NAME)))


def folder_for(opts: Mapping[str, Any]) -> Path:
    checked = cfg.check_cache_dir(opts["spic_folder"]) if opts["spic_folder"] else None
    return _real(checked if checked is not None else Path(cfg.CACHE_DIR))


def free_bytes(folder: Path) -> int:
    """Room on the drive; the folder itself need not exist yet. -1 = unknown."""
    folder = _real(folder)
    for place in (folder, *folder.parents):
        try:
            return shutil.disk_usage(place).free
        except OSError:
            continue
    return -1


# -- questions to Steam ------------------------------------------------------------------------------
def _reason(exc: BaseException) -> str:
    """What really went wrong: urllib wraps "no such host", "certificate" ... in one general error."""
    inner = getattr(exc, "reason", None)
    return (inner if isinstance(inner, BaseException) else exc).__class__.__name__


class Web:
    """Downloads. Picture lines stay open: one greeting per line instead of one per picture."""

    def __init__(self, opener: Optional[Callable[..., Any]] = None) -> None:
        self._opener = opener or urllib.request.urlopen
        self._keep = opener is None and not urllib.request.getproxies().get("https")
        self._lines = threading.local()
        self._host = urllib.parse.urlsplit(STEAM_ASSETS).hostname or ""
        self._now = self._host           # where Steam sent us last

    def get(self, url: str) -> Optional[bytes]:
        """The answer, or ``None`` when there is nothing at this address."""
        if self._keep and urllib.parse.urlsplit(url).hostname == self._host:
            return self._get_kept(url)
        try:
            with self._opener(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=12.0) as resp:
                return resp.read(MAX_BYTES + 1)
        except urllib.error.HTTPError as exc:
            exc.close()
            return self._refused(exc.code, exc.headers)
        except (OSError, ValueError, http.client.HTTPException) as exc:
            raise Offline(_reason(exc)) from None

    @staticmethod
    def _refused(code: int, headers: Any) -> None:
        if code in (400, 404, 410):
            return None
        if code in (403, 429, 503):
            text = str(headers.get("Retry-After") or "") if headers is not None else ""
            raise Refused(code, float(text) if text.isdigit() else 0.0)
        raise Offline(f"HTTP {code}")

    def _get_kept(self, url: str) -> Optional[bytes]:
        """Over an open line. ``http.client`` does not follow a "moved" by itself (Steam moved its picture server
        in December 2026), so this does, and goes straight to the new house from then on."""
        parts = urllib.parse.urlsplit(url)
        host, path = self._now, parts.path + ("?" + parts.query if parts.query else "")
        for _hop in range(4):
            status, headers, data = self._ask(host, path)
            if status == 200:
                self._now = host
                return data
            if status not in (301, 302, 303, 307, 308):
                return self._refused(status, headers)
            to = urllib.parse.urlsplit(urllib.parse.urljoin(f"https://{host}{path}", headers.get("Location") or ""))
            name = to.hostname or ""
            if to.scheme != "https" or not name.endswith(".steamstatic.com") or to.port not in (None, 443):
                break                    # only to another house of Steam
            host, path = name, to.path + ("?" + to.query if to.query else "")
        raise Offline(f"HTTP {status}")

    def _ask(self, host: str, path: str) -> tuple[int, Any, bytes]:
        for fresh in (False, True):          # the server may have hung up an idle line: once more with a new one
            line = getattr(self._lines, "line", None)
            if line is not None and (fresh or self._lines.host != host):
                self._hang_up()
                line = None
            reused = line is not None
            if line is None:
                line = http.client.HTTPSConnection(host, timeout=12.0)
            self._lines.line, self._lines.host = line, host
            try:
                line.request("GET", path, headers={"User-Agent": USER_AGENT})
                resp = line.getresponse()
                data = resp.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES or resp.will_close:
                    self._hang_up()
            except (OSError, ValueError, http.client.HTTPException) as exc:
                self._hang_up()
                if reused:
                    continue
                self._now = self._host       # the next question starts at the usual door again
                raise Offline(_reason(exc)) from None
            return resp.status, resp.headers, data
        raise Offline("no line")

    def _hang_up(self) -> None:
        line, self._lines.line = getattr(self._lines, "line", None), None
        if line is not None:
            line.close()


@dataclass(frozen=True)
class Place:
    url: str
    ver: str                         # changes when the picture does


def places(appids: Iterable[int], size: str, web: Web) -> dict[int, Place]:
    """Where Steam keeps the pictures of these apps; apps without one are left out."""
    ask = {"ids": [{"appid": a} for a in appids], "context": {"language": "english", "country_code": "US"},
           "data_request": {"include_assets": True}}
    raw = web.get(STEAM_ITEMS + "?" + urllib.parse.urlencode({"input_json": json.dumps(ask, separators=(",", ":"))}))
    try:
        items = json.loads(raw or b"")["response"].get("store_items") or []
    except (ValueError, KeyError, TypeError, AttributeError):
        raise Offline("unreadable answer") from None     # never read as "none of them has a picture"
    out: dict[int, Place] = {}
    for item in items if isinstance(items, list) else []:
        assets = item.get("assets") if isinstance(item, dict) else None
        if not isinstance(assets, dict):
            continue
        appid, pattern = item.get("appid") or item.get("id"), assets.get("asset_url_format")
        name = next((assets[k] for k in ASSETS[size] if isinstance(assets.get(k), str) and assets[k]), None)
        if isinstance(appid, int) and name and isinstance(pattern, str) and "${FILENAME}" in pattern:
            # new pictures have a fingerprint as folder name; old ones only a time stamp behind the "?"
            stamp = "" if "/" in name else pattern.partition("?")[2]
            out[appid] = Place(STEAM_ASSETS + pattern.replace("${FILENAME}", name).lstrip("/"),
                               f"{name}?{stamp}" if stamp else name)
    return out


# -- the file ------------------------------------------------------------------------------------------
class Archive:
    """The database file. Every method may be called from any thread."""

    def __init__(self, path: Path, clock: Callable[[], float] = time.time) -> None:
        self.path, self._clock = Path(_inside(Path(path).parent, Path(path).name)), clock
        self._lock = threading.RLock()
        self._con: Optional[sqlite3.Connection] = None       # writes
        self._eye: Optional[sqlite3.Connection] = None       # reads, never waits for a write
        self._eye_lock = threading.Lock()
        self._look_again = 0.0
        self.away = False                                    # on its way to another folder

    def _connect(self) -> sqlite3.Connection:
        con = sqlite3.connect(self.path, timeout=20.0, check_same_thread=False, isolation_level=None)
        try:
            con.execute("PRAGMA journal_mode=WAL")
            con.execute("PRAGMA synchronous=NORMAL")
        except sqlite3.Error:                # not a database
            con.close()
            raise
        return con

    @staticmethod
    def _tables(con: sqlite3.Connection) -> None:
        con.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID")
        # state 1 = picture there, 0 = Steam has none; ver = "" (fetched by a list), "sgdb" or Steam's version
        con.execute("CREATE TABLE IF NOT EXISTS pics(appid INTEGER PRIMARY KEY, state INTEGER NOT NULL, "
                    "size INTEGER NOT NULL, ver TEXT NOT NULL, at INTEGER NOT NULL, q INTEGER NOT NULL)")
        con.execute("CREATE TABLE IF NOT EXISTS data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)")
        # v4.5.7: what the lists know about a game: src "sgdb" (with the author) or "none" (when, asked where)
        con.execute("CREATE TABLE IF NOT EXISTS notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, "
                    "t INTEGER NOT NULL, places TEXT NOT NULL, author TEXT NOT NULL)")

    def open(self) -> sqlite3.Connection:
        with self._lock:
            if self.away:                    # never a new, empty file at the place it is just leaving
                raise OSError("the pictures are being moved")
            if self._con is None:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                if not self.path.exists():
                    con = sqlite3.connect(self.path, isolation_level=None)
                    try:                     # both only work before the first table
                        con.execute("PRAGMA page_size=8192")
                        con.execute("PRAGMA auto_vacuum=INCREMENTAL")
                        con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID")
                    finally:
                        con.close()
                con = self._connect()
                self._tables(con)
                self._con = con
            return self._con

    def close(self) -> None:
        with self._eye_lock:
            if self._eye is not None:
                self._eye.close()
                self._eye = None
        with self._lock:
            con, self._con = self._con, None
            if con is not None:
                try:
                    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                except sqlite3.Error:
                    pass
                con.close()

    # -- pictures -----------------------------------------------------------------------------------
    def _look(self, sql: str, appid: int) -> Optional[tuple]:
        """One row, or ``None``. Costs next to nothing while there is no file."""
        with self._eye_lock:
            if self.away:
                return None
            try:
                if self._eye is None:
                    now = time.monotonic()
                    if now < self._look_again:
                        return None
                    if not self.path.is_file():
                        self._look_again = now + 5.0
                        return None
                    eye = self._connect()
                    try:
                        self._tables(eye)            # a file from before v4.5.7 has no notes yet
                    except sqlite3.Error:
                        eye.close()
                        raise
                    self._eye = eye
                return self._eye.execute(sql, (int(appid),)).fetchone()
            except (sqlite3.Error, OSError):         # damaged or just being made: no picture, no harm
                self._look_again = time.monotonic() + 5.0
                return None

    def read(self, appid: int) -> Optional[bytes]:
        row = self._look("SELECT body FROM data WHERE appid=?", appid)
        return bytes(row[0]) if row else None

    def has(self, appid: int) -> bool:
        return self._look("SELECT 1 FROM data WHERE appid=?", appid) is not None

    @contextmanager
    def _writing(self) -> Iterator[sqlite3.Connection]:
        """All or nothing."""
        with self._lock:
            con = self.open()
            con.execute("BEGIN IMMEDIATE")
            try:
                yield con
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                raise
            self._look_again = 0.0           # there is a file now, readers need not wait

    @staticmethod
    def _store(con: sqlite3.Connection, appid: int, body: bytes, ver: str, now: int, step: int) -> None:
        con.execute("REPLACE INTO data VALUES(?,?)", (appid, body))
        con.execute("REPLACE INTO pics VALUES(?,1,?,?,?,?)", (appid, len(body), ver, now, step))
        con.execute("DELETE FROM notes WHERE appid=?", (appid,))      # an author or a "nobody has one" of before

    def put(self, new: Iterable[tuple[int, bytes, str, int]], none: Iterable[int], same: Iterable[int], q: int,
            ) -> None:
        """One box: new pictures ``(app, picture, version, size step)``, apps without one, unchanged ones."""
        now = int(self._clock())
        with self._writing() as con:
            for appid, body, ver, step in new:
                self._store(con, appid, body, ver, now, step)
            for appid in none:               # a picture that Steam has taken down stays
                con.execute("INSERT INTO pics VALUES(?,0,0,'',?,?) ON CONFLICT(appid) DO UPDATE SET at=excluded.at",
                            (appid, now, q))
            con.executemany("UPDATE pics SET at=? WHERE appid=?", [(now, a) for a in same])

    # -- the counter for the lists (v4.5.7) ---------------------------------------------------------
    def keep(self, appid: int, body: bytes, author: Optional[str] = None) -> None:
        """A picture a list has fetched. It counts as loaded: the worker does not fetch it once more."""
        with self._writing() as con:
            self._store(con, appid, body, "" if author is None else SRC_SGDB, int(self._clock()), NORMAL)
            if author is not None:
                self._note(con, appid, {"src": SRC_SGDB, "by": author})

    @staticmethod
    def _note(con: sqlite3.Connection, appid: int, note: Mapping[str, Any], word: str = "REPLACE") -> None:
        stamp = note.get("t")
        con.execute(f"{word} INTO notes VALUES(?,?,?,?,?)", (
            int(appid), str(note.get("src") or ""), int(stamp) if isinstance(stamp, (int, float)) else 0,
            str(note.get("at") or ""), str(note.get("by") or "")))

    def note(self, appid: int) -> dict:
        """``{"src": "none", "t": when, "at": asked where}``, ``{"src": "sgdb", "by": author}`` or nothing."""
        row = self._look("SELECT src, t, places, author FROM notes WHERE appid=?", appid)
        if row is None:
            return {}
        return {"src": row[0], "by": row[3]} if row[0] == SRC_SGDB else {"src": row[0], "t": row[1], "at": row[2]}

    def write_notes(self, new: Mapping[int, Mapping[str, Any]]) -> None:
        with self._writing() as con:
            for appid, note in new.items():
                self._note(con, appid, note)

    def forget_missing(self) -> int:
        """Look again for games nobody had a picture for."""
        if not self.path.is_file():
            return 0
        with self._writing() as con:
            return con.execute("DELETE FROM notes WHERE src=?", (SRC_NONE,)).rowcount

    def expire(self) -> None:
        """"Refresh": nothing is deleted. Steam is asked again which pictures are new or have changed."""
        if not self.path.is_file():
            return
        with self._writing() as con:
            con.execute("DELETE FROM notes WHERE src=?", (SRC_NONE,))
            # those a list fetched have no version to compare: leave them, or all would travel again
            con.execute("UPDATE pics SET at=0 WHERE state=0 OR ver<>''")

    def stats(self) -> tuple[int, int, int, int]:
        """Pictures, their bytes, how many of them from SteamGridDB, games nobody has one for."""
        if not self.path.is_file():
            return 0, 0, 0, 0
        files, size = self.totals()
        with self._lock:
            counts = dict(self.open().execute("SELECT src, COUNT(*) FROM notes GROUP BY src").fetchall())
        return files, size, int(counts.get(SRC_SGDB, 0)), int(counts.get(SRC_NONE, 0))

    def adopt(self, files: Mapping[int, bytes], notes: Mapping[int, Mapping[str, Any]]) -> set[int]:
        """Take pictures over from single files; what is here already stays. Returns those that are safely here."""
        now, copied = int(self._clock()), set()
        with self._writing() as con:
            for appid, body in files.items():
                row = con.execute("SELECT body FROM data WHERE appid=?", (appid,)).fetchone()
                if row is None or not is_picture(bytes(row[0])):
                    note = notes.get(appid, {})
                    ours = note.get("src") == SRC_SGDB
                    self._store(con, appid, body, SRC_SGDB if ours else "", now, NORMAL)
                    copied.add(appid)
                    if ours:
                        self._note(con, appid, note)
        with self._lock:                     # really on the disk, not only on its way there
            self.open().execute("PRAGMA wal_checkpoint(PASSIVE)").fetchall()
        return {a for a, body in files.items() if (got := self.read(a)) is not None
                and (got == body if a in copied else is_picture(got))}

    def adopt_missing(self, notes: Mapping[int, Mapping[str, Any]]) -> None:
        with self._writing() as con:
            for appid, note in notes.items():
                if note.get("src") == SRC_NONE and \
                        con.execute("SELECT 1 FROM data WHERE appid=?", (appid,)).fetchone() is None:
                    self._note(con, appid, note, "INSERT OR IGNORE")

    def changed_at(self) -> int:
        """When the last picture came in."""
        with self._lock:
            return int(self.open().execute("SELECT COALESCE(MAX(at),0) FROM pics WHERE state=1").fetchone()[0])

    def known(self, appids: Iterable[int]) -> dict[int, tuple[str, int]]:
        """Version and size step of the pictures that are there."""
        ids = [int(a) for a in appids]
        with self._lock:
            rows = self.open().execute(f"SELECT appid, ver, q FROM pics WHERE state=1 AND appid IN "
                                       f"({','.join('?' * len(ids))})", ids).fetchall()
        return {a: (v, q) for a, v, q in rows}

    def fresh(self, q: int, have_since: int, none_since: int) -> Iterator[list[int]]:
        """Apps nothing has to be done for, in small portions so that the window keeps its turn."""
        last = -1
        while True:
            with self._lock:
                rows = self.open().execute(
                    "SELECT appid FROM pics WHERE appid>? AND ((state=1 AND q>=? AND at>=?) OR (state=0 AND at>=?)) "
                    "ORDER BY appid LIMIT 4000", (last, q, have_since, none_since)).fetchall()
            if not rows:
                return
            last = rows[-1][0]
            yield [r[0] for r in rows]

    def totals(self) -> tuple[int, int]:
        """Pictures and their bytes."""
        with self._lock:
            n, size = self.open().execute("SELECT COUNT(*), COALESCE(SUM(size),0) FROM pics WHERE state=1").fetchone()
        return int(n), int(size)

    def file_size(self) -> int:
        total = 0
        for name in (self.path.name, self.path.name + "-wal"):
            try:
                total += (self.path.parent / name).stat().st_size
            except OSError:
                pass
        return total

    # -- who is at work? ------------------------------------------------------------------------------
    def lease(self, token: str) -> bool:
        """Take or keep the job; ``False`` while the other app has it."""
        now = self._clock()
        with self._writing() as con:
            row = con.execute("SELECT value FROM meta WHERE key='worker'").fetchone()
            who, _, at = (row[0] if row else "").partition("|")
            mine = who in ("", token) or not 0 <= now - float(at or 0) < LEASE_SECONDS
            if mine:
                con.execute("REPLACE INTO meta VALUES('worker',?)", (f"{token}|{int(now)}",))
        return mine

    def release(self, token: str) -> None:
        with self._lock:
            if self._con is not None:
                self._con.execute("DELETE FROM meta WHERE key='worker' AND value LIKE ?", (token + "|%",))

    def delete(self) -> None:
        """Everything goes. While the other app has the file open it is emptied instead."""
        with self._lock:
            self.close()
            try:
                for tail in ("", "-wal", "-shm"):
                    (self.path.parent / (self.path.name + tail)).unlink(missing_ok=True)
                return
            except OSError:
                pass
            con = self.open()
            con.execute("DROP TABLE data")
            con.execute("DELETE FROM pics")
            con.execute("DELETE FROM notes")
            con.execute("CREATE TABLE data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)")
            con.execute("PRAGMA incremental_vacuum").fetchall()
            self.close()


# -- the single files from before v4.5.7 ----------------------------------------------------------------------
def _old_folder(folder: Path) -> str:
    """The old folder itself, reached through a checked file path."""
    return os.path.dirname(_inside(folder, NOTES_FILE))


def _old_files(folder: Path) -> tuple[list[str], list[str]]:
    """Pictures (``620.jpg``) and unfinished downloads of the app in the old folder; nothing else is touched."""
    try:
        names = [e.name for e in os.scandir(_old_folder(folder)) if e.is_file(follow_symlinks=False)]
    except (OSError, ValueError):
        return [], []
    return ([n for n in names if OLD_PICTURE.fullmatch(n)], [n for n in names if OLD_PART.fullmatch(n)])


def _old_notes(folder: Path) -> dict[int, dict]:
    raw = safe_store.read_json(Path(_inside(folder, NOTES_FILE)), {}, expect=dict, recover=False)
    return {int(k): v for k, v in raw.items() if k.isascii() and k.isdigit() and isinstance(v, dict)}


def _drop(path: str) -> None:
    try:
        os.unlink(path)
    except OSError:                          # in use or read-only: next start
        pass


def take_over(archive: Archive, folder: Path, halt: Callable[[], bool] = lambda: False) -> int:
    """Bring the pictures and notes of ``cover_cache`` into the database: copy, read back, compare, and only
    then delete the file. May be interrupted at any time and goes on with what is left. Both apps may do it
    at once. Returns the number of pictures; raises ``OSError``/``sqlite3.Error`` when the disk is full ..."""
    names, parts = _old_files(folder)
    notes, count = _old_notes(folder), 0
    for start in range(0, len(names), OLD_BATCH):
        if halt():
            return count
        files: dict[int, bytes] = {}
        for name in names[start:start + OLD_BATCH]:
            full = _inside(folder, name)
            try:
                with open(full, "rb") as fh:
                    body = fh.read(MAX_BYTES + 1)
            except OSError:
                continue
            if is_picture(body):
                files[int(name[:-4])] = body
            else:
                _drop(full)                  # a torn download: it is fetched again when it is needed
        safe = archive.adopt(files, notes) if files else set()
        for appid in safe:
            _drop(_inside(folder, f"{appid}.jpg"))
        count += len(safe)
    if halt():
        return count
    if notes:
        archive.adopt_missing(notes)
    clear_old(folder, pictures=False, parts=parts)
    return count


def clear_old(folder: Path, *, pictures: bool = True, parts: Optional[Iterable[str]] = None) -> None:
    """Delete the app's own files in the old folder, and the folder when nothing else is in it."""
    names, found = _old_files(folder)
    left = [*(names if pictures else ()), *(found if parts is None else parts)]
    if pictures or not names:
        left.append(NOTES_FILE)
    for name in left:
        _drop(_inside(folder, name))
    try:
        os.rmdir(_inside(folder.parent, folder.name))
    except (OSError, ValueError):
        pass


# -- what is to be loaded ----------------------------------------------------------------------------------
def wanted(opts: Mapping[str, Any], apps: Mapping[int, Any], library: Iterable[int], wishes: Iterable[int],
           pause: Callable[[], None] = lambda: None) -> list[int]:
    """All apps of the chosen scope: your own first, then your wishes, then what most people know."""
    first = dict.fromkeys(a for a in library if 0 < a < MAX_APPID)
    second = dict.fromkeys(a for a in wishes if 0 < a < MAX_APPID and a not in first)
    if opts["spic_scope"] == "library":
        return list(first)
    if opts["spic_scope"] == "wishlist":
        return list(dict.fromkeys(a for a in wishes if 0 < a < MAX_APPID))
    piles: list[list[int]] = [[] for _ in range(66)]     # by number of reviews (powers of two): no big sort needed
    for i, appid in enumerate(list(apps)):
        if i % 2000 == 1999:
            pause()
        app = apps.get(appid)
        kind = app.kind if app is not None else None
        if kind is None or kind < 0 or appid in first or appid in second or not opts[KIND_KEY.get(kind, "spic_other")] \
                or (app.coming_soon and not opts["spic_soon"]) or not 0 < appid < MAX_APPID \
                or (kind == 0 and app.rv_count < opts["spic_min_reviews"]):
            continue
        piles[min(32, app.rv_count.bit_length()) + (33 if kind == 0 else 0)].append(appid)
    out = [*first, *second]
    for pile in reversed(piles):
        out += pile
        pause()
    return out


@dataclass(frozen=True)
class Estimate:
    count: int = 0                   # pictures still to load
    have: int = 0
    average: int = 0                 # bytes per picture, measured
    sample: int = 0                  # how many were loaded to find out
    seconds: float = 0.0
    free: int = -1
    error: str = ""                  # a state: W_CATALOG_OFF, W_CATALOG, W_OFFLINE, W_STEAM
    detail: str = ""                 # W_OFFLINE / W_STEAM: what happened

    @property
    def size(self) -> int:
        return self.count * self.average


@dataclass(frozen=True)
class Status:
    state: str = OFF
    done: int = 0
    total: int = 0
    files: int = 0
    size: int = 0                    # bytes of the pictures
    rate: float = 0.0                # pictures per second
    until: float = 0.0               # W_STEAM / W_OFFLINE: next try (clock time)
    detail: str = ""

    @property
    def seconds(self) -> float:
        return (self.total - self.done) / self.rate if self.rate > 0 else 0.0

    @property
    def active(self) -> bool:
        return self.state in (RUNNING, PLANNING)


@dataclass
class Sources:
    """What the archive wants to know from the app around it. All called outside the window thread."""
    settings: Any
    catalog: Callable[[], Any]                                   # SteamCatalog or None
    library: Callable[[], Iterable[int]]
    wishes: Callable[[], Iterable[int]] = lambda: ()             # may ask Steam
    need_catalog: Callable[[], None] = lambda: None
    busy: Callable[[], bool] = lambda: False                     # games are idling, packages being added
    playing: Callable[[], bool] = lambda: False                  # the user plays
    log: Callable[[str], None] = lambda _text: None
    changed: Callable[[], None] = lambda: None
    save: Callable[[], None] = lambda: None


class Stop(Exception):
    pass


class Worker(threading.Thread):
    """Loads until everything is there, or until :meth:`stop`."""

    def __init__(self, owner: "StorePictures", opts: dict[str, Any]) -> None:
        super().__init__(name="store-pictures", daemon=True)
        self.owner, self.opts = owner, opts
        self.halt = threading.Event()
        self.token = secrets.token_hex(8)
        self._lock = threading.Lock()
        self._slot = 0.0                             # when the next picture may start
        self._recent: deque[tuple[float, int]] = deque(maxlen=20)
        self._left = False                           # some pictures did not arrive

    def stop(self) -> None:
        self.halt.set()

    def _check(self) -> None:
        if self.halt.is_set():
            raise Stop

    def _pause(self) -> None:
        if self.halt.wait(0.002):
            raise Stop

    def run(self) -> None:
        o = self.owner
        try:
            if not o.archive.lease(self.token):
                o._ended(self, W_OTHER, retry=30.0)
                return
            o._show(state=PLANNING)
            todo, total = self._plan()
            self._work(todo, total)
            o._ended(self, DONE, retry=REPLAN_SECONDS if self._settled() and not self._left else REPLAN_SOON)
        except Stop:
            o._ended(self, "", retry=0.0)
        except _Full as exc:
            o._ended(self, exc.args[0], retry=60.0)
        except (sqlite3.Error, OSError) as exc:
            full = "full" in str(exc).lower() or getattr(exc, "errno", None) == 28
            o._ended(self, W_DISK if full else W_ERROR, retry=300.0, detail=f"{exc.__class__.__name__}: {exc}")
        except Exception as exc:  # noqa: BLE001 - pictures never break the program
            o._ended(self, W_ERROR, retry=600.0, detail=f"{exc.__class__.__name__}: {exc}")
        finally:
            try:
                o.archive.release(self.token)
            except (sqlite3.Error, OSError):
                pass

    def _settled(self) -> bool:
        cat = self.owner.src.catalog()
        return self.opts["spic_scope"] != "store" or bool(cat is not None and getattr(cat, "complete", True))

    def _plan(self) -> tuple[list[int], int]:
        ids = self.owner._wanted(self.opts, self._pause)
        done = self.owner._fresh(self.opts, self._pause)
        return [a for a in ids if a not in done], len(ids)

    def _work(self, todo: list[int], total: int) -> None:
        o, opts = self.owner, self.opts
        q, wait, parallel = SIZES.index(opts["spic_size"]), 0.0, opts["spic_parallel"]
        files, size = o.archive.totals()
        o._show(state=RUNNING, done=total - len(todo), total=total, files=files, size=size)
        again: list[int] = []                        # single pictures that did not arrive: once more at the end
        at, second = 0, False
        with ThreadPoolExecutor(opts["spic_parallel"], thread_name_prefix="store-picture") as pool:
            while at < len(todo) or again:
                if at >= len(todo):
                    if second:
                        self._left = True
                        return                       # next plan
                    todo, at, again, second = again, 0, [], True
                self._check()
                self._room(size)
                if not o.archive.lease(self.token):
                    raise _Full(W_OTHER)
                batch, began = todo[at:at + BATCH], time.monotonic()
                try:
                    found = places(batch, opts["spic_size"], o.web)
                    known = o.archive.known(batch)
                    # the ledger knows the version: only what is new or bigger travels
                    same = [a for a, p in found.items() if known.get(a, ("", -1))[0] == p.ver and known[a][1] >= q]
                    keep = set(same)
                    got = self._load({a: p for a, p in found.items() if a not in keep}, pool, parallel)
                except (Refused, Offline) as exc:
                    wait = self._break(exc, wait, total - (len(todo) - at) - len(again))
                    parallel = max(1, parallel // 2) if isinstance(exc, Refused) else parallel
                    continue
                new = [(a, body, found[a].ver, q) for a, body in got.items() if isinstance(body, bytes)]
                gone = [a for a in batch if a not in found] + [a for a, body in got.items() if body is None]
                again += [a for a, body in got.items() if body is False]
                o.archive.put(new, gone, same, q)
                size += sum(len(b) for _a, b, _v, _q in new)
                files, size = o.archive.totals() if at % (BATCH * 50) == 0 else (
                    files + sum(1 for a, *_r in new if a not in known), size)
                at += len(batch)
                wait, parallel = 0.0, min(opts["spic_parallel"], parallel + 1)
                self._recent.append((time.monotonic() - began, len(batch)))
                spent = sum(t for t, _n in self._recent)
                o._show(state=RUNNING, done=total - (len(todo) - at) - len(again), total=total, files=files, size=size,
                        rate=sum(n for _t, n in self._recent) / spent if spent > 0 else 0.0)
                if not got:                          # only questions, no pictures: they are limited, too
                    self._sleep(1.0)

    def _room(self, size: int) -> None:
        cap = self.opts["spic_cap_gb"]
        if cap and size >= cap * GB:
            raise _Full(W_CAP)
        free = free_bytes(self.owner.archive.path.parent)
        if 0 <= free < self.opts["spic_min_free_gb"] * GB:
            raise _Full(W_DISK)

    def _sleep(self, seconds: float) -> None:
        if self.halt.wait(max(0.0, seconds)):
            raise Stop

    def _break(self, exc: Exception, last: float, done: int) -> float:
        """Steam or the network needs a break: 1, 2, 4 ... up to 30 minutes, or as long as Steam says."""
        o = self.owner
        wait = min(WAIT_MAX, last * 2 if last else o.first_wait)
        if isinstance(exc, Refused):
            wait = max(wait, min(exc.after, WAIT_MAX))
        o._show(state=W_STEAM if isinstance(exc, Refused) else W_OFFLINE, done=max(0, done), rate=0.0,
                until=o.clock() + wait, detail=str(exc))
        end = time.monotonic() + wait
        while (left := end - time.monotonic()) > 0:
            self._sleep(min(left, 30.0))
            if not o.archive.lease(self.token):
                raise _Full(W_OTHER)
        o._show(state=RUNNING, until=0.0, detail="")
        return wait

    def _load(self, found: Mapping[int, Place], pool: ThreadPoolExecutor, parallel: int) -> dict[int, Any]:
        """Picture, ``None`` (there is none) or ``False`` (did not arrive) for every app."""
        gate, out = threading.Semaphore(parallel), {}
        refused: list[Refused] = []
        lost: list[Offline] = []

        def one(job: tuple[int, Place]) -> None:
            appid, place = job
            with gate:
                if self.halt.is_set() or any(r.code != 403 for r in refused) or len(lost) >= 5:
                    out[appid] = False
                    return
                self._my_turn()
                try:
                    data = self.owner.web.get(place.url)
                except Refused as exc:
                    refused.append(exc)
                    out[appid] = None if exc.code == 403 else False
                except Offline as exc:
                    lost.append(exc)
                    out[appid] = False
                else:
                    out[appid] = data if data is not None and is_picture(data) else None
                    self._traffic(len(data or b""))

        list(pool.map(one, found.items()))
        self._check()
        arrived = any(isinstance(v, bytes) for v in out.values())
        hard = [r for r in refused if r.code != 403]
        if (hard or refused) and not arrived:        # a single "forbidden" among good ones means: no such picture
            raise max(hard or refused, key=lambda r: r.after)
        if hard:
            self._sleep(min(WAIT_MAX, max(self.owner.first_wait, *(r.after for r in hard))))
        if lost and not arrived:
            raise lost[0]
        return out

    def _my_turn(self) -> None:
        """At most so many pictures per second, evenly spread."""
        step = 1.0 / self.opts["spic_per_second"]
        with self._lock:
            now = time.monotonic()
            at = self._slot = max(now, self._slot + step)
        self.halt.wait(max(0.0, at - now))

    def _traffic(self, size: int) -> None:
        if self.opts["spic_mbit"]:
            with self._lock:
                self._slot = max(self._slot, time.monotonic()) + size * 8 / (self.opts["spic_mbit"] * 1_000_000)


class _Full(Exception):
    """Work ends here for now; the state says why."""


class StorePictures:
    """The archive as the app sees it: options in, pictures and :class:`Status` out."""

    def __init__(self, src: Sources, *, opener: Optional[Callable[..., Any]] = None,
                 clock: Callable[[], float] = time.time, first_wait: float = WAIT_FIRST) -> None:
        self.src, self.web, self.clock, self.first_wait = src, Web(opener), clock, first_wait
        self._lock = threading.RLock()
        self._status = Status()
        self._worker: Optional[Worker] = None
        self.held = False           # v4.4.0: "Stop everything" was pressed
        self._next = 0.0                             # when to start again
        self._why = ""                               # how the last run ended
        self._used: Optional[dict[str, Any]] = None
        self._moving = self._closed = self._held = self._leaving = False
        self._next_play, self._plays = 0.0, False
        self._moving_failed = 0.0
        self._chosen: tuple = ()
        self._wish: tuple[float, tuple[int, ...]] = (-1.0, ())
        self._taking: Optional[threading.Thread] = None      # v4.5.7: the old single files come in
        self._taken, self._take_next = "", 0.0
        self.archive = Archive(self._place() / FILE_NAME, clock)

    # -- where it lies ----------------------------------------------------------------------------------
    @property
    def options(self) -> dict[str, Any]:
        return options_from(self.src.settings)

    def _place(self) -> Path:
        """The folder used last (``spic_place``) as long as its file has not moved to the chosen one."""
        want, last = folder_for(self.options), str(getattr(self.src.settings, "spic_place", "") or "")
        checked = cfg.check_cache_dir(last) if last else None
        old = _real(checked) if checked is not None else None
        if old is not None and old != want and (old / FILE_NAME).is_file() and not (want / FILE_NAME).exists():
            return old
        return want

    def _follow(self) -> None:
        """Another folder was chosen, for the pictures or for all caches: the file goes along in the background."""
        chosen = (self.src.settings.spic_folder, str(cfg.CACHE_DIR))
        want, now = folder_for(self.options) if chosen != self._chosen else self.archive.path.parent, \
            self.archive.path.parent
        if want == now:
            self._chosen, self._leaving = chosen, False
            if self.src.settings.spic_place != str(want) and self.archive.path.is_file():
                self.src.settings.spic_place = str(want)
                self.src.save()
            return
        if self._worker is not None or self._taking is not None:     # the next tick finds them gone
            if self._worker is not None:
                self._worker.stop()
            self._leaving = True
            return
        self._leaving = False
        self.archive.away = True
        self.archive.close()
        self._moving = True
        self._show(state=W_MOVING, rate=0.0)

        def work() -> None:
            error = ""
            try:
                error = move_file(self.archive.path, want / FILE_NAME)
            except OSError as exc:
                error = f"{exc.__class__.__name__}: {exc}"
            with self._lock:
                if error:                            # stays where it is, and is tried again later
                    self._why, self._next = W_ERROR, time.monotonic() + 600.0
                    self._status = replace(self._status, state=W_ERROR, detail=error)
                    self._moving_failed = time.monotonic() + 600.0
                    self.archive.away = False
                else:
                    self.archive.close()
                    self.archive = Archive(want / FILE_NAME, self.clock)
                    self._next, self._why = 0.0, ""
                self._moving = False
            self.src.changed()

        threading.Thread(target=work, name="store-pictures-move", daemon=True).start()

    # -- the old single files (v4.5.7) --------------------------------------------------------------------
    def _take_over(self) -> None:
        """Once per start and folder: what still lies in ``cover_cache`` moves into the database."""
        folder = Path(cfg.CACHE_DIR) / FOLDER
        if self._taking is not None or self._moving or self._leaving or str(folder) == self._taken \
                or time.monotonic() < self._take_next:
            return
        try:
            there = os.path.isdir(_old_folder(folder))
        except ValueError:                       # its notes are a link to somewhere else: not our folder
            there = False
        if not there:
            self._taken = str(folder)
            return
        archive = self.archive

        def stop() -> bool:
            return self._closed or self._held or self._leaving

        def work() -> None:
            count, error = 0, ""
            try:
                count = take_over(archive, folder, stop)
            except (sqlite3.Error, OSError, ValueError) as exc:
                error = f"{exc.__class__.__name__}: {exc}"
            if error or stop():
                self._take_next = time.monotonic() + (600.0 if error else 0.0)
            else:
                self._taken = str(folder)
            self._taking = None
            if error:
                self.src.log(f"[pictures] {folder}: {error}")
            if count:
                self.src.log(f"[pictures] {count} single files are now in {archive.path.name}")
                self.count()

        self._taking = threading.Thread(target=work, name="pictures-take-over", daemon=True)
        self._taking.start()

    # -- status ---------------------------------------------------------------------------------------------
    @property
    def status(self) -> Status:
        return self._status

    def _show(self, **new: Any) -> None:
        with self._lock:
            old, self._status = self._status, replace(self._status, **new)
        if self._status != old:
            self.src.changed()

    def _ended(self, worker: Worker, state: str, *, retry: float, detail: str = "") -> None:
        with self._lock:
            if worker is not self._worker:
                return
            self._worker = None
            self._why, self._next = state, time.monotonic() + retry
        if state:
            before = self._status.state
            self._show(state=state, rate=0.0, until=0.0, detail=detail,
                       **({"done": self._status.total} if state == DONE else {}))
            if state == W_ERROR and before != W_ERROR:
                self.src.log(f"[store pictures] {detail}")

    # -- the plan -------------------------------------------------------------------------------------------
    def _wanted(self, opts: Mapping[str, Any], pause: Callable[[], None]) -> list[int]:
        cat = self.src.catalog() if opts["spic_scope"] == "store" else None
        wishes: Iterable[int] = ()
        if opts["spic_scope"] != "library":
            now = time.monotonic()
            if self._wish[0] < 0 or now - self._wish[0] > 3600.0:
                self._wish = (now, tuple(self.src.wishes()))
            wishes = self._wish[1]
        return wanted(opts, cat.core if cat is not None else {}, list(self.src.library()), wishes, pause)

    def _fresh(self, opts: Mapping[str, Any], pause: Callable[[], None]) -> set[int]:
        now, days = int(self.clock()), opts["spic_refresh_days"]
        out: set[int] = set()
        for part in self.archive.fresh(SIZES.index(opts["spic_size"]), now - days * 86400 if days else 0,
                                       now - NONE_DAYS * 86400):
            out.update(part)
            pause()
        return out

    def _gate(self, opts: Mapping[str, Any]) -> str:
        """Why nothing may be loaded right now, "" = go."""
        if not opts["spic_on"]:
            return OFF
        if opts["spic_paused"] or self.held:
            return PAUSED
        if self._moving:
            return W_MOVING
        if opts["spic_scope"] == "store" and self.src.catalog() is None:
            if not self.src.settings.catalog_cache:
                return W_CATALOG_OFF
            self.src.need_catalog()
            return W_CATALOG
        if opts["spic_when"] == "window" and not in_hours(opts["spic_from_hour"], opts["spic_to_hour"],
                                                          datetime.fromtimestamp(self.clock()).hour):
            return W_HOURS
        if opts["spic_when"] == "idle" and self.src.busy():
            return W_BUSY
        if opts["spic_pause_playing"]:
            now = time.monotonic()
            if now >= self._next_play:
                self._next_play, self._plays = now + 10.0, bool(self.src.playing())
            if self._plays:
                return W_PLAYING
        return ""

    def tick(self) -> None:
        """Once a second or so: start, stop or leave alone."""
        if self._closed or self._held:
            return
        opts = self.options
        if not self._moving and time.monotonic() >= self._moving_failed:
            self._follow()
        self._take_over()
        why, worker = self._gate(opts), self._worker
        if why:
            if worker is not None:
                worker.stop()
            self._next, self._why = 0.0, ""
            self._show(state=why, rate=0.0, until=0.0, detail="")
            return
        if self._used is not None and any(self._used[k] != v for k, v in opts.items()):
            self._next = 0.0                         # other options: look again at once
            if worker is not None:
                worker.stop()                        # the next tick starts a new one with them
        if worker is None and time.monotonic() >= self._next:
            self._used = opts
            self._worker = Worker(self, opts)
            self._worker.start()

    def refresh(self) -> None:
        """Something new to load (library read, catalog updated): do not wait for the next plan."""
        if self._why == DONE:
            self._next = 0.0

    def _halt(self, wait: float) -> None:
        worker = self._worker
        if worker is not None:
            worker.stop()
            worker.join(timeout=wait)
        taking = self._taking
        if taking is not None:                       # ends after the box in its hands
            taking.join(timeout=wait)

    # -- orders ------------------------------------------------------------------------------------------------
    def read(self, appid: int) -> Optional[bytes]:
        return self.archive.read(appid)

    def has(self, appid: int) -> bool:
        return self.archive.has(appid)

    def lists(self) -> Store:
        """The same pictures as the lists use them."""
        return Store(lambda: self.archive, Path(cfg.CACHE_DIR) / FOLDER)

    def count(self) -> None:
        """Fill the numbers of the status when nothing is running. Not in the window thread."""
        try:
            files, size = self.archive.totals() if self.archive.path.is_file() else (0, 0)
        except (sqlite3.Error, OSError):
            return
        self._show(files=files, size=size)

    def overview(self) -> dict[str, Any]:
        """For the table of all caches: like one row of :func:`cache_store.info`. Not in the window thread."""
        archive = self.archive
        try:
            if not archive.path.is_file():
                return {}
            files, size = archive.totals()
            return {"rows": files, "bytes": size, "updated_at": archive.changed_at()} if files else {}
        except (sqlite3.Error, OSError):
            return {}

    def look_again(self) -> None:
        """"Refresh": nothing is deleted; ask again what is missing or has changed. Not in the window thread."""
        self.archive.expire()
        self._next = 0.0

    def estimate(self, opts: Optional[Mapping[str, Any]] = None) -> Estimate:
        """How many, how big, how long: measured with a few real pictures. Not in the window thread."""
        opts = dict(opts or self.options)
        if opts["spic_scope"] == "store" and self.src.catalog() is None:
            if self.src.settings.catalog_cache:
                self.src.need_catalog()
            return Estimate(error=W_CATALOG if self.src.settings.catalog_cache else W_CATALOG_OFF)

        def pause() -> None:
            time.sleep(0.002)

        ids = self._wanted(opts, pause)
        done = self._fresh(opts, pause) if self.archive.path.is_file() else set()
        todo = [a for a in ids if a not in done]
        free = free_bytes(folder_for(opts))
        if not todo:
            return Estimate(have=len(ids), free=free)
        failed: list[Exception] = []                 # one lost picture of forty does not spoil the measuring

        def size_of(place: Place) -> int:
            if len(failed) >= 5:
                return 0
            try:
                data = self.web.get(place.url)
            except (Refused, Offline) as exc:
                failed.append(exc)
                return 0
            return len(data) if data and is_picture(data) else 0

        began = time.monotonic()
        try:
            found = places(random.sample(todo, min(SAMPLE, len(todo))), opts["spic_size"], self.web)
            asked = time.monotonic() - began
            began = time.monotonic()
            with ThreadPoolExecutor(opts["spic_parallel"]) as pool:
                sizes = [n for n in pool.map(size_of, found.values()) if n]
            if failed and not sizes:
                raise failed[0]
        except (Refused, Offline) as exc:
            self.src.log(f"[store pictures] measuring: {exc}")
            return Estimate(len(todo), len(ids) - len(todo), free=free,
                            error=W_STEAM if isinstance(exc, Refused) else W_OFFLINE, detail=str(exc))
        spent = max(0.001, time.monotonic() - began)
        average = sum(sizes) // len(sizes) if sizes else 0
        rate = min(max(1, len(sizes)) / spent, float(opts["spic_per_second"]))
        if opts["spic_mbit"] and average:
            rate = min(rate, opts["spic_mbit"] * 1_000_000 / 8 / average)
        return Estimate(len(todo), len(ids) - len(todo), average, len(sizes), len(todo) / rate
                        + len(todo) / BATCH * asked, free)

    def delete(self) -> None:
        """All pictures. Not in the window thread; the caller has asked before."""
        self._leaving = True                         # stops the old files from coming in
        try:
            self._halt(30.0)
            with self._lock:
                self.archive.delete()
                self._next, self._why = 0.0, ""
            clear_old(Path(cfg.CACHE_DIR) / FOLDER)
        finally:
            self._leaving = False
        self._show(done=0, total=0, files=0, size=0)

    def hold(self, on: bool) -> None:
        """The file is being copied to another folder (v4.2.6): load nothing meanwhile. Not in the window thread."""
        self._held = on
        if on:
            self._halt(30.0)
            self.archive.close()
        self.archive.away = on

    def close(self) -> None:
        self._closed = True
        self._halt(3.0)
        self.archive.close()
        self.archive.away = True                     # a list that is still busy does not open it again


def move_file(old: Path, new: Path) -> str:
    """Bring the archive along; "" or what went wrong. A file at the new place is never overwritten."""
    if not old.is_file() or new.exists():
        return ""
    new.parent.mkdir(parents=True, exist_ok=True)
    part = new.with_name(new.name + ".part")
    test = old.with_name(old.name + ".test")
    try:                                             # Windows refuses this while the other app has the file open
        os.replace(old, test)
    except OSError:
        return "in use"
    os.replace(test, old)
    try:
        try:
            os.replace(old, new)                     # same drive: done at once
        except OSError:
            size, free = old.stat().st_size, free_bytes(new.parent)
            if 0 <= free < size + GB:
                return "not enough space"
            shutil.copyfile(old, part)
            os.replace(part, new)
            old.unlink()
    finally:
        part.unlink(missing_ok=True)
    for tail in ("-wal", "-shm"):
        old.with_name(old.name + tail).unlink(missing_ok=True)
    return ""
