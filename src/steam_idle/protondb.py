"""ProtonDB ratings: how well does a Windows game run on Linux and the Steam Deck (v4.3.3)?

ProtonDB (protondb.com) collects reports of players and sums them up as platinum, gold, silver,
bronze or borked. Its pages read one small file per game, which needs no key; there is no list
with all games. So this module asks one game at a time, with a pause in between, and only for
games somebody wants to know about: those a collection rule depends on, or the hits of a store
search on request. Every answer is kept in ``protondb_cache`` of ``steam_cache.db``, also "nobody
has reported on this one". The Flutter app shares it (``lib/core/protondb.dart``).
"""
from __future__ import annotations

import json
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store
from .price_target import USER_AGENT

# best first; "none" = asked, but nobody has reported on the game
TIERS = ("native", "platinum", "gold", "silver", "bronze", "borked", "pending", "none")
RANK = {"native": 6, "platinum": 5, "gold": 4, "silver": 3, "bronze": 2, "borked": 1}   # the rest has no rating yet

DEFAULTS = {
    "proton_cache_days": 30,       # ask again after this many days
    "proton_pause_ms": 300,        # pause between two questions
}
LIMITS = {"proton_cache_days": (1, 365), "proton_pause_ms": (100, 5000)}

CACHE_FILE_NAME = "protondb_cache.json"
SUMMARY_URL = "https://www.protondb.com/api/v1/reports/summaries/{appid}.json"
PAGE_URL = "https://www.protondb.com/app/{appid}"
KNOWN_APPID = 620                  # Portal 2 has thousands of reports: tells a moved address from "no reports"
SUSPICIOUS_MISSES = 20
SAVE_EVERY = 25
MAX_FAILURES = 3
_cache_lock = threading.Lock()


class ProtonError(Exception):
    """ProtonDB did not answer (offline, busy, changed)."""


@dataclass(frozen=True)
class Rating:
    tier: str
    reports: int = 0
    fetched: float = 0.0

    @property
    def rank(self) -> Optional[int]:
        return RANK.get(self.tier)


def options_from(source: Any) -> dict[str, int]:
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out = {}
    for key, default in DEFAULTS.items():
        low, high = LIMITS[key]
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    return out


# -- file ------------------------------------------------------------------------------
def load_cache(path: Path) -> dict[int, Rating]:
    try:
        raw = cache_store.load(path, {})
    except (OSError, ValueError):
        return {}
    apps = raw.get("apps") if isinstance(raw, dict) else None
    out: dict[int, Rating] = {}
    for key, v in (apps.items() if isinstance(apps, dict) else ()):
        try:
            if v["tier"] in TIERS:
                out[int(key)] = Rating(v["tier"], int(v.get("n") or 0), float(v.get("t") or 0))
        except (TypeError, ValueError, KeyError, AttributeError):
            continue
    return out


def save_cache(path: Path, ratings: Mapping[int, Rating]) -> None:
    cache_store.save(path, {"version": 1, "apps": {
        str(a): {"tier": r.tier, "n": r.reports, "t": round(r.fetched, 1)} for a, r in sorted(ratings.items())}})


def _add_to_cache(path: Path, fresh: Mapping[int, Rating]) -> None:
    """Store search and collections may load at the same time: neither may lose the other's answers."""
    with _cache_lock:
        save_cache(path, {**load_cache(path), **fresh})


# -- questions -------------------------------------------------------------------------
def parse(raw: Any, now: float) -> Rating:
    if not isinstance(raw, dict) or not raw.get("tier"):
        raise ProtonError("unexpected answer")
    tier = str(raw["tier"]).lower()
    try:
        reports = max(0, int(raw.get("total") or 0))
    except (TypeError, ValueError):
        reports = 0
    return Rating(tier if tier in TIERS else "pending", reports, now)


def fetch(appid: int, *, opener: Callable[..., Any] = urllib.request.urlopen, now: Optional[float] = None) -> Rating:
    """Ask for one game. Raises :class:`ProtonError`; "no reports" is an answer."""
    now = time.time() if now is None else now
    req = urllib.request.Request(SUMMARY_URL.format(appid=int(appid)),
                                 headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener(req, timeout=20.0) as resp:
            return parse(json.loads(resp.read().decode("utf-8")), now)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return Rating("none", 0, now)
        raise ProtonError(f"HTTP {exc.code}") from None
    except (OSError, ValueError) as exc:
        raise ProtonError(exc.__class__.__name__) from None


def stale(appids: Iterable[int], ratings: Mapping[int, Rating], days: float, now: Optional[float] = None) -> list[int]:
    """Games never asked for or asked too long ago; the never asked ones first."""
    now = time.time() if now is None else now
    ids = [a for a in dict.fromkeys(appids) if a not in ratings or now - ratings[a].fetched >= days * 86400.0]
    return sorted(ids, key=lambda a: a in ratings)


def refresh(appids: Iterable[int], cache_dir: Path, settings: Any, *, force: bool = False,
            opener: Callable[..., Any] = urllib.request.urlopen, now: Optional[float] = None,
            pause: Callable[[float], None] = time.sleep, should_stop: Callable[[], bool] = lambda: False,
            on_progress: Callable[[int, int], None] = lambda done, total: None) -> tuple[dict[int, Rating], str]:
    """All cached ratings plus those that had to be asked for, and what went wrong ("" = nothing).

    An interrupted run keeps what it has. An old rating stays when the new question fails.
    """
    opts, path = options_from(settings), Path(cache_dir) / CACHE_FILE_NAME
    ratings = load_cache(path)
    todo = stale(appids, ratings, 0 if force else opts["proton_cache_days"], now)
    fresh: dict[int, Rating] = {}
    unsaved = 0
    failures = misses = pos = 0
    checked = False
    error = ""

    def save() -> None:
        try:
            _add_to_cache(path, fresh)
        except OSError:
            pass                        # the ratings still count for this session

    while pos < len(todo) and not should_stop():
        try:
            rating = fetch(todo[pos], opener=opener, now=now)
            misses = misses + 1 if rating.tier == "none" else 0
            if misses >= SUSPICIOUS_MISSES and not checked:
                checked = True
                if fetch(KNOWN_APPID, opener=opener, now=now).tier == "none":
                    fresh = {a: r for a, r in fresh.items() if r.tier != "none"}
                    raise ProtonError("address changed")
        except ProtonError as exc:
            failures += 1
            error = str(exc)
            if failures >= MAX_FAILURES or error == "address changed":
                break
            pause(3.0 * failures)
            continue
        failures, error = 0, ""
        fresh[todo[pos]] = rating
        pos += 1
        unsaved += 1
        on_progress(pos, len(todo))
        if unsaved >= SAVE_EVERY:
            save()
            unsaved = 0
        if pos < len(todo):
            pause(opts["proton_pause_ms"] / 1000)
    if fresh:
        save()
    return {**ratings, **fresh}, error
