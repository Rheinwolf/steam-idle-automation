"""The whole Steam catalog, cached ahead of time (v3.6.2).

Until v3.6.1 the caches only knew the games of the own library: which game the Steam
profile counts ("Steam is learning about this game", see :mod:`profile_features`) and how
many achievements a free package has (``free_cache.json``). Every new game – a new purchase,
a free package that was just claimed – had to be looked up first.

With "Cache the whole Steam catalog" switched on, the app learns these answers for EVERY
app on Steam once, in the background:

1. ``IStoreService/GetAppList`` (API key, 50,000 apps per request): every game, DLC and
   software title with its name and ``last_modified`` time.
2. ``IPlayerService/GetTopAchievementsForGames`` (API key + SteamID64, 100 apps per
   request): how many achievements each app has (0 = none).
3. The profile check of :mod:`profile_features` then reads the store page of every app
   with achievements – games of the own library first, then the rest of Steam.

Everything lands in ``steam_catalog.json`` next to the other files (``Documents\\Steam Idle
Automation``), sorted 0 to infinity. A new game is then already known when it arrives.

Two ways to refresh it:

* **Update** – only apps that are new or changed since the last run are asked again
  (``if_modified_since``); stale profile answers are refreshed by their usual timer.
* **Rebuild** – the catalog file AND the profile cache are deleted and written from scratch.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from . import safe_store
from .debug_log import dlog_debug

FILE_NAME = "steam_catalog.json"
CATALOG_VERSION = 1
APP_LIST_URL = "https://api.steampowered.com/IStoreService/GetAppList/v1/"
TOP_ACHIEVEMENTS_URL = "https://api.steampowered.com/IPlayerService/GetTopAchievementsForGames/v1/"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"
PAGE_SIZE = 50000
COUNT_BATCH = 100
COUNT_DELAY_SECONDS = 0.3       # ~3 requests a second: far below the Web API's daily limit
REFRESH_AFTER_SECONDS = 24 * 3600
OVERLAP_SECONDS = 3600          # ask a little further back than the last run, nothing slips through

PHASE_IDLE = "idle"
PHASE_LIST = "list"
PHASE_COUNTS = "counts"
PHASE_DONE = "done"
ERR_NO_KEY = "no_key"
ERR_NETWORK = "network"


class CatalogError(Exception):
    """Steam could not be asked (network error, invalid key …)."""


@dataclass
class CatalogApp:
    name: str = ""
    modified: int = 0
    achievements: Optional[int] = None   # None = not asked yet, 0 = no achievements


class SteamCatalog:
    """``steam_catalog.json``: ``{"apps": {"<appid>": {"ach": …, "modified": …, "name": …}}, …}``."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path
        self.apps: dict[int, CatalogApp] = {}
        self.synced_at = 0.0          # start time of the last complete app-list run
        self.complete = False         # the app list was read to the end at least once
        self.resume_appid = 0         # where an interrupted app-list run goes on
        self._dirty = False
        if path is not None:
            raw = safe_store.read_json(path, {}, expect=dict, recover=False) or {}
            try:
                self.synced_at = float(raw.get("synced_at") or 0.0)
                self.complete = bool(raw.get("complete", False))
                self.resume_appid = int(raw.get("resume_appid") or 0)
                for key, val in (raw.get("apps") or {}).items():
                    if not isinstance(val, dict):
                        continue
                    ach = val.get("ach")
                    self.apps[int(key)] = CatalogApp(str(val.get("name") or ""), int(val.get("modified") or 0),
                                                     None if ach is None else max(0, int(ach)))
            except (ValueError, TypeError, AttributeError):
                self.apps, self.synced_at, self.complete, self.resume_appid = {}, 0.0, False, 0

    # -- reading ---------------------------------------------------------------------------
    def achievement_totals(self) -> dict[int, int]:
        """Every app on Steam that has achievements -> how many."""
        return {a: e.achievements for a, e in self.apps.items() if e.achievements}

    def known_counts(self) -> dict[int, int]:
        """Every app whose achievement count is known (also 0) – for the Free Packages cache."""
        return {a: e.achievements for a, e in self.apps.items() if e.achievements is not None}

    def needs_counts(self) -> list[int]:
        return sorted(a for a, e in self.apps.items() if e.achievements is None)

    def is_due(self, now: Optional[float] = None) -> bool:
        """True when the catalog was never finished or the last update is older than a day."""
        stamp = time.time() if now is None else now
        return not self.complete or bool(self.needs_counts()) or stamp - self.synced_at > REFRESH_AFTER_SECONDS

    # -- writing ---------------------------------------------------------------------------
    def merge_app(self, appid: int, name: str, modified: int) -> bool:
        """Add or update one app from the app list. Returns True if it is new or changed."""
        entry = self.apps.get(appid)
        if entry is not None and entry.modified == modified and entry.name == name:
            return False
        if entry is None or entry.modified != modified:
            self.apps[appid] = CatalogApp(name, modified, None)   # (new) changes: count again
        else:
            entry.name = name
        self._dirty = True
        return True

    def set_count(self, appid: int, count: int) -> None:
        entry = self.apps.setdefault(appid, CatalogApp())
        entry.achievements = max(0, int(count))
        self._dirty = True

    def detach(self) -> None:
        """Never write this object to disk again ("rebuild" while an update still runs)."""
        self.path = None
        self._dirty = False

    def save(self, force: bool = False) -> None:
        if (not self._dirty and not force) or self.path is None:
            return
        data = {
            "version": CATALOG_VERSION,
            "synced_at": round(self.synced_at, 1),
            "complete": self.complete,
            "resume_appid": self.resume_appid,
            "apps": {str(a): {"ach": e.achievements, "modified": e.modified, "name": e.name}
                     for a, e in self.apps.items()},
        }
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            # big cache: no .bak copy, it can always be loaded again from Steam
            safe_store.atomic_write_json(self.path, data, keep_backup=False)
            self._dirty = False
        except OSError as exc:
            dlog_debug("catalog", f"save failed: {exc}")


@dataclass
class CatalogProgress:
    phase: str = PHASE_IDLE
    done: int = 0           # list: apps read so far · counts: apps counted so far
    total: int = 0          # counts: apps to count (list: unknown -> 0)
    apps: int = 0           # apps in the catalog
    with_achievements: int = 0
    new_or_changed: int = 0
    error: str = ""

    @property
    def running(self) -> bool:
        return self.phase in (PHASE_LIST, PHASE_COUNTS)


def _get_json(url: str, opener: Callable[..., Any], timeout: float = 60) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        raise CatalogError(f"HTTP {exc.code}") from exc
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        raise CatalogError(str(exc)) from exc


def fetch_app_list_page(api_key: str, last_appid: int, if_modified_since: int,
                        opener: Callable[..., Any] = urllib.request.urlopen) -> tuple[list[dict], bool, int]:
    """One page of ``GetAppList``: ``(apps, have_more, last_appid)``."""
    params = {"key": api_key, "include_games": "true", "include_dlc": "true", "include_software": "true",
              "max_results": str(PAGE_SIZE), "last_appid": str(max(0, last_appid))}
    if if_modified_since > 0:
        params["if_modified_since"] = str(if_modified_since)
    data = _get_json(APP_LIST_URL + "?" + urllib.parse.urlencode(params), opener)
    resp = data.get("response") or {}
    apps = [a for a in resp.get("apps") or [] if isinstance(a, dict)]
    last = int(resp.get("last_appid") or (apps[-1].get("appid") if apps else last_appid) or 0)
    return apps, bool(resp.get("have_more_results")), last


def fetch_counts(api_key: str, steam_id: str, appids: list[int],
                 opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, int]:
    """Achievement counts for up to 100 apps. Apps Steam leaves out have none (0)."""
    params: list[tuple[str, str]] = [("key", api_key), ("steamid", steam_id), ("max_achievements", "1")]
    params += [(f"appids[{i}]", str(a)) for i, a in enumerate(appids)]
    data = _get_json(TOP_ACHIEVEMENTS_URL + "?" + urllib.parse.urlencode(params), opener, timeout=30)
    out = {a: 0 for a in appids}
    for game in (data.get("response") or {}).get("games") or []:
        try:
            aid = int(game.get("appid"))
        except (TypeError, ValueError):
            continue
        if aid in out:
            out[aid] = max(0, int(game.get("total_achievements") or 0))
    return out


def update(catalog: SteamCatalog, api_key: str, steam_id: str, *,
           opener: Callable[..., Any] = urllib.request.urlopen,
           on_progress: Optional[Callable[[CatalogProgress], None]] = None,
           should_stop: Callable[[], bool] = lambda: False,
           sleep: Callable[[float], None] = time.sleep,
           count_delay: float = COUNT_DELAY_SECONDS,
           now: Optional[float] = None) -> CatalogProgress:
    """Bring the catalog up to date: new/changed apps from the app list, then their counts.

    Saves as it goes, so an interrupted run goes on where it stopped next time.
    """
    key, sid = (api_key or "").strip(), (steam_id or "").strip()
    prog = CatalogProgress(apps=len(catalog.apps), with_achievements=len(catalog.achievement_totals()))
    if len(key) != 32 or not sid.isdigit():
        prog.error = ERR_NO_KEY
        prog.phase = PHASE_DONE
        if on_progress:
            on_progress(prog)
        return prog

    def report() -> None:
        prog.apps = len(catalog.apps)
        if on_progress:
            on_progress(prog)

    started = time.time() if now is None else now
    # 1. app list: everything (first run / interrupted run) or only what changed since last time
    prog.phase = PHASE_LIST
    report()
    since = int(catalog.synced_at - OVERLAP_SECONDS) if catalog.complete and catalog.synced_at > 0 else 0
    last = catalog.resume_appid if not catalog.complete else 0
    try:
        while not should_stop():
            apps, more, last = fetch_app_list_page(key, last, since, opener)
            for row in apps:
                try:
                    appid = int(row.get("appid"))
                except (TypeError, ValueError):
                    continue
                if catalog.merge_app(appid, str(row.get("name") or ""), int(row.get("last_modified") or 0)):
                    prog.new_or_changed += 1
                prog.done += 1
            if not more or not apps:
                catalog.complete = True
                catalog.synced_at = started
                catalog.resume_appid = 0
                catalog.save(force=True)
                break
            if not catalog.complete:
                catalog.resume_appid = last
            catalog.save()
            report()
    except CatalogError as exc:
        dlog_debug("catalog", f"app list: {exc}")
        catalog.save()
        prog.error = ERR_NETWORK
        prog.phase = PHASE_DONE
        report()
        return prog
    if should_stop():
        catalog.save()
        prog.phase = PHASE_DONE
        report()
        return prog

    # 2. achievement counts of every app not counted yet
    todo = catalog.needs_counts()
    prog.phase, prog.done, prog.total = PHASE_COUNTS, 0, len(todo)
    report()
    failures = 0
    for i in range(0, len(todo), COUNT_BATCH):
        if should_stop():
            break
        chunk = todo[i:i + COUNT_BATCH]
        try:
            counts = fetch_counts(key, sid, chunk, opener)
        except CatalogError as exc:
            dlog_debug("catalog", f"counts: {exc}")
            failures += 1
            if failures >= 5:
                prog.error = ERR_NETWORK
                break
            sleep(10.0 * failures)
            continue
        failures = 0
        for appid, count in counts.items():
            catalog.set_count(appid, count)
        prog.done += len(chunk)
        if (i // COUNT_BATCH) % 20 == 19:
            catalog.save()
        prog.with_achievements = len(catalog.achievement_totals())
        report()
        sleep(count_delay)
    catalog.save()
    prog.with_achievements = len(catalog.achievement_totals())
    prog.phase = PHASE_DONE
    report()
    return prog


def merge_into_free_cache(counts: dict[int, int], achievements: dict[int, int]) -> int:
    """Copy known counts into the Free Packages cache (only where it has none). Returns how many."""
    added = 0
    for appid, count in counts.items():
        if appid not in achievements:
            achievements[appid] = count
            added += 1
    return added


def list_seconds_left(prog: CatalogProgress) -> float:
    """Rough rest of the counting phase (the app list itself takes about a minute)."""
    if prog.phase == PHASE_COUNTS:
        batches = max(0, prog.total - prog.done) / COUNT_BATCH
        return batches * (COUNT_DELAY_SECONDS + 0.7)
    return 60.0 if prog.phase == PHASE_LIST else 0.0
