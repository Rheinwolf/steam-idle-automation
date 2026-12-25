"""The watch list of the Steam market with a price alarm (v4.9.9).

A thing on the list has a wish price (from below or from above), a change in percent, or both. Every so often
Steam is asked for its price, and when a wish comes true somebody is told. That is all it does: nothing in here
can buy, sell or place an order, and it asks without a login, so it could not even if it wanted to.

* The list belongs to the person, so it lies in ``market_watch.json`` in the data folder and not in a cache.
* An alarm rings once. It is ready again after the price has clearly gone back (``mw_rearm``), so a price that
  jumps around its limit does not ring all day. Further steps and reminders are options.
* In the quiet hours the prices are still looked at. What rings is kept, also over a restart, and told afterwards.
* One question at a time, slowly. Steam counts the questions of the whole line, see :meth:`Watch._wait_turn`.
"""
from __future__ import annotations

import re
import threading
import time
import urllib.parse
from collections import deque
from dataclasses import asdict, dataclass, field, fields, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import give_way, market as mk, safe_store
from .debug_log import dlog_info, dlog_warn

FILE_NAME = "market_watch.json"
VERSION = 1
HOUR, DAY = 3600, 86400
MOST = 500                      # things on the list
FIRST_DELAY = 45.0
RECHECK = 300.0                 # so soon it looks again when an alarm wants to be confirmed
OFFLINE_WAIT = 300.0
REST_MOST = 120                 # minutes
SLOWEST = 4.0
FINE_DAYS = 3                   # prices of the last days are kept by the hour, older ones by the day
KEEP_DAYS = 100
SPANS = (0, 1, 3, 7, 14, 30, 90)        # days a change is counted over, 0 = since it was put on the list
BELOW, ABOVE, DROP, RISE = KINDS = ("below", "above", "drop", "rise")
DOWN = (BELOW, DROP)

LIMITS = {"mw_minutes": (30, 5, 10080), "mw_pause": (8, 3, 60), "mw_rest_minutes": (5, 1, 60),
          "mw_confirm": (1, 1, 5), "mw_rearm": (3, 0, 50), "mw_more": (10, 0, 90), "mw_repeat_hours": (0, 0, 720),
          "mw_min_sold": (0, 0, 100_000), "mw_quiet_from": (22, 0, 23), "mw_quiet_to": (8, 0, 23),
          "mw_new_drop": (10, 0, 95), "mw_new_rise": (0, 0, 1000), "mw_log_most": (200, 0, 5000)}
SWITCHES = {"mw_on": True, "mw_adapt": True, "mw_quiet": False, "mw_desktop": True, "mw_phone": True, "mw_new_once": False}
CHOICES = {"mw_source": ("lowest", "median"), "mw_quiet_do": ("later", "drop"), "mw_new_days": (7, *(d for d in SPANS if d != 7))}

OFF, EMPTY, IDLE, RUNNING, RESTING, WAITING = "off", "empty", "idle", "running", "resting", "waiting"
BUSY_INVENTORY, BUSY_LINE, NO_NET = "inventory", "line", "offline"


def options_from(settings: Any) -> dict[str, Any]:
    """The checked options; whatever makes no sense becomes the recommended value."""
    out: dict[str, Any] = {key: max(low, min(mk.to_number(getattr(settings, key, default), default), high))
                           for key, (default, low, high) in LIMITS.items()}
    out.update({key: bool(getattr(settings, key, default)) for key, default in SWITCHES.items()})
    for key, values in CHOICES.items():
        value = getattr(settings, key, values[0])
        out[key] = value if value in values and not isinstance(value, bool) else values[0]
    return out


def quiet_at(opts: Mapping[str, Any], hour: int) -> bool:
    start, end = opts["mw_quiet_from"], opts["mw_quiet_to"]
    if not opts["mw_quiet"] or start == end:
        return False
    return start <= hour < end if start < end else hour >= start or hour < end


def key_from_link(text: Any) -> str:
    """The market key of a pasted address of a market page, "" when it is none."""
    found = re.search(r"steamcommunity\.com/market/listings/(\d+)/([^?#\s]+)", str(text or ""))
    name = urllib.parse.unquote(found[2]).strip("/ ") if found else ""
    return mk.market_key(int(found[1]), name) if found and name else ""


def plain_name(key: str) -> str:
    """"440-Scout" is a card of game 440 called Scout."""
    app, name = mk.split_key(key)
    return re.sub(r"^\d+-", "", name) if app == mk.STEAM_APP else name


def game_of(key: str) -> int:
    app, name = mk.split_key(key)
    found = re.match(r"(\d+)-", name) if app == mk.STEAM_APP else None
    return int(found[1]) if found else app


# -- one thing on the list ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Entry:
    key: str                    # market key, see market.split_key
    name: str = ""
    game: str = ""
    currency: int = 3           # all prices of this thing are hundredths of it
    below: int = 0              # tell when it costs at most this, 0 = off
    above: int = 0
    drop: int = 0               # tell when it fell by so many percent, 0 = off
    rise: int = 0
    days: int = 7               # … within so many days, 0 = since it was put on the list
    minutes: int = 0            # an interval of its own, 0 = the general one
    once: bool = False          # switches itself off after an alarm
    on: bool = True
    added: float = 0.0
    base: int = 0               # the first price, for days = 0
    price: int = 0              # the last known price
    sold: int = 0               # pieces sold in 24 hours
    checked: float = 0.0        # last answer of Steam
    points: tuple[tuple[int, int, int], ...] = ()       # (time, lowest, highest), by the hour, then by the day
    fired: Mapping[str, tuple[int, float]] = field(default_factory=dict)      # kind -> price and time of the last alarm
    seen: Mapping[str, int] = field(default_factory=dict)       # kind -> looks in a row, until it is confirmed

    @property
    def rules(self) -> tuple:
        return self.below, self.above, self.drop, self.rise, self.days

    @property
    def armed(self) -> bool:
        return self.on and any(self.rules[:4])

    @property
    def game_appid(self) -> int:
        return game_of(self.key)


def entry_from(raw: Any) -> Optional[Entry]:
    """One entry of the file; ``None`` when it is not one."""
    if not isinstance(raw, Mapping) or not isinstance(raw.get("key"), str) or not raw["key"].strip():
        return None

    def whole(key: str, low: int, high: int, default: int = 0) -> int:
        return max(low, min(mk.to_number(raw.get(key, default), default), high))

    def pairs(key: str) -> dict[str, Any]:
        value = raw.get(key)
        return value if isinstance(value, dict) else {}

    points = tuple((int(p[0]), int(p[1]), int(p[2])) for p in (raw.get("points") if isinstance(raw.get("points"), list) else ())
                   if isinstance(p, (list, tuple)) and len(p) == 3 and all(type(n) in (int, float) and n > 0 for n in p))
    currency, days = whole("currency", 0, 999, 3), whole("days", 0, 999, 7)
    return Entry(
        key=raw["key"], name=str(raw.get("name") or plain_name(raw["key"])), game=str(raw.get("game") or ""),
        currency=currency if currency in mk.CURRENCIES else 3,
        below=whole("below", 0, 10 ** 10), above=whole("above", 0, 10 ** 10), drop=whole("drop", 0, 95), rise=whole("rise", 0, 1000),
        days=days if days in SPANS else 7, minutes=whole("minutes", 0, LIMITS["mw_minutes"][2]),
        once=raw.get("once") is True, on=raw.get("on") is not False, added=mk.to_number(raw.get("added"), 0.0),
        base=whole("base", 0, 10 ** 10), price=whole("price", 0, 10 ** 10), sold=whole("sold", 0, 10 ** 10),
        checked=mk.to_number(raw.get("checked"), 0.0), points=tuple(sorted(points)),
        fired={k: (int(v[0]), float(v[1])) for k, v in pairs("fired").items() if k in KINDS and isinstance(v, (list, tuple))
               and len(v) == 2 and all(type(n) in (int, float) for n in v)},
        seen={k: v for k, v in pairs("seen").items() if k in KINDS and type(v) is int})


def add_point(points: Iterable[tuple[int, int, int]], price: int, now: float) -> tuple[tuple[int, int, int], ...]:
    """The new price joins its hour; hours that got old become days, days that got very old go."""
    fine, out = now - FINE_DAYS * DAY, []
    for at, low, high in (*points, (int(now), price, price)):
        if at <= now - KEEP_DAYS * DAY:
            continue
        size = HOUR if at > fine else DAY
        if out and out[-1][0] // size == at // size:
            old = out[-1]
            out[-1] = (old[0], min(old[1], low), max(old[2], high))
        else:
            out.append((at, low, high))
    return tuple(out)


def reference(entry: Entry, kind: str, now: float) -> int:
    """What a change is counted from: the dearest (for a drop) or cheapest price of the time, 0 = nothing known yet."""
    if not entry.days:
        return entry.base
    first = now - entry.days * DAY
    prices = [high if kind == DROP else low for at, low, high in entry.points if at >= first]
    return (max if kind == DROP else min)(prices, default=0)


def limit_of(entry: Entry, kind: str, now: float) -> int:
    """The price at which this rings, 0 = it does not ring."""
    if kind in (BELOW, ABOVE):
        return entry.below if kind == BELOW else entry.above
    percent, start = entry.drop if kind == DROP else entry.rise, reference(entry, kind, now)
    if not percent or not start:
        return 0
    # whole hundredths: 10 % below 0.05 is 0.045, so only 0.04 has really fallen so far
    return start * (100 - percent) // 100 if kind == DROP else -(-start * (100 + percent) // 100)


@dataclass(frozen=True)
class Alarm:
    key: str
    name: str
    kind: str
    price: int
    limit: int                  # the wish price, or the price the change is counted from
    currency: int
    time: float
    days: int = 0
    again: bool = False         # it had rung before and the price never came back


def alarm_from(raw: Any) -> Optional[Alarm]:
    try:
        made = Alarm(**{f.name: raw[f.name] for f in fields(Alarm)})
    except (TypeError, KeyError):
        return None
    fine = made.kind in KINDS and all(type(n) in (int, float) for n in (made.price, made.limit, made.currency, made.time, made.days)) \
        and isinstance(made.key, str) and isinstance(made.name, str)
    return made if fine else None


def judge(entry: Entry, price: mk.Price, opts: Mapping[str, Any], now: float) -> tuple[Entry, list[Alarm]]:
    """A new answer of Steam: the entry as it is now, and what has to be told."""
    cents = (price.lowest if opts["mw_source"] == "lowest" else price.median) or 0
    if not cents:               # nobody offers it just now, or none was sold: the other number would be a false alarm
        return replace(entry, checked=now, sold=price.volume), []
    fired, seen, alarms = dict(entry.fired), {}, []
    for kind in KINDS:
        limit, down = limit_of(entry, kind, now), kind in DOWN
        if not limit:
            fired.pop(kind, None)
            continue
        if cents > limit if down else cents < limit:
            margin = opts["mw_rearm"] / 100
            if kind in fired and (cents > limit * (1 + margin) if down else cents < limit * (1 - margin)):
                del fired[kind]
            continue
        if price.volume < opts["mw_min_sold"]:
            continue
        again = kind in fired
        if again:
            told, at = fired[kind]
            step = opts["mw_more"] / 100
            further = step and (cents <= told * (1 - step) if down else cents >= told * (1 + step))
            if not further and not (opts["mw_repeat_hours"] and now - at >= opts["mw_repeat_hours"] * HOUR):
                continue
        seen[kind] = entry.seen.get(kind, 0) + 1
        if seen[kind] < opts["mw_confirm"]:
            continue
        del seen[kind]
        fired[kind] = (cents, now)
        about = limit if kind in (BELOW, ABOVE) else reference(entry, kind, now)
        alarms.append(Alarm(entry.key, entry.name, kind, cents, about, entry.currency, now, entry.days, again))
    # the wish price says more than the change that led there
    if any(a.kind in (BELOW, ABOVE) for a in alarms):
        alarms = [a for a in alarms if a.kind in (BELOW, ABOVE)]
    return replace(entry, price=cents, sold=price.volume, checked=now, base=entry.base or cents, fired=fired, seen=seen,
                   points=add_point(entry.points, cents, now), on=entry.on and not (alarms and entry.once)), alarms


def changed(old: Entry, new: Entry) -> Entry:
    """The person has edited it: other rules start from the beginning."""
    if new.currency != old.currency:
        new = replace(new, price=0, base=0, points=(), checked=0.0)
    if new.rules != old.rules or new.currency != old.currency or new.on and not old.on:
        new = replace(new, fired={}, seen={})
    return new


# -- the list and its worker --------------------------------------------------------------------------
@dataclass(frozen=True)
class Status:
    state: str = OFF
    waits: str = ""             # with WAITING: for whom
    things: int = 0             # on the list
    armed: int = 0              # … that are looked at
    done: int = 0               # of this round
    total: int = 0
    name: str = ""
    until: float = 0.0          # the next look, or the end of the rest
    held: int = 0               # alarms that wait for the end of the quiet hours
    pause: float = 0.0


class Watch:
    """The owner calls :meth:`tick` once a second; the questions run in a thread of their own."""

    def __init__(self, folder: Callable[[], Path], settings: Any, *, tell: Callable[[list[Alarm]], Any] = lambda _a: None,
                 changed: Callable[[], None] = lambda: None, busy: Callable[[], str] = lambda: "",
                 client: Optional[mk.MarketClient] = None, clock: Callable[[], float] = time.time,
                 pause: Optional[Callable[[float], Any]] = None) -> None:
        self._folder, self._settings, self._tell, self._changed, self._busy = folder, settings, tell, changed, busy
        self.client, self._clock = client or mk.OpenMarket(), clock
        self._stop = threading.Event()
        self._pause = pause or self._stop.wait
        self._lock = threading.RLock()          # the list, the log and what is held back
        self._thread: Optional[threading.Thread] = None
        self._path: Optional[Path] = None
        self._entries: dict[str, Entry] = {}
        self.alarms: deque[Alarm] = deque()     # the newest last
        self._held: list[Alarm] = []
        self._closed = self.held = False
        self._not_before = clock() + FIRST_DELAY
        self._force: set[str] = set()
        self._extra, self._good = 1.0, 0
        self.status = Status()

    # -- the file ----------------------------------------------------------------------------------------
    def _load(self) -> None:
        """Follows the data folder."""
        path = Path(self._folder()) / FILE_NAME
        if path == self._path:
            return
        first, self._path = self._path is None, path
        data = safe_store.read_json(path, None, expect=dict)
        if data is None and not first:          # the folder has moved, the file comes with the next save
            return
        data = data or {}

        def rows(key: str) -> list:
            return data[key] if isinstance(data.get(key), list) else []
        self._entries = {e.key: e for e in map(entry_from, rows("items")) if e is not None}
        self.alarms = deque(a for a in map(alarm_from, rows("alarms")) if a is not None)
        self._held = [a for a in map(alarm_from, rows("held")) if a is not None]

    def _save(self) -> None:
        with self._lock:
            most = self.options()["mw_log_most"]
            while len(self.alarms) > most:
                self.alarms.popleft()
            data = {"version": VERSION, "items": [asdict(e) for e in self._entries.values()],
                    "alarms": [asdict(a) for a in self.alarms], "held": [asdict(a) for a in self._held]}
            assert self._path is not None
            try:
                safe_store.atomic_write_json(self._path, data)
            except OSError as exc:
                dlog_warn("market", f"watch list not saved: {exc.__class__.__name__}")

    # -- the list ------------------------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return options_from(self._settings)

    def entries(self) -> list[Entry]:
        with self._lock:
            self._load()
            return list(self._entries.values())

    def get(self, key: str) -> Optional[Entry]:
        with self._lock:
            self._load()
            return self._entries.get(key)

    def recent(self) -> list[Alarm]:
        """The newest first."""
        with self._lock:
            self._load()
            return list(reversed(self.alarms))

    def fresh(self, key: str, name: str = "", game: str = "", currency: int = 3) -> Entry:
        """A new entry with the values the person has chosen for new ones."""
        o = self.options()
        return Entry(key, name or plain_name(key), game, currency, drop=o["mw_new_drop"], rise=o["mw_new_rise"],
                     days=o["mw_new_days"], once=o["mw_new_once"], added=self._clock())

    def put(self, entries: Iterable[Entry]) -> int:
        """Adds or changes. Returns how many are on the list now that were not before."""
        new = 0
        with self._lock:
            self._load()
            for e in entries:
                old = self._entries.get(e.key)
                if old is None and len(self._entries) >= MOST:
                    break
                new += old is None
                self._entries[e.key] = changed(old, e) if old is not None else e
            self._save()
        self.look_again()
        return new

    def edit(self, key: str, **values: Any) -> None:
        """Only these values, so that a price that came in meanwhile is not lost."""
        with self._lock:
            old = self.get(key)
            if old is not None:
                self.put([replace(old, **values)])

    def count_from_now(self, keys: Iterable[str]) -> None:
        """The price of today is what a change is counted from."""
        with self._lock:
            self._load()
            for key in keys:
                if (e := self._entries.get(key)) is not None:
                    now = ((int(e.checked), e.price, e.price),) if e.price and e.checked else ()
                    rest = {k: v for k, v in e.fired.items() if k in (BELOW, ABOVE)}
                    self._entries[key] = replace(e, base=e.price, points=now, fired=rest, seen={}, added=self._clock())
            self._save()
        self._changed()

    def remove(self, keys: Iterable[str]) -> None:
        with self._lock:
            self._load()
            for key in keys:
                self._entries.pop(key, None)
            self._save()
        self.look_again()

    def clear_log(self) -> None:
        with self._lock:
            self._load()
            self.alarms.clear()
            self._save()
        self._changed()

    # -- when ----------------------------------------------------------------------------------------------
    def _gap(self, e: Entry, opts: Mapping[str, Any]) -> float:
        own = max(LIMITS["mw_minutes"][1], e.minutes) if e.minutes else opts["mw_minutes"]
        return min(own * 60.0, RECHECK) if e.seen else own * 60.0

    def due(self, now: float) -> list[Entry]:
        """What has to be looked at now, the longest waiting first. A clock that was set back does not stop it."""
        opts = self.options()
        with self._lock:
            found = [e for e in self._entries.values() if e.key in self._force
                     or e.armed and not 0 <= now - e.checked < self._gap(e, opts)]
        return sorted(found, key=lambda e: (e.key not in self._force, e.checked))

    def next_look(self) -> float:
        opts = self.options()
        with self._lock:
            return max(self._not_before, min((e.checked + self._gap(e, opts) for e in self._entries.values() if e.armed), default=0.0))

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def round_seconds(self) -> float:
        """How long one look at everything takes."""
        return sum(e.armed for e in self.entries()) * float(self.options()["mw_pause"])

    # -- buttons -------------------------------------------------------------------------------------------
    def look_now(self, keys: Optional[Iterable[str]] = None) -> None:
        """By hand: these, or everything that is switched on."""
        with self._lock:
            self._load()
            self._force |= set(keys) if keys is not None else {e.key for e in self._entries.values() if e.on}
        self.held = False
        if self.status.state != RESTING:        # Steam has asked for a rest: not even by hand
            self._not_before = 0.0
        self._begin()

    def look_again(self) -> None:
        """The list or the options have changed."""
        self._show_rest()

    def halt(self) -> None:
        """Ends what runs now ("Stop everything")."""
        with self._lock:
            self._force.clear()
        self._stop.set()

    def close(self, wait: float = 3.0) -> None:
        self._closed = True
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=wait)

    # -- the clock -----------------------------------------------------------------------------------------
    def tick(self) -> None:
        if self._closed:
            return
        with self._lock:
            self._load()
        now, opts = self._clock(), self.options()
        if self._held and not quiet_at(opts, time.localtime(now).tm_hour):
            with self._lock:
                late, self._held = self._held, []
                self._save()
            self._tell(late)
            self._show_rest()
        if self.held or not opts["mw_on"] and not self._force:
            if self.running and not self._force:
                self._stop.set()
        elif not self.running and now >= self._not_before and self.due(now):
            self._begin()
        if not self.running and (self.status.state == OFF) == bool(opts["mw_on"]):
            self._show_rest()

    def _begin(self) -> bool:
        with self._lock:
            if self._closed or self.running:
                return False
            self._stop.clear()
            self._thread = threading.Thread(target=self._work, name="market-watch", daemon=True)
            self._thread.start()
        return True

    # -- the work --------------------------------------------------------------------------------------------
    def _show(self, **more: Any) -> None:
        with self._lock:
            armed = sum(e.armed for e in self._entries.values())
            self.status = replace(self.status, things=len(self._entries), armed=armed, held=len(self._held), **more)
        self._changed()

    def _show_rest(self) -> None:
        """What it says while nobody asks anything."""
        if self.running and threading.current_thread() is not self._thread:
            self._show()
            return
        now = self._clock()
        if self.status.state in (RESTING, WAITING) and now < self._not_before:
            self._show()
            return
        state = OFF if not self.options()["mw_on"] else IDLE if any(e.armed for e in self.entries()) else EMPTY
        self._show(state=state, waits="", name="", done=0, total=0, until=max(now, self.next_look()) if state == IDLE else 0.0)

    def _work(self) -> None:
        try:
            self._round()
        except Exception as exc:  # noqa: BLE001 - an odd answer must not end the program
            dlog_warn("market", f"watch list: {exc.__class__.__name__}: {exc}")
            self._not_before = self._clock() + OFFLINE_WAIT
        finally:
            with self._lock:
                self._save()
        self._show_rest()

    def _wait_turn(self) -> bool:
        """The inventory goes first, and nobody asks while Steam wants a rest from another part of the program."""
        said = ""
        while not self._stop.is_set():
            who = self._busy()
            if not who:
                return True
            if who != said:
                said = who
                self._show(state=WAITING, waits=who, name="", until=0.0)
            self._pause(2.0)
        return False

    def _round(self) -> None:
        todo = self.due(self._clock())
        limits = 0
        for number, planned in enumerate(todo):
            while True:
                if not self._wait_turn():
                    return
                opts, entry = self.options(), self.get(planned.key)
                if entry is None or not entry.armed and entry.key not in self._force:
                    with self._lock:
                        self._force.discard(planned.key)
                    break
                self._show(state=RUNNING, waits="", name=entry.name, done=number, total=len(todo), until=0.0,
                           pause=opts["mw_pause"] * self._extra)
                give_way.breathe()
                try:
                    answer = self.client.price(entry.key, entry.currency)
                except mk.MarketError as exc:
                    if exc.code != "limit":     # no line, or Steam is down: everything else would fail as well
                        self._not_before = self._clock() + OFFLINE_WAIT
                        self._show(state=WAITING, waits=NO_NET, name="", until=self._not_before)
                        return
                    limits += 1
                    self._good = 0
                    if opts["mw_adapt"]:
                        self._extra = min(SLOWEST, self._extra * 1.25)
                    minutes = min(REST_MOST, opts["mw_rest_minutes"] * 2 ** min(limits - 1, 8))
                    dlog_info("market", f"watch list: too many requests, going on in {minutes} min, {self._extra:.2f} times slower")
                    self._not_before = self._clock() + minutes * 60
                    self._show(state=RESTING, waits="", name="", until=self._not_before)
                    self._pause(minutes * 60)
                    if self._stop.is_set():
                        return
                    continue
                self._good += 1
                if self._good >= 100 and self._extra > 1.0:
                    self._good, self._extra = 0, max(1.0, self._extra / 1.25)
                self._take(entry.key, entry.currency, answer, opts)
                if number + 1 < len(todo):
                    self._pause(opts["mw_pause"] * self._extra)
                break

    def _take(self, key: str, currency: int, answer: mk.Price, opts: Mapping[str, Any]) -> None:
        now, late = self._clock(), False
        with self._lock:
            self._force.discard(key)
            entry = self._entries.get(key)      # it may have been edited while Steam was thinking
            if entry is None or entry.currency != currency:
                return
            self._entries[key], alarms = judge(entry, answer, opts, now)
            if alarms:
                self.alarms.extend(alarms)
                late = quiet_at(opts, time.localtime(now).tm_hour)
                if late and opts["mw_quiet_do"] == "later":
                    self._held.extend(alarms)
                self._save()
        if alarms and not late:
            self._tell(alarms)
