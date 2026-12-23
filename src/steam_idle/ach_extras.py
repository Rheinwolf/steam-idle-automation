"""Achievement extras (v4.0.8): quickest games to finish, guide search, unlocks per day.

Three small things that share the same data:

* **Quickest 100 %** – ranks the unfinished games of the library by how much is still in the
  way. The worldwide unlock rate of every *open* achievement counts. Many owners never even
  start a game, so a rate is measured against the most common achievement of the same game.
  The result is a number of points to compare games with, not a number of hours; hours are only
  shown when somebody hands in how long a game takes (``hours``).
* **Search a guide** – builds the address of a search for one achievement.
* **Unlocks per day** – when each achievement was unlocked, as a row of bars.

Sources: worldwide rates need no key. The own unlock times come from the Steam Web API (own
key) or, without a key, from the files the Steam client keeps in ``appcache/stats``. Both land
in ``ach_extras_cache``; a game is only asked again when its number of unlocked achievements
changed or its rates got old.

No window code in here. Same rules as ``flutter_preview/lib/core/ach_extras.dart``; both are
checked against ``tests/fixtures/shared/ach_extras.json``.
"""
from __future__ import annotations

import concurrent.futures
import datetime as _dt
import json
import math
import struct
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Mapping, Optional

from . import cache_store, family
from .achievement_view import GLOBAL_PERCENT_URL, parse_global_percentages
from .library import STEAMID64_BASE, Game, _as_int, _read_bvdf, _read_bvdf_skipping
from .unlock_pacing import API, parse_friend_times

CACHE_FILE = "ach_extras_cache.json"

SORTS = ("effort", "rarest", "open", "progress", "hours")
GUIDE_SITES = ("steam", "google", "duckduckgo", "bing", "youtube", "custom")
GUIDE_ORDERS = ("trend", "toprated", "mostrecent")
SPANS = (30, 90, 365, 0)                    # days, 0 = everything
GROUPS = ("day", "week", "month", "year")
SOURCES = ("auto", "web", "local")
LEVELS = ("very_easy", "easy", "medium", "hard", "very_hard")
_LEVEL_FROM = (50.0, 25.0, 10.0, 2.0)       # rarest open achievement, % of those who play

DEFAULTS: dict = {
    "ach_fast_sort": "effort",
    "ach_fast_max_open": 0,                 # 0 = any number
    "ach_fast_min_rate": 0.0,               # hide games with a rarer open achievement (%)
    "ach_fast_min_progress": 0,             # %
    "ach_fast_only_started": False,
    "ach_fast_hide_excluded": False,
    "ach_fast_hide_limited": False,         # games that do not count on the profile
    "ach_fast_free_games": True,
    "ach_fast_relative": True,
    "ach_fast_overlap": 75,                 # % of the easier ones that come along with the hardest
    "ach_fast_rarity": 0.7,                 # how strongly rare ones weigh
    "ach_rates_days": 30,
    "ach_scan_parallel": 4,
    "ach_scan_delay_ms": 200,
    "ach_guide_site": "steam",
    "ach_guide_custom": "",
    "ach_guide_words": "",
    "ach_guide_quotes": False,
    "ach_guide_order": "trend",
    "ach_chart_span": 90,
    "ach_chart_group": "day",
    "ach_chart_source": "auto",
    "ach_chart_log": False,
    "ach_chart_total": False,               # running total instead of single amounts
}
_CHOICES = {"ach_fast_sort": SORTS, "ach_guide_site": GUIDE_SITES, "ach_guide_order": GUIDE_ORDERS,
            "ach_chart_span": SPANS, "ach_chart_group": GROUPS, "ach_chart_source": SOURCES}
LIMITS = {"ach_fast_max_open": (0, 10_000), "ach_fast_min_rate": (0.0, 100.0), "ach_fast_min_progress": (0, 99),
          "ach_fast_overlap": (0, 100), "ach_fast_rarity": (0.1, 3.0), "ach_rates_days": (1, 365),
          "ach_scan_parallel": (1, 12), "ach_scan_delay_ms": (0, 10_000)}

MIN_RATE = 0.1          # Steam rounds rarer ones to 0
THROTTLE_PAUSE = 60.0
SAVE_SECONDS = 45.0
GIVE_UP_AFTER = 8       # so many failures in a row end a scan


def normalize_options(values: Mapping) -> dict:
    """Every option with a valid value; broken ones fall back to the default."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in _CHOICES:
            out[key] = raw if raw in _CHOICES[key] and not isinstance(raw, bool) else default
        elif isinstance(default, str):
            out[key] = str(raw or "").strip()
        else:
            try:
                number = float(raw)
                if not math.isfinite(number):
                    raise ValueError
            except (TypeError, ValueError):
                number = float(default)
            low, high = LIMITS[key]
            number = max(low, min(number, high))
            out[key] = int(number) if isinstance(default, int) else float(number)
    return out


def options_from(settings: object) -> dict:
    if isinstance(settings, Mapping):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


# -- cache -------------------------------------------------------------------------------------

@dataclass
class OwnTimes:
    count: int                              # unlocked achievements the library showed when this was read
    times: dict[str, int]                   # API name -> Unix time, 0 = Steam does not know when
    read_at: float = 1.0                    # 0 = "Refresh" was pressed: ask again


class ExtrasCache:
    """``rates``: worldwide, for everybody. ``own``: unlock times, kept apart per Steam account."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path
        self.lock = threading.Lock()
        self.rates: dict[int, tuple[float, dict[str, float]]] = {}
        self.own: dict[tuple[str, int], OwnTimes] = {}
        self._dirty = False
        raw = cache_store.load(path, {}) if path is not None else {}
        for key, val in _entries(raw, "rates"):
            try:
                self.rates[int(key)] = (float(val["t"]), {str(k): float(v) for k, v in val["a"].items()})
            except (AttributeError, KeyError, TypeError, ValueError):
                continue
        for key, val in _entries(raw, "own"):
            sid, _sep, appid = key.partition("/")
            try:
                self.own[(sid, int(appid))] = OwnTimes(int(val["n"]), {str(k): int(v) for k, v in val["a"].items()},
                                                         float(val.get("t", 1)))
            except (AttributeError, KeyError, TypeError, ValueError):
                continue

    def put_rates(self, appid: int, rates: dict[str, float], now: float) -> None:
        with self.lock:
            self.rates[appid] = (now, rates)
            self._dirty = True

    def put_own(self, sid: str, appid: int, count: int, times: dict[str, int], now: float) -> None:
        with self.lock:
            self.own[(sid, appid)] = OwnTimes(count, times, now)
            self._dirty = True

    def rates_fresh(self, appid: int, days: float, now: float) -> bool:
        entry = self.rates.get(appid)
        return entry is not None and 0 <= now - entry[0] < days * 86400

    def times_of(self, sid: str) -> dict[int, dict[str, int]]:
        with self.lock:
            return {appid: entry.times for (owner, appid), entry in self.own.items() if owner == sid}

    def detach(self) -> None:
        """Never write this object again: the cache was deleted or moved while a scan was running."""
        self.path = None

    def save(self) -> None:
        if self.path is None:
            return
        with self.lock:
            if not self._dirty:
                return
            data = {"version": 1,
                    "rates": {str(a): {"t": int(t), "a": dict(r)} for a, (t, r) in self.rates.items()},
                    "own": {f"{sid}/{a}": {"n": e.count, "t": int(e.read_at), "a": dict(e.times)}
                            for (sid, a), e in self.own.items()}}
            self._dirty = False
        cache_store.save(self.path, data)


def _entries(raw: object, part: str) -> list[tuple[str, dict]]:
    block = raw.get(part) if isinstance(raw, dict) else None
    return [(str(k), v) for k, v in block.items() if isinstance(v, dict)] if isinstance(block, dict) else []


# -- reading from Steam ------------------------------------------------------------------------

class SourceError(Exception):
    """``code``: no_data, private, throttled or network. Never contains the address (it holds the key)."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _get_json(url: str, timeout: float = 20.0) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:
            data = json.loads(answer.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as exc:
        code = {400: "no_data", 401: "private", 403: "private", 404: "no_data", 429: "throttled"}.get(exc.code)
        raise SourceError(code or "network") from None
    except Exception:  # noqa: BLE001 – the text of the error could contain the key
        raise SourceError("network") from None
    return data if isinstance(data, dict) else {}


def fetch_rates(appid: int, get: Callable[[str], dict] = _get_json) -> dict[str, float]:
    """Worldwide rates; empty when the game has none. Steam answers 403 for games without achievements."""
    try:
        return parse_global_percentages(get(GLOBAL_PERCENT_URL.format(appid=int(appid))))
    except SourceError as exc:
        if exc.code in ("no_data", "private"):
            return {}
        raise


def fetch_own_times(api_key: str, sid: str, appid: int, get: Callable[[str], dict] = _get_json) -> dict[str, int]:
    query = urllib.parse.urlencode({"key": api_key, "steamid": sid, "appid": int(appid)})
    try:
        return parse_friend_times(get(f"{API}ISteamUserStats/GetPlayerAchievements/v1/?{query}"))
    except SourceError as exc:
        if exc.code == "no_data":
            return {}
        raise


def parse_local_times(schema: bytes, user: bytes, appid: int) -> dict[str, int]:
    """Unlock times from the two files the Steam client keeps per game."""
    skv, _ = _read_bvdf_skipping(schema, 0, {"display", "progress"})
    root = skv.get(str(appid)) or (next(iter(skv.values())) if skv else {})
    stats = root.get("stats") if isinstance(root, dict) else None
    ukv, _ = _read_bvdf(user, 0)
    cache = ukv.get("cache") if isinstance(ukv, dict) else None
    out: dict[str, int] = {}
    if not isinstance(stats, dict) or not isinstance(cache, dict):
        return out
    for stat_id, definition in stats.items():
        bits = definition.get("bits") if isinstance(definition, dict) else None
        entry = cache.get(str(stat_id))
        if not isinstance(bits, dict) or not isinstance(entry, dict):
            continue
        mask = _as_int(entry.get("data")) & 0xFFFFFFFF
        times = next((v for k, v in entry.items() if str(k).lower() == "achievementtimes" and isinstance(v, dict)), {})
        for bit, info in bits.items():
            if str(bit).isdigit() and mask >> int(bit) & 1:
                name = str(info.get("name") or f"{stat_id}_{bit}") if isinstance(info, dict) else f"{stat_id}_{bit}"
                out[name] = _as_int(times.get(str(bit))) & 0xFFFFFFFF
    return out


def read_local_times(steam: Optional[Path], sid: str, appid: int) -> Optional[dict[str, int]]:
    """``None``: Steam has no files for this game on this computer."""
    if steam is None or not sid.isdigit():
        return None
    folder = steam / "appcache" / "stats"
    try:
        return parse_local_times((folder / f"UserGameStatsSchema_{int(appid)}.bin").read_bytes(),
                                 (folder / f"UserGameStats_{int(sid) - STEAMID64_BASE}_{int(appid)}.bin").read_bytes(),
                                 int(appid))
    except (OSError, ValueError, struct.error, IndexError):
        return None


@dataclass
class ScanResult:
    asked: int = 0
    failed: int = 0
    error: str = ""                         # code of :class:`SourceError` that ended the scan early


def open_jobs(games: Iterable[Game], cache: ExtrasCache, sid: str, opts: Mapping, now: float,
              own_possible: bool = True) -> list[tuple[Game, bool, bool]]:
    """``(game, ask for rates, ask for own times)`` for every game with something missing."""
    jobs = []
    for game in games:
        total = game.achievements_total or 0
        if total <= 0:
            continue
        rates = game.achievements_unlocked < total and not cache.rates_fresh(game.appid, opts["ach_rates_days"], now)
        known = cache.own.get((sid, game.appid))
        own = (own_possible and bool(sid) and game.achievements_unlocked > 0
               and (known is None or not known.read_at or known.count != game.achievements_unlocked))
        if rates or own:
            jobs.append((game, rates, own))
    # started games first: they are the interesting ones and the list fills from the top
    jobs.sort(key=lambda j: (-(j[0].achievements_unlocked / (j[0].achievements_total or 1)), j[0].appid))
    return jobs


def scan(games: Iterable[Game], cache: ExtrasCache, sid: str, api_key: str, steam: Optional[Path], opts: Mapping,
         progress: Callable[[int, int], None] = lambda done, total: None,
         stop: Optional[threading.Event] = None, get: Callable[[str], dict] = _get_json) -> ScanResult:
    """Fill the cache. Blocks, so call it from a thread; ``progress`` arrives from that thread."""
    stop = stop or threading.Event()
    source = opts["ach_chart_source"]
    web = source != "local" and bool(api_key and sid)
    jobs = open_jobs(games, cache, sid, opts, time.time(), web or source != "web")
    result = ScanResult()
    in_a_row = 0
    guard = threading.Lock()
    delay = opts["ach_scan_delay_ms"] / 1000.0

    def ask(fn: Callable[[], dict]) -> dict:
        try:
            return fn()
        except SourceError as exc:
            if exc.code != "throttled" or stop.wait(THROTTLE_PAUSE):
                raise
        return fn()

    def own_times(game: Game) -> Optional[dict[str, int]]:
        if web:
            try:
                return ask(lambda: fetch_own_times(api_key, sid, game.appid, get))
            except SourceError:
                if source == "web":
                    raise
                local = read_local_times(steam, sid, game.appid)
                if local is None:
                    raise
                return local
        return read_local_times(steam, sid, game.appid)

    def one(job: tuple[Game, bool, bool]) -> None:
        nonlocal in_a_row
        game, rates, own = job
        if stop.is_set():
            return
        try:
            if rates:
                cache.put_rates(game.appid, ask(lambda: fetch_rates(game.appid, get)), time.time())
            if own:
                times = own_times(game)
                if times is not None:
                    cache.put_own(sid, game.appid, game.achievements_unlocked, times, time.time())
        except SourceError as exc:
            with guard:
                result.failed += 1
                in_a_row += 1
                if in_a_row >= GIVE_UP_AFTER:
                    result.error = exc.code
                    stop.set()
            return
        with guard:
            in_a_row = 0
            result.asked += 1
        if rates or web:                    # local files need no politeness
            stop.wait(delay)

    progress(0, len(jobs))
    saved = time.monotonic()
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=int(opts["ach_scan_parallel"])) as pool:
            for done, _ in enumerate(pool.map(one, jobs), 1):
                progress(done, len(jobs))
                if time.monotonic() - saved > SAVE_SECONDS:
                    cache.save()
                    saved = time.monotonic()
    finally:
        cache.save()
    return result


# -- quickest 100 % ----------------------------------------------------------------------------

@dataclass
class Candidate:
    appid: int
    name: str
    unlocked: int
    total: int
    rarest: float                           # worldwide rate of the rarest open achievement, %
    rarest_played: float                    # the same among those who play the game, %
    effort: float                           # points, lower = quicker
    level: str
    exact: bool = True                      # False: which ones are open was guessed from the numbers
    hours: Optional[float] = None           # only when a playing time for the game is known

    @property
    def open(self) -> int:
        return self.total - self.unlocked

    @property
    def progress(self) -> float:
        return 100.0 * self.unlocked / self.total if self.total else 0.0


def open_rates(rates: Mapping[str, float], unlocked: Optional[Iterable[str]], count: int, total: int
               ) -> tuple[list[float], bool]:
    """Rates of the open achievements, common ones first, and whether they are known for sure.

    Without names the common ones count as unlocked: that is how nearly everybody plays.
    """
    names = set(unlocked) if unlocked is not None else None
    if names is not None and len(names & set(rates)) == count:
        return sorted((v for k, v in rates.items() if k not in names), reverse=True), True
    ordered = sorted(rates.values(), reverse=True)
    return ordered[min(count, max(0, len(ordered) - 1)):][:max(1, total - count)], count == 0


def weight(share: float, rarity: float) -> float:
    """Points of one achievement that ``share`` % of the players have: 1 for "everybody has it"."""
    return (max(MIN_RATE, min(share, 100.0)) / 100.0) ** -rarity


def level_of(share: float) -> str:
    for name, low in zip(LEVELS, _LEVEL_FROM):
        if share >= low:
            return name
    return LEVELS[-1]


def rate_game(appid: int, name: str, unlocked: int, total: int, rates: Mapping[str, float],
              own: Optional[Iterable[str]], opts: Mapping, hours: Optional[float] = None) -> Optional[Candidate]:
    """``None``: finished, no achievements, or no worldwide rates."""
    if total <= 0 or unlocked >= total or not rates:
        return None
    left, exact = open_rates(rates, own, unlocked, total)
    if not left:
        return None
    base = max(max(rates.values()), MIN_RATE) if opts["ach_fast_relative"] else 100.0

    def points(rate: float) -> float:
        return weight(100.0 * rate / base, opts["ach_fast_rarity"])

    open_points = [points(r) for r in left]
    hardest = max(open_points)
    effort = hardest + (sum(open_points) - hardest) * (1.0 - opts["ach_fast_overlap"] / 100.0)
    share = min(100.0, 100.0 * left[-1] / base)
    rest = None
    if hours is not None and hours > 0:
        rest = hours * min(1.0, sum(open_points) / sum(points(r) for r in rates.values()))
    return Candidate(appid, name, unlocked, total, left[-1], share, effort, level_of(share), exact, rest)


_SORT_KEYS: dict[str, Callable[[Candidate], tuple]] = {
    "effort": lambda c: (c.effort,),
    "rarest": lambda c: (-c.rarest_played,),
    "open": lambda c: (c.open, c.effort),
    "progress": lambda c: (-c.progress, c.effort),
    "hours": lambda c: (c.hours is None, c.hours or 0.0, c.effort),
}


def quickest(games: Iterable[Game], cache: ExtrasCache, sid: str, opts: Mapping, *,
             excluded: Iterable[int] = (), limited: Iterable[int] = (),
             hours: Optional[Mapping[int, float]] = None) -> list[Candidate]:
    """The unfinished games, the quickest first. ``hours``: how long a game takes to 100 %, if known."""
    skip = set(excluded) if opts["ach_fast_hide_excluded"] else set()
    if opts["ach_fast_hide_limited"]:
        skip |= set(limited)
    found = []
    for g in games:
        if g.appid in skip or (g.kind == "free" and not opts["ach_fast_free_games"]):
            continue
        if family.held(g.appid, True):   # borrowed and not part of Achievements runs
            continue
        if opts["ach_fast_only_started"] and g.achievements_unlocked <= 0:
            continue
        entry = cache.rates.get(g.appid)
        own = cache.own.get((sid, g.appid))
        c = rate_game(g.appid, g.name, g.achievements_unlocked, g.achievements_total or 0, entry[1] if entry else {},
                      own.times if own else (() if g.achievements_unlocked == 0 else None), opts,
                      (hours or {}).get(g.appid))
        if (c is None or (opts["ach_fast_max_open"] and c.open > opts["ach_fast_max_open"])
                or c.rarest < opts["ach_fast_min_rate"] or c.progress < opts["ach_fast_min_progress"]):
            continue
        found.append(c)
    key = _SORT_KEYS[opts["ach_fast_sort"]]
    return sorted(found, key=lambda c: (*key(c), c.name.casefold(), c.appid))


# -- guides ------------------------------------------------------------------------------------

_SEARCH = {"google": "https://www.google.com/search?q=", "duckduckgo": "https://duckduckgo.com/?q=",
           "bing": "https://www.bing.com/search?q=", "youtube": "https://www.youtube.com/results?search_query="}
CUSTOM_FIELDS = ("{query}", "{achievement}", "{game}", "{appid}")


def _quote(text: str) -> str:
    return urllib.parse.quote(text, safe="")


def custom_ok(text: str) -> bool:
    """A web address that contains at least one of the placeholders."""
    text = text.strip()
    return text.lower().startswith(("https://", "http://")) and any(f in text for f in CUSTOM_FIELDS)


def guide_url(appid: int, game: str, achievement: str, opts: Mapping) -> str:
    """Address of the search. The Steam guides belong to one game already, so its name is left out there."""
    wanted = f'"{achievement}"' if opts["ach_guide_quotes"] and achievement else achievement
    words = opts["ach_guide_words"]
    site = opts["ach_guide_site"]
    query = " ".join(p for p in (game, wanted, words) if p)
    if site == "custom" and custom_ok(opts["ach_guide_custom"]):
        url = opts["ach_guide_custom"].strip()
        for mark, value in zip(CUSTOM_FIELDS, (query, achievement, game, str(int(appid)))):
            url = url.replace(mark, _quote(value))
        return url
    if site in _SEARCH:
        return _SEARCH[site] + _quote(query)
    text = " ".join(p for p in (wanted, words) if p)
    return (f"https://steamcommunity.com/app/{int(appid)}/guides/?browsefilter={opts['ach_guide_order']}"
            + (f"&searchText={_quote(text)}" if text else "&requiredtags%5B%5D=Achievements"))


# -- unlocks per day ---------------------------------------------------------------------------

@dataclass
class History:
    bars: list[tuple[_dt.date, int]] = field(default_factory=list)      # first day of the group, amount
    total: int = 0                          # inside the chosen span
    everything: int = 0                     # with a date, over all time
    undated: int = 0
    best: Optional[tuple[_dt.date, int]] = None                         # best single day of the span
    active_days: int = 0
    streak: int = 0                         # days in a row up to today (or yesterday)
    longest: int = 0


def group_start(day: _dt.date, group: str) -> _dt.date:
    if group == "week":
        return day - _dt.timedelta(days=day.weekday())
    if group == "month":
        return day.replace(day=1)
    if group == "year":
        return day.replace(month=1, day=1)
    return day


def next_group(day: _dt.date, group: str) -> _dt.date:
    if group == "month":
        return (day + _dt.timedelta(days=31)).replace(day=1)
    if group == "year":
        return day.replace(year=day.year + 1)
    return day + _dt.timedelta(days=7 if group == "week" else 1)


def history(per_day: Mapping[_dt.date, int], undated: int, opts: Mapping, today: _dt.date) -> History:
    """Bars without gaps, from the first day of the span (or the first unlock) to today."""
    days = {d: n for d, n in per_day.items() if n > 0 and d <= today}
    h = History(everything=sum(days.values()), undated=undated)
    if not days:
        return h
    span, group = opts["ach_chart_span"], opts["ach_chart_group"]
    first = today - _dt.timedelta(days=span - 1) if span else min(days)
    inside = {d: n for d, n in days.items() if d >= first}
    h.total, h.active_days = sum(inside.values()), len(inside)
    if inside:
        h.best = min(inside.items(), key=lambda x: (-x[1], -x[0].toordinal()))
    amounts: dict[_dt.date, int] = {}
    for d, n in inside.items():
        start = group_start(d, group)
        amounts[start] = amounts.get(start, 0) + n
    running = h.everything - h.total
    at = group_start(first, group)
    while at <= today:
        n = amounts.get(at, 0)
        running += n
        h.bars.append((at, running if opts["ach_chart_total"] else n))
        at = next_group(at, group)
    run, before = 0, None
    for d in sorted(days):
        run = run + 1 if before is not None and (d - before).days == 1 else 1
        h.longest = max(h.longest, run)
        before = d
    if before is not None and (today - before).days <= 1:
        h.streak = run
    return h


def count_days(times: Mapping[int, Mapping[str, int]]) -> tuple[dict[_dt.date, int], int]:
    """``({local day: unlocks}, unlocks without a date)``"""
    days: dict[_dt.date, int] = {}
    undated = 0
    for game in times.values():
        for stamp in game.values():
            if stamp <= 0:
                undated += 1
                continue
            try:
                day = _dt.date.fromtimestamp(stamp)
            except (OverflowError, OSError, ValueError):
                undated += 1
                continue
            days[day] = days.get(day, 0) + 1
    return days, undated


def bar_share(amount: int, peak: int, log: bool) -> float:
    """Height of a bar, 0–1. ``log``: one huge day does not flatten all the others."""
    if amount <= 0 or peak <= 0:
        return 0.0
    return math.log1p(amount) / math.log1p(peak) if log else amount / peak


# -- one scan at a time ------------------------------------------------------------------------

class Runner:
    """Keeps the cache in memory and runs the scan on its own thread."""

    def __init__(self, path: Callable[[], Path]) -> None:
        self._path = path
        self._cache: Optional[ExtrasCache] = None
        self._lock = threading.Lock()
        self.stop_event = threading.Event()
        self.running = False
        self.progress = (0, 0)
        self.last: Optional[ScanResult] = None

    def cache(self) -> ExtrasCache:
        """May read a big file the first time: call it from a background thread."""
        with self._lock:
            if self._cache is None:
                self._cache = ExtrasCache(self._path())
            return self._cache

    def percentages(self, appid: int, days: float, fetch: Callable[[int], dict[str, float]]) -> dict[str, float]:
        """Worldwide rates of one game: the kept ones while they are young enough, else Steam's. Not for the window."""
        cache, now = self.cache(), time.time()
        if cache.rates_fresh(appid, days, now) and cache.rates[appid][1]:
            return cache.rates[appid][1]
        rates = fetch(appid)
        if rates:
            cache.put_rates(appid, rates, now)
            cache.save()
        return rates or cache.rates.get(appid, (0.0, {}))[1]

    def forget(self) -> None:
        """The cache was deleted, marked old, or moves to another folder."""
        self.stop_event.set()
        with self._lock:
            if self._cache is not None:
                self._cache.detach()
            self._cache = None

    def stop(self) -> None:
        self.stop_event.set()

    def save(self) -> None:
        """Before the cache is exported or moved."""
        with self._lock:
            cache = self._cache
        if cache is not None:
            cache.save()

    def start(self, games: Iterable[Game], sid: str, api_key: str, steam: Optional[Path], opts: Mapping) -> bool:
        """``False``: a scan is running already."""
        with self._lock:
            if self.running:
                return False
            self.running = True
            stop = self.stop_event = threading.Event()
            self.progress, self.last = (0, 0), None
        games = list(games)

        def tell(done: int, total: int) -> None:
            self.progress = (done, total)

        def work() -> None:
            result = ScanResult(error="network")
            try:
                result = scan(games, self.cache(), sid, api_key, steam, opts, tell, stop)
            finally:
                self.last = result
                self.running = False

        threading.Thread(target=work, name="ach-extras", daemon=True).start()
        return True


def known_hours() -> dict[int, float]:
    """How long games take to 100 %, if the app has looked that up; empty without such data."""
    try:
        from .beat_times import full_hours
        from .config import CACHE_DIR
        return full_hours(CACHE_DIR)
    except Exception:  # noqa: BLE001 - the ranking works without hours
        return {}
