"""New free packages the moment Steam creates them, instead of at the next Store search (v1.8.4).

Every few minutes :class:`LiveFinder` asks Steam's list of changes (:mod:`steam_stream`, no account
needed) which packages are new or different. A free one is looked up in the Store:

* it can be had now        -> a *find*; Free Packages puts it in front of the long queue
* not released yet         -> remembered, looked at again when the app changes and every few hours
* free without an offer    -> left alone (keys for testers, parts of something that costs money)

After a long break Steam no longer tells what has changed. Package numbers only ever grow, so the new
numbers are simply asked for one after the other. The state lives in ``free_live.json``.

Steam names the changed games, DLC and demos in the same answer. With the Steam catalog switched on, the
Store is asked about them too, and the owner writes the answers into the catalog in the cache.
"""
from __future__ import annotations

import json
import os
import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import safe_store
from .debug_log import dlog_warn
from .freepackages import FreeItem
from .steam_stream import Changes, SteamStream, StreamError

FIRST_ALL, FIRST_TIMED, FIRST_OFF = "all", "timed", "off"
CHOICES = (FIRST_ALL, FIRST_TIMED, FIRST_OFF)
MINUTES_MAX, KEEP_DAYS_MAX, RECHECK_HOURS_MAX = 1440, 365, 168

FREE_ON_DEMAND = 12               # Steam's billing type of a licence anybody may add
KINDS = {0: "games", 1: "demos", 2: "mods", 4: "dlc", 6: "software", 11: "soundtracks"}
FEATURE_ACHIEVEMENTS, FEATURE_CARDS = 22, 29
LOOK_BACK = (30_000, 15_000, 5_000)     # Steam remembers about half a day of changes
PROBE_MAX = 60_000                # new package numbers looked at after a long break
PROBE_GAP = 750                   # that many unknown numbers in a row = the end
WAITING_MAX, FINDS_MAX, ITEMS_BATCH = 5_000, 300, 200
APPS_MAX = 10_000                 # changed apps kept for the catalog; its daily update knows the rest
APPS_PAUSE = 1.0                  # seconds between two questions about them
FIRST_DELAY = 20.0                # seconds after the start of the program
RETRY_MAX = 3600.0

FIND, WAIT, DROP = "find", "wait", "drop"


def env_disabled() -> bool:
    """``STEAM_IDLE_NO_STREAM=1`` keeps the program from listening (tests, special setups)."""
    return os.environ.get("STEAM_IDLE_NO_STREAM", "") == "1"


def _int(raw: Any, default: int, low: int, high: int) -> int:
    try:
        return max(low, min(int(float(raw)), high))
    except (TypeError, ValueError, OverflowError):
        return default


@dataclass(frozen=True)
class LiveOptions:
    on: bool = True
    minutes: int = 5
    first: str = FIRST_ALL        # which finds go in front of the queue
    claim: bool = False           # add finds although Free Packages is not running
    tell: str = FIRST_ALL         # which finds are announced
    unreleased: bool = True       # remember what is not out yet
    recheck_hours: int = 6
    keep_days: int = 30           # a find nobody added disappears again
    catalog: bool = True          # write changed apps into the Steam catalog

    @classmethod
    def from_settings(cls, s: Any) -> "LiveOptions":
        def choice(raw: Any) -> str:
            return raw if raw in CHOICES else FIRST_ALL

        return cls(bool(s.free_live), _int(s.free_live_minutes, 5, 1, MINUTES_MAX), choice(s.free_live_first),
                   bool(s.free_live_claim), choice(s.free_live_tell), bool(s.free_live_unreleased),
                   _int(s.free_live_recheck_hours, 6, 1, RECHECK_HOURS_MAX),
                   _int(s.free_live_keep_days, 30, 1, KEEP_DAYS_MAX), bool(s.free_live_catalog))


def normalize(settings: Any) -> None:
    o = LiveOptions.from_settings(settings)
    (settings.free_live, settings.free_live_minutes, settings.free_live_first, settings.free_live_claim,
     settings.free_live_tell, settings.free_live_unreleased, settings.free_live_recheck_hours,
     settings.free_live_keep_days, settings.free_live_catalog) = (
        o.on, o.minutes, o.first, o.claim, o.tell, o.unreleased, o.recheck_hours, o.keep_days, o.catalog)


# -- what a package is ---------------------------------------------------------------------------------
@dataclass(frozen=True)
class Offer:
    """A free package. ``starts``/``ends`` are Unix times, 0 = no limit."""

    subid: int
    apps: tuple[int, ...]
    starts: int = 0
    ends: int = 0

    def to_json(self) -> list:
        return [self.subid, list(self.apps), self.starts, self.ends]

    @classmethod
    def from_json(cls, raw: Any) -> Optional["Offer"]:
        try:
            subid, apps, starts, ends = raw
            return cls(int(subid), tuple(int(a) for a in apps), int(starts), int(ends))
        except (TypeError, ValueError):
            return None


def offer_from(package: dict[str, Any], now: float) -> Optional[Offer]:
    """The offer in one package record; ``None``: not free, switched off, over, or only a free weekend."""
    if package.get("billingtype") != FREE_ON_DEMAND or package.get("status", 0) != 0:
        return None
    extra = package.get("extended") if isinstance(package.get("extended"), dict) else {}
    apps = package.get("appids") if isinstance(package.get("appids"), dict) else {}
    starts, ends = _int(extra.get("starttime"), 0, 0, 2**40), _int(extra.get("expirytime"), 0, 0, 2**40)
    if str(extra.get("freeweekend", 0)) not in ("0", "") or str(extra.get("deactivated_demo", 0)) not in ("0", ""):
        return None
    ids = tuple(a for a in (_int(v, 0, 0, 2**31) for v in apps.values()) if a)
    subid = _int(package.get("packageid"), 0, 0, 2**31)
    if not subid or not ids or 0 < ends <= now:
        return None
    return Offer(subid, ids, starts, ends)


@dataclass
class Find:
    subid: int
    appid: int
    name: str = ""
    kind: str = "games"
    ends: int = 0
    found: float = 0.0
    achievements: Optional[int] = None
    cards: bool = False

    def item(self) -> FreeItem:
        return FreeItem(appid=self.appid, subid=self.subid, name=self.name, source="live",
                        achievements=self.achievements)

    def to_json(self) -> dict[str, Any]:
        return dict(self.__dict__)

    @classmethod
    def from_json(cls, raw: Any) -> Optional["Find"]:
        try:
            ach = raw.get("achievements")
            return cls(int(raw["subid"]), int(raw["appid"]), str(raw.get("name") or ""),
                       raw["kind"] if raw.get("kind") in KINDS.values() else "games", int(raw.get("ends") or 0),
                       float(raw.get("found") or 0), None if ach is None else int(ach), bool(raw.get("cards")))
        except (AttributeError, KeyError, TypeError, ValueError):
            return None


def judge(offer: Offer, store: dict[int, dict], now: float) -> tuple[str, Optional[Find]]:
    """What the Store says about an offer: can it be had now, later, or not at all?"""
    if 0 < offer.ends <= now:
        return DROP, None
    shown = [(a, store[a]) for a in offer.apps
             if store.get(a, {}).get("success") == 1 and store[a].get("visible") is not False]
    if not shown or offer.starts > now:
        return WAIT, None
    shown.sort(key=lambda row: row[1].get("type") == 1)         # v4.0.6: a package with a game and its demo is the game
    soon = False
    for appid, entry in shown:
        kind = KINDS.get(_int(entry.get("type"), 99, 0, 99))      # no type is no game (v4.0.6)
        if kind is None:
            continue
        release = entry.get("release") if isinstance(entry.get("release"), dict) else {}
        if release.get("is_coming_soon") is True:
            soon = True
            continue
        best = entry.get("best_purchase_option") if isinstance(entry.get("best_purchase_option"), dict) else {}
        costs_nothing = (_int(best.get("packageid"), 0, 0, 2**31) == offer.subid
                         and _int(best.get("final_price_in_cents"), 1, 0, 2**40) == 0)
        if not (entry.get("is_free") is True or offer.ends or costs_nothing):
            continue
        cats = entry.get("categories") if isinstance(entry.get("categories"), dict) else {}
        features = cats.get("feature_categoryids") or []
        return FIND, Find(offer.subid, appid, str(entry.get("name") or ""), kind, offer.ends, now,
                          None if FEATURE_ACHIEVEMENTS in features else 0, FEATURE_CARDS in features)
    return (WAIT, None) if soon else (DROP, None)


# -- what is remembered ------------------------------------------------------------------------------------
@dataclass
class LiveState:
    number: int = 0               # Steam's number of the last change that was read
    top: int = 0                  # the highest package number ever seen
    last_check: float = 0.0
    last_recheck: float = 0.0
    waiting: dict[int, Offer] = field(default_factory=dict)
    finds: dict[int, Find] = field(default_factory=dict)

    def to_json(self) -> dict[str, Any]:
        return {"number": self.number, "top": self.top, "last_check": self.last_check,
                "last_recheck": self.last_recheck, "waiting": [o.to_json() for o in self.waiting.values()],
                "finds": [f.to_json() for f in self.finds.values()]}

    @classmethod
    def from_json(cls, raw: Any) -> "LiveState":
        if not isinstance(raw, dict):
            return cls()

        def rows(key: str) -> list:
            return raw[key] if isinstance(raw.get(key), list) else []

        def stamp(key: str) -> float:
            value = raw.get(key)
            return float(value) if isinstance(value, (int, float)) else 0.0

        offers = [o for o in map(Offer.from_json, rows("waiting")) if o]
        finds = [f for f in map(Find.from_json, rows("finds")) if f]
        return cls(_int(raw.get("number"), 0, 0, 2**40), _int(raw.get("top"), 0, 0, 2**31), stamp("last_check"),
                   stamp("last_recheck"), {o.subid: o for o in offers}, {f.subid: f for f in finds})

    def tidy(self, now: float, keep_days: int) -> None:
        kept = [f for f in self.finds.values() if not 0 < f.ends <= now and now - f.found < keep_days * 86400]
        self.finds = {f.subid: f for f in sorted(kept, key=lambda f: f.found)[-FINDS_MAX:]}
        late = [o for o in self.waiting.values() if not 0 < o.ends <= now]
        self.waiting = {o.subid: o for o in sorted(late, key=lambda o: o.subid)[-WAITING_MAX:]}


def load_state(path: Path) -> LiveState:
    try:
        with open(safe_store.inside(path.parent, path.name), encoding="utf-8") as file:
            return LiveState.from_json(json.load(file))
    except (OSError, ValueError):
        return LiveState()


# -- one look ------------------------------------------------------------------------------------------------
@dataclass
class Look:
    """What one visit to Steam brought."""

    fresh: list[Find] = field(default_factory=list)
    changed: int = 0              # packages Steam named
    free: int = 0                 # free ones among them


@dataclass
class News:
    """What Steam's list of changes says since the last look."""

    offers: dict[int, Offer] = field(default_factory=dict)
    gone: set[int] = field(default_factory=set)      # changed and not (or no longer) free
    apps: Optional[set[int]] = None                  # changed apps; ``None``: too many to tell
    changed: int = 0
    number: int = 0
    top: int = 0
    packages: set[int] = field(default_factory=set)            # v2.1.9: every changed or new package ...
    details: dict[int, dict] = field(default_factory=dict)     # ... and what Steam tells everybody about them
    lost: bool = False                                         # too long ago: there were more changes than these


def read_news(stream: Any, state: LiveState, now: float, keep_on: Callable[[], bool]) -> News:
    offers: dict[int, Offer] = {}
    named: set[int] = set()
    details: dict[int, dict] = {}
    changed = 0
    newest = stream.changes(state.number or 1)
    answer: Changes = newest
    if newest.packages_lost or not state.number:
        for back in LOOK_BACK:
            answer = stream.changes(max(1, newest.number - back))
            if not answer.packages_lost:
                break
    top = state.top

    def take(packages: list[dict[str, Any]]) -> None:
        for package in packages:
            number = _int(package.get("packageid"), 0, 0, 2**31)
            if number:
                named.add(number)
                details[number] = package
            offer = offer_from(package, now)
            if offer is not None:
                offers[offer.subid] = offer

    if not answer.packages_lost:
        named.update(answer.packages)
        changed = len(answer.packages)
        for packages, _exist in stream.packages(answer.packages, keep_on):
            take(packages)
        top = max([top, *answer.packages])
    if newest.packages_lost and state.top:
        # A long break: ask for the numbers that did not exist back then.
        empty, begin = 0, state.top + 1
        for packages, exist in stream.packages(range(begin, begin + PROBE_MAX), keep_on):
            take(packages)
            empty = 0 if exist else empty + 250
            changed += exist
            top = max([top, *(p.get("packageid", 0) for p in packages)])
            if empty >= PROBE_GAP:
                break
    apps = None if newest.apps_lost or not state.number else set(newest.apps)
    return News(offers, set(answer.packages) - set(offers), apps, changed, newest.number, top,
                named, details, newest.packages_lost or not state.number)


def finds_first(rows: list, front: dict[str, int], key: Callable[[Any], str]) -> list:
    """The list in its own order, with the finds moved to the top."""
    if not front:
        return rows
    top = [r for r in rows if key(r) in front]
    return sorted(top, key=lambda r: front[key(r)]) + [r for r in rows if key(r) not in front] if top else rows


class LiveFinder:
    """Looks every few minutes on a thread of its own; the owner calls :meth:`tick` once a second."""

    def __init__(self, path: Callable[[], Path], options: Callable[[], LiveOptions], *,
                 on_change: Callable[[], None] = lambda: None,
                 on_look: Callable[[Look], None] = lambda _look: None,
                 fetch_items: Optional[Callable[[list[int]], dict[int, dict]]] = None,
                 count: Callable[[list[int]], dict[int, int]] = lambda _ids: {},
                 catalog_on: Callable[[], bool] = lambda: False,
                 take_apps: Callable[[dict[int, dict]], None] = lambda _items: None,
                 take_packages: Callable[[set[int], dict[int, dict], bool], None] = lambda _ids, _details, _lost: None,
                 rests: Callable[[], bool] = lambda: False,
                 open_stream: Callable[[], Any] = SteamStream.open, clock: Callable[[], float] = time.time) -> None:
        self._path, self._options, self._on_change, self._on_look = path, options, on_change, on_look
        self._fetch, self._count, self._open, self._clock = fetch_items or self._store_items, count, open_stream, clock
        self._catalog_on, self._take_apps, self._take_packages = catalog_on, take_apps, take_packages
        self.rests = rests                        # v1.9.7: no look by itself after "Stop everything"
        self._apps_due: set[int] = set()          # changed apps the catalog does not have yet
        self._apps_known: dict[int, dict] = {}    # Store answers this look needed anyway
        self._apps_lock = threading.Lock()
        self.apps_kept = 0                        # catalog entries refreshed since the program started
        self._lock = threading.Lock()
        self._state = load_state(path())
        self._from = path()
        self.stop = threading.Event()
        self.busy = False
        self.error = ""
        self._failed = 0
        self.next_at = clock() + FIRST_DELAY

    @staticmethod
    def _store_items(ids: list[int]) -> dict[int, dict]:
        from . import catalog
        return catalog.fetch_store_items(ids)

    # -- what others see --------------------------------------------------------------------------------------
    @property
    def last_check(self) -> float:
        return self._state.last_check

    @property
    def waiting(self) -> int:
        return len(self._state.waiting)

    def finds(self) -> list[Find]:
        """Newest first, what ends soon before everything else."""
        now = self._clock()
        rows = [f for f in list(self._state.finds.values()) if not 0 < f.ends <= now]
        return sorted(rows, key=lambda f: (f.ends == 0, f.ends or -f.found))

    def items(self, flt: Any) -> list[FreeItem]:
        """Finds that fit the kinds and features chosen for the list."""
        word = (flt.term or "").strip().lower()
        return [f.item() for f in self.finds()
                if getattr(flt, f"include_{f.kind}", True) and not (flt.only_achievements and f.achievements == 0)
                and not (flt.only_trading_cards and not f.cards) and (not word or word in f.name.lower())]

    def front(self) -> dict[str, int]:
        """Place of every find that is added before everything else, by its key."""
        first = self._options().first
        if first == FIRST_OFF:
            return {}
        return {f.item().key: i for i, f in enumerate(self.finds()) if first == FIRST_ALL or f.ends}

    # -- the clock ------------------------------------------------------------------------------------------------
    def tick(self) -> None:
        if self._options().on and not self.busy and self._clock() >= self.next_at and not env_disabled() \
                and not self.rests():
            self.look_now()

    def options_changed(self) -> None:
        self.next_at = min(self.next_at, max(self._clock(), self.last_check + self._options().minutes * 60.0))
        self._on_change()

    def look_now(self) -> bool:
        with self._lock:
            if self.busy or self.stop.is_set():
                return False
            self.busy = True
        threading.Thread(target=self._work, name="free-live", daemon=True).start()
        return True

    def close(self) -> None:
        self.stop.set()

    def reread(self) -> None:
        """The data folder has changed."""
        if not self.busy:
            self._state, self._from = load_state(self._path()), self._path()

    # -- the work ---------------------------------------------------------------------------------------------------
    def _work(self) -> None:
        self._on_change()
        look = None
        try:
            look = self.look()
            self.error, self._failed = "", 0
        except (StreamError, OSError, RuntimeError) as exc:
            self.error = str(exc) or exc.__class__.__name__
            self._failed += 1
        except Exception as exc:  # noqa: BLE001 - the next look tries again
            self.error = f"{exc.__class__.__name__}: {exc}"
            self._failed += 1
            dlog_warn("free", f"live: {self.error}")
        pause = self._options().minutes * 60.0
        if self._failed:
            pause = max(pause, min(RETRY_MAX, 60.0 * 2 ** min(self._failed - 1, 6)))
        self.next_at = self._clock() + pause
        self.busy = False
        if look is not None:
            self._on_look(look)
        self._on_change()
        if look is not None:
            self.keep_apps()

    def keep_apps(self) -> None:
        """Hand the changed apps to the catalog. What fails is asked again after the next look."""
        if not self._apps_lock.acquire(blocking=False):
            return
        try:
            if not (self._options().catalog and self._catalog_on()):
                self._apps_due.clear()
                self._apps_known = {}
                return
            known, self._apps_known = self._apps_known, {}
            if known:
                self._hand_over(known)
            todo = sorted(self._apps_due)
            for start in range(0, len(todo), ITEMS_BATCH):
                if start and self.stop.wait(APPS_PAUSE) or self.stop.is_set() or self.rests():
                    return
                part = todo[start:start + ITEMS_BATCH]
                answers = self._fetch(part)
                self._hand_over({a: answers.get(a, {"success": 0}) for a in part})
        except Exception as exc:  # noqa: BLE001 - the finds are safe, the catalog has its daily update
            dlog_warn("free", f"live catalog: {exc.__class__.__name__}: {exc}")
        finally:
            self._apps_lock.release()
        self._on_change()

    def _hand_over(self, items: dict[int, dict]) -> None:
        self._take_apps(items)
        self._apps_due.difference_update(items)
        self.apps_kept += len(items)

    def look(self) -> Look:
        """One visit: read the changes, ask the Store about free packages, remember the result."""
        options, now, state = self._options(), self._clock(), self._state
        with self._open() as stream:
            news = read_news(stream, state, now, lambda: not self.stop.is_set())
        if self.stop.is_set():
            return Look()
        self._take_packages(news.packages, news.details, news.lost)     # v2.1.9: the package catalog
        look, offers = Look(changed=news.changed, free=len(news.offers)), news.offers
        waiting = {s: o for s, o in state.waiting.items() if s not in news.gone}
        finds = {s: replace(f, ends=offers[s].ends) if s in offers else f
                 for s, f in state.finds.items() if s not in news.gone}
        recheck = news.apps is None or now - state.last_recheck >= options.recheck_hours * 3600.0
        due = {s: o for s, o in waiting.items()
               if recheck or 0 < o.starts <= now or not news.apps.isdisjoint(o.apps)}
        asked = {**due, **{s: o for s, o in offers.items() if s not in finds}}
        ids = sorted({a for o in asked.values() for a in o.apps})
        store: dict[int, dict] = {}
        for start in range(0, len(ids), ITEMS_BATCH):
            if self.stop.is_set():
                return Look()
            store.update(self._fetch(ids[start:start + ITEMS_BATCH]))
        for subid, offer in asked.items():
            verdict, find = judge(offer, store, now)
            waiting.pop(subid, None)
            if verdict == FIND and find is not None:
                look.fresh.append(find)
            elif verdict == WAIT and options.unreleased:
                waiting[subid] = offer
        unknown = [f.appid for f in look.fresh if f.achievements is None]
        counts = self._count(unknown) if unknown else {}
        for find in look.fresh:
            if find.achievements is None:
                find.achievements = counts.get(find.appid)
            finds[find.subid] = find
        fresh = LiveState(news.number, news.top, now, now if recheck else state.last_recheck, waiting, finds)
        fresh.tidy(now, options.keep_days)
        if self._path() == self._from:
            self._state = fresh
            self.save()
            self._apps_known = store
            self._apps_due.update(news.apps or ())
            self._apps_due.difference_update(sorted(self._apps_due)[:-APPS_MAX])
        return look

    def save(self) -> None:
        try:
            safe_store.atomic_write_json(self._from, self._state.to_json(), indent=None)
        except OSError as exc:
            dlog_warn("free", f"live state not saved: {exc}")
