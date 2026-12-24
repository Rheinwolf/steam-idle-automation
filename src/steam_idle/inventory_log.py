"""What lay in the inventory and when (v4.7.8): a logbook for every single thing, kept in ``steam_cache.db``.

:mod:`price_history` knows what the whole world paid; this knows what *you* had. After every reading of the
inventory a line is added for each thing whose number of pieces or price has changed, so a thing that lies
still costs nothing. A state holds until the next line.

Document ``inventory_log``, map ``items``: ``"SteamID|market key"`` -> name, game, app and the lines as one flat
list ``[time, pieces, price in hundredths or 0, currency, …]``. ``reads`` in the head says for each account when
its inventory was read last, which games were missing then and what was followed.
"""
from __future__ import annotations

import json
import sqlite3
import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import cache_store
from .debug_log import dlog_warn

DOC = "inventory_log"
CACHE_FILE = DOC + ".json"
ITEMS, READS = "items", "reads"
DAY = 86400
SPANS = (3, 7, 14, 30, 90, 180, 365)
OFF, ALL, OWN, LIKE_ALL = "off", "all", "own", ""
KEEPS = (OFF, *map(str, SPANS), ALL, OWN)       # what can be chosen for everything …
ITEM_KEEPS = (LIKE_ALL, *KEEPS[:-1])            # … and for a single thing
STEPS = ("change", "hour", "day")               # how closely prices are followed
EVENTS = ("start", "new", "more", "less", "gone", "price")
WIDTH = 4


@dataclass(frozen=True)
class Point:
    time: int
    count: int
    price: int = 0              # lowest offer in hundredths, 0 = not known
    currency: int = 0


@dataclass(frozen=True)
class Entry:
    key: str                    # market key
    name: str
    game: str = ""
    app: int = 0                # for the picture
    points: tuple[Point, ...] = ()
    start: bool = True          # it was there when the logbook began (or older lines were dropped)

    def at(self, moment: float) -> Optional[Point]:
        """The line that counted at ``moment``; ``None`` before the first one."""
        return next((p for p in reversed(self.points) if p.time <= moment), None)


@dataclass(frozen=True)
class Thing:
    """One thing as the inventory shows it now."""
    name: str
    game: str
    app: int
    count: int
    price: Optional[int] = None


@dataclass(frozen=True)
class Event:
    time: int
    entry: Entry
    what: str
    before: Optional[Point]
    after: Point


@dataclass(frozen=True)
class Rules:
    """How long to keep what. Days, 0 = for good, ``None`` = not at all."""
    everything: Optional[int] = None
    single: Mapping[str, Optional[int]] = field(default_factory=dict)
    counts: bool = True
    prices: bool = True
    step: str = STEPS[0]

    def keep(self, key: str) -> Optional[int]:
        return self.single.get(key, self.everything)

    @property
    def on(self) -> bool:
        return (self.counts or self.prices) and (
            self.everything is not None or any(v is not None for v in self.single.values()))


def days_of(choice: Any, own_days: int = 0) -> Optional[int]:
    if choice == ALL:
        return 0
    if choice == OWN:
        return max(1, own_days)
    return int(choice) if choice in KEEPS and choice != OFF else None


def rules_from(options: Mapping[str, Any]) -> Rules:
    """From the cleaned options of :func:`inventory.options_from`."""
    own = int(options["inventory_log_own_days"])
    return Rules(days_of(options["inventory_log_keep"], own),
                 {k: days_of(v, own) for k, v in options["inventory_log_items"].items()},
                 options["inventory_log_counts"], options["inventory_log_prices"], options["inventory_log_step"])


# -- the lines -------------------------------------------------------------------------------------
def _bucket(moment: float, step: str) -> tuple:
    return tuple(time.localtime(moment))[:4 if step == "hour" else 3]


def add(points: tuple[Point, ...], new: Point, rules: Rules) -> tuple[Point, ...]:
    """``points`` with the new state, unchanged when nothing happened."""
    last = points[-1] if points else None
    if last is None:
        return (new if rules.prices else Point(new.time, new.count),)
    if not rules.counts and new.count and last.count:
        new = Point(new.time, last.count, new.price, new.currency)
    if not new.price or not rules.prices:       # not asked for this time: what was known last still stands
        new = Point(new.time, new.count, last.price, last.currency)
    if (new.count, new.price, new.currency) == (last.count, last.price, last.currency) or new.time < last.time:
        return points
    if new.count == last.count and rules.step != "change" and len(points) > 1 \
            and _bucket(new.time, rules.step) == _bucket(last.time, rules.step) and points[-2].count == last.count:
        return (*points[:-1], Point(last.time, new.count, new.price, new.currency))
    return (*points, new)


def cut(points: tuple[Point, ...], days: Optional[int], now: float) -> tuple[Point, ...]:
    """Without what is too old. The last line before the limit stays, it says how things stood then;
    nothing at all is left of a thing that was gone even before."""
    if not days or not points:
        return points
    limit = now - days * DAY
    first = max((i for i, p in enumerate(points) if p.time <= limit), default=0)
    rest = points[first:]
    return () if len(rest) == 1 and not rest[0].count and rest[0].time <= limit else rest


def to_row(entry: Entry) -> dict[str, Any]:
    flat = [n for p in entry.points for n in (p.time, p.count, p.price, p.currency)]
    return {"name": entry.name, "game": entry.game, "app": entry.app, "start": entry.start, "log": flat}


def from_row(key: str, row: Any) -> Optional[Entry]:
    flat = row.get("log") if isinstance(row, dict) else None
    if not isinstance(flat, list) or not flat or len(flat) % WIDTH or not all(type(n) is int for n in flat):
        return None
    points = tuple(Point(*flat[i:i + WIDTH]) for i in range(0, len(flat), WIDTH))
    app = row.get("app")
    return Entry(key, str(row.get("name") or key), str(row.get("game") or ""), app if type(app) is int else 0,
                 points, row.get("start") is not False)


def merge_rows(a: Any, b: Any) -> Any:
    """Two logbooks of the same thing (an old data folder is taken over): the lines of both, in order."""
    one, two = from_row("", a), from_row("", b)
    if one is None or two is None:
        return b if one is None else a
    points: list[Point] = []
    for p in sorted({*one.points, *two.points}, key=lambda p: p.time):
        if not points or (points[-1].count, points[-1].price) != (p.count, p.price):
            points.append(p)
    first = one if one.points[0].time <= two.points[0].time else two
    newer = one if one.points[-1].time >= two.points[-1].time else two
    return to_row(Entry("", newer.name, newer.game, newer.app, tuple(points), first.start))


class Log:
    """The logbook of all accounts. Nothing stays in memory; call it from a thread."""

    def __init__(self, folder: Path) -> None:
        self.path = Path(folder) / CACHE_FILE
        self._lock = threading.Lock()       # the desk and the window may both write

    def entries(self, steam_id: Any) -> list[Entry]:
        start, out = f"{steam_id}|", []
        for full, text in cache_store.iter_map(self.path, ITEMS):
            if full.startswith(start) and (entry := from_row(full[len(start):], json.loads(text))) is not None:
                out.append(entry)
        return out

    def entry(self, steam_id: Any, key: str) -> Optional[Entry]:
        full = f"{steam_id}|{key}"
        return from_row(key, cache_store.load_entries(self.path, ITEMS, [full]).get(full))

    def last_read(self, steam_id: Any) -> float:
        reads = cache_store.load_head(self.path).get(READS)
        mine = reads.get(str(steam_id)) if isinstance(reads, dict) else None
        return float(mine.get("time") or 0) if isinstance(mine, dict) else 0.0

    def note(self, steam_id: Any, things: Mapping[str, Thing], currency: int, rules: Rules, now: float, *,
             missing: Iterable[int] = (), counted: bool = True) -> int:
        """Write down what is different now. Returns how many things changed.

        ``counted``: the inventory was just read; otherwise only prices are new. ``missing``: games whose
        inventory was not read, their things are not gone.
        """
        if not rules.on:
            return 0
        with self._lock:
            return self._note(str(steam_id), things, currency, rules, now, set(missing), counted)

    def _note(self, steam_id: str, things: Mapping[str, Thing], currency: int, rules: Rules, now: float,
              missing: set[int], counted: bool) -> int:
        stamp, start = int(now), f"{steam_id}|"
        reads = cache_store.load_head(self.path).get(READS)
        reads = dict(reads) if isinstance(reads, dict) else {}
        last = reads.get(steam_id) if isinstance(reads.get(steam_id), dict) else {}
        unseen, followed, left_out = (set(last.get(k) or ()) for k in ("missing", "single", "off"))

        def was_watched(key: str) -> bool:
            """The last reading would have shown it: if it was not there then, it is new now."""
            return _owner(key) not in unseen and (key in followed or bool(last.get("all")) and key not in left_out)

        known = {e.key: e for e in self.entries(steam_id)}
        fresh: dict[str, Any] = {}
        gone: list[str] = []
        for key in {**known, **things}:
            keep, old, thing = rules.keep(key), known.get(key), things.get(key)
            if keep is None or not key:
                continue
            if thing is not None:
                price, money = (thing.price, currency) if thing.price else (0, 0)
                if old is None:
                    if not counted:
                        continue
                    new = Entry(key, thing.name, thing.game, thing.app,
                                add((), Point(stamp, thing.count, price, money), rules), not was_watched(key))
                else:
                    count = thing.count if counted else old.points[-1].count
                    new = Entry(key, thing.name, thing.game or old.game, thing.app or old.app,
                                add(old.points, Point(stamp, count, price, money), rules), old.start)
            else:
                assert old is not None
                left = counted and old.points[-1].count and _owner(key) not in missing
                new = replace(old, points=add(old.points, Point(stamp, 0), rules)) if left else old
            points = cut(new.points, keep, now)
            if not points:
                gone.append(start + key)
            elif new != old or points != new.points:
                fresh[start + key] = to_row(replace(new, points=points,
                                                    start=new.start or points[0] != new.points[0]))
        head: dict[str, Any] = {"version": 1}
        if counted:
            reads[steam_id] = {"time": stamp, "missing": sorted(missing), "all": rules.everything is not None,
                               "single": sorted(k for k, v in rules.single.items() if v is not None),
                               "off": sorted(k for k, v in rules.single.items() if v is None)}
            head[READS] = reads
        if counted or fresh or gone:
            cache_store.write_rows(self.path, {ITEMS: fresh}, {ITEMS: gone}, head)
        return len(fresh) + len(gone)


def _owner(key: str) -> int:
    from .market import split_key
    return split_key(key)[0]


def safe_note(log: Log, *args: Any, **kw: Any) -> int:
    """A full disk or a broken file must not hide what Steam said."""
    try:
        return log.note(*args, **kw)
    except (OSError, ValueError, sqlite3.Error) as exc:
        dlog_warn("market", f"inventory log not kept: {exc}")
        return 0


# -- looking back -----------------------------------------------------------------------------------
def what(before: Optional[Point], after: Point, start: bool) -> str:
    if before is None:
        return "start" if start else "new"
    if after.count != before.count:
        return "gone" if not after.count else "new" if not before.count else \
            "more" if after.count > before.count else "less"
    return "price"


def events(entries: Iterable[Entry], since: float = 0.0, kinds: Iterable[str] = EVENTS) -> list[Event]:
    """Every change since then, the newest first."""
    wanted, out = set(kinds), []
    for e in entries:
        before = None
        for p in e.points:
            kind = what(before, p, e.start)
            if p.time >= since and kind in wanted:
                out.append(Event(p.time, e, kind, before, p))
            before = p
    return sorted(out, key=lambda x: (-x.time, x.entry.game.casefold(), x.entry.name.casefold()))


def state_at(entries: Iterable[Entry], moment: float) -> list[tuple[Entry, Point]]:
    """What was there at that moment."""
    return [(e, p) for e in entries if (p := e.at(moment)) is not None and p.count]


def lost(entries: Iterable[Entry], days: int, now: float) -> int:
    """When the oldest line was written that would go if only ``days`` were kept, 0 = none would."""
    return begin(e for e in entries if cut(e.points, days, now) != e.points)


def begin(entries: Iterable[Entry]) -> int:
    """When the first line was written, 0 = never."""
    return min((e.points[0].time for e in entries), default=0)


def daily(entry: Entry, first: int, last: int, currency: int) -> list[tuple[int, int, int]]:
    """Day since 1970 (local), price and pieces for every day of a chart, as things stood in the evening.
    A price in another currency counts as unknown (0)."""
    out, points, i = [], entry.points, -1
    for day in range(max(first, local_day(points[0].time)), last + 1) if points else ():
        while i + 1 < len(points) and local_day(points[i + 1].time) <= day:
            i += 1
        out.append((day, points[i].price if points[i].currency == currency else 0, points[i].count))
    return out


def local_day(moment: float) -> int:
    lt = time.localtime(moment)
    return int((moment + lt.tm_gmtoff) // DAY)


def evening(year: int, month: int, day: int) -> float:
    """The last second of a day on this PC's clock."""
    return time.mktime((year, month, day + 1, 0, 0, 0, 0, 0, -1)) - 1
