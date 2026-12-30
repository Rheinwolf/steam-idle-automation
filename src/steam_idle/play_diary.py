"""What the person played, without the idling (v3.4.1): the notes and the sums – rules only, no window in here.

Steam adds up idling and playing, so its hours say little here. This diary notes when a game ran that this program did not
start itself. One file in the data folder, ``play_diary.json``::

    {"accounts": {"<SteamID64>": {"since": 1798000000,              the diary began
                                  "runs": {"<start>-<appid>": <end>, …},    0 = deleted by the person
                                  "told": {"limit": "2026-12-28", "week": "2026-12-28"}}},
     "names": {"<appid>": "…"}}

Only what was seen goes in. What makes one session, and what is too short to matter, is decided when the diary is read, so
another option also counts for the past.
"""
from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Collection, Iterable, Mapping, Optional

from . import safe_store
from .play_history import merge_spans

NONE, WEEK, MONTH = REPORTS = ("none", "week", "month")
SWITCHES = {"diary_on": True, "diary_desktop": True, "diary_phone": True}
# key: (default, least, most)
LIMITS = {"diary_min": (3, 0, 120), "diary_gap": (10, 0, 240), "diary_max": (24, 0, 168), "diary_day": (0, 0, 12), "diary_keep": (0, 0, 36500),
          "diary_break": (0, 0, 1440), "diary_break_again": (30, 0, 1440), "diary_limit": (0, 0, 1440), "diary_hour": (9, 0, 23)}
FILE_NAME = "play_diary.json"
DAY = 86400
PERIODS = {"today": 1, "week": 7, "month": 30, "year": 365, "all": 0}      # days, today included


def options_from(source: Any) -> dict[str, Any]:
    """All ``diary_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, on in SWITCHES.items():
        value = get(key, on)
        out[key] = value if isinstance(value, bool) else on
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    report = get("diary_report", NONE)
    out["diary_report"] = report if isinstance(report, str) and report in REPORTS else NONE
    games = get("diary_never", [])
    out["diary_never"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    return out


# -- the file --------------------------------------------------------------------------------------------------
def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _stamp(value: Any) -> Optional[int]:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e11 else None


def parse(key: Any) -> Optional[tuple[int, int]]:
    """``(start, appid)`` of a run, ``None`` for anything else."""
    start, _, appid = str(key).partition("-")
    return (int(start), int(appid)) if start.isascii() and start.isdigit() and appid.isascii() and appid.isdigit() else None


def clean(doc: Any) -> dict:
    """The file without anything that is not a note."""
    accounts = {}
    for sid, raw in _dict(_dict(doc).get("accounts")).items():
        mine = _dict(raw)
        runs = {str(k): end for k, v in _dict(mine.get("runs")).items() if parse(k) is not None and (end := _stamp(v)) is not None}
        accounts[str(sid)] = {"since": _stamp(mine.get("since")) or 0, "runs": runs,
                              "told": {str(k): v for k, v in _dict(mine.get("told")).items() if isinstance(v, str)}}
    return {"accounts": accounts, "names": {str(k): v for k, v in _dict(_dict(doc).get("names")).items() if str(k).isdigit() and isinstance(v, str)}}


def combine(theirs: Any, ours: Any, _newer: bool = True) -> dict:
    """Both sides together: a run keeps its later end, and what was deleted on one side stays deleted."""
    a, b = clean(theirs), clean(ours)
    for sid, new in b["accounts"].items():
        have = a["accounts"].setdefault(sid, {"since": 0, "runs": {}, "told": {}})
        have["since"] = min(filter(None, (have["since"], new["since"])), default=0)
        for key, end in new["runs"].items():
            old = have["runs"].get(key)
            have["runs"][key] = end if old is None else 0 if not old or not end else max(old, end)
        for key, value in new["told"].items():
            have["told"][key] = max(value, have["told"].get(key, ""))
    a["names"].update(b["names"])
    return a


def purge(doc: dict, days: int, now: float) -> dict:
    """Without what is older than wanted. 0 = everything is kept."""
    if days:
        for mine in doc["accounts"].values():
            mine["runs"] = {k: end for k, end in mine["runs"].items() if (end or parse(k)[0]) >= now - days * DAY}       # type: ignore[index]
    return doc


def load(path: Path) -> dict:
    return clean(safe_store.read_json(path, default={}, expect=dict))


def save(path: Path, ours: dict, days: int, now: float) -> dict:
    """Writes the notes together with those on the disk, and returns them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        doc = purge(combine(load(path), ours), days, now)
        safe_store.atomic_write_json(path, doc)
    return doc


# -- days ------------------------------------------------------------------------------------------------------
def day_of(stamp: float, hour: int) -> _dt.date:
    """The day this moment belongs to when a day begins at ``hour``: a night of playing is not two days."""
    return (_dt.datetime.fromtimestamp(stamp) - _dt.timedelta(hours=hour)).date()


def day_start(day: _dt.date, hour: int) -> float:
    return _dt.datetime(day.year, day.month, day.day, hour).timestamp()


def by_day(spans: Iterable[tuple[float, float]], hour: int) -> dict[_dt.date, float]:
    """Seconds on each day."""
    out: dict[_dt.date, float] = {}
    for start, end in spans:
        while start < end:
            day = day_of(start, hour)
            stop = min(end, day_start(day + _dt.timedelta(days=1), hour))
            if stop <= start:               # the clocks were changed right here
                stop = end
            out[day] = out.get(day, 0.0) + stop - start
            start = stop
    return out


# -- sessions --------------------------------------------------------------------------------------------------
Run = tuple[int, int, int]                  # appid, start, end


@dataclass(frozen=True)
class Session:
    """One game, played without a longer break."""
    appid: int
    spans: tuple[tuple[int, int], ...]

    @property
    def start(self) -> int:
        return self.spans[0][0]

    @property
    def end(self) -> int:
        return max(b for _a, b in self.spans)

    @property
    def seconds(self) -> int:
        return round(sum(b - a for a, b in merge_spans(self.spans)))

    @property
    def keys(self) -> tuple[str, ...]:
        """Its runs in the file."""
        return tuple(f"{a}-{self.appid}" for a, _b in self.spans)


def _groups(spans: Iterable[tuple[int, int]], gap: float) -> list[list[tuple[int, int]]]:
    out: list[list[tuple[int, int]]] = []
    last = 0
    for a, b in sorted(spans):
        if out and a - last <= gap:
            out[-1].append((a, b))
            last = max(last, b)
        else:
            out.append([(a, b)])
            last = b
    return out


def sessions(runs: Iterable[Run], o: Mapping[str, Any], gone: Collection[int] = ()) -> list[Session]:
    """The sessions that count, the newest first. ``gone``: games that are not to be seen here."""
    games: dict[int, list[tuple[int, int]]] = {}
    for appid, start, end in runs:
        if end > start and appid not in gone and appid not in o["diary_never"]:
            games.setdefault(appid, []).append((start, end))
    found = [Session(appid, tuple(group)) for appid, spans in games.items() for group in _groups(spans, o["diary_gap"] * 60)]
    most = o["diary_max"] * 3600 or float("inf")
    return sorted((s for s in found if o["diary_min"] * 60 <= s.seconds <= most), key=lambda s: (-s.start, s.appid))


def stretch(runs: Iterable[Run], o: Mapping[str, Any], now: float) -> tuple[int, int]:
    """``(since, seconds)`` of the playing that goes on right now, over all games; ``(0, 0)`` = nobody plays."""
    groups = _groups(((a, b) for appid, a, b in runs if b > a and appid not in o["diary_never"]), o["diary_gap"] * 60)
    if not groups or max(b for _a, b in groups[-1]) < now - 60:
        return 0, 0
    return groups[-1][0][0], round(sum(b - a for a, b in merge_spans(groups[-1])))


# -- sums ------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class GameSum:
    appid: int
    seconds: int
    sessions: int
    longest: int
    last: int                   # when it was closed last


@dataclass(frozen=True)
class DaySum:
    day: _dt.date
    seconds: int
    games: tuple[int, ...]      # the longest played first


@dataclass(frozen=True)
class Summary:
    """One period. Two games at the same time count once in ``seconds``, and each on its own in ``games``."""
    seconds: int = 0
    sessions: int = 0
    longest: int = 0
    before: Optional[int] = None        # the same number of days before, None = the diary does not reach that far back
    games: tuple[GameSum, ...] = ()
    days: tuple[DaySum, ...] = ()
    begin: float = 0.0
    listed: tuple[Session, ...] = field(default=(), repr=False)


def _cut(spans: Iterable[tuple[float, float]], begin: float, end: float) -> list[tuple[float, float]]:
    return [(max(a, begin), min(b, end)) for a, b in spans if b > begin and a < end]


def _seconds(found: Iterable[Session], begin: float, end: float) -> int:
    return round(sum(b - a for a, b in merge_spans(_cut((x for s in found for x in s.spans), begin, end))))


def between(found: Iterable[Session], begin: float, end: float, hour: int) -> Summary:
    """What was played from ``begin`` to ``end``."""
    listed = [s for s in found if s.end > begin and s.start < end]
    spans: dict[int, list[tuple[float, float]]] = {}
    longest: dict[int, int] = {}
    count: dict[int, int] = {}
    last: dict[int, int] = {}
    for s in listed:
        spans.setdefault(s.appid, []).extend(_cut(s.spans, begin, end))
        longest[s.appid] = max(longest.get(s.appid, 0), s.seconds)
        count[s.appid] = count.get(s.appid, 0) + 1
        last[s.appid] = max(last.get(s.appid, 0), s.end)
    games, days = [], {}
    for appid, own in spans.items():
        merged = merge_spans(own)
        games.append(GameSum(appid, round(sum(b - a for a, b in merged)), count[appid], longest[appid], last[appid]))
        for day, seconds in by_day(merged, hour).items():
            days.setdefault(day, []).append((-seconds, appid))
    whole = merge_spans(x for own in spans.values() for x in own)
    total = by_day(whole, hour)
    return Summary(round(sum(b - a for a, b in whole)), len(listed), max(longest.values(), default=0), None,
                   tuple(sorted(games, key=lambda g: (-g.seconds, g.appid))),
                   tuple(DaySum(day, round(total[day]), tuple(a for _s, a in sorted(days[day]))) for day in sorted(total, reverse=True)), begin, tuple(listed))


def summary(found: list[Session], period: str, o: Mapping[str, Any], now: float, since: float = 0.0) -> Summary:
    """The period that ends today."""
    hour, days = o["diary_day"], PERIODS[period]
    if not days:
        return between(found, 0.0, now, hour)
    first = day_of(now, hour) - _dt.timedelta(days=days - 1)
    begin, earlier = day_start(first, hour), day_start(first - _dt.timedelta(days=days), hour)
    out = between(found, begin, now, hour)
    before = _seconds(found, earlier, begin) if since and since <= earlier else None
    return Summary(**{**out.__dict__, "before": before})


def bars(s: Summary, period: str, o: Mapping[str, Any], now: float) -> tuple[list[tuple[_dt.date, int]], str]:
    """Minutes for the chart, empty days included, and what one bar stands for: day, week, month or year."""
    if not s.days and period == "all":
        return [], "day"
    today, days = day_of(now, o["diary_day"]), PERIODS[period]
    first = today - _dt.timedelta(days=days - 1) if days else s.days[-1].day
    span = (today - first).days + 1
    group = "day" if span <= 62 else "week" if span <= 400 else "month" if span <= 3700 else "year"

    def begin(day: _dt.date) -> _dt.date:
        return day - _dt.timedelta(days=day.weekday()) if group == "week" else day.replace(day=1) if group == "month" else day.replace(month=1, day=1) if group == "year" else day

    out = {begin(first + _dt.timedelta(days=i)): 0 for i in range(span)}
    for d in s.days:
        key = begin(d.day)
        out[key] = out.get(key, 0) + d.seconds
    return [(day, round(seconds / 60)) for day, seconds in sorted(out.items())], group


def report_span(kind: str, o: Mapping[str, Any], now: float) -> tuple[_dt.date, _dt.date]:
    """First day of the last whole week or month, and the first day after it."""
    today = day_of(now, o["diary_day"])
    if kind == WEEK:
        end = today - _dt.timedelta(days=today.weekday())
        return end - _dt.timedelta(days=7), end
    end = today.replace(day=1)
    return (end - _dt.timedelta(days=1)).replace(day=1), end


# -- the whole library -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Owned:
    """One game of the library, in minutes: what Steam says, and how much of it this program is known to have idled."""
    appid: int
    name: str
    total: int
    idled: int

    @property
    def own(self) -> int:
        return self.total - self.idled


def owned(games: Iterable[Any], runs: Mapping[str, Mapping[int, list[tuple[float, float]]]]) -> tuple[Owned, ...]:
    """Every game Steam counts time for, the ones that were really played first."""
    out = []
    for g in games:
        idled = sum(b - a for a, b in merge_spans([*runs["idle"].get(g.appid, ()), *runs["ach"].get(g.appid, ())])) / 60
        if g.playtime_minutes > 0:
            out.append(Owned(g.appid, g.name, g.playtime_minutes, min(g.playtime_minutes, round(idled))))
    return tuple(sorted(out, key=lambda g: (-g.own, -g.total, g.name)))
