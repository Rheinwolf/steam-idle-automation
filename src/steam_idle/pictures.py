"""Pictures of the games in the lists, and where a missing one comes from (v4.1.1).

A game's wide picture (460 x 215) is looked for in this order:

1. the cache folder (``cover_cache/<appid>.jpg``, shared with the Flutter app),
2. Steam's fixed address (``…/apps/<appid>/header.jpg``). Newer games do not have it any more,
3. Steam's store details (``GetItems`` with ``include_assets``), which name the real address.
   No key needed, up to 100 games per question,
4. SteamGridDB, a picture collection made by players. Only with the user's own free key.

SteamGridDB's terms allow personal, non-commercial use and forbid heavy load and passing its
pictures on. So it is only asked for games Steam has no picture for, one after the other with a
pause, only for rows on the screen, and its pictures stay in the cache folder: they are never
sent to the phone. The author's name is kept and shown.

What was found where is noted in ``cover_cache/pictures.json``; "nobody has one" is asked again
after ``pic_retry_days``. Losing that file only means asking again. The same rules are in
``flutter_preview/lib/core/picture_finder.dart``.
"""

from __future__ import annotations

import json
import os
import secrets
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import safe_store

USER_AGENT = "SteamIdleAutomation (game pictures)"
FOLDER = "cover_cache"
NOTES_FILE = "pictures.json"
KEY_PAGE = "https://www.steamgriddb.com/profile/preferences/api"

STYLES = ("any", "alternate", "blurred", "white_logo", "material", "no_logo")
# setting -> default; the same keys and values in the Flutter app
DEFAULTS: dict[str, Any] = {
    "pic_library": True,             # pictures in the library list of the new window
    "pic_store_lists": True,         # ... and in the Store search and Free Packages (v4.1.7)
    "pic_steam_lookup": True,        # step 3
    "pic_sgdb": True,                # step 4, does nothing without sgdb_key
    "pic_sgdb_style": "any",
    "pic_sgdb_humor": False,         # also joke pictures
    "pic_sgdb_nsfw": False,          # also pictures for adults
    "pic_retry_days": 14,            # ask again for games nobody has a picture for
}
RETRY_DAYS = (1, 365)

STEAM_FIXED = "https://cdn.cloudflare.steamstatic.com/steam/apps/{appid}/header.jpg"
STEAM_ITEMS = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
STEAM_ASSETS = "https://shared.cloudflare.steamstatic.com/store_item_assets/"
SGDB_GRIDS = "https://www.steamgriddb.com/api/v2/grids/steam/"
SGDB_HOST = "steamgriddb.com"
SGDB_SIZES = "460x215,920x430"
SRC_STEAM, SRC_SGDB, SRC_NONE = "steam", "sgdb", "none"
ERR_KEY = "key"

DETAILS_BATCH = 100
PARALLEL = 4
SPARE_BATCH = 8                      # pictures nobody looks at yet are fetched in small groups ...
SPARE_PAUSE = 1.0                    # ... with this pause in between, from Steam only
SGDB_PAUSE = 0.5                     # seconds between two games at SteamGridDB
OFFLINE_PAUSE = 300.0                # after a network error this game waits that long
MIN_BYTES, MAX_BYTES = 256, 5 * 1024 * 1024
MAX_APPID = 2 ** 32


class Failed(Exception):
    """The question could not be answered (network, limit). Says nothing about the picture."""


class BadKey(Failed):
    pass


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        elif key == "pic_sgdb_style":
            value = value if value in STYLES else default
        else:
            try:
                value = max(RETRY_DAYS[0], min(RETRY_DAYS[1], int(float(value))))
            except (TypeError, ValueError, OverflowError):
                value = default
        out[key] = value
    return out


def is_picture(data: bytes) -> bool:
    return MIN_BYTES < len(data) <= MAX_BYTES and (data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n")


# -- questions ---------------------------------------------------------------------------
def _get(url: str, opener: Callable[..., Any], headers: Optional[Mapping[str, str]] = None) -> Optional[bytes]:
    """The answer, or ``None`` when there is nothing at this address."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with opener(req, timeout=12.0) as resp:
            return resp.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        exc.close()
        if exc.code in (400, 404, 410):
            return None
        raise (BadKey if exc.code in (401, 403) and headers else Failed)(f"HTTP {exc.code}") from None
    except (OSError, ValueError) as exc:
        raise Failed(exc.__class__.__name__) from None


def _json(data: Optional[bytes]) -> dict:
    try:
        value = json.loads(data or b"{}")
    except ValueError:
        raise Failed("unreadable answer") from None
    return value if isinstance(value, dict) else {}


def _rows(value: Any) -> list[dict]:
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def steam_addresses(appids: Iterable[int], opener: Callable[..., Any]) -> dict[int, str]:
    """Where Steam keeps the wide picture of these games today; games without one are left out."""
    ask = {"ids": [{"appid": a} for a in appids], "context": {"language": "english", "country_code": "US"},
           "data_request": {"include_assets": True}}
    url = STEAM_ITEMS + "?" + urllib.parse.urlencode({"input_json": json.dumps(ask, separators=(",", ":"))})
    response = _json(_get(url, opener)).get("response")
    out: dict[int, str] = {}
    for item in _rows(response.get("store_items") if isinstance(response, dict) else None):
        assets = item.get("assets")
        if not isinstance(assets, dict):
            continue
        name, pattern = assets.get("header") or assets.get("main_capsule"), assets.get("asset_url_format")
        appid = item.get("appid") or item.get("id")
        if isinstance(appid, int) and isinstance(name, str) and isinstance(pattern, str) and "${FILENAME}" in pattern:
            out[appid] = STEAM_ASSETS + pattern.replace("${FILENAME}", name).lstrip("/")
    return out


def sgdb_choice(appid: int, key: str, opts: Mapping[str, Any], opener: Callable[..., Any]) -> Optional[tuple[str, str]]:
    """Address and author of the best rated picture at SteamGridDB; its small version is enough here."""
    query = {"dimensions": SGDB_SIZES, "mimes": "image/png,image/jpeg", "types": "static", "epilepsy": "false",
             "nsfw": "any" if opts["pic_sgdb_nsfw"] else "false", "humor": "any" if opts["pic_sgdb_humor"] else "false"}
    if opts["pic_sgdb_style"] != "any":
        query["styles"] = opts["pic_sgdb_style"]
    answer = _json(_get(f"{SGDB_GRIDS}{appid}?{urllib.parse.urlencode(query, safe=',/')}", opener,
                        {"Authorization": "Bearer " + key}))
    for row in _rows(answer.get("data")):
        for address in (row.get("thumb"), row.get("url")):
            if isinstance(address, str) and _is_sgdb(address):
                author = row.get("author")
                return address, str(author.get("name") or "")[:80] if isinstance(author, dict) else ""
    return None


def _is_sgdb(address: str) -> bool:
    try:
        parts = urllib.parse.urlsplit(address)
        host = parts.hostname or ""
    except ValueError:
        return False
    return parts.scheme == "https" and (host == SGDB_HOST or host.endswith("." + SGDB_HOST))


# -- the folder ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Stats:
    files: int = 0
    size: int = 0
    sgdb: int = 0
    missing: int = 0


class Store:
    """Picture files and the notes about them."""

    def __init__(self, cache_dir: Path) -> None:
        self.folder = Path(cache_dir) / FOLDER
        self._lock = threading.Lock()
        self._notes: Optional[dict[str, dict]] = None
        self.elsewhere: Callable[[int], bool] = lambda _appid: False     # e.g. in the archive of the whole store

    def path(self, appid: int) -> Path:
        return self.folder / f"{int(appid)}.jpg"

    def has(self, appid: int) -> bool:
        try:
            return self.path(appid).stat().st_size > MIN_BYTES
        except OSError:
            return self.elsewhere(appid)

    def _read(self) -> dict[str, dict]:
        raw = safe_store.read_json(self.folder / NOTES_FILE, {}, expect=dict, recover=False)
        return {k: v for k, v in raw.items() if k.isdigit() and isinstance(v, dict)}

    def _all(self) -> dict[str, dict]:
        if self._notes is None:
            self._notes = self._read()
        return self._notes

    def note(self, appid: int) -> dict:
        with self._lock:
            return dict(self._all().get(str(appid), {}))

    def write_notes(self, new: Mapping[int, Mapping[str, Any]]) -> None:
        """Add to what is in the file now: the other app may have written meanwhile."""
        if not new:
            return
        with self._lock:
            self._notes = {**self._all(), **self._read(), **{str(a): dict(n) for a, n in new.items()}}
            safe_store.atomic_write_json(self.folder / NOTES_FILE, self._notes, indent=None, keep_backup=False)

    def save(self, appid: int, data: bytes) -> None:
        target = self.path(appid)
        self.folder.mkdir(parents=True, exist_ok=True)
        part = target.with_name(f"{target.name}.{secrets.token_hex(4)}.tmp")
        try:
            part.write_bytes(data)
            os.replace(part, target)
        finally:
            part.unlink(missing_ok=True)

    def forget_missing(self) -> int:
        """Games nobody had a picture for are asked again. Pictures stay."""
        with self._lock:
            notes = {**self._all(), **self._read()}
            keep = {k: v for k, v in notes.items() if v.get("src") != SRC_NONE}
            self._notes = keep
            if len(keep) != len(notes):
                safe_store.atomic_write_json(self.folder / NOTES_FILE, keep, indent=None, keep_backup=False)
            return len(notes) - len(keep)

    def clear(self) -> int:
        """Delete the pictures and the notes; only files this module or the Flutter app wrote."""
        count = 0
        with self._lock:
            self._notes = {}
            for file in self._files():
                try:
                    file.unlink()
                    count += 1
                except OSError:
                    pass
            (self.folder / NOTES_FILE).unlink(missing_ok=True)
        return count

    def _files(self) -> list[Path]:
        try:
            return [f for f in self.folder.iterdir() if f.suffix == ".jpg" and f.stem.isdigit()]
        except OSError:
            return []

    def stats(self) -> Stats:
        size, have = 0, set()
        for file in self._files():
            try:
                size += file.stat().st_size
                have.add(file.stem)
            except OSError:
                pass
        with self._lock:
            notes = self._all()
            return Stats(len(have), size, sum(1 for k, v in notes.items() if v.get("src") == SRC_SGDB and k in have),
                         sum(1 for k, v in notes.items() if v.get("src") == SRC_NONE and k not in have))


# -- looking for pictures ----------------------------------------------------------------------
class Finder:
    """Finds pictures in the background. ``ready(appid)`` is called from that thread."""

    def __init__(self, store: Store, options: Mapping[str, Any], key: str, ready: Callable[[int], None], *,
                 opener: Callable[..., Any] = urllib.request.urlopen, log: Optional[Callable[[str], None]] = None,
                 clock: Callable[[], float] = time.time, pause: float = SGDB_PAUSE) -> None:
        self.store, self._ready, self._opener, self._log = store, ready, opener, log
        self._clock, self._pause = clock, pause
        self._wake = threading.Condition()
        self._wanted: list[int] = []
        self._late: deque[int] = deque()             # games for SteamGridDB
        self._spare: deque[int] = deque()            # games that are not on the screen
        self._wait_until: dict[int, float] = {}
        self._sgdb_from = 0.0
        self._thread: Optional[threading.Thread] = None
        self._closed = False
        self.error = ""
        self.configure(options, key)

    def configure(self, options: Mapping[str, Any], key: str) -> None:
        with self._wake:
            opts, key = options_from(options), key.strip()
            if not hasattr(self, "_key") or key != self._key:
                self.error, self._sgdb_from = "", 0.0
            self._opts, self._key = opts, key
            self._wait_until.clear()

    def _uses_sgdb(self) -> bool:
        return bool(self._opts["pic_sgdb"] and self._key and self.error != ERR_KEY)

    def _asked_places(self) -> str:
        """Which places a "nobody has one" is about; with a new key or switch it no longer counts."""
        o = self._opts
        steam = "s" if o["pic_steam_lookup"] else ""
        return steam + (f"g:{o['pic_sgdb_style']}:{o['pic_sgdb_humor']:d}{o['pic_sgdb_nsfw']:d}" if self._uses_sgdb() else "")

    def worth_asking(self, appid: int) -> bool:
        now = self._clock()
        if not 0 < appid < MAX_APPID or self._wait_until.get(appid, 0) > now:
            return False
        note = self.store.note(appid)
        if note.get("src") != SRC_NONE or note.get("at") != self._asked_places():
            return True
        asked = note.get("t")
        return not isinstance(asked, (int, float)) or not 0 <= now - asked < self._opts["pic_retry_days"] * 86400

    def _spare_worth(self, appid: int) -> bool:
        """Steam alone is asked for these; "Steam has none" counts although SteamGridDB was not asked."""
        note, now = self.store.note(appid), self._clock()
        asked = note.get("t")
        if note.get("src") == SRC_NONE and str(note.get("at") or "").startswith("s") and isinstance(asked, (int, float)) \
                and 0 <= now - asked < self._opts["pic_retry_days"] * 86400:
            return False
        return self.worth_asking(appid)

    def fill_up(self, appids: Iterable[int]) -> None:
        """Fetch these when nothing on the screen is missing: slowly and from Steam only."""
        with self._wake:
            if self._closed:
                return
            self._spare = deque(dict.fromkeys(appids))
            if self._spare:
                self._begin()
            self._wake.notify()

    def _begin(self) -> None:
        if self._thread is None:
            self._thread = threading.Thread(target=self._run, name="game-pictures", daemon=True)
            self._thread.start()

    def want(self, appids: Iterable[int]) -> None:
        """These rows are on the screen now. Earlier wishes that were not started are dropped."""
        with self._wake:
            if self._closed:
                return
            self._wanted = list(dict.fromkeys(appids))
            visible = set(self._wanted)
            self._late = deque(a for a in self._late if a in visible)
            if self._wanted:
                self._begin()
            self._wake.notify()

    def retry(self) -> None:
        self.store.forget_missing()
        with self._wake:
            self._wait_until.clear()
            self.error, self._sgdb_from = "", 0.0

    def close(self) -> None:
        with self._wake:
            self._closed = True
            self._wanted, self._late, self._spare = [], deque(), deque()
            self._wake.notify()
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=1.0)

    def _run(self) -> None:
        with ThreadPoolExecutor(PARALLEL, thread_name_prefix="game-picture") as pool:
            while True:
                with self._wake:
                    while not self._closed and not self._wanted and not self._late and not self._spare:
                        self._wake.wait()
                    if self._closed:
                        return
                    batch, self._wanted = self._wanted[:DETAILS_BATCH], self._wanted[DETAILS_BATCH:]
                    late = self._late.popleft() if not batch and self._late else 0
                    spare = [self._spare.popleft() for _ in range(min(SPARE_BATCH, len(self._spare)))] \
                        if not batch and not late else []
                try:
                    if batch:
                        self._from_steam(batch, pool)
                    elif late:
                        self._from_sgdb(late)
                    else:
                        self._fill(spare, pool)
                except (OSError, safe_store.StoreError) as exc:     # folder not writable: no pictures, no harm
                    self._say(f"cannot be saved: {exc.__class__.__name__}")
                    self._later([late, *batch, *spare])
                    self._spare.clear()

    def _say(self, text: str) -> None:
        if self._log:
            self._log(f"[pictures] {text}")

    def _later(self, appids: Iterable[int]) -> None:
        until = self._clock() + OFFLINE_PAUSE
        self._wait_until.update((a, until) for a in appids)

    def _download(self, appid: int, address: str) -> bool:
        data = _get(address, self._opener)
        if data is None or not is_picture(data):
            return False
        self.store.save(appid, data)
        return True

    def _try(self, job: tuple[int, str]) -> Optional[bool]:
        try:
            return self._download(*job)
        except Failed:
            return None

    def _from_steam(self, batch: list[int], pool: ThreadPoolExecutor) -> None:
        ask = []
        for appid in batch:
            if self.store.has(appid):
                self._ready(appid)
            elif appid not in self._late and self.worth_asking(appid):
                ask.append(appid)
        missing = self._fetch({a: STEAM_FIXED.format(appid=a) for a in ask}, pool)
        if missing and self._opts["pic_steam_lookup"]:
            try:
                places = steam_addresses(missing, self._opener)
            except Failed as exc:
                self._say(f"Steam: {exc}")
                self._later(missing)
                return
            missing = [a for a in missing if a not in places] + self._fetch(places, pool)
        if self._uses_sgdb():
            with self._wake:
                self._late.extend(a for a in missing if a not in self._late)
        else:
            self._nobody(missing)

    def _fill(self, batch: list[int], pool: ThreadPoolExecutor) -> None:
        ask = [a for a in batch if not self.store.has(a) and self._spare_worth(a)]
        if not ask:
            return
        missing = self._fetch({a: STEAM_FIXED.format(appid=a) for a in ask}, pool)
        if missing and self._opts["pic_steam_lookup"]:
            try:
                places = steam_addresses(missing, self._opener)
            except Failed:
                places = None
                self._later(missing)
            if places is not None:
                missing = [a for a in missing if a not in places] + self._fetch(places, pool)
                now = int(self._clock())
                self.store.write_notes({a: {"src": SRC_NONE, "t": now, "at": "s"} for a in missing})
        with self._wake:
            if all(a in self._wait_until for a in ask):
                self._spare.clear()                  # no network: another time
            self._wake.wait_for(lambda: self._closed or bool(self._wanted), timeout=SPARE_PAUSE)

    def _fetch(self, places: Mapping[int, str], pool: ThreadPoolExecutor) -> list[int]:
        """Load these addresses; returns the games that have nothing there."""
        missing, found = [], {}
        for appid, result in zip(places, pool.map(self._try, places.items())):
            if result:
                if self.store.note(appid):
                    found[appid] = {"src": SRC_STEAM}
                self._ready(appid)
            elif result is None:
                self._later([appid])
            else:
                missing.append(appid)
        self.store.write_notes(found)
        return missing

    def _nobody(self, appids: list[int]) -> None:
        now, at = int(self._clock()), self._asked_places()
        self.store.write_notes({a: {"src": SRC_NONE, "t": now, "at": at} for a in appids})

    def _from_sgdb(self, appid: int) -> None:
        if not self._uses_sgdb() or self._clock() < self._sgdb_from:
            self._later([appid])
            return
        try:
            choice = sgdb_choice(appid, self._key, self._opts, self._opener)
            if choice and self._download(appid, choice[0]):
                self.store.write_notes({appid: {"src": SRC_SGDB, "by": choice[1]}})
                self._ready(appid)
            else:
                self._nobody([appid])
        except BadKey:
            self.error = ERR_KEY
            self._say("SteamGridDB does not accept the key")
        except Failed as exc:
            self._sgdb_from = self._clock() + OFFLINE_PAUSE
            self._later([appid])
            self._say(f"SteamGridDB: {exc}")
        with self._wake:
            if not self._closed:
                self._wake.wait_for(lambda: self._closed, timeout=self._pause)
