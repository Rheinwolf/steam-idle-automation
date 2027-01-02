"""A small party when the total playtime reaches a goal (v3.0.7): the rules and the file, no window code.

* **Total** – the one of the rank hunter (:mod:`rank_hunter`); nothing is counted a second time.
* **Goals** – a line of their own (``party_goals``), those of the countdown, or both.
* **Once** – every goal that is behind stands in ``milestones.json``, per Steam account and before anything is said.
  A restart, another filter or a total that falls and climbs again therefore never celebrates twice.
* **Quiet** – goals that were behind before the program looked for the first time are only written down. If the hourly
  samples show that one was passed in the last days (``party_late_days``), its party is made up for.
* **Real** – a total that jumps because the library was read differently is not playtime and is no reason to celebrate.
"""
from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

from . import rank_hunter as rh, safe_store

FILE = "milestones.json"

SOURCES = ("own", "countdown", "both")
SHOWS = ("note", "open", "off")
FORMS = {"wide": (1920, 1080), "square": (1080, 1080), "story": (1080, 1920)}
LOOKS = ("auto", "dark", "light")
DEFAULTS: dict = {
    "party_on": True,
    "party_goals": "20000",         # written like rank_goals: "20k; Halfway = 50000"
    "party_source": "own",          # own | countdown (goals of the rank hunter) | both
    "party_view": "all",            # which total counts, see rank_hunter.VIEWS
    "party_late_days": 7,           # a goal passed this many days before the first look is still celebrated, 0 = never
    "party_show": "note",           # note = a line with a button | open = the picture at once while the window is in front | off
    "party_animate": True,          # a little confetti in the window
    "party_wait_play": True,        # not while the person plays
    "party_quiet": True,            # not at night
    "party_quiet_from": 22,
    "party_quiet_to": 8,
    "party_phone": True,
    "party_humor": True,            # one dry sentence below the number
    "party_pic_form": "wide",
    "party_pic_look": "auto",       # auto = as the window
    "party_pic_name": "",           # a name on the picture, "" = none
    "party_pic_date": True,
    "party_pic_days": True,         # the hours once more in days
    "party_pic_games": True,
}
CHOICES = {"party_source": SOURCES, "party_view": rh.VIEWS, "party_show": SHOWS, "party_pic_form": tuple(FORMS),
           "party_pic_look": LOOKS}
LIMITS = {"party_late_days": (0, 60), "party_quiet_from": (0, 23), "party_quiet_to": (0, 23)}
NAME_MAX = 40

SAVE_SECONDS = 3600.0           # the total alone is written down this often; an old one does no harm
SLACK = {"all": 100.0}          # hours another device may hand in at once
LOOK_MIN, LOOK_MAX = 5.0, 300.0


def normalize_options(values: Mapping) -> dict:
    """Every option with a valid value; broken ones fall back to the default."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in CHOICES:
            out[key] = raw if raw in CHOICES[key] else default
        elif isinstance(default, str):
            out[key] = raw.strip() if isinstance(raw, str) else default
        else:
            try:
                number = default if isinstance(raw, bool) else int(float(raw))
            except (TypeError, ValueError, OverflowError):
                number = default
            low, high = LIMITS[key]
            out[key] = max(low, min(number, high))
    out["party_pic_name"] = " ".join(out["party_pic_name"].split())[:NAME_MAX]
    return out


def options_from(settings: object) -> dict:
    if isinstance(settings, Mapping):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


def goals(total: float, opts: Mapping, rank: Mapping) -> list[rh.Goal]:
    """What is celebrated, nearest to zero first; two goals with the same hours are one, and a name wins."""
    found: list[rh.Goal] = []
    if opts["party_source"] != "countdown":
        found += rh.parse_goals(opts["party_goals"])
    if opts["party_source"] != "own":
        found += rh.goals_for(total, rank)
        if rank["rank_far_goal"] > 0:
            found.append(rh.Goal(float(rank["rank_far_goal"])))
    each: dict[float, rh.Goal] = {}
    for goal in found:
        if goal.hours not in each or goal.name and not each[goal.hours].name:
            each[goal.hours] = goal
    return [each[hours] for hours in sorted(each)]


def basis(opts: Mapping, rank: Mapping, keyed: bool) -> str:
    """What the total is made of. Another basis is another number: it starts over without a party."""
    return "|".join((opts["party_view"], *(str(int(bool(x))) for x in (
        rank["rank_count_free"], rank["rank_count_apps"], rank["rank_count_tools"], rank["rank_count_family"], rank["rank_paid_unsold"], keyed))))


def quiet_at(opts: Mapping, hour: int) -> bool:
    start, end = opts["party_quiet_from"], opts["party_quiet_to"]
    if not opts["party_quiet"] or start == end:
        return False
    return start <= hour < end if start < end else hour >= start or hour < end


def real(gain: float, seconds: float, view: str) -> bool:
    """Can that many hours have been played in this time?"""
    return gain <= max(0.0, seconds) / 3600 * rh.MOST_PER_HOUR + SLACK.get(view, rh.SLACK_HOURS)


def passed_at(samples: Sequence[tuple[float, float]], hours: float) -> float:
    """When the hourly samples went past ``hours``, 0 = they do not show it."""
    rows = sorted(samples)
    for (t0, h0), (t1, h1) in zip(rows, rows[1:]):
        if h0 < hours <= h1:
            if h1 - h0 > (t1 - t0) / 3600 * rh.MOST_PER_HOUR + rh.SLACK_HOURS:
                return 0.0          # the library was read differently
            return t0 + (t1 - t0) * (hours - h0) / (h1 - h0)
    return 0.0


def next_look(total: float, running: int, ahead: Iterable[rh.Goal]) -> float:
    """Seconds until the total is worth another look: often just before a goal, rarely otherwise."""
    missing = min((g.hours - total for g in ahead if g.hours > total), default=None)
    if missing is None or running <= 0:
        return LOOK_MAX
    return max(LOOK_MIN, min(LOOK_MAX, missing / running * 3600))


@dataclass
class Reached:
    """One goal that is behind."""
    hours: float
    name: str = ""
    at: float = 0.0             # 0 = nobody knows: it was before the first look
    total: float = 0.0          # the total at that moment, 0 = not known
    games: int = 0              # games with playtime at that moment
    view: str = "all"
    told: bool = True

    @property
    def days(self) -> float:
        return self.hours / 24

    def to_dict(self) -> dict:
        return {"hours": self.hours, "name": self.name, "at": int(self.at), "total": round(self.total, 2),
                "games": self.games, "view": self.view, "told": self.told}


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e12 else 0.0


def _reached(raw: Any) -> Optional[Reached]:
    if not isinstance(raw, dict) or _number(raw.get("hours")) <= 0:
        return None
    view = raw.get("view")
    return Reached(_number(raw["hours"]), str(raw.get("name") or ""), _number(raw.get("at")), _number(raw.get("total")),
                   int(_number(raw.get("games"))), view if view in rh.VIEWS else "all", raw.get("told") is not False)


@dataclass
class Book:
    """What is known about one Steam account."""
    basis: str = ""
    high: float = 0.0           # the highest total so far
    at: float = 0.0             # when it was seen
    reached: dict[str, Reached] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, raw: Any) -> "Book":
        raw = raw if isinstance(raw, dict) else {}
        rows = raw.get("reached") if isinstance(raw.get("reached"), dict) else {}
        found = {str(key): _reached(row) for key, row in rows.items()}
        return cls(str(raw.get("basis") or ""), _number(raw.get("high")), _number(raw.get("at")),
                   {key: row for key, row in found.items() if row is not None})

    def to_dict(self) -> dict:
        return {"basis": self.basis, "high": round(self.high, 2), "at": int(self.at),
                "reached": {key: row.to_dict() for key, row in sorted(self.reached.items(), key=lambda x: x[1].hours)}}

    @property
    def rows(self) -> list[Reached]:
        """Every goal that is behind, the biggest first."""
        return sorted(self.reached.values(), key=lambda r: -r.hours)

    @property
    def waiting(self) -> list[Reached]:
        return [r for r in self.rows if not r.told]

    def look(self, total: float, games: int, wanted: Iterable[rh.Goal], opts: Mapping, made_of: str,
             samples: Sequence[tuple[float, float]], now: float) -> bool:
        """Compare with the goals. ``True``: a goal is newly behind and the book has to be saved."""
        view = opts["party_view"]
        known = self.basis == made_of and self.high > 0 and real(total - self.high, now - self.at, view)
        new = False
        for goal in wanted:
            key = str(int(goal.hours))
            if goal.hours > total or key in self.reached:
                continue
            fresh = known and self.high < goal.hours
            at = passed_at(samples, goal.hours)
            if fresh and (not at or at < self.at):
                at = now            # the samples are an hour apart, this look is closer
            late = at > 0 and now - at <= opts["party_late_days"] * 86400
            self.reached[key] = Reached(goal.hours, goal.name, at, total if fresh else 0.0, games if fresh or late else 0, view,
                                        told=not (opts["party_on"] and (fresh or late)))
            new = True
        if not self.basis == made_of:
            self.basis, self.high, self.at = made_of, total, now
        elif total >= self.high:
            self.high, self.at = total, now
        return new

    def take(self) -> Optional[Reached]:
        """The goal to celebrate now, the biggest of those that wait. All of them count as told."""
        waiting = self.waiting
        for row in waiting:
            row.told = True
        return waiting[0] if waiting else None


def load(path: Path) -> dict[str, Book]:
    raw = safe_store.read_json(path, {}, expect=dict)
    return {str(key): Book.from_dict(row) for key, row in (raw if isinstance(raw, dict) else {}).items()}


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, {key: book.to_dict() for key, book in books.items()})


def allowed(opts: Mapping, playing: bool, now: float) -> bool:
    """May the party begin now? Otherwise it waits."""
    return not (opts["party_wait_play"] and playing) and not quiet_at(opts, _dt.datetime.fromtimestamp(now).hour)


def merge(theirs: Any, ours: Any, newer: bool) -> dict:
    """Two folders become one: a goal that was celebrated in either of them stays celebrated."""
    a, b = ({str(k): Book.from_dict(v) for k, v in side.items()} if isinstance(side, dict) else {} for side in (theirs, ours))
    out = {}
    for account in {**a, **b}:
        first, second = a.get(account), b.get(account)
        if first is None or second is None:
            out[account] = (first or second).to_dict()
            continue
        head, other = (second, first) if newer else (first, second)
        for key, row in other.reached.items():
            have = head.reached.setdefault(key, row)
            have.told = have.told or row.told
            if row.at and (not have.at or row.at < have.at):
                have.at, have.total, have.games = row.at, row.total, row.games
        out[account] = head.to_dict()
    return out
