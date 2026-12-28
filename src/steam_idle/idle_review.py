"""The year in review (v1.9.8): numbers for the personnel file of the computer. No window code.

Everything is counted from recorded runs (:mod:`play_history`) and from the unlock times Steam
itself keeps (:mod:`ach_extras`). Nothing is estimated: days before the first recorded run are
marked as "no records", and :attr:`Review.since` says from when on the hours count.
"""
from __future__ import annotations

import datetime as _dt
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Collection, Iterable, Mapping, Optional

from . import play_history as ph, steam_replay

DEFAULTS: dict = {
    "review_top": 8,                # games on the duty list
    "review_ach_runs": True,        # runs that only unlock achievements count as well
    "review_names": True,           # names of games on the pages and in saved pictures
    "review_humor": True,           # the reference letter with a wink, else plain sentences
    "review_animate": True,         # pages turn, the stamp comes down
    "review_remind": True,          # a line on the statistics page around New Year
    "review_steam": True,           # the page with the numbers of Steam Replay (v2.6.8)
    "review_steam_compare": True,   # what the app recorded next to it
    "review_steam_months": True,    # hours per month
    "review_steam_top": 5,          # most played games, 0 = none
    "review_steam_open": "browser", # where the button opens Steam's own page: browser | steam
}
TOP_LIMITS = (3, 12)
STEAM_TOP_LIMITS = (0, 10)        # Steam gives exact hours for ten games


def options_from(settings: object) -> dict:
    out = {k: getattr(settings, k, v) for k, v in DEFAULTS.items()}
    for key, (low, high) in (("review_top", TOP_LIMITS), ("review_steam_top", STEAM_TOP_LIMITS)):
        try:
            out[key] = max(low, min(high, int(out[key])))
        except (TypeError, ValueError):
            out[key] = DEFAULTS[key]
    if out["review_steam_open"] not in steam_replay.OPEN:
        out["review_steam_open"] = DEFAULTS["review_steam_open"]
    for key, value in DEFAULTS.items():
        if isinstance(value, bool):
            out[key] = bool(out[key])
    return out


@dataclass
class Review:
    year: int
    since: Optional[float] = None               # first recorded moment in this year, None = nothing recorded
    until: float = 0.0
    from_log: bool = False                      # part of it was read from the log
    machine: float = 0.0                        # seconds of all games together
    clock: float = 0.0                          # seconds in which at least one game ran
    most: int = 0                               # games at the same time
    most_at: Optional[float] = None
    runs: int = 0
    games: int = 0
    longest: Optional[tuple[int, float]] = None  # (appid, seconds) of the longest run without a break
    top: list[tuple[int, str, float]] = field(default_factory=list)
    days: dict[_dt.date, float] = field(default_factory=dict)
    hours: list[float] = field(default_factory=lambda: [0.0] * 24)
    best_day: Optional[tuple[_dt.date, float]] = None
    unlocked: int = 0
    unlocked_games: int = 0
    unlock_day: Optional[tuple[_dt.date, int]] = None
    unlock_months: list[int] = field(default_factory=lambda: [0] * 12)
    unlock_read: int = 0                        # games whose unlock times are known
    unlock_total: int = 0                       # games that have unlocked achievements
    free: int = 0
    names: Mapping[int, str] = field(default_factory=dict)      # of every game the app knows
    skip: Collection[int] = ()                  # hidden games, no list names them (v3.2.2)
    replay: Optional[steam_replay.Replay] = None    # what Steam says about the same year, None = not asked

    @property
    def factor(self) -> float:
        """Hours collected per hour that really went by."""
        return self.machine / self.clock if self.clock else 0.0

    @property
    def empty(self) -> bool:
        return not self.machine and not self.unlocked and not self.free


def bounds(year: int) -> tuple[float, float]:
    return (time.mktime((year, 1, 1, 0, 0, 0, 0, 0, -1)), time.mktime((year + 1, 1, 1, 0, 0, 0, 0, 0, -1)))


def _hours(start: float, end: float) -> Iterable[tuple[time.struct_time, float]]:
    """A stretch of time cut at every full hour of the local clock."""
    while start < end:
        local = time.localtime(start)
        cut = min(end, start + 3600 - (local.tm_min * 60 + local.tm_sec) - start % 1)
        yield local, cut - start
        start = cut


def _peak(spans: Iterable[tuple[float, float]]) -> tuple[int, Optional[float]]:
    edges = sorted([(s, 1) for s, _ in spans] + [(e, -1) for _, e in spans], key=lambda x: (x[0], x[1]))
    count, most, when = 0, 0, None
    for at, step in edges:
        count += step
        if count > most:
            most, when = count, at
    return most, when


def years(history: ph.History, times: Mapping[int, Mapping[str, int]], now: float) -> list[int]:
    """Every year there is something to tell about, the newest first; always the current one."""
    found = {ph.year_of(now)}
    for games in history.runs.values():
        for spans in games.values():
            for start, end in spans:
                found.update((ph.year_of(start), ph.year_of(end)))
    found.update(ph.year_of(ts) for ts in history.free)
    found.update(ph.year_of(ts) for one in times.values() for ts in one.values() if ts > 0)
    return sorted((y for y in found if y <= ph.year_of(now)), reverse=True)


def build(history: ph.History, times: Mapping[int, Mapping[str, int]], year: int, now: float, opts: Mapping,
          names: Optional[Mapping[int, str]] = None, unlock_total: int = 0, skip: Collection[int] = ()) -> Review:
    """``skip``: AppIDs that no list names (v3.2.2); their hours still count."""
    first, last = bounds(year)
    last = min(last, now)
    known = {**history.names, **(names or {})}
    out = Review(year, until=last, names=known, skip=skip)

    kinds = ph.KINDS if opts.get("review_ach_runs", True) else (ph.IDLE,)
    games: dict[int, list[tuple[float, float]]] = {}
    for kind in kinds:
        for appid, spans in history.runs.get(kind, {}).items():
            cut = [(max(s, first), min(e, last)) for s, e in spans if e > first and s < last]
            if cut:
                games.setdefault(appid, []).extend(cut)
    games = {appid: ph.merge_spans(spans) for appid, spans in games.items()}
    every = [span for spans in games.values() for span in spans]
    starts = [s for s in (history.since, history.log_from, min((s for s, _ in every), default=None)) if s is not None]
    if starts and min(starts) < last:
        out.since = max(first, min(starts))
    out.from_log = history.log_from is not None and history.log_from < last and (
        history.since is None or history.log_from < history.since)

    totals = {appid: sum(e - s for s, e in spans) for appid, spans in games.items()}
    out.machine, out.games, out.runs = sum(totals.values()), len(totals), len(every)
    out.clock = sum(e - s for s, e in ph.merge_spans(every))
    out.most, out.most_at = _peak(every)
    if every:
        out.longest = max(((appid, e - s) for appid, spans in games.items() for s, e in spans), key=lambda x: x[1])
    out.top = [(appid, known.get(appid, f"App {appid}"), seconds)
               for appid, seconds in sorted(((a, n) for a, n in totals.items() if a not in skip), key=lambda x: (-x[1], x[0]))[:int(opts["review_top"])]]
    for start, end in every:
        for local, seconds in _hours(start, end):
            day = _dt.date(local.tm_year, local.tm_mon, local.tm_mday)
            out.days[day] = out.days.get(day, 0.0) + seconds
            out.hours[local.tm_hour] += seconds
    if out.days:
        out.best_day = max(out.days.items(), key=lambda x: (x[1], x[0]))

    per_day: dict[_dt.date, int] = {}
    for one in times.values():
        stamps = [ts for ts in one.values() if first <= ts < last]
        out.unlocked += len(stamps)
        out.unlocked_games += bool(stamps)
        for ts in stamps:
            day = _dt.date.fromtimestamp(ts)
            per_day[day] = per_day.get(day, 0) + 1
            out.unlock_months[day.month - 1] += 1
    if per_day:
        out.unlock_day = max(per_day.items(), key=lambda x: (x[1], x[0]))
    out.unlock_read, out.unlock_total = len(times), max(unlock_total, len(times))
    out.free = sum(first <= ts < last for ts in history.free)
    return out


def load(folder: Path, account: str) -> ph.History:
    ph.flush()                      # what is running right now counts up to this second
    return ph.load(folder, account)


def season(today: Optional[_dt.date] = None) -> Optional[int]:
    """The year to look back on from 27 December to 15 January."""
    if today.month == 12 and today.day >= 27:
        return today.year
    if today.month == 1 and today.day <= 15:
        return today.year - 1
    return None


def reminder_year(settings: Any, today: Optional[_dt.date] = None) -> Optional[int]:
    """The year to point at around New Year; ``None``: no line now."""
    return season(today or _dt.date.today()) if options_from(settings)["review_remind"] else None
