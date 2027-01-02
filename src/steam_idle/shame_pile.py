"""The pile of shame (v3.4.4): which games still wait to be played or finished, and how long that takes – rules only, no window in here.

A game is judged by the hours the person really played. Steam adds the idling to its hours and to its "last played", and this
program can unlock achievements, so none of the three says much here until that is taken off. One file in the data folder,
``shame_pile.json``::

    {"accounts": {"<SteamID64>": {"marks": {"<appid>": ["done", 1798000000]},       set by hand, and when; "" = taken back
                                  "days": {"2026-12-29": [new, going, stalled, done, full, minutes left]},
                                  "done": [<appid>, …],       known as finished, null = nobody has looked yet
                                  "told": {"week": "2026-12-28"}}}}
"""
from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Collection, Iterable, Mapping, Optional

from . import beat_times, safe_store
from .game_dice import PLAYED_LATELY, own_play
from .library import KIND_EXTRA, KIND_FAMILY, KIND_FREE, NO_GAMES, SYSTEM_APPIDS, SYSTEM_NAME, Game
from .play_diary import NONE, REPORTS, day_of
from .play_history import ACH, UNKNOWN, History

# what a game is: the first five are worked out, all but the second and third can be set by hand as well
NEW, GOING, STALLED, DONE, FULL, DROPPED, ENDLESS = STATES = ("new", "going", "stalled", "done", "full", "dropped", "endless")
AUTO = ""
MARKS = (DONE, FULL, DROPPED, ENDLESS, STALLED, NEW)
OPEN = (NEW, GOING, STALLED)            # still to be played
COUNTED = (NEW, GOING, STALLED, DONE, FULL)
NEAR, SHORT, OLD, LONG = ORDERS = ("near", "short", "old", "long")
CHOICES = {"pile_time": (beat_times.KINDS, beat_times.KIND_MAIN), "pile_order": (ORDERS, NEAR), "pile_report": (REPORTS, NONE)}
SWITCHES = {"pile_on": True, "pile_going": True, "pile_full": True, "pile_igdb": True, "pile_free": False, "pile_family": False, "pile_cheer": False,
            "pile_desktop": True, "pile_phone": True}
# key: (default, least, most)
LIMITS = {"pile_touch": (15, 0, 600), "pile_rest": (60, 1, 3650), "pile_done": (100, 10, 500), "pile_guess": (0, 0, 1000), "pile_next_max": (0, 0, 10_000),
          "pile_pace": (0, 0, 168), "pile_pace_days": (30, 7, 365), "pile_hour": (9, 0, 23)}
FILE_NAME = "shame_pile.json"
DAY = 86400
OWN, DIARY, STEAM = SOURCES = ("own", "diary", "steam")      # where the pace comes from


def options_from(source: Any) -> dict[str, Any]:
    """All ``pile_*`` settings, checked. ``source`` = Settings or a dict."""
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
    for key, (allowed, usual) in CHOICES.items():
        value = get(key, usual)
        out[key] = value if isinstance(value, str) and value in allowed else usual
    games = get("pile_never", [])
    out["pile_never"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    return out


# -- the file --------------------------------------------------------------------------------------------------
def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _whole(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _day(text: Any) -> Optional[_dt.date]:
    try:
        return _dt.date.fromisoformat(text) if isinstance(text, str) and len(text) == 10 else None
    except ValueError:
        return None


def empty() -> dict:
    return {"marks": {}, "days": {}, "done": None, "told": {}}


def clean(doc: Any) -> dict:
    """The file without anything that does not belong in it."""
    accounts = {}
    for sid, raw in _dict(_dict(doc).get("accounts")).items():
        mine = _dict(raw)
        done = mine.get("done")
        accounts[str(sid)] = {
            "marks": {k: [v[0], v[1]] for k, v in _dict(mine.get("marks")).items()
                      if k.isascii() and k.isdigit() and isinstance(v, list) and len(v) == 2 and v[0] in (AUTO, *MARKS) and _whole(v[1])},
            "days": {k: v for k, v in _dict(mine.get("days")).items() if _day(k) and isinstance(v, list) and len(v) == len(COUNTED) + 1 and all(map(_whole, v))},
            "done": sorted({a for a in done if _whole(a)}) if isinstance(done, list) else None,
            "told": {k: v for k, v in _dict(mine.get("told")).items() if _day(v)}}
    return {"accounts": accounts}


def _join(have: dict, new: Mapping[str, Any]) -> None:
    for key, mark in new["marks"].items():
        if key not in have["marks"] or mark[1] >= have["marks"][key][1]:
            have["marks"][key] = mark
    have["days"].update(new["days"])
    if new["done"] is not None:
        have["done"] = sorted({*(have["done"] or ()), *new["done"]})
    for key, value in new["told"].items():
        have["told"][key] = max(value, have["told"].get(key, ""))


def combine(theirs: Any, ours: Any, newer: bool = True) -> dict:
    """Both sides together: of two marks the later one counts. ``newer``: ours is the younger file and names the counts of a day."""
    a, b = (clean(theirs), clean(ours)) if newer else (clean(ours), clean(theirs))
    for sid, new in b["accounts"].items():
        _join(a["accounts"].setdefault(sid, empty()), new)
    return a


def adopt(doc: dict, sid: str) -> dict:
    """What was noted before the SteamID was known belongs to this person."""
    if sid != UNKNOWN and (old := doc["accounts"].pop(UNKNOWN, None)) is not None:
        _join(doc["accounts"].setdefault(sid, empty()), old)
    return doc


def load(path: Path) -> dict:
    return clean(safe_store.read_json(path, default={}, expect=dict))


def save(path: Path, ours: dict, sid: str) -> dict:
    """Writes the notes together with those on the disk, and returns them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        disk = load(path)
        safe_store.not_from_backup(path)
        doc = adopt(combine(disk, ours), sid)
        safe_store.atomic_write_json(path, doc)
    return doc


# -- one game --------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Fact:
    """What is known about one game, before any option looks at it."""
    appid: int
    name: str
    kind: str
    minutes: int                # really played
    last: int = 0               # really played last, 0 = not known
    recent: int = 0             # really played within the last two weeks, maybe on another device
    hidden: bool = False        # Steam's own date is one of idling, so "last" is not known
    have: int = 0
    total: int = 0              # achievements, 0 = none or not known
    whole: bool = False         # every achievement that can be unlocked is, and this program did not do it

    @property
    def lately(self) -> bool:
        return self.recent >= PLAYED_LATELY


def facts(games: Iterable[Game], played: Mapping[int, int], seen: Mapping[int, int], history: History, now: float) -> tuple[Fact, ...]:
    """``played``: Steam's dates, ``seen``: when the diary saw a game last. Steam only keeps the last date, and that may be the idling."""
    played = {a: d for a, d in played.items() if DAY < d <= now + DAY}
    real, last = own_play(games, played, history, now)
    helped = history.runs[ACH]
    return tuple(Fact(g.appid, g.name, g.kind, g.playtime_minutes, max(last.get(g.appid, 0), seen.get(g.appid, 0)), g.recent_minutes,
                      g.appid in played and g.appid not in last and not seen.get(g.appid), g.achievements_unlocked, g.achievements_total or 0,
                      g.achievements_reachable_done and g.appid not in helped) for g in real)


def counts(f: Fact, o: Mapping[str, Any]) -> bool:
    """Does this game belong in the list at all?"""
    if f.appid in o["pile_never"] or f.appid in SYSTEM_APPIDS or (f.kind in NO_GAMES or f.kind == KIND_EXTRA) or SYSTEM_NAME.search(f.name):
        return False
    return not (f.kind == KIND_FREE and not o["pile_free"] or f.kind == KIND_FAMILY and not o["pile_family"])


@dataclass(frozen=True)
class Row:
    """One game as the options see it, in minutes."""
    fact: Fact
    state: str
    by_hand: bool = False
    need: int = 0               # the playthrough time, 0 = not known
    guess: bool = False         # nobody knows it, the options assume it
    left: int = -1              # to the end of it, -1 = not known; 0 for what is not to be played any more

    @property
    def appid(self) -> int:
        return self.fact.appid

    @property
    def name(self) -> str:
        return self.fact.name

    @property
    def share(self) -> float:
        """How far, 0 to 1; -1 = not known."""
        return min(1.0, self.fact.minutes / (self.fact.minutes + self.left)) if self.left > 0 else 1.0 if self.left == 0 else -1.0

    @property
    def percent(self) -> int:
        """The same number on the PC and on the phones, and never 100 while something is left; -1 = not known."""
        return int(self.share * 100 + 1e-9) if self.share >= 0 else -1


def _state(f: Fact, need: int, o: Mapping[str, Any], now: float) -> str:
    if f.minutes < max(1, o["pile_touch"]):
        return NEW                      # also with 100 %: somebody who never played it has not finished it
    if o["pile_full"] and f.whole:
        return FULL
    if need and f.minutes >= need:
        return DONE
    return GOING if f.lately or f.last and now - f.last < o["pile_rest"] * DAY else STALLED


def judge(f: Fact, times: Mapping[int, beat_times.BeatTime], own: Mapping[int, float], marks: Mapping[int, str], beat: Mapping[str, Any], o: Mapping[str, Any], now: float) -> Row:
    hours = beat_times.base_hours(f.appid, times, own, beat)
    full = max(1, round(hours * 60)) if hours else o["pile_guess"] * 60
    need = round(full * o["pile_done"] / 100)
    state = marks.get(f.appid, AUTO)
    by_hand = bool(state)
    state = state or _state(f, need, o, now)
    left = 0 if state not in OPEN else max(0, need - f.minutes) if need else -1
    return Row(f, state, by_hand, full, bool(full) and not hours, left)


def beat_options(settings: Any, o: Mapping[str, Any]) -> dict[str, Any]:
    """The rules for the playthrough times, with the kind this page wants. The closest other time is better than none."""
    return {**beat_times.options_from(settings), "beat_kind": o["pile_time"], "beat_next_best": True}


# -- the pile --------------------------------------------------------------------------------------------------
def on_pile(r: Row, o: Mapping[str, Any]) -> bool:
    return r.state in OPEN and (o["pile_going"] or r.state != GOING)


def _rank(r: Row, order: str, now: float) -> tuple[float, ...]:
    """The smallest comes first. A game without a known time stands behind all others."""
    unknown = r.left < 0
    if order == SHORT:
        return unknown, r.left
    if order == LONG:
        return unknown, -r.left
    if order == OLD:
        # never touched has waited for ever, played without a known date for a long time
        return 0 if r.state == NEW else 1 if not r.fact.last and not r.fact.lately else 2, now if r.fact.lately and not r.fact.last else r.fact.last
    return unknown, -r.share, r.left


def queue(rows: Iterable[Row], o: Mapping[str, Any], now: float) -> list[Row]:
    """What to finish next, the best first."""
    most = o["pile_next_max"] * 60
    found = [r for r in rows if on_pile(r, o) and (not most or 0 <= r.left <= most)]
    return sorted(found, key=lambda r: (*_rank(r, o["pile_order"], now), r.name.casefold()))


@dataclass(frozen=True)
class Sums:
    states: Mapping[str, int]
    pile: int = 0               # games on it
    left: int = 0               # minutes, as far as known
    unknown: int = 0            # games on it nobody knows the time of
    guessed: int = 0            # … or only the options do

    @property
    def share(self) -> int:
        """Percent of the games that are to be played to an end which are finished."""
        done = self.states[DONE] + self.states[FULL]
        whole = done + sum(self.states[s] for s in OPEN)
        return round(100 * done / whole) if whole else 0


def sums(rows: Iterable[Row], o: Mapping[str, Any]) -> Sums:
    states, pile, left, unknown, guessed = dict.fromkeys(STATES, 0), 0, 0, 0, 0
    for r in rows:
        states[r.state] += 1
        if on_pile(r, o):
            pile, left, unknown, guessed = pile + 1, left + max(0, r.left), unknown + (r.left < 0), guessed + r.guess
    return Sums(states, pile, left, unknown, guessed)


@dataclass(frozen=True)
class Pace:
    minutes: float = 0.0        # really played in a week
    source: str = STEAM


def pace(o: Mapping[str, Any], spans: Iterable[tuple[float, float]], since: float, recent: float, now: float) -> Pace:
    """``spans``: the sessions of the diary, ``since``: its beginning, ``recent``: minutes really played in the last two weeks, by Steam."""
    if o["pile_pace"]:
        return Pace(o["pile_pace"] * 60.0, OWN)
    days = min(o["pile_pace_days"], (now - since) / DAY) if since else 0.0
    if days < min(14, o["pile_pace_days"]):     # the diary is too young: Steam knows two weeks, on every device
        return Pace(recent / 2, STEAM)
    spans = list(spans)

    def played(begin: float) -> float:
        return sum(max(0.0, min(b, now) - max(a, begin)) for a, b in spans) / 60
    # what Steam knows of the last two weeks and the diary does not was played on another device
    elsewhere = max(0.0, recent - played(now - 14 * DAY))
    return Pace(played(now - days * DAY) / days * 7 + elsewhere / 2, DIARY)


def finish(left: int, p: Pace) -> Optional[float]:
    """Seconds until everything is played at this pace; ``None`` = that never happens."""
    return left / p.minutes * 7 * DAY if p.minutes >= 1 else None


def today(now: float) -> _dt.date:
    return day_of(now, 0)


# -- how it develops ----------------------------------------------------------------------------------------------
def note(s: Sums) -> list[int]:
    """What is written down for one day. Without the options about what is on the pile, so another choice also counts for the past."""
    return [*(s.states[x] for x in COUNTED), s.left]


def games_of(day: Iterable[int], o: Mapping[str, Any]) -> int:
    new, going, stalled, *_ = day
    return new + stalled + (going if o["pile_going"] else 0)


def trend(days: Mapping[str, list[int]], o: Mapping[str, Any], day: _dt.date, back: int = 30) -> Optional[tuple[_dt.date, int]]:
    """``(since, games more than then)``: against the first note within the last ``back`` days, ``None`` = there is no older one."""
    known = sorted(d for k in days if (d := _dt.date.fromisoformat(k)) >= day - _dt.timedelta(days=back) and d <= day)
    if len(known) < 2:
        return None
    return known[0], games_of(days[known[-1].isoformat()], o) - games_of(days[known[0].isoformat()], o)


def bars(days: Mapping[str, list[int]], o: Mapping[str, Any], end: _dt.date) -> tuple[list[tuple[_dt.date, int]], str]:
    """Games on the pile for the chart. A day without a note looks like the one before; long spans show the end of each week or month."""
    known = {d: games_of(v, o) for k, v in days.items() if (d := _dt.date.fromisoformat(k)) <= end}
    if len(known) < 2:
        return [], "day"
    first = min(known)
    span = (end - first).days + 1
    group = "day" if span <= 62 else "week" if span <= 400 else "month"
    out: dict[_dt.date, int] = {}
    value = known[first]
    for i in range(span):
        day = first + _dt.timedelta(days=i)
        value = known.get(day, value)
        out[day - _dt.timedelta(days=day.weekday()) if group == "week" else day.replace(day=1) if group == "month" else day] = value
    return sorted(out.items()), group


def news(rows: Iterable[Row], known: Optional[Collection[int]], now: float) -> tuple[list[Row], list[int]]:
    """The games finished since the last look, and all that are finished now. The first look says nothing, a mark by hand is no news,
    and neither is a game nobody has played for a week: there only the playthrough time or an option has changed."""
    done = [r for r in rows if r.state in (DONE, FULL)]
    return [r for r in done if not r.by_hand and r.appid not in known and (r.fact.lately or now - r.fact.last < 7 * DAY)] if known is not None else [], sorted({*(known or ()), *(r.appid for r in done)})
