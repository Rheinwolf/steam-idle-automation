"""Makes room on full drives (v3.4.0): which installed games could go, and when a drive is nearly full – the rules, no window in here.

Every game is judged by its size and by when somebody really played it: Steam notes a game this program has idled as played,
so those runs (:mod:`play_history`) are taken off first. The suggestions stop as soon as the wanted room is reached, and what
Steam forgot (:class:`storage.Leftover`) counts first, since nobody misses it.

This module only suggests. Games are uninstalled by Steam and its own question, never by this program.
"""
from __future__ import annotations

import os
import shutil
from dataclasses import dataclass, replace
from pathlib import Path
from types import MappingProxyType
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import safe_store
from .game_dice import FORTNIGHT, IDLE_EDGE, PLAYED_LATELY, _overlap
from .library import SYSTEM_APPIDS, SYSTEM_NAME, Game
from .play_history import History, idled, idled_minutes
from .storage import InstalledApp, StorageReport

GB, PERCENT = MODES = ("gb", "percent")
MIX, OLD, SIZE, HOURS = ORDERS = ("mix", "old", "size", "hours")
CHOICES = {"room_mode": (MODES, GB), "room_order": (ORDERS, MIX)}
SWITCHES = {"room_on": False, "room_real": True, "room_leftovers": True, "room_desktop": True, "room_phone": True}
# key: (default, least, most)
LIMITS = {"room_gb": (50, 1, 100_000), "room_percent": (10, 1, 90), "room_goal": (100, 1, 100_000), "room_every": (60, 5, 1440), "room_again": (7, 0, 365),
          "room_rest": (90, 0, 3650), "room_fresh": (14, 0, 365), "room_hours": (0, 0, 100_000), "room_min_mb": (1000, 0, 1_000_000)}
FILE_NAME = "room_guard.json"
MEGA, GIGA, DAY = 1024 ** 2, 1024 ** 3, 86400
NEVER_DAYS = 1095               # a game nobody played counts as if it lay there for three years; older ones do not count more
UNKNOWN_DAYS = 365              # played, but the idling after it hides when: it may well have been later than "never"
CALM = 1.1                      # a drive is fine again once it has a tenth more than the limit, so the message does not come and go
MOST = 0.9                      # of a small drive no more than this is asked for

# why a game is not suggested
TOOL, RUNNING, UPDATING, NEVER, RECENT, FRESH, MANY, SMALL = KEEPS = ("tool", "running", "updating", "never", "recent", "fresh", "hours", "small")


def options_from(source: Any) -> dict[str, Any]:
    """All ``room_*`` settings, checked. ``source`` = Settings or a dict."""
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
    games = get("room_never", [])
    out["room_never"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    skip = get("room_skip", "")
    out["room_skip"] = skip.strip() if isinstance(skip, str) else ""
    return out


# -- the drives ------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Place:
    """One drive with Steam libraries on it."""
    path: str                   # where it is mounted: "D:\\" or "/media/games"
    label: str                  # short and without a user's name in it
    total: int = 0
    free: int = 0
    libraries: tuple[str, ...] = ()


def mount_of(path: Path) -> Path:
    """The folder where the drive of ``path`` begins."""
    here = Path(os.path.realpath(path))
    while here != here.parent and not os.path.ismount(here):
        here = here.parent
    return here


def _label(mount: Path) -> str:
    drive = os.path.splitdrive(str(mount))[0]
    return drive if drive and mount == mount.parent else mount.name or str(mount)


def places(libraries: Iterable[Path], usage: Callable[[Path], tuple[int, int, int]] = shutil.disk_usage,
           mount: Callable[[Path], Path] = mount_of) -> tuple[Place, ...]:
    """The drives of these libraries. Two libraries on one drive share its room; a drive that does not answer is left out."""
    found: dict[str, Place] = {}
    names: set[str] = set()
    for library in libraries:
        try:
            at = mount(library)
            if str(at) not in found:
                total, _used, free = usage(library)
                label = base = _label(at)
                n = 2
                while label in names:
                    label, n = f"{base} ({n})", n + 1
                names.add(label)
                found[str(at)] = Place(str(at), label, int(total), int(free))
        except OSError:
            continue
        found[str(at)] = replace(found[str(at)], libraries=(*found[str(at)].libraries, str(library)))
    return tuple(found.values())


def skipped(place: Place, o: Mapping[str, Any]) -> bool:
    """Is this drive on the list of those nobody wants to hear about?"""
    def plain(text: str) -> str:
        return os.path.normcase(text.strip().rstrip("\\/")) or text.strip()
    words = {plain(x) for x in str(o["room_skip"]).replace("\n", ";").split(";") if x.strip()}
    return bool(words & {plain(place.path), plain(place.label), *map(plain, place.libraries)})


def limit_of(place: Place, o: Mapping[str, Any]) -> int:
    """Less free than this is too little."""
    return round(place.total * o["room_percent"] / 100) if o["room_mode"] == PERCENT else min(o["room_gb"] * GIGA, round(place.total * MOST))


def is_low(place: Place, o: Mapping[str, Any]) -> bool:
    return place.total > 0 and place.free < limit_of(place, o)


def goal_of(place: Place, o: Mapping[str, Any]) -> int:
    """So much should be free in the end; never less than what the warning wants."""
    return min(max(o["room_goal"] * GIGA, limit_of(place, o)), round(place.total * MOST))


# -- the games ---------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Item:
    """One installed game, with what is really known about it."""
    appid: int
    name: str
    size: int
    drive: str                          # Place.path
    path: str                           # its folder
    played: int = 0                     # really played last, 0 = not known
    minutes: Optional[int] = None       # really played in all, None = not known
    lately: bool = False                # really played within the last two weeks, maybe on another device
    idled: bool = False                 # this program has idled it, Steam's own date says nothing
    updated: int = 0
    updating: bool = False
    running: bool = False
    keep: str = ""                      # why it is not suggested (KEEPS)
    pick: bool = False                  # it is one of those that make the room
    library: str = ""                   # the Steam library it is in

    @property
    def key(self) -> tuple[str, int]:
        return self.path, self.appid


def item_of(app: InstalledApp, drive: str, game: Optional[Game], played: int, history: Optional[History], running: bool, now: float, seen: int = 0) -> Item:
    """``history`` None = believe Steam. ``played``: Steam's date for this account, beside the one of the installation.
    ``seen``: when the diary saw it being played last; Steam only keeps the last date, and that may be the idling after it."""
    spans = idled(history, app.appid)
    dates = [d for d in (app.last_played, played) if 86400 < d <= now + DAY]
    real = [d for d in dates if not any(a - IDLE_EDGE <= d <= b + IDLE_EDGE for a, b in spans)]
    if DAY < seen <= now + DAY:
        real.append(seen)
    minutes = recent = None
    if game is not None:
        minutes = game.playtime_minutes - idled_minutes(game.playtime_minutes, spans)
        recent = game.recent_minutes - _overlap(spans, now - FORTNIGHT, now) / 60
    return Item(app.appid, app.name, max(0, app.size), drive, str(app.path), max(real, default=0), minutes, recent is not None and recent >= PLAYED_LATELY,
                bool(dates) and not real, app.last_updated, app.updating, running, library=str(app.library))


def why_keep(g: Item, o: Mapping[str, Any], now: float) -> str:
    """"" = this game may be suggested."""
    if g.appid in SYSTEM_APPIDS or SYSTEM_NAME.search(g.name):
        return TOOL
    if g.running:
        return RUNNING
    if g.updating:
        return UPDATING
    if g.appid in o["room_never"]:
        return NEVER
    if o["room_rest"] and (g.lately or g.played and now - g.played < o["room_rest"] * DAY):
        return RECENT
    if o["room_fresh"] and not g.played and g.updated and now - g.updated < o["room_fresh"] * DAY:
        return FRESH                    # just installed and not tried yet
    if o["room_hours"] and (g.minutes or 0) >= o["room_hours"] * 60:
        return MANY
    return SMALL if g.size < max(1, o["room_min_mb"] * MEGA) else ""


def rest_days(g: Item, now: float) -> float:
    """For so long nobody has played it."""
    if g.lately:
        return 0.0
    if g.played:
        return min(NEVER_DAYS, max(0.0, now - g.played) / DAY)
    return float(UNKNOWN_DAYS if g.idled and g.minutes else NEVER_DAYS)


def rank(g: Item, order: str, now: float) -> tuple[float, ...]:
    """The smallest goes first."""
    days = rest_days(g, now)
    if order == OLD:
        return -days, -g.size
    if order == SIZE:
        return -g.size, -days
    if order == HOURS:
        return float("inf") if g.minutes is None else g.minutes, -g.size
    return -(days + 1) * g.size, -g.size


@dataclass(frozen=True)
class Plan:
    """One drive and what would make room on it."""
    place: Place
    items: tuple[Item, ...] = ()        # suggestions first and in their order, then what stays
    left: int = 0                       # bytes Steam forgot there
    low: bool = False
    skip: bool = False
    goal: int = 0
    need: int = 0                       # bytes missing to the goal

    @property
    def picks(self) -> tuple[Item, ...]:
        return tuple(g for g in self.items if g.pick)

    @property
    def gain(self) -> int:
        """What the suggested games free."""
        return sum(g.size for g in self.picks)

    @property
    def enough(self) -> bool:
        return self.gain + self.left >= self.need


def choose(games: list[Item], need: int) -> set[tuple[str, int]]:
    """As few of the best as reach ``need``; whoever turns out to be unnecessary is let off, the worst choice first."""
    taken, total = [], 0
    for g in games:
        if total >= need:
            break
        taken.append(g)
        total += g.size
    for g in reversed(taken[:]):
        if total - g.size >= need:
            taken.remove(g)
            total -= g.size
    return {g.key for g in taken}


def plan(place: Place, items: Iterable[Item], left: int, o: Mapping[str, Any], now: float) -> Plan:
    games = [replace(g, keep=why_keep(g, o, now), pick=False) for g in items if g.drive == place.path]
    goal = goal_of(place, o)
    need = max(0, goal - place.free)
    could = sorted((g for g in games if not g.keep), key=lambda g: (*rank(g, o["room_order"], now), g.name.casefold()))
    picks = choose(could, need - (left if o["room_leftovers"] else 0))
    rest = sorted((g for g in games if g.keep), key=lambda g: (-g.size, g.name.casefold()))
    rows = [replace(g, pick=g.key in picks) for g in could]
    return Plan(place, (*(g for g in rows if g.pick), *(g for g in rows if not g.pick), *rest), left if o["room_leftovers"] else 0,
                is_low(place, o), skipped(place, o), goal, need)


def read(report: StorageReport, found: Iterable[Place], games: Iterable[Game], played: Mapping[int, int], history: Optional[History],
         running: Collection[int], now: float, seen: Mapping[int, int] = MappingProxyType({})) -> tuple[tuple[Item, ...], dict[str, int]]:
    """The games, and the bytes of the leftovers per drive."""
    drive = {library: p.path for p in found for library in p.libraries}
    own = {g.appid: g for g in games}
    items = tuple(item_of(a, drive[str(a.library)], own.get(a.appid), played.get(a.appid, 0), history, a.appid in running, now, seen.get(a.appid, 0))
                  for a in report.apps if str(a.library) in drive)
    left: dict[str, int] = {}
    for x in report.leftovers:
        if str(x.library) in drive:
            left[drive[str(x.library)]] = left.get(drive[str(x.library)], 0) + x.size
    return items, left


# -- what was said already --------------------------------------------------------------------------------------
def load(path: Path) -> dict[str, float]:
    """Drive -> when somebody was told that it is nearly full."""
    told = safe_store.read_json(path, {}, expect=dict).get("told")
    return {k: float(v) for k, v in told.items() if isinstance(v, (int, float)) and not isinstance(v, bool)} if isinstance(told, dict) else {}


def save(path: Path, told: Mapping[str, float]) -> None:
    safe_store.atomic_write_json(path, {"told": dict(told)}, indent=1)


def due(found: Iterable[Place], told: Mapping[str, float], o: Mapping[str, Any], now: float) -> tuple[list[Place], dict[str, float]]:
    """The drives to speak about now, and the notes without those that are fine again. A drive that is not plugged in keeps its note."""
    news, notes = [], dict(told)
    for p in found:
        if skipped(p, o):
            continue
        if is_low(p, o):
            at = notes.get(p.path)
            if at is None or at > now + DAY or o["room_again"] and now - at >= o["room_again"] * DAY:
                news.append(p)
        elif p.free >= min(limit_of(p, o) * CALM, (limit_of(p, o) + p.total) / 2):
            notes.pop(p.path, None)
    return news, notes
