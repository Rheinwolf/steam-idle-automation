"""Every package of Steam in ``steam_cache.db`` (v4.6.2), next to the catalog with every app.

Steam numbers its packages from 1 upwards, about two million by now. Nobody hands out the list, so the
numbers are asked for one after the other, without an account:

* ``listed``   the packages the Store shows in its own list,
* ``bundles``  every bundle number,
* ``shop``     every package number at the Store: name, price, what is inside, for all it shows,
* ``hidden``   every package number at Steam's product database: what it tells everybody about packages
  the Store does not show (keys, gifts, old editions). About many it says only that they exist.

One such walk takes hours, is written down after every question and goes on where it stopped. After that
Steam's list of changes (:mod:`free_live`) names what is new or different every few minutes, and a short
walk now and then asks again for the prices. Nothing is lost: a package that leaves the Store moves to
the other list with its name and contents.

Document ``steam_packages``: the maps ``shop`` (key ``sub:469`` / ``bundle:232``, rows like
:func:`bundles._to_row`) and ``hidden`` (``[name, AppIDs, billing, license, status]``) and a head with the
place of the walk. It is never read as a whole: there are hundreds of thousands of rows.

The Flutter app follows the same rules in ``lib/core/steam_packages.dart``.
"""
from __future__ import annotations

import json
import threading
import time
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

from . import bundles, cache_manager as cm, cache_store, free_live, give_way
from .bundles import BATCH, BUNDLE, SUB, BundleError, Pack, _int
from .debug_log import dlog_info, dlog_warn
from .steam_stream import SteamStream, StreamError

DOC = "steam_packages"
CACHE_FILE = DOC + ".json"
SHOP, HIDDEN = "shop", "hidden"                     # the two maps
STORE, ALL = "store", "all"                         # scopes; the third one is HIDDEN
SCOPES = (HIDDEN, ALL, STORE)
P_LISTED, P_BUNDLES, P_SHOP, P_HIDDEN = "listed", "bundles", "shop", "hidden"
PHASES = {STORE: (P_LISTED, P_BUNDLES), ALL: (P_LISTED, P_BUNDLES, P_SHOP),
          HIDDEN: (P_LISTED, P_BUNDLES, P_SHOP, P_HIDDEN)}
FULL, QUICK = "full", "quick"
BLOCK = 250                     # numbers per question to the product database
GUESS = {P_LISTED: 4_000, P_BUNDLES: 117_000, P_SHOP: 2_000_000, P_HIDDEN: 2_000_000}   # before the end is known
EMPTY_BUNDLES, EMPTY_KNOWN, EMPTY_BLIND = bundles.EMPTY_STOP, 4, 50     # empty questions in a row = the end
LAST_NUMBER = 20_000_000
DUE_MAX = 60_000                # changed packages kept while something else runs
AUTO_HOURS = 24.0               # the rule "automatic": prices once a day
FIRST_DELAY, RETRY_SECONDS = 60.0, 1800.0
MAX_FAILURES = 6

LIMITS = {"pkgs_full_days": (30, 1, 365), "pkgs_recent": (100_000, 0, 1_000_000), "pkgs_pause_ms": (500, 250, 10_000),
          "pkgs_minutes": (5, 1, 1440)}
SWITCHES = {"pkgs_on": False, "pkgs_paused": False, "pkgs_stream": True, "pkgs_single": False}

OFF, IDLE, RUNNING, LIVE, PAUSED, WAITING = "off", "idle", "running", "live", "paused", "waiting"


def options_from(settings: Any) -> dict[str, Any]:
    """The checked options; whatever makes no sense becomes the recommended value."""
    out: dict[str, Any] = {}
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(int(float(getattr(settings, key, default))), high))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    out.update({key: bool(getattr(settings, key, default)) for key, default in SWITCHES.items()})
    scope = getattr(settings, "pkgs_scope", HIDDEN)
    out["pkgs_scope"] = scope if scope in SCOPES else HIDDEN
    return out


# -- one package ---------------------------------------------------------------------------------------
def shop_row(item: Any) -> Optional[tuple[str, list]]:
    """``(key, row)`` of whatever the Store shows, free and unpriced ones too (price 0 and -1)."""
    if not isinstance(item, dict) or _int(item.get("success")) != 1 or item.get("visible") is False:
        return None
    pack = bundles.parse_item(item)
    if pack is not None:
        return pack.key, bundles._to_row(pack)
    kind, number = {1: SUB, 2: BUNDLE}.get(_int(item.get("item_type"), -1)), _int(item.get("id"))
    if kind is None or number <= 0:
        return None
    option = item.get("best_purchase_option") if isinstance(item.get("best_purchase_option"), dict) else {}
    price = 0 if item.get("is_free") is True else _int(option.get("final_price_in_cents"), -1)
    apps = sorted({_int(a) for a in item.get("included_appids") or [] if _int(a) > 0})
    # the last entry marks it as nothing for the pack search: no price, no game inside, or a parcel by post
    return f"{kind}:{number}", [str(item.get("name") or "").strip()[:200], price, max(0, price), 0,
                                _int(option.get("included_game_count")), apps, 0, 0, -1, 0, 0, 1]


def hidden_row(package: dict, name: str = "") -> list:
    apps = package.get("appids") if isinstance(package.get("appids"), dict) else {}
    ids = sorted({a for a in (_int(v) for v in apps.values()) if a > 0})
    return [name, ids, _int(package.get("billingtype"), -1), _int(package.get("licensetype"), -1),
            _int(package.get("status"), -1)]


def _number(key: str) -> int:
    return _int(key.rpartition(":")[2])


# -- what the pack search gets ---------------------------------------------------------------------------
def packs(path: Path, single: bool = False) -> dict[str, Pack]:
    """Everything on sale with two games or more (``single``: with one, too)."""
    out: dict[str, Pack] = {}
    for count, (key, text) in enumerate(cache_store.iter_map(path, SHOP), 1):
        if count % 400 == 0:
            give_way.breathe()
        row = json.loads(text)
        if len(row) == 11 and row[4] >= (1 if single else 2):
            pack = bundles._from_row(key, row)
            if pack is not None:
                out[key] = pack
    return out


def shelf(folder: Path, settings: Any) -> bundles.Shelf:
    """The stock of the pack search: this catalog once its bundles are complete, before that the own list."""
    born = bundles.generation()
    old = bundles.load(folder / bundles.CACHE_FILE)
    opts = options_from(settings)
    if not opts["pkgs_on"]:
        return old
    head = cache_store.load_head(folder / CACHE_FILE)
    ready = _stamp(head, "bundles_at")
    if not ready:
        return old
    known = packs(folder / CACHE_FILE, opts["pkgs_single"])
    if not _stamp(head, "full"):        # the first walk is not through: what the old list has stays
        known = {**old.packs, **known}
    return bundles.Shelf(known, _stamp(head, "t") or ready, _stamp(head, "full"), born=born, kept=True)


def _stamp(head: dict, key: str) -> float:
    value = head.get(key)
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


# -- what the settings show ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Status:
    state: str = OFF
    walk: str = ""              # FULL | QUICK while one is unfinished
    phase: str = ""
    done: int = 0               # questions of this walk
    total: int = 0
    seconds: float = 0.0        # left, a guess
    bundles: int = 0
    subs: int = 0               # packages the Store shows
    hidden: int = 0             # packages known from the product database
    exist: int = 0              # package numbers that exist at all, 0 = not counted yet
    waiting: int = 0            # changed packages still to be asked for
    live: int = 0               # packages renewed by the stream since the program started
    live_at: float = 0.0
    updated: float = 0.0
    full: float = 0.0
    error: str = ""
    until: float = 0.0          # when a failed walk is tried again

    @property
    def busy(self) -> bool:
        return self.state in (RUNNING, LIVE)


class PackageCatalog:
    """One worker for both windows. The owner calls :meth:`tick` once a second; everything slow has a thread."""

    def __init__(self, path: Callable[[], Path], settings: Any, *, changed: Callable[[], None] = lambda: None,
                 save: Callable[[], None] = lambda: None,
                 language: Callable[[], str] = lambda: "english",
                 opener: Callable[..., Any] = urllib.request.urlopen,
                 open_stream: Callable[[], Any] = SteamStream.open, clock: Callable[[], float] = time.time,
                 pause: Optional[Callable[[float], Any]] = None) -> None:
        self._path_of, self._settings, self._changed, self._save = path, settings, changed, save
        self._language, self._opener, self._open_stream, self._clock = language, opener, open_stream, clock
        self._stop = threading.Event()
        self._pause = pause or self._stop.wait
        self._lock = threading.Lock()
        self._due: dict[int, Optional[dict]] = {}       # changed packages and what the product database says
        self._thread: Optional[threading.Thread] = None
        self._path: Optional[Path] = None
        self._head: dict[str, Any] = {}
        self._gen = 0
        self._closed = False
        self._retry_at = clock() + FIRST_DELAY
        self._look_at = clock() + FIRST_DELAY
        self._speed: list[float] = []
        self._search = self._searched()
        self._wanted: Optional[str] = None
        self.held = False
        self.status = Status()

    def _searched(self) -> tuple[bool, bool]:
        """The options that change what the pack search shows."""
        opts = self.options()
        return opts["pkgs_on"], opts["pkgs_single"]

    # -- options and state ------------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return options_from(self._settings)

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    @property
    def wants_stream(self) -> bool:
        opts = self.options()
        return opts["pkgs_on"] and opts["pkgs_stream"] and not self._closed

    def _set(self, **values: Any) -> None:
        self.status = replace(self.status, **values)
        self._changed()

    def _read_head(self) -> None:
        """What the file says; again after the folder moved or the cache was emptied."""
        path = self._path_of()
        self._head, self._path = cache_store.load_head(path), path
        due = self._head.get("due")
        with self._lock:
            for number in due if isinstance(due, list) else ():
                if _int(number) > 0:
                    self._due.setdefault(_int(number), None)

    def _show(self, **more: Any) -> None:
        h, n = self._head, self._head.get("n") if isinstance(self._head.get("n"), dict) else {}
        blocks = h.get("blocks") if isinstance(h.get("blocks"), list) else []
        self._set(**{**dict(
            walk=h.get("walk") or "", phase=h.get("phase") or "", bundles=_int(n.get("bundles")), subs=_int(n.get("subs")),
            hidden=_int(n.get("hidden")), exist=sum(map(_int, blocks)), waiting=len(self._due),
            updated=_stamp(h, "t"), full=_stamp(h, "full"), live_at=_stamp(h, "live_at")), **more})

    def refresh_status(self) -> None:
        """Not while something runs, and not on the window's thread the first time: reads the file."""
        if self.running:
            return
        if self._path != self._path_of():
            self._read_head()
        opts = self.options()
        state = OFF if not opts["pkgs_on"] else PAUSED if opts["pkgs_paused"] else \
            WAITING if self.status.error else IDLE
        self._show(state=state)

    # -- buttons ------------------------------------------------------------------------------------------
    def start(self, full: bool = False) -> bool:
        """By hand: switches the catalog on, goes on with an unfinished walk or begins a new one."""
        if not self._settings.pkgs_on or self._settings.pkgs_paused:
            self._settings.pkgs_on, self._settings.pkgs_paused = True, False
            self._save()
        walk = FULL if full else ""
        if self._begin(walk):
            return True
        if self.status.state == LIVE:               # it is just adding changes: right after that
            self._wanted = walk
        return False

    def pause(self) -> None:
        """Stops until somebody presses start; the place is kept."""
        self._settings.pkgs_paused = True
        self._save()
        self._stop.set()
        if not self.running:
            self._set(state=PAUSED)

    def halt(self) -> None:
        """Ends what runs now ("Stop everything"); automatic starts are the owner's matter (``held``)."""
        self._stop.set()

    def options_changed(self) -> None:
        opts = self.options()
        if not opts["pkgs_on"] or opts["pkgs_paused"]:
            self._stop.set()
        self._retry_at = min(self._retry_at, self._clock())
        self._look_at = min(self._look_at, self._clock() + opts["pkgs_minutes"] * 60)
        if self._search != self._searched():
            self._search = self._searched()
            bundles.forget()
        self.look_up()

    def look_up(self) -> None:
        """How far it came last time; reads the file on a helper thread."""
        threading.Thread(target=self.refresh_status, name="packages-state", daemon=True).start()

    def forget(self) -> None:
        """The cache is being emptied: nothing that still runs may write into it, and nobody who deletes
        hours of work wants it to begin again by itself a minute later."""
        if self._settings.pkgs_on and not self._settings.pkgs_paused:
            self._settings.pkgs_paused = True
            self._save()
        with self._lock:
            self._gen += 1
            self._due.clear()
        self._stop.set()
        self._path, self._head = None, {}
        self.status = Status(state=PAUSED if self._settings.pkgs_on else OFF)
        self._retry_at = self._clock() + FIRST_DELAY
        bundles.forget()

    def close(self, wait: float = 3.0) -> None:
        self._closed = True
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=wait)

    # -- the stream ---------------------------------------------------------------------------------------
    def take(self, numbers: Iterable[int], details: dict[int, dict], lost: bool = False) -> None:
        """Steam's list of changes names these packages. ``lost``: there were more than it remembers."""
        if not self.wants_stream:
            return
        with self._lock:
            for number in numbers:
                self._due[number] = details.get(number)
            for number in sorted(self._due)[:-DUE_MAX]:
                del self._due[number]
                lost = True
            due = sorted(self._due)
            gen = self._gen
        head: dict[str, Any] = {"due": due}
        if lost:
            head["gap"] = True
        try:
            if gen == self._gen and (due or lost):
                self._head.update(head)
                cache_store.write_rows(self._path_of(), {}, head=head)
        except OSError as exc:
            dlog_warn("packages", f"stream: {exc}")
        if due and not self.status.error:
            self._retry_at = min(self._retry_at, self._clock())     # no need to wait for the next minute
        self._set(waiting=len(due))

    def _look(self) -> None:
        """The own look at the list of changes, for when Free Packages does not listen."""
        state = free_live.LiveState(_int(self._head.get("number")), _int(self._head.get("top")))
        with self._open_stream() as stream:
            news = free_live.read_news(stream, state, self._clock(), lambda: not self._stop.is_set())
        if not self._stop.is_set():
            self._write({}, head={"number": news.number})
            self.take(news.packages, news.details, news.lost)

    # -- the clock ------------------------------------------------------------------------------------------
    def tick(self) -> None:
        opts, now = self.options(), self._clock()
        if self._closed:
            return
        if not opts["pkgs_on"] or opts["pkgs_paused"] or self.held:
            if self.running:
                self._stop.set()
            return
        if self._wanted is not None and not self.running:
            walk, self._wanted = self._wanted, None
            self._begin(walk)
        elif not self.running and (now >= self._retry_at or self._own_look_due(opts, now)):
            self._begin(None)

    def _own_look_due(self, opts: dict[str, Any], now: float) -> bool:
        """Free Packages reads the same list; its looks count when they come often enough."""
        s = self._settings
        served = getattr(s, "free_live", False) and getattr(s, "free_live_minutes", 5) <= opts["pkgs_minutes"]
        return opts["pkgs_stream"] and not served and now >= self._look_at and not free_live.env_disabled()

    def _next_walk(self, opts: dict[str, Any], now: float) -> str:
        """Which walk is due by itself."""
        h = self._head
        if h.get("walk") in (FULL, QUICK):
            return h["walk"]
        if not _stamp(h, "full") or h.get("scope") != opts["pkgs_scope"] and h.get("scope") != HIDDEN:
            return FULL
        rule = cm.rule_for(getattr(self._settings, "cache_refresh", {}) or {}, DOC)
        if rule.unit == cm.UNIT_NEVER:
            return ""
        if now - _stamp(h, "full") >= opts["pkgs_full_days"] * 86400:
            return FULL
        span = cm.interval_seconds(DOC, rule) or AUTO_HOURS * 3600
        return QUICK if h.get("gap") or now - _stamp(h, "t") >= span else ""

    def _begin(self, walk: Optional[str]) -> bool:
        """``None`` = whatever is due, "" = by hand, go on or a short walk, FULL = from the first number."""
        with self._lock:
            if self._closed or self.running:
                return False
            self._stop.clear()
            self._thread = threading.Thread(target=self._work, args=(walk, self._gen), name="packages", daemon=True)
            self._thread.start()
        return True

    # -- the work ---------------------------------------------------------------------------------------------
    def _work(self, asked: Optional[str], gen: int) -> None:
        opts, error = self.options(), ""
        try:
            if self._path != self._path_of():
                self._read_head()
            now = self._clock()
            if asked is None:
                walk = self._next_walk(opts, now) if now >= self._retry_at else ""
            else:
                walk = asked or self._head.get("walk") or (QUICK if _stamp(self._head, "full") else FULL)
            if asked is None and not walk and self._own_look_due(opts, now):
                self._look_at = now + opts["pkgs_minutes"] * 60
                self._look()
            if walk:
                self._walk(walk, opts, gen, restart=asked == FULL)
            elif self._due:
                self._set(state=LIVE, error="")
                self._drain(opts, gen)
        except (BundleError, StreamError, OSError) as exc:
            error = str(exc) or exc.__class__.__name__
        except Exception as exc:  # noqa: BLE001 - an odd answer must not end the program
            error = f"{exc.__class__.__name__}: {exc}"
        if error:
            dlog_warn("packages", error)
        now = self._clock()
        self._retry_at = now + (RETRY_SECONDS if error else 60.0)
        if gen != self._gen:
            self._path = None
            self._changed()
            return
        opts = self.options()
        state = OFF if not opts["pkgs_on"] else PAUSED if opts["pkgs_paused"] else WAITING if error else IDLE
        self._show(state=state, error=error, until=self._retry_at if error else 0.0, seconds=0.0)

    def _write(self, parts: dict[str, dict], gone: Optional[dict[str, list]] = None,
               head: Optional[dict[str, Any]] = None, gen: Optional[int] = None) -> None:
        with self._lock:                                # never after the cache was emptied
            if gen is not None and gen != self._gen:
                return
            self._head.update(head or {})
            cache_store.write_rows(self._path or self._path_of(), parts, gone, {"version": 1, **(head or {})})

    def _ask(self, work: Callable[[], Any]) -> Any:
        """One question with patience; ``None`` = stopped meanwhile."""
        failures = 0
        while not self._stop.is_set():
            give_way.breathe()
            try:
                return work()
            except (BundleError, StreamError, OSError) as exc:
                failures += 1
                if failures >= MAX_FAILURES:
                    raise
                text = str(exc)
                self._pause(min(300.0, 60.0 * failures) if "429" in text or "403" in text else 5.0 * failures)
        return None

    def _keep_shop(self, items: list[dict], gen: int, head: dict[str, Any],
                   details: Optional[dict[int, Optional[dict]]] = None) -> int:
        """Write down what the Store said about these numbers. Returns how many it shows."""
        shown = dict(r for r in map(shop_row, items) if r)
        names = {}
        for item in items:
            kind = {1: SUB, 2: BUNDLE}.get(_int(item.get("item_type"), -1))
            if kind and _int(item.get("id")) > 0:
                names[f"{kind}:{_int(item.get('id'))}"] = str(item.get("name") or "").strip()[:200]
        path, asked = self._path or self._path_of(), list(names)
        had, dark = cache_store.load_entries(path, SHOP, asked), cache_store.load_entries(path, HIDDEN, asked)
        hidden: dict[str, list] = {}
        for key in asked:
            if key in shown:
                continue
            package = (details or {}).get(_number(key)) if key.startswith(SUB) else None
            before = dark.get(key) or ([had[key][0], had[key][5], -1, -1, -1] if key in had else None)
            name = names[key] or (before[0] if before else "")
            if package:
                hidden[key] = hidden_row(package, name)
                hidden[key][1] = hidden[key][1] or (before[1] if before else [])
            elif before or name:
                hidden[key] = [name, *(before[1:] if before else ([], -1, -1, -1))]
        lost = [k for k in had if k not in shown]
        head["n"] = self._count(new=[k for k in shown if k not in had], lost=lost,
                                hidden=len([k for k in hidden if k not in dark]) - len([k for k in shown if k in dark]))
        self._write({SHOP: {k: v for k, v in shown.items() if v != had.get(k)}, HIDDEN: {k: v for k, v in hidden.items() if v != dark.get(k)}},
                    {SHOP: lost, HIDDEN: [k for k in shown if k in dark]}, head, gen)
        return len(shown)

    def _count(self, new: Iterable[str] = (), lost: Iterable[str] = (), hidden: int = 0) -> dict[str, int]:
        n = dict(self._head.get("n") or {})
        for keys, sign in ((new, 1), (lost, -1)):
            for key in keys:
                kind = "bundles" if key.startswith(BUNDLE) else "subs"
                n[kind] = max(0, _int(n.get(kind)) + sign)
        n["hidden"] = max(0, _int(n.get("hidden")) + hidden)
        return n

    def _recount(self) -> dict[str, int]:
        path, n = self._path or self._path_of(), {"bundles": 0, "subs": 0}
        for key in cache_store.iter_keys(path, SHOP):
            n["bundles" if key.startswith(BUNDLE) else "subs"] += 1
        n["hidden"] = cache_store.count_rows(path, HIDDEN)
        return n

    def _fetch(self, kind: str, numbers: list[int]) -> list[dict]:
        name = "bundleid" if kind == BUNDLE else "packageid"
        return bundles.fetch_items([{name: i} for i in numbers], self._opener, self._language())

    def _drain(self, opts: dict[str, Any], gen: int) -> None:
        """Ask the Store about the packages the stream named."""
        done = 0
        while self._due and not self._stop.is_set() and gen == self._gen:
            with self._lock:
                part = {i: self._due[i] for i in sorted(self._due)[-BATCH:]}      # the newest first
            items = self._ask(lambda: self._fetch(SUB, list(part)))
            if items is None:
                break
            with self._lock:
                for number, seen in part.items():
                    if self._due.get(number, 0) is seen:            # else it changed once more
                        del self._due[number]
                due = sorted(self._due)
            head = {"due": due, "live_at": round(self._clock(), 1), "top": max(_int(self._head.get("top")), *part)}
            self._keep_shop(items, gen, head, part if opts["pkgs_scope"] == HIDDEN else None)
            done += len(part)
            self._show(live=self.status.live + len(part))
            self._pause(opts["pkgs_pause_ms"] / 1000)
        if done:
            dlog_info("packages", f"stream: {done} packages renewed")
            if _stamp(self._head, "bundles_at"):    # the pack search reads this list already
                bundles.forget()

    # -- walking through the numbers -----------------------------------------------------------------------------
    def _known(self, kind: str) -> list[int]:
        path = self._path or self._path_of()
        return sorted(_number(k) for k in cache_store.iter_keys(path, SHOP) if k.startswith(kind + ":"))

    def _plan(self, phase: str, walk: str, opts: dict[str, Any]) -> tuple[list[int], int, int, int]:
        """``(known numbers to ask for one by one, first number of the range, its size, where the end should be)``"""
        top, size = _int(self._head.get("top")), BLOCK if phase == P_HIDDEN else BATCH
        known = self._known(BUNDLE if phase == P_BUNDLES else SUB) if phase in (P_BUNDLES, P_SHOP) else []
        end = max(known[-1] if known else 0, top if phase != P_BUNDLES else 0)
        if walk == FULL or phase in (P_HIDDEN, P_SHOP) and not end:
            return [], 1, size, end
        first = max(1, end + 1 - (opts["pkgs_recent"] // 10 if phase == P_BUNDLES else opts["pkgs_recent"]))
        first = (first - 1) // size * size + 1
        return [i for i in known if i < first], first, size, end

    def _questions(self, phase: str, walk: str, opts: dict[str, Any], pos: int) -> int:
        """About how many questions are left in a phase."""
        if phase == P_LISTED:
            return max(0, GUESS[phase] - pos) // bundles.PAGE
        known, first, size, end = self._plan(phase, walk, opts)
        far = max(end, GUESS[phase] if not end or walk == FULL and phase == P_BUNDLES else 0) + EMPTY_KNOWN * size
        return len([i for i in known if i > pos]) // size + max(0, far - max(first - 1, pos)) // size + 1

    def _steps(self, known: list[int], first: int, size: int, pos: int) -> Iterator[tuple[list[int], bool]]:
        """``(numbers, are they part of the range)``, going on behind ``pos``."""
        left = [i for i in known if i > pos]
        for i in range(0, len(left), size):
            yield left[i:i + size], False
        start = max(first, pos // size * size + 1)
        while start <= LAST_NUMBER:
            yield list(range(start, start + size)), True
            start += size

    def _find_top(self) -> None:
        """The newest package number, from the list of changes. Without it the walk feels its way to the end."""
        try:
            with self._open_stream() as stream:
                newest = stream.changes(1).number
                named = stream.changes(max(1, newest - 5_000)).packages
            if named and max(named) > _int(self._head.get("top")):
                self._head["top"] = max(named)
        except (StreamError, OSError) as exc:
            dlog_warn("packages", f"newest number: {exc}")

    def _walk(self, walk: str, opts: dict[str, Any], gen: int, restart: bool) -> None:
        phases = PHASES[opts["pkgs_scope"]]
        fresh = restart or self._head.get("walk") != walk
        if not free_live.env_disabled():
            self._find_top()
        head: dict[str, Any] = {"walk": walk, "top": _int(self._head.get("top")), "n": self._recount()}
        if fresh or self._head.get("phase") not in phases:
            head.update(phase=phases[0], pos=0, began=round(self._clock(), 1), scope=opts["pkgs_scope"])
            if walk == QUICK:
                head["scope"] = self._head.get("scope") or opts["pkgs_scope"]
        # both maps exist from the start: asking for entries of a missing one reads the whole document
        self._write({SHOP: {}, HIDDEN: {}}, head=head, gen=gen)
        self._speed, done = [], 0
        at = phases.index(self._head["phase"])
        ahead = {p: self._questions(p, walk, opts, _int(self._head.get("pos")) if i == at else 0)
                 for i, p in enumerate(phases) if i >= at}
        dlog_info("packages", f"{walk} walk from {self._head['phase']} {self._head.get('pos')}")
        last = self._clock()

        def moved(phase: str) -> None:
            nonlocal done, last
            done, now = done + 1, self._clock()
            self._speed = [*self._speed[-49:], now - last]
            last = now
            ahead[phase] = max(1, ahead[phase] - 1)
            left = sum(ahead.values())
            pace = sum(self._speed) / len(self._speed)
            self._show(state=RUNNING, error="", done=done, total=done + left, seconds=left * pace)
        self._show(state=RUNNING, error="", done=0, total=sum(ahead.values()), seconds=0.0)
        for i in range(at, len(phases)):
            phase = phases[i]
            if not self._phase(phase, walk, opts, gen, lambda: moved(phase)):   # noqa: B023 - used right here
                return                                                          # stopped; the place is written down
            ahead.pop(phase, None)
            head = {"pos": 0, "phase": phases[i + 1] if i + 1 < len(phases) else ""}
            if phase == P_BUNDLES:
                head["bundles_at"] = round(self._clock(), 1)
            self._write({}, head=head, gen=gen)
            bundles.forget()                        # an open pack search reads the new state
        now = round(self._clock(), 1)
        head = {"walk": "", "t": now, "gap": False}
        if walk == FULL:
            head.update(full=now, scope=opts["pkgs_scope"])
        self._write({}, head=head, gen=gen)
        bundles.forget()                            # only now is the old list out of the pack search
        n = self._head["n"]
        dlog_info("packages", f"{walk} walk done: {n}")

    def _phase(self, phase: str, walk: str, opts: dict[str, Any], gen: int, moved: Callable[[], None]) -> bool:
        """One pass through the numbers of a phase. False when it was stopped."""
        wait, pos = opts["pkgs_pause_ms"] / 1000, _int(self._head.get("pos"))
        if phase == P_LISTED:
            while True:
                page = self._ask(lambda: bundles.fetch_packages(pos, self._opener, self._language()))
                if page is None or gen != self._gen:
                    return False
                pos += bundles.PAGE
                self._keep_shop(page[0], gen, {"pos": pos})
                moved()
                if pos >= page[1] or not page[0]:
                    return True
                self._pause(wait)
        known, first, size, end = self._plan(phase, walk, opts)
        stop_after = EMPTY_BUNDLES if phase == P_BUNDLES else EMPTY_KNOWN if end else EMPTY_BLIND
        empty, stream = 0, None
        try:
            for numbers, ranged in self._steps(known, first, size, pos):
                if self._due and phase != P_HIDDEN:         # the stream goes first
                    self._drain(opts, gen)
                if phase == P_HIDDEN:
                    def ask() -> tuple[list[dict], int]:
                        nonlocal stream
                        if stream is None:
                            stream = self._open_stream()
                        try:
                            return next(iter(stream.packages(numbers)))      # noqa: B023 - used right here
                        except (StreamError, OSError):
                            stream.line.close()
                            stream = None
                            raise
                    answer = self._ask(ask)
                    if answer is None or gen != self._gen:
                        return False
                    found = answer[1]
                    self._keep_hidden(answer[0], numbers, found, gen)
                else:
                    items = self._ask(lambda: self._fetch(BUNDLE if phase == P_BUNDLES else SUB, numbers))  # noqa: B023
                    if items is None or gen != self._gen:
                        return False
                    found = self._keep_shop(items, gen, {"pos": numbers[-1]})
                moved()
                empty = 0 if found or not ranged or numbers[0] <= end else empty + 1
                if empty >= stop_after:
                    return True
                self._pause(wait / 4 if phase == P_HIDDEN else wait)
            return True
        finally:
            if stream is not None:
                stream.line.close()

    def _keep_hidden(self, found: list[dict], numbers: list[int], exist: int, gen: int) -> None:
        packages = {f"{SUB}:{_int(p.get('packageid'))}": p for p in found if _int(p.get("packageid")) > 0}
        path = self._path or self._path_of()
        shown, dark = cache_store.load_entries(path, SHOP, packages), cache_store.load_entries(path, HIDDEN, packages)
        rows = {}
        for key, package in packages.items():
            if key not in shown:
                rows[key] = hidden_row(package, dark[key][0] if key in dark else "")
                rows[key][1] = rows[key][1] or (dark[key][1] if key in dark else [])
        blocks = list(self._head.get("blocks") or [])
        at = (numbers[0] - 1) // BLOCK
        blocks += [0] * (at + 1 - len(blocks))
        blocks[at] = exist
        while blocks and not blocks[-1]:
            blocks.pop()
        head = {"pos": numbers[-1], "blocks": blocks, "n": self._count(hidden=len([k for k in rows if k not in dark]))}
        if exist:
            head["top"] = max(_int(self._head.get("top")), max((_number(k) for k in packages), default=0))
        self._write({HIDDEN: {k: v for k, v in rows.items() if v != dark.get(k)}}, None, head, gen)
