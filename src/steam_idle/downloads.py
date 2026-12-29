"""Steam's downloads (v3.4.6): what is loading, what waits and why, and what was loaded before – the rules, no window in here.

Steam writes into ``appmanifest_*.acf`` what every game still needs, and into ``logs/content_log.txt`` how fast it is loading.
Both are only read. Unless the person allows it, Steam does not load while a game runs, and to Steam an idled game is a running
one: that is what "held" means here, and the only reason why idling may step aside for a while.

Nobody asks Steam online for this, and Steam's own settings are never changed.
"""
from __future__ import annotations

import datetime as _dt
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import safe_store
from .library import SYSTEM_APPIDS, SYSTEM_NAME
from .pc_power import in_hours
from .storage import human_size as size_text

FILE_NAME = "downloads.json"
RUNNING, UNPACKING, HELD, WAITING, PAUSED = STATES = ("running", "unpacking", "held", "waiting", "paused")
NONE, EACH, ALL = TELLS = ("none", "each", "all")
OFF, WAIT, ALONE = POWERS = ("off", "wait", "alone")
BYTES, BITS = UNITS = ("bytes", "bits")
CHOICES = {"dl_tell": (TELLS, NONE), "dl_power": (POWERS, WAIT), "dl_unit": (UNITS, BYTES)}
SWITCHES = {"dl_on": True, "dl_tools": False, "dl_held": False, "dl_yield": False, "dl_desktop": True, "dl_phone": True}
# key: (default, least, most)
LIMITS = {"dl_every": (15, 5, 600), "dl_calm": (60, 10, 3600), "dl_min_mb": (0, 0, 1_000_000), "dl_held_after": (10, 1, 1440), "dl_yield_max": (120, 5, 1440),
          "dl_yield_from": (0, 0, 23), "dl_yield_to": (0, 0, 23), "dl_keep": (365, 0, 3650)}
MEGA = 1024 ** 2

# StateFlags of a manifest
INSTALLED, PAUSED_BIT = 4, 512
OPEN_BITS = 2 | 256 | 512 | 1024        # needs an update, is getting one, was paused, was begun
BUSY_BITS = 256 | 1024
QUEUED = 8                              # stands in the queue, although it was begun before
STALL = 120.0                           # without a single new byte for so long, nothing is loading any more
GRACE = 180.0                           # between two games of the queue Steam takes a break
RATE_FRESH = 60.0                       # a speed older than this says nothing about now
HOPELESS = 900.0                        # idling has stepped aside for so long and still nothing loads: it was not the reason
MOST_DONE = 5000

_PAIR = re.compile(r'"([^"]+)"\s+"((?:[^"\\]|\\.)*)"')
_RATE = re.compile(r"^\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\] Current download rate: ([\d.]+) Mbps", re.M)


def options_from(source: Any) -> dict[str, Any]:
    """All ``dl_*`` settings, checked. ``source`` = Settings or a dict."""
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
    games = get("dl_never", [])
    out["dl_never"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    return out


def is_tool(appid: int, name: str) -> bool:
    return appid in SYSTEM_APPIDS or SYSTEM_NAME.search(name) is not None


def counts(x: Any, o: Mapping[str, Any]) -> bool:
    """Does the person want to hear of this one at all? ``x`` has an ``appid`` and a ``name``."""
    return x.appid not in o["dl_never"] and (o["dl_tools"] or not is_tool(x.appid, x.name))


# -- what Steam wrote -------------------------------------------------------------------------------------------
def _int(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError):
        return 0


@dataclass(frozen=True)
class App:
    """One ``appmanifest_*.acf``."""
    appid: int
    name: str
    flags: int = 0
    need: int = 0               # bytes to download
    have: int = 0               # … already here
    stage: int = 0              # bytes to unpack
    staged: int = 0
    updated: int = 0            # when the last download was finished
    planned: int = 0            # Steam wants to load it then, 0 = as soon as it can

    @property
    def open(self) -> bool:
        return bool(self.flags & OPEN_BITS)


def parse_app(text: str) -> Optional[App]:
    values: dict[str, str] = {}
    for key, value in _PAIR.findall(text):
        values.setdefault(key.lower(), value)
    appid = _int(values.get("appid"))
    if not appid:
        return None
    name = values.get("name", "").replace('\\"', '"').replace("\\\\", "\\") or f"App {appid}"
    return App(appid, name, *(_int(values.get(k)) for k in ("stateflags", "bytestodownload", "bytesdownloaded", "bytestostage", "bytesstaged", "lastupdated", "scheduledautoupdate")))


@dataclass(frozen=True)
class Rules:
    """What the person set in Steam under "Downloads"."""
    allow: Optional[bool] = None        # downloads while a game runs; None = Steam's file does not say, then it usually does not load
    window: Optional[tuple[int, int]] = None    # updates only between these hours
    limit: int = 0                      # kbit/s at most, 0 = none


def parse_rules(text: str) -> Rules:
    """Only these five values are taken from ``config.vdf``; the file also has sign-in data, which nobody touches."""
    def value(key: str) -> Optional[int]:
        found = re.search(rf'"{key}"\s+"(\d{{1,9}})"', text, re.I)
        return int(found[1]) if found else None

    allow, start, end = value("AllowDownloadsDuringGameplay"), value("AutoUpdateWindowStart"), value("AutoUpdateWindowEnd")
    window = (start, end) if value("AutoUpdateWindowEnabled") and start is not None and end is not None and start < 24 and end < 24 else None
    return Rules(None if allow is None else allow != 0, window, value("DownloadThrottleKbps") or 0)


def last_rate(text: str, now: float) -> Optional[float]:
    """Bytes a second, from the end of ``content_log.txt``; ``None`` = Steam has not written any lately."""
    found = _RATE.findall(text)
    if not found:
        return None
    try:
        at = _dt.datetime.strptime(found[-1][0], "%Y-%m-%d %H:%M:%S").timestamp()
        return float(found[-1][1]) * 1_000_000 / 8 if -5 <= now - at <= RATE_FRESH else None
    except (ValueError, OverflowError, OSError):
        return None


# -- from one look to the next ----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Item:
    """One game that is not up to date."""
    appid: int
    name: str
    state: str
    need: int = 0
    have: int = 0
    install: bool = False       # new on this PC, not an update
    planned: int = 0
    speed: float = 0.0          # bytes a second, only while it is running

    @property
    def left(self) -> int:
        return max(0, self.need - self.have)

    @property
    def share(self) -> int:
        """In percent; -1 = Steam has not said how much it will be."""
        return min(100, self.have * 100 // self.need) if self.need else -1


@dataclass(frozen=True)
class Done:
    """One finished download. ``secs`` and ``got`` only count what this program saw, 0 = it was not running."""
    appid: int
    name: str
    at: int
    size: int
    install: bool = False
    secs: int = 0
    got: int = 0

    @property
    def speed(self) -> float:
        return self.got / self.secs if self.secs >= 5 else 0.0


@dataclass
class _Mark:
    have: int
    staged: int
    moved: float
    install: bool
    need: int = 0
    secs: float = 0.0
    got: int = 0
    speed: float = 0.0
    flags: int = 0


@dataclass
class Watch:
    """Compares every look with the one before. Belongs to one thread."""
    marks: dict[int, _Mark] = field(default_factory=dict)
    at: float = 0.0

    def step(self, apps: Iterable[App], rate: Optional[float], now: float, seen: dict[int, int], first: bool) -> tuple[list[Item], list[Done], bool]:
        """What is open and what was finished. ``seen``: AppID -> when its last download was finished, is brought up to date.
        ``first``: nobody has ever looked at this PC, so nothing is news. The last answer: is there anything to write down?"""
        gap = now - self.at if self.marks and 0 < now - self.at < 900 else 0.0
        last, self.at = self.at, now
        items, done, there = [], [], set()
        changed, newest = first, max(seen.values(), default=0)
        for a in apps:
            if a.appid in there:
                continue                        # one manifest in two libraries: a game that is being moved
            there.add(a.appid)
            mark = self.marks.get(a.appid)
            if a.open:
                items.append(self._open(a, mark, rate, now, gap))
                continue
            before = seen.get(a.appid)
            if a.flags & INSTALLED and a.updated and a.updated != before:
                size = max(a.need, a.have, mark.need if mark else 0)
                if not first and a.updated > (before or 0) and size and (before is not None or mark is not None or a.updated > newest):
                    # not in the notes, but newer than all of them: installed while this program was closed. A drive that was plugged in is older
                    # … or loaded from begin to end between two looks: seen all the same, only how long it took is not known
                    got = min(size, mark.got + max(0, size - mark.have)) if mark else size if last and a.updated >= last - 5 else 0
                    done.append(Done(a.appid, a.name, a.updated, size, mark.install if mark else before is None, round(mark.secs + gap) if mark and got else 0, got))
                seen[a.appid], changed = a.updated, True
            self.marks.pop(a.appid, None)
        for appid in [x for x in self.marks if x not in there]:
            del self.marks[appid]               # cancelled, or its drive was pulled out
        return items, done, changed

    def _open(self, a: App, mark: Optional[_Mark], rate: Optional[float], now: float, gap: float) -> Item:
        begun = bool(a.flags & BUSY_BITS) and not a.flags & (QUEUED | PAUSED_BIT)
        if mark is None:
            mark = self.marks[a.appid] = _Mark(a.have, a.staged, now if begun else 0.0, not a.flags & INSTALLED)
        elif begun and not mark.flags & BUSY_BITS:
            mark.moved = now                    # has just begun
        new = a.have - mark.have if a.have >= mark.have else 0
        if new or a.staged > mark.staged or begun and rate:
            mark.moved = now
        mark.flags = a.flags
        running = 0 <= now - mark.moved < (30.0 if a.flags & PAUSED_BIT else STALL) if mark.moved else False       # below 0: the clock was put back
        if running:
            mark.secs += gap
            mark.got += new
            mark.speed = rate if rate is not None else new / gap if new and gap else mark.speed
        else:
            mark.speed = 0.0
        mark.have, mark.staged, mark.need = a.have, a.staged, max(a.need, a.have)
        whole = a.need > 0 and a.have >= a.need
        state = (UNPACKING if whole else RUNNING) if running else PAUSED if a.flags & PAUSED_BIT else WAITING
        return Item(a.appid, a.name, state, mark.need, a.have, mark.install, a.planned if a.planned > now else 0, mark.speed if state == RUNNING else 0.0)


def held(items: list[Item], rules: Rules, busy: bool, now: float) -> list[Item]:
    """The same items; those that only wait because something is played or idled say so."""
    if not busy or rules.allow or any(x.state in (RUNNING, UNPACKING) for x in items):
        return items
    return [Item(**{**vars(x), "state": HELD}) if x.state == WAITING and _due(x, rules, now) else x for x in items]


def _due(x: Item, rules: Rules, now: float) -> bool:
    """Steam would load it now. An update waits for the hours the person set in Steam, a new game does not."""
    return not x.planned and (x.install or rules.window is None or in_hours(time.localtime(now).tm_hour, *rules.window))


def awaited(items: Iterable[Item], rules: Rules, now: float) -> list[Item]:
    """What idling makes way for: nobody has to step aside for an update that Steam only loads tonight."""
    return [x for x in items if x.state != PAUSED and (x.state != WAITING or _due(x, rules, now))]


# -- the sums ---------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Sums:
    games: int = 0
    need: int = 0
    have: int = 0
    speed: float = 0.0
    left: int = 0               # bytes, without the paused ones
    seconds: float = -1.0       # until everything is here, -1 = nobody knows
    states: Mapping[str, int] = field(default_factory=dict)


def sums(items: Iterable[Item]) -> Sums:
    items = list(items)
    speed = max((x.speed for x in items if x.state == RUNNING), default=0.0)      # Steam names one speed for everything
    left = sum(x.left for x in items if x.state != PAUSED)
    return Sums(len(items), sum(x.need for x in items), sum(x.have for x in items), speed, left, left / speed if speed > 0 and left else -1.0,
                {s: sum(x.state == s for x in items) for s in STATES})


def in_order(items: Iterable[Item]) -> list[Item]:
    return sorted(items, key=lambda x: (STATES.index(x.state), x.name.casefold()))


def bars(done: Iterable[Done], today: _dt.date, days: int = 30) -> list[tuple[_dt.date, int]]:
    """Megabytes for each of the last days, none left out."""
    out = {today - _dt.timedelta(days=n): 0 for n in range(days - 1, -1, -1)}
    for d in done:
        if (day := _dt.date.fromtimestamp(d.at)) in out:
            out[day] += d.size
    return [(day, round(size / MEGA)) for day, size in out.items()] if any(out.values()) else []


def speed_text(n: float, unit: str) -> str:
    if n <= 0:
        return ""
    if unit == BITS:
        value = n * 8 / 1_000_000
        return f"{value:.0f} Mbit/s" if value >= 10 else f"{value:.1f} Mbit/s"
    return size_text(n) + "/s"


# -- stepping aside ---------------------------------------------------------------------------------------------
@dataclass
class Way:
    """When idling makes way for the downloads, and when it goes on."""
    since: float = 0.0              # held back since
    until: float = 0.0              # making way until, 0 = it does not
    began: float = 0.0
    by_hand: bool = False
    tired: frozenset[int] = frozenset()     # it was no use for these, or it took too long

    @property
    def on(self) -> bool:
        return self.until > 0

    def begin(self, o: Mapping[str, Any], now: float, by_hand: bool = False) -> None:
        self.until, self.began, self.by_hand = now + o["dl_yield_max"] * 60, now, by_hand

    def end(self, items: Iterable[Item] = ()) -> None:
        self.since = self.until = self.began = 0.0
        self.by_hand = False
        self.tired = frozenset(x.appid for x in items)

    def over(self, o: Mapping[str, Any], now: float) -> bool:
        """It took too long, also when the clock was put back."""
        return self.on and (self.until - o["dl_yield_max"] * 60 > now + 60 or now >= self.until)

    def step(self, items: list[Item], o: Mapping[str, Any], now: float, moved: float, own: bool, other: float = 0.0) -> str:
        """``""``, ``"begin"``, or why it ends: ``"done"``, ``"late"`` or ``"useless"``. ``moved``: when one of these was loading last,
        ``other``: when one that does not count was, ``own``: the person is playing, then it would be no use."""
        wait = [x for x in items if x.state != PAUSED and not x.planned]
        if self.on:
            if self.over(o, now):
                self.end(wait)
                return "late"
            if not wait and now - moved > 30:
                self.end()
                return "done"
            if now - max(moved, other, self.began) > HOPELESS:
                self.end(wait)
                return "useless"
            if not self.by_hand and not o["dl_yield"]:
                self.end()
                return "late"
            return ""
        now_held = [x for x in items if x.state == HELD]
        if not now_held:
            self.since = 0.0
            if not wait:
                self.tired = frozenset()
            return ""
        if not 0 < self.since <= now:
            self.since = now
        if (o["dl_yield"] and not own and now - self.since >= o["dl_held_after"] * 60 and any(x.appid not in self.tired for x in now_held)
                and in_hours(time.localtime(now).tm_hour, o["dl_yield_from"], o["dl_yield_to"])):
            self.begin(o, now)
            return "begin"
        return ""


# -- the file ---------------------------------------------------------------------------------------------------
def _whole(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and 0 <= value < 1 << 60


def clean(doc: Any) -> dict[str, Any]:
    """The file without anything that does not belong in it. ``seen`` None = nobody has ever looked at this PC."""
    doc = doc if isinstance(doc, dict) else {}
    seen, done = doc.get("seen"), {}
    for x in doc.get("done") if isinstance(doc.get("done"), list) else ():
        if isinstance(x, dict) and isinstance(x.get("name"), str) and all(_whole(x.get(k, 0)) for k in ("appid", "at", "size", "secs", "got")) and x.get("appid") and x.get("at"):
            d = Done(x["appid"], x["name"], x["at"], x.get("size", 0), x.get("install") is True, x.get("secs", 0), x.get("got", 0))
            done[(d.appid, d.at)] = d
    return {"seen": {int(k): v for k, v in seen.items() if k.isascii() and k.isdigit() and _whole(v)} if isinstance(seen, dict) else None,
            "done": sorted(done.values(), key=lambda d: (-d.at, d.appid))}


def _plain(doc: Mapping[str, Any]) -> dict[str, Any]:
    return {**({"seen": {str(k): v for k, v in sorted(doc["seen"].items())}} if doc["seen"] is not None else {}),
            "done": [{k: v for k, v in vars(d).items() if v or k in ("appid", "name", "at", "size")} for d in doc["done"]]}


def _join(a: Mapping[str, Any], b: Mapping[str, Any]) -> dict[str, Any]:
    have = {(d.appid, d.at): d for d in a["done"]}
    for d in b["done"]:                     # the one that was watched knows more than the one that was only found
        if (old := have.get((d.appid, d.at))) is None or d.secs >= old.secs:
            have[(d.appid, d.at)] = d
    seen = None if a["seen"] is None and b["seen"] is None else {**(a["seen"] or {})}
    for appid, at in (b["seen"] or {}).items():
        seen[appid] = max(at, seen.get(appid, 0))       # type: ignore[index]
    return {"seen": seen, "done": sorted(have.values(), key=lambda d: (-d.at, d.appid))}


def combine(theirs: Any, ours: Any, _newer: bool = True) -> dict[str, Any]:
    """Two folders become one: every download of both, as the file has it."""
    return _plain(_join(clean(theirs), clean(ours)))


def load(path: Path) -> dict[str, Any]:
    return clean(safe_store.read_json(path, default={}, expect=dict))


def kept(done: Iterable[Done], o: Mapping[str, Any], now: float) -> list[Done]:
    return [d for d in done if not o["dl_keep"] or now - d.at < o["dl_keep"] * 86400][:MOST_DONE]


def save(path: Path, seen: Mapping[int, int], new: Iterable[Done], o: Mapping[str, Any], now: float) -> tuple[Done, ...]:
    """Adds the new ones to what is on the disk, and returns the whole list."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        disk = load(path)
        safe_store.not_from_backup(path)
        doc = _join(disk, {"seen": dict(seen), "done": list(new)})
        doc["done"] = kept(doc["done"], o, now)
        safe_store.atomic_write_json(path, _plain(doc))
    return tuple(doc["done"])


def forget(path: Path) -> None:
    """Empties the list. What is up to date stays known, so nothing comes back as new."""
    with safe_store.FileLock(path):
        disk = load(path)
        safe_store.not_from_backup(path)
        safe_store.atomic_write_json(path, _plain({**disk, "done": []}))
