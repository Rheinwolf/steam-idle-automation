"""Achievement sets: how far each one is, and how far each one should go (v4.9.7).

A game can sort its achievements into sets: one per update, per DLC, per class. Steam's public list
(:func:`dlc_sets.fetch_list`) says which achievement is in which set. This module turns that into rows with a bar, and
keeps a goal for every set: "50%", or a plain number of achievements. 100 % is the default, 0 % leaves a set alone.

* **by hand** the page "Sets" of a game shows the rows and unlocks a set up to its goal.
* **in the run** the worker gets the goals on its command line, leaves out what lies beyond them, and the game is
  checked off once every set is where it should be (:mod:`dlc_sets` keeps that verdict).

A goal counts what this account can reach: protected achievements and those of a missing DLC or an archived set are not
part of it. If Steam's list cannot be read, a game with goals waits instead of unlocking too much: an achievement too
many cannot be taken back without a trace, one too few can.
"""
from __future__ import annotations

import math
import random
import re
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import safe_store

FILE_NAME = "ach_sets.json"
VERSION = 1
LINE = "ACH_SETS "                   # the worker's line for the achievement view, followed by JSON
FULL = "100%"
PICKS = ("common", "rare", "order", "random")            # which achievements a goal below 100 % takes first
SORTS = ("steam", "name", "least", "most", "size")
SHOWS = ("all", "open", "done", "closed")
QUICK = ("0%", "25%", "50%", "75%", FULL)
MISSING, ARCHIVED = "dlc", "archived"                    # why an achievement or a set is out of reach

DEFAULTS: dict[str, Any] = {
    "achs_on": True,                 # the page "Sets" of a game
    "achs_run": True,                # the automatic run keeps to the goals
    "achs_goal": 100,                # percent, for sets without a goal of their own
    "achs_goal_dlc": 100,            # the same for sets of a DLC
    "achs_pick": "common",
    "achs_sort": "steam",
    "achs_show": "all",
    "achs_single": True,             # also for games with a single set
    "achs_column": True,             # column "Set" in the list of achievements
    "achs_english": False,           # names of the sets in English instead of the language of the program
}
_CHOICES = {"achs_pick": PICKS, "achs_sort": SORTS, "achs_show": SHOWS}
_GOAL = re.compile(r"(\d{1,6})\s*([%٪％]?)")


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        elif key in _CHOICES:
            value = value if value in _CHOICES[key] else default
        else:
            try:
                value = max(0, min(100, int(float(value))))
            except (TypeError, ValueError, OverflowError):
                value = default
        out[key] = value
    return out


# -- goals -------------------------------------------------------------------------------------
def parse_goal(text: Any) -> Optional[str]:
    """"50 %" -> "50%", "12" -> "12"; ``None`` = not a goal."""
    found = _GOAL.fullmatch(str(text).strip())
    if found is None:
        return None
    number = int(found.group(1))
    return (f"{number}%" if number <= 100 else None) if found.group(2) else str(number)


def target(goal: str, reachable: int) -> int:
    """How many achievements that is, out of the ones within reach."""
    number = int(goal.rstrip("%"))
    return min(reachable, math.ceil(reachable * number / 100) if goal.endswith("%") else number)


@dataclass(frozen=True)
class Goals:
    base: str = FULL
    dlc: str = FULL
    pick: str = "common"
    own: Mapping[int, str] = field(default_factory=dict)

    def of(self, group: "Group") -> str:
        return self.own.get(group.id) or (self.dlc if group.dlc else self.base)

    def encode(self) -> str:
        """For the worker's command line; "" = everything, so it need not even look."""
        own = {k: v for k, v in sorted(self.own.items())}
        if self.base == self.dlc == FULL and all(v == FULL for v in own.values()):
            return ""
        return ";".join([f"pick={self.pick}", f"base={self.base}", f"dlc={self.dlc}",
                         *(f"{k}={v}" for k, v in own.items())])


def decode_goals(text: str) -> Goals:
    """The other way round; raises ``ValueError`` for anything that :meth:`Goals.encode` does not write."""
    pick, named, own = "common", {"base": FULL, "dlc": FULL}, {}
    for part in filter(None, text.split(";")):
        key, _, value = part.partition("=")
        if key == "pick" and value in PICKS:
            pick = value
            continue
        goal = parse_goal(value)
        if goal is None or not (key in named or key.isdigit()):
            raise ValueError(f"not a goal: {part!r}")
        if key in named:
            named[key] = goal
        else:
            own[int(key)] = goal
    return Goals(named["base"], named["dlc"], pick, own)


# -- Steam's list ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Group:
    id: int
    name: str = ""
    dlc: int = 0
    archived: bool = False
    order: int = 0


@dataclass(frozen=True)
class Book:
    """The sets of one game and who belongs to which."""
    groups: Mapping[int, Group] = field(default_factory=dict)
    member: Mapping[str, int] = field(default_factory=dict)
    rates: Mapping[str, float] = field(default_factory=dict)

    def group_of(self, name: str) -> Group:
        """Achievements Steam's list does not name belong to the game itself."""
        return self.groups.get(self.member.get(name, 0)) or Group(0)


def parse(payload: Any) -> Book:
    answer = payload.get("response") if isinstance(payload, Mapping) else None
    answer = answer if isinstance(answer, Mapping) else {}
    groups: dict[int, Group] = {}
    for g in answer.get("groups") or ():
        try:
            found = Group(int(g["groupid"]), str(g.get("localized_name") or ""), max(0, int(g.get("dlcappid") or 0)),
                          g.get("archived") is True, int(g.get("order") or 0))
        except (KeyError, TypeError, ValueError, AttributeError):
            continue
        groups[found.id] = found
    member: dict[str, int] = {}
    rates: dict[str, float] = {}
    for a in answer.get("achievements") or ():
        try:
            name, group = str(a["internal_name"]), int(a.get("groupid") or 0)
        except (KeyError, TypeError, ValueError, AttributeError):
            continue
        member[name] = group if group in groups else 0
        try:
            rates[name] = float(a.get("player_percent_unlocked"))
        except (TypeError, ValueError):
            pass
    return Book(groups, member, rates)


def describe(book: Book, shut: Mapping[str, int]) -> dict[str, Any]:
    """What the worker tells the achievement view; ``shut``: achievement -> missing DLC, 0 = archived."""
    lacking = {dlc for dlc in shut.values() if dlc}
    used = set(book.member.values())
    return {"sets": [{"id": g.id, "name": g.name, "dlc": g.dlc, "archived": g.archived, "order": g.order,
                      "missing": g.dlc in lacking} for g in book.groups.values() if g.id in used]}


def _in_order(names: list[str], pick: str, rates: Mapping[str, float], rng: Optional[random.Random]) -> list[str]:
    if pick == "random":
        out = list(names)
        (rng or random).shuffle(out)
        return out
    if pick == "rare":
        return sorted(names, key=lambda n: rates.get(n, 101.0))
    if pick == "common":
        return sorted(names, key=lambda n: -rates.get(n, -1.0))
    return list(names)


def within(states: Mapping[str, bool], closed: Iterable[str], group_of: Callable[[str], Group], goals: Goals,
           rates: Mapping[str, float], rng: Optional[random.Random] = None) -> tuple[list[str], list[str]]:
    """Locked achievements ``(up to the goal, beyond it)``. ``closed``: out of reach, they count for nothing."""
    shut = set(closed)
    sets: dict[int, list[str]] = {}
    groups: dict[int, Group] = {}
    for name in states:
        if name in shut:
            continue
        group = group_of(name)
        groups[group.id] = group
        sets.setdefault(group.id, []).append(name)
    take: list[str] = []
    leave: list[str] = []
    for number, names in sets.items():
        locked = [n for n in names if not states[n]]
        room = max(0, target(goals.of(groups[number]), len(names)) - (len(names) - len(locked)))
        ordered = _in_order(locked, goals.pick, rates, rng)
        take += ordered[:room]
        leave += ordered[room:]
    return take, leave


# -- rows of the page "Sets" -------------------------------------------------------------------
@dataclass(frozen=True)
class SetRow:
    group: Group
    missing: bool                # the DLC is not on the account
    got: int
    total: int                   # within reach, or everything if nothing is
    out: int                     # locked and out of reach
    goal: str
    own: bool                    # the goal was set for this very set
    want: int

    @property
    def id(self) -> int:
        return self.group.id

    @property
    def closed(self) -> bool:
        """Nothing in here can be unlocked any more on this account."""
        return self.out > 0 and self.missing or self.group.archived

    @property
    def fraction(self) -> float:
        return self.got / self.total if self.total else 0.0

    @property
    def left(self) -> int:
        return 0 if self.closed else max(0, self.want - self.got)

    @property
    def state(self) -> str:
        """closed | full | reached | skipped | open"""
        if self.closed and self.got < self.total:
            return "closed"
        if self.got >= self.total:
            return "full"
        if self.left:
            return "open"
        return "reached" if self.want else "skipped"


def rows(achievements: Iterable[Any], groups: Mapping[int, Group], missing: Iterable[int], goals: Goals) -> list[SetRow]:
    """``achievements``: rows with ``set``, ``achieved``, ``protected`` and ``closed`` (achievement_view)."""
    members: dict[int, list[Any]] = {}
    for a in achievements:
        members.setdefault(a.set if a.set in groups else 0, []).append(a)
    lacking = set(missing)
    out = []
    for number, inside in members.items():
        group = groups.get(number) or Group(number)
        got = sum(1 for a in inside if a.achieved)
        reach = sum(1 for a in inside if a.achieved or not (a.closed or a.protected))
        goal, absent = goals.of(group), bool(group.dlc and group.dlc in lacking)
        total = len(inside) if absent or group.archived or not reach else reach
        out.append(SetRow(group, absent, got, total, len(inside) - reach, goal, number in goals.own, target(goal, reach)))
    return out


def shown(found: Iterable[SetRow], show: str, sort: str, name: Callable[[SetRow], str]) -> list[SetRow]:
    """The rows for the list, filtered and in the wanted order."""
    keep = {"open": ("open",), "done": ("full", "reached", "skipped"), "closed": ("closed",)}.get(show)
    keys = {"name": lambda r: name(r).casefold(), "least": lambda r: r.fraction, "most": lambda r: -r.fraction,
            "size": lambda r: -r.total}
    return sorted((r for r in found if keep is None or r.state in keep),
                  key=lambda r: (*((keys[sort](r),) if sort in keys else ()), r.group.order, r.id))


# -- the goals of this account -----------------------------------------------------------------
@dataclass
class _State:
    folder: Optional[Path] = None
    account: str = ""
    goals: dict[int, dict[int, str]] = field(default_factory=dict)


_lock = threading.RLock()
_now = _State()


def _read(path: Path) -> dict[str, dict[int, dict[int, str]]]:
    raw = safe_store.read_json(path, None, expect=dict) or {}
    accounts = raw.get("accounts") if raw.get("version") == VERSION else None
    out: dict[str, dict[int, dict[int, str]]] = {}
    for account, games in accounts.items() if isinstance(accounts, dict) else ():
        for appid, sets in games.items() if isinstance(games, dict) else ():
            for number, value in sets.items() if isinstance(sets, dict) else ():
                goal = parse_goal(value)
                if goal is not None and str(appid).isdigit() and str(number).isdigit():
                    out.setdefault(str(account), {}).setdefault(int(appid), {})[int(number)] = goal
    return out


def set_library(folder: Optional[Path], account: str) -> None:
    """Which account it is; called with every library load."""
    with _lock:
        folder = Path(folder) if folder is not None else None
        if (folder, account) != (_now.folder, _now.account):
            _now.goals = _read(folder / FILE_NAME).get(account, {}) if folder is not None else {}
            _now.folder, _now.account = folder, account


def reset() -> None:
    """Forget everything in memory (tests)."""
    global _now
    with _lock:
        _now = _State()


def own_goals(appid: int) -> dict[int, str]:
    with _lock:
        return dict(_now.goals.get(appid, {}))


def set_goals(appid: int, sets: Iterable[int], goal: Optional[str]) -> None:
    """A goal for these sets of a game; ``None`` = the default counts again. Raises ``OSError`` if it cannot be kept."""
    with _lock:
        before = _now.goals.get(appid, {})
        wanted = set(sets)
        mine = {k: v for k, v in before.items() if k not in wanted}
        if goal is not None:
            mine.update(dict.fromkeys(wanted, goal))
        if mine == before:
            return
        goals = {**_now.goals, appid: mine}
        if not mine:
            del goals[appid]
        if _now.folder is not None:
            path = _now.folder / FILE_NAME
            accounts = {**_read(path), _now.account: goals}
            safe_store.atomic_write_json(path, {"version": VERSION, "accounts": {
                a: {str(g): {str(k): v for k, v in sorted(s.items())} for g, s in sorted(games.items())}
                for a, games in sorted(accounts.items()) if games}}, keep_backup=False)
        _now.goals = goals


def goals_for(settings: Any, appid: int) -> Goals:
    opts = options_from(settings)
    return Goals(f"{opts['achs_goal']}%", f"{opts['achs_goal_dlc']}%", opts["achs_pick"], own_goals(appid))


def worker_goals(settings: Any, appid: int) -> str:
    """The value of ``--set-goals`` for a run; "" = unlock everything."""
    return goals_for(settings, appid).encode() if options_from(settings)["achs_run"] else ""


def sign(settings: Any) -> str:
    """Changes when an option changes what counts as "goal reached" in the run."""
    opts = options_from(settings)
    return f"{opts['achs_run']}|{opts['achs_goal']}|{opts['achs_goal_dlc']}"
