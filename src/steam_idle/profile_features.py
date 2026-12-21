"""Which games count towards the achievement numbers on the Steam profile (v3.5.2).

The app adds up every achievement of every game in the library. The Steam profile
("Achievement Showcase", "Achievement Collector", "Completed Games") is stricter: games
whose store page says "Steam is learning about this game" (formerly "Profile Features
Limited") are left out. Steam's own tooltip on that line reads:

    "This game is not currently eligible to appear in certain showcases on your Steam
    Profile, and does not contribute to global Achievement or game collector counts."

Steam has no API field for it, so the status is found in two steps:

1. ``IStoreBrowseService/GetItems`` (100 apps per request, no key): an app that is not on
   the store any more -> "unknown".
2. Every other game's store page is read and searched for the "learning about this game" /
   "Profile Features Limited" line. One page every two seconds, so Steam never throttles.

v3.5.6: the shortcuts of v3.5.2 ("more than 100 achievements" and "Steam Trading Cards"
-> counts) were wrong. Older games keep their thousands of achievements and their cards
and can still be limited ("18+": 5,000 achievements, "Deuterium Wars": cards). Caches
written before v3.5.6 (no ``version``) therefore forget their "counts" answers once.

Results go to ``profile_features_cache.json``. Steam only ever *lifts* the limit, so a
"counts" answer is kept for 60 days, "limited" is asked again after 7 days and "unknown"
after 14 days. "Unknown" games are counted (Steam never said they are limited) and the
overview says how many there are.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from glob import escape as glob_escape
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, safe_store
from .debug_log import dlog_debug

FULL = "full"          # counts on the profile
LIMITED = "limited"    # "Steam is learning about this game": does not count
UNKNOWN = "unknown"    # no store page (removed, region-locked …): counted, but marked

TTL_SECONDS = {FULL: 60 * 24 * 3600, LIMITED: 7 * 24 * 3600, UNKNOWN: 14 * 24 * 3600}
CACHE_VERSION = 2      # v3.5.6: "counts" answers of version 1 may come from the wrong shortcuts
PAGE_DELAY_SECONDS = 2.0
THROTTLE_PAUSE_SECONDS = 60.0
BATCH = 100

GETITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/?input_json="
STORE_PAGE_URL = "https://store.steampowered.com/app/{appid}/?l=english"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"
AGE_COOKIE = "birthtime=0; lastagecheckage=1-0-1990; wants_mature_content=1; Steam_Language=english"
LIMITED_MARKERS = ("ico_learning_about_game", "learning about this game", "profile features limited")
PAGE_MARKERS = ("category_block", "game_area_purchase", "apphub_appname")


@dataclass
class Entry:
    status: str
    checked_at: float


class ProfileFeaturesCache:
    """``profile_features_cache.json``: ``{"apps": {"<appid>": {"status": …, "checked_at": …}}}``."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path
        self._items: dict[int, Entry] = {}
        self._dirty = False
        self.max_age: Optional[float] = None   # v3.7.4: rule from the settings (None = the TTLs below)
        if path is not None:
            try:
                raw = cache_store.load(path, {}) or {}
                old = int(raw.get("version") or 1) < CACHE_VERSION
                for key, val in (raw.get("apps") or {}).items():
                    status = str(val.get("status") or "")
                    if old and status == FULL:
                        self._dirty = True  # maybe guessed from >100 achievements or cards: ask again
                        continue
                    if status in TTL_SECONDS:
                        self._items[int(key)] = Entry(status, float(val.get("checked_at") or 0.0))
            except (OSError, ValueError, AttributeError, TypeError):
                self._items = {}

    def peek(self, appid: int) -> Optional[str]:
        """Last known status, even when it is due to be asked again."""
        entry = self._items.get(appid)
        return entry.status if entry else None

    def is_fresh(self, appid: int, now: Optional[float] = None) -> bool:
        entry = self._items.get(appid)
        if entry is None:
            return False
        stamp = time.time() if now is None else now
        ttl = TTL_SECONDS.get(entry.status, 0)
        if self.max_age is not None:
            ttl = self.max_age
        return stamp - entry.checked_at <= ttl

    def expire_all(self) -> int:
        """v3.7.4 "Refresh": every answer is asked again, but stays known until the new one arrives."""
        for entry in self._items.values():
            entry.checked_at = 0.0
        self._dirty = bool(self._items)
        return len(self._items)

    def put(self, appid: int, status: str, now: Optional[float] = None) -> None:
        self._items[appid] = Entry(status, time.time() if now is None else now)
        self._dirty = True

    def statuses(self) -> dict[int, str]:
        return {k: v.status for k, v in self._items.items()}

    def detach(self) -> None:
        """Never write this object to disk again (v3.5.6: a scan still running after "start over")."""
        self.path = None
        self._dirty = False

    def save(self) -> None:
        if not self._dirty or self.path is None:
            return
        data = {"version": CACHE_VERSION, "apps": {str(k): {"status": v.status, "checked_at": v.checked_at}
                         for k, v in sorted(self._items.items())}}
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            cache_store.save(self.path, data)
            self._dirty = False
        except OSError:
            pass  # cache only: written again with the next batch


def status_from_store_item(item: Mapping[str, Any]) -> Optional[str]:
    """``UNKNOWN`` without a store page, else ``None`` (read the page).

    Trading cards do NOT mean "counts": "Deuterium Wars" has cards and is limited.
    """
    if not item or int(item.get("success") or 0) != 1 or item.get("visible") is False:
        return UNKNOWN
    return None


def parse_store_page(html: str, final_url: str = "", appid: int = 0) -> str:
    """Status from the store page's HTML (and where the request ended up)."""
    text = (html or "").lower()
    if any(marker in text for marker in LIMITED_MARKERS):
        return LIMITED
    if appid and final_url and f"/app/{appid}" not in final_url:
        return UNKNOWN  # Steam sent us to the front page: there is no store page
    if any(marker in text for marker in PAGE_MARKERS):
        return FULL
    return UNKNOWN


class Throttled(Exception):
    """Steam answered 429/403: wait a minute."""


def fetch_store_items(appids: list[int], opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, dict]:
    """``GetItems`` for up to 100 apps. Missing apps are left out of the answer."""
    payload = {"ids": [{"appid": a} for a in appids],
               "context": {"language": "english", "country_code": "US"},
               "data_request": {"include_basic_info": False}}
    req = urllib.request.Request(GETITEMS_URL + urllib.parse.quote(json.dumps(payload, separators=(",", ":"))),
                                 headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with opener(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    out: dict[int, dict] = {}
    for item in (data.get("response") or {}).get("store_items") or []:
        try:
            out[int(item.get("id") or item.get("appid"))] = item
        except (TypeError, ValueError):
            continue
    return out


def fetch_store_page_status(appid: int, opener: Callable[..., Any] = urllib.request.urlopen) -> Optional[str]:
    """Read one store page. ``None`` on network errors, :class:`Throttled` on 429/403."""
    req = urllib.request.Request(STORE_PAGE_URL.format(appid=appid),
                                 headers={"User-Agent": USER_AGENT, "Accept": "text/html", "Cookie": AGE_COOKIE})
    try:
        with opener(req, timeout=25) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            final = resp.geturl() if hasattr(resp, "geturl") else ""
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise Throttled() from exc
        if exc.code == 404:
            return UNKNOWN
        dlog_debug("profile", f"store page {appid}: HTTP {exc.code}")
        return None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        dlog_debug("profile", f"store page {appid}: {exc}")
        return None
    return parse_store_page(body, final, appid)


@dataclass
class ScanProgress:
    checked: int = 0      # apps whose status is known now (fresh)
    total: int = 0        # apps that need a status
    running: bool = False


def plan(totals: Mapping[int, Optional[int]], cache: ProfileFeaturesCache,
         now: Optional[float] = None) -> tuple[list[int], int]:
    """Apps still to ask and how many need a status at all."""
    stamp = time.time() if now is None else now
    todo: list[int] = []
    needed = 0
    for appid, total in totals.items():
        if not total or total <= 0:
            continue
        needed += 1
        if cache.is_fresh(appid, stamp):
            continue
        todo.append(appid)
    return todo, needed


def scan(totals: Mapping[int, Optional[int]], cache: ProfileFeaturesCache, *,
         opener: Callable[..., Any] = urllib.request.urlopen,
         on_progress: Optional[Callable[[ScanProgress], None]] = None,
         should_stop: Callable[[], bool] = lambda: False,
         sleep: Callable[[float], None] = time.sleep,
         page_delay: float = PAGE_DELAY_SECONDS) -> ScanProgress:
    """Find the status of every game with achievements; saves the cache as it goes."""
    todo, needed = plan(totals, cache)
    prog = ScanProgress(checked=needed - len(todo), total=needed, running=bool(todo))
    cache.save()
    if on_progress:
        on_progress(prog)
    pages: list[int] = []
    for i in range(0, len(todo), BATCH):
        if should_stop():
            break
        chunk = todo[i:i + BATCH]
        try:
            items = fetch_store_items(chunk, opener)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            dlog_debug("profile", f"GetItems: {exc}")
            items = None
        for appid in chunk:
            status = status_from_store_item(items.get(appid, {})) if items is not None else None
            if status:
                cache.put(appid, status)
                prog.checked += 1
            else:
                pages.append(appid)
        cache.save()
        if on_progress:
            on_progress(prog)
    save_every = 10 if len(pages) < 2000 else 50   # v3.6.2: whole catalog -> big file, write less often
    for appid in pages:
        if should_stop():
            break
        while True:
            try:
                status = fetch_store_page_status(appid, opener)
                break
            except Throttled:
                dlog_debug("profile", "store throttled, waiting")
                sleep(THROTTLE_PAUSE_SECONDS)
                if should_stop():
                    status = None
                    break
        if status:
            cache.put(appid, status)
            prog.checked += 1
            if prog.checked % save_every == 0:
                cache.save()
        if on_progress:
            on_progress(prog)
        sleep(page_delay)
    prog.running = False
    cache.save()
    if on_progress:
        on_progress(prog)
    return prog


def delete_cache(path: Path) -> int:
    """v3.5.6 "start over": remove the cache file and every side file safe_store may leave.

    Returns how many files were removed. A file that cannot be removed is emptied instead.
    """
    removed = 0
    targets = [path]
    try:
        targets += sorted(path.parent.glob(glob_escape(path.name) + ".*"))  # .bak, .corrupt, .lock, .tmp
    except OSError:
        pass
    folder = os.path.realpath(path.parent)
    for target in targets:
        real = os.path.realpath(target)
        # only plain files right in the data folder whose name starts with the cache's name
        # (no symlink leading somewhere else, nothing outside the folder)
        if not real.startswith(folder + os.sep) or not os.path.basename(real).startswith(path.name):
            continue
        try:
            if os.path.isfile(real) and not os.path.islink(target):
                os.remove(real)
                removed += 1
        except OSError:
            try:
                with open(real, "w", encoding="utf-8") as fh:
                    fh.write('{"apps": {}}')
            except OSError:
                pass
    safe_store.forget(path)
    try:
        if cache_store.delete(path):   # v3.7.4: the rows in steam_cache.db
            removed += 1
    except Exception:  # noqa: BLE001 - deleting a cache never breaks the app
        pass
    return removed


@dataclass
class ScanSummary:
    full: int = 0         # count on the profile
    limited: int = 0      # left out by Steam
    unknown: int = 0      # no store page, counted
    open: int = 0         # not checked yet

    @property
    def total(self) -> int:
        return self.full + self.limited + self.unknown + self.open

    @property
    def checked(self) -> int:
        return self.full + self.limited + self.unknown


def summarize(totals: Mapping[int, Optional[int]], statuses: Mapping[int, str]) -> ScanSummary:
    """How far the check is for the games with achievements in ``totals`` (for the settings)."""
    out = ScanSummary()
    for appid, total in totals.items():
        if not total or total <= 0:
            continue
        status = statuses.get(appid)
        if status == FULL:
            out.full += 1
        elif status == LIMITED:
            out.limited += 1
        elif status == UNKNOWN:
            out.unknown += 1
        else:
            out.open += 1
    return out


def remaining_seconds(open_games: int, page_delay: float = PAGE_DELAY_SECONDS) -> float:
    """Upper estimate: every open game needs its store page."""
    return max(0, open_games) * (page_delay + 0.5)


@dataclass
class SteamCounts:
    unlocked: int = 0
    total: int = 0
    perfect: int = 0
    games: int = 0        # games with achievements that count on the profile
    limited: int = 0      # games left out ("learning about this game")
    unknown: int = 0      # counted, but no store page to check
    unchecked: int = 0    # counted for now, status not known yet


def steam_counts(rows: Iterable[tuple[int, int, Optional[int]]], statuses: Mapping[int, str]) -> SteamCounts:
    """Add up like the Steam profile: ``rows`` = ``(appid, unlocked, total)`` of the WHOLE library.

    Steam counts every game on the account, also ones the app skips (excluded, filtered).
    """
    out = SteamCounts()
    for appid, unlocked, total in rows:
        if not total or total <= 0:
            continue
        status = statuses.get(appid)
        if status == LIMITED:
            out.limited += 1
            continue
        if status == UNKNOWN:
            out.unknown += 1
        elif status is None:
            out.unchecked += 1
        got = max(0, min(int(unlocked), int(total)))
        out.games += 1
        out.unlocked += got
        out.total += int(total)
        if got >= total:
            out.perfect += 1
    return out
