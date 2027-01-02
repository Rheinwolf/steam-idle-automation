"""The price history of everything on the Steam market (v2.4.4): every day since a thing exists, for all 460,000.

Steam only tells one thing at a time, so a full run takes weeks. That is why it works like this:

* off until somebody wants it, and before that it says how long it takes and how much room it needs,
* a file of its own (``market_history.db``): no other cache gets slower by it, and nobody waits for its lock,
* no list of what is done in memory. The file knows it, so the run goes on after any restart where it was,
* the person's own things first, then what is traded most (or another order),
* asked without a login. While the inventory or the market catalog talk to Steam it waits and says for whom,
* when Steam says "too many requests" it rests and is slower from then on.

A history is fetched once. After that every walk of the market catalog brings a new price for each thing, and
:func:`with_walks` hangs those on, so nobody has to ask 460,000 questions again. Nothing is ever deleted by itself.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sqlite3
import threading
import time
import zlib
from contextlib import contextmanager
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional

from . import cache_store, give_way, market as mk, market_catalog as mc, price_history as ph
from .debug_log import dlog_info, dlog_warn

DOC = "market_history"
FILE_NAME = DOC + ".db"
DAY = 86400
GB = 1024 ** 3
FIRST_DELAY = 120.0
BATCH = 200                     # things taken from the file at once
ORDERS = ("offers", "dear", "cheap", "name")
EVERY = (0, 30, 90, 180, 365)   # ask again after so many days, 0 = once
KEEPS = (0, 30, 90, 180, 365, 1825)             # days of history that are kept, 0 = all
BYTES_EACH = 1100               # measured on 24 Dec 2026 with things picked at random; the file's own mean is better
STEAM_SHARE = 0.72              # of everything on the market are cards, backgrounds and the like
ANSWER_SECONDS = 0.3
ODD_MOST = 5                    # strange answers in a row: then it is Steam and not the thing

# Steam lets these questions through about every 8 seconds (measured on 24 Dec 2026: 36 went through at 5 s, 78 at 6.5 s)
LIMITS = {"mh_pause": (8, 3, 60), "mh_rest_minutes": (5, 1, 60), "mh_min_offers": (0, 0, 1_000_000),
          "mh_min_price": (0.0, 0.0, 10_000.0), "mh_cap_gb": (10, 1, 500), "mh_min_free_gb": (5, 1, 500)}
SWITCHES = {"mh_on": False, "mh_paused": False, "mh_own_first": True, "mh_adapt": True}
CHOICES = {"mh_scope": mc.SCOPES + ("own",), "mh_order": ORDERS, "mh_days": EVERY, "mh_keep_days": KEEPS}

OFF, IDLE, RUNNING, PAUSED, RESTING, WAITING = mc.OFF, mc.IDLE, mc.RUNNING, mc.PAUSED, mc.RESTING, mc.WAITING
LISTING, BUSY_INVENTORY, BUSY_MARKET, NO_LIST, FULL, NO_ROOM = "listing", "inventory", "market", "no_list", "full", "no_room"
BUSY_WATCH = "watch"            # v2.6.1: the price alarm looks at its list
BUSY_CARDS = "cards"            # v3.9.8: the prices of the missing trading cards


def options_from(settings: Any) -> dict[str, Any]:
    """The checked options; whatever makes no sense becomes the recommended value."""
    out: dict[str, Any] = {key: max(low, min(mk.to_number(getattr(settings, key, default), default), high))
                           for key, (default, low, high) in LIMITS.items()}
    out.update({key: bool(getattr(settings, key, default)) for key, default in SWITCHES.items()})
    for key, values in CHOICES.items():
        value = getattr(settings, key, values[0])
        out[key] = value if value in values and not isinstance(value, bool) else values[0]
    for key in ("mh_only", "mh_skip"):
        out[key] = ", ".join(str(n) for n in sorted(mk.app_ids(getattr(settings, key, ""))))
    return out


# -- what belongs to it -----------------------------------------------------------------------------
def picker(opts: Mapping[str, Any], own: frozenset[str]) -> Callable[[int, str, int, int], bool]:
    """Is this thing wanted? By its game, market name, price in US cents and offers. Own things always are."""
    only, skip = mk.app_ids(opts["mh_only"]), mk.app_ids(opts["mh_skip"])
    scope, offers, cents = opts["mh_scope"], opts["mh_min_offers"], round(100 * opts["mh_min_price"])

    def wanted(app: int, name: str, price: int, count: int) -> bool:
        if mk.market_key(app, name) in own:
            return True
        return scope != "own" and app not in skip and (not only or app in only) and count >= offers and price >= cents \
            and (scope == "all" or (app == mk.STEAM_APP) == (scope == "steam"))
    return wanted


def listed(path: Path) -> Iterator[tuple[int, str, int, int]]:
    """(game, market name, price, offers) of everything in the market catalog, without ever holding all of it."""
    for app in sorted(mc.games_of(path)):
        for number, (name, text) in enumerate(cache_store.iter_map(path, mc.part_of(app))):
            if number % 200 == 0:
                give_way.breathe()
            row = json.loads(text)
            if isinstance(row, list) and len(row) == 6 and type(row[2]) is int and type(row[3]) is int:
                yield app, name, row[2], row[3]


@dataclass(frozen=True)
class Estimate:
    """What a run with these options would take."""
    things: int = 0
    seconds: float = 0.0
    size: int = 0
    guess: bool = False         # the market catalog is not complete yet


def estimate(path: Path, opts: Mapping[str, Any], own: Iterable[str] = (), each: float = 0.0) -> Estimate:
    """Reads the catalog: a second or two, not on the window's thread."""
    mine = frozenset(own)
    wanted, found = picker(opts, mine), 0
    for row in listed(path):
        found += wanted(*row)
    guess = not cache_store.load_head(path).get("full") and opts["mh_scope"] != "own"
    if opts["mh_scope"] == "own":
        found = max(found, len(mine))
    elif guess and not (opts["mh_only"] or opts["mh_min_offers"] or opts["mh_min_price"]):
        share = {"steam": STEAM_SHARE, "games": 1 - STEAM_SHARE}.get(opts["mh_scope"], 1.0)
        found = max(found, round(mc.GUESS_THINGS * share))
    return Estimate(found, found * (opts["mh_pause"] + ANSWER_SECONDS), round(found * (each or BYTES_EACH)), guess)


# -- the file ---------------------------------------------------------------------------------------
def pack(days: ph.Days) -> bytes:
    flat, last = [], 0
    for day, price, sold in days:
        flat += [day - last, price, sold]
        last = day
    return zlib.compress(json.dumps(flat, separators=(",", ":")).encode(), 9)


def unpack(body: Any) -> ph.Days:
    try:
        flat = json.loads(zlib.decompress(bytes(body)))
    except (zlib.error, ValueError, TypeError):
        return ()
    if not isinstance(flat, list) or len(flat) % 3 or not all(type(n) is int for n in flat):
        return ()
    days, day = [], 0
    for i in range(0, len(flat), 3):
        day += flat[i]
        days.append((day, flat[i + 1], flat[i + 2]))
    return tuple(days)


def _inside(folder: Path) -> str:
    """The file in ``folder`` as a real path."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, FILE_NAME))
    if not full.startswith(base.rstrip(os.sep) + os.sep):
        raise ValueError("not in its folder")
    return full


class Archive:
    """The database file. Every method may be called from any thread; reading never waits for writing."""

    def __init__(self, folder: Path) -> None:
        self.folder = Path(folder)
        self.path = Path(_inside(folder))
        self._lock = threading.RLock()
        self._con: Optional[sqlite3.Connection] = None

    def _connect(self) -> sqlite3.Connection:
        con = sqlite3.connect(self.path, timeout=20.0, check_same_thread=False, isolation_level=None)
        try:
            con.execute("PRAGMA auto_vacuum=INCREMENTAL")       # only works before the first table
            con.execute("PRAGMA journal_mode=WAL")
            con.execute("PRAGMA synchronous=NORMAL")
            con.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID")
            # at: when Steam was asked (0 = never); round: the list this thing was last on
            con.execute("CREATE TABLE IF NOT EXISTS things(id INTEGER PRIMARY KEY, app INTEGER NOT NULL, name TEXT NOT NULL, "
                        "own INTEGER NOT NULL DEFAULT 0, price INTEGER NOT NULL DEFAULT 0, offers INTEGER NOT NULL DEFAULT 0, "
                        "round INTEGER NOT NULL DEFAULT 0, at INTEGER NOT NULL DEFAULT 0, size INTEGER NOT NULL DEFAULT 0, "
                        "month INTEGER, year INTEGER, UNIQUE(app, name))")
            con.execute("CREATE TABLE IF NOT EXISTS days(id INTEGER PRIMARY KEY, body BLOB NOT NULL)")
        except sqlite3.Error:                # not a database
            con.close()
            raise
        return con

    def there(self) -> bool:
        return self.path.is_file()

    @contextmanager
    def _writing(self) -> Iterator[sqlite3.Connection]:
        """All or nothing."""
        with self._lock:
            if self._con is None:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                self._con = self._connect()
            con = self._con
            con.execute("BEGIN IMMEDIATE")
            try:
                yield con
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                raise

    def _read(self, sql: str, args: Iterable[Any] = ()) -> list[tuple]:
        """With a connection of its own, so the window never waits for a list that is just being written."""
        if not self.there():
            return []
        con = sqlite3.connect(self.path, timeout=5.0, isolation_level=None)
        try:
            return con.execute(sql, tuple(args)).fetchall()
        except sqlite3.OperationalError as exc:
            if "no such table" in str(exc):     # just being made
                return []
            raise
        finally:
            con.close()

    def close(self) -> None:
        with self._lock:
            con, self._con = self._con, None
            if con is not None:
                try:
                    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                except sqlite3.Error:
                    pass
                con.close()

    def delete(self) -> None:
        with self._lock:
            self.close()
            for tail in ("", "-wal", "-shm"):
                (self.path.parent / (self.path.name + tail)).unlink(missing_ok=True)

    # -- the list -----------------------------------------------------------------------------------
    def meta(self) -> dict[str, str]:
        return dict(self._read("SELECT key, value FROM meta"))

    def set_meta(self, **values: Any) -> None:
        with self._writing() as con:
            con.executemany("REPLACE INTO meta VALUES(?,?)", [(k, str(v)) for k, v in values.items()])

    def put_list(self, rows: Iterable[tuple[int, str, int, int]], own: frozenset[str], sign: str,
                 stop: Callable[[], bool] = lambda: False) -> bool:
        """The things that are wanted now. In small steps; the new list only counts once it is complete."""
        number = mk.to_number(self.meta().get("round"), 0) + 1
        left, some = set(own), []

        def write() -> None:
            give_way.breathe()
            with self._writing() as con:
                con.executemany(
                    "INSERT INTO things(app, name, own, price, offers, round) VALUES(?,?,?,?,?,?) ON CONFLICT(app, name) DO "
                    "UPDATE SET own=excluded.own, price=excluded.price, offers=excluded.offers, round=excluded.round", some)
            some.clear()

        for app, name, price, offers in rows:
            key = mk.market_key(app, name)
            left.discard(key)
            some.append((app, name, int(key in own), price, offers, number))
            if len(some) >= 2000:
                write()
                if stop():
                    return False
        for key in left:                    # own things the catalog has not come to yet
            app, name = mk.split_key(key)
            some.append((app, name, 1, 0, 0, number))
        write()
        self.set_meta(round=number, sign=sign)
        return True

    def counts(self, due: int) -> tuple[int, int, int, int]:
        """Things on the list, how many of them are through, kept histories and their bytes."""
        rows = self._read("SELECT COALESCE(SUM(round=r.n),0), COALESCE(SUM(round=r.n AND at>=?),0), COALESCE(SUM(size>0),0), "
                          "COALESCE(SUM(size),0) FROM things, (SELECT COALESCE((SELECT CAST(value AS INTEGER) FROM meta "
                          "WHERE key='round'),0) AS n) AS r", (max(1, due),))
        return tuple(int(n) for n in rows[0]) if rows else (0, 0, 0, 0)

    def next(self, due: int, order: str, own_first: bool, limit: int = BATCH) -> list[tuple[int, int, str]]:
        """What Steam is asked for now: first what it was never asked for, then what is too old."""
        by = {"offers": "offers DESC, app, name", "dear": "price DESC, app, name", "cheap": "price=0, price, app, name",
              "name": "app, name"}[order]
        return self._read("SELECT id, app, name FROM things WHERE round=(SELECT CAST(value AS INTEGER) FROM meta WHERE "
                          f"key='round') AND at<? ORDER BY at>0, {'own DESC, ' if own_first else ''}{by} LIMIT ?",
                          (max(1, due), limit))

    # -- the histories --------------------------------------------------------------------------------
    def put(self, number: int, history: ph.History, keep_days: int = 0) -> int:
        """Returns the bytes. An empty answer never replaces what is there."""
        days, short = history.days, ph.shorten(history)
        if keep_days:
            days = tuple(d for d in days if d[0] > history.time // DAY - keep_days)
        body = pack(days) if days else b""
        with self._writing() as con:
            if body:
                con.execute("REPLACE INTO days VALUES(?,?)", (number, body))
                con.execute("UPDATE things SET at=?, size=?, month=?, year=? WHERE id=?",
                            (int(history.time), len(body), short.month, short.year, number))
            else:
                con.execute("UPDATE things SET at=? WHERE id=?", (int(history.time), number))
        return len(body)

    def get(self, key: str) -> ph.History:
        """The history of one thing in US dollars, empty when it is not there (yet)."""
        app, name = mk.split_key(key)
        rows = self._read("SELECT t.at, d.body FROM things t LEFT JOIN days d ON d.id=t.id WHERE t.app=? AND t.name=?", (app, name))
        if not rows or not rows[0][0]:
            return ph.History()
        return ph.History(mc.USD, unpack(rows[0][1]) if rows[0][1] else (), float(rows[0][0]))

    def months(self, keys: Iterable[tuple[int, str]]) -> dict[tuple[int, str], int]:
        """How the price changed in a month, for the lines a list shows."""
        wanted, out = list(keys), {}
        for start in range(0, len(wanted), 400):
            some = wanted[start:start + 400]
            marks = ",".join(["(?,?)"] * len(some))
            for app, name, month in self._read(f"SELECT app, name, month FROM things WHERE month IS NOT NULL AND (app, name) IN "
                                               f"(VALUES {marks})", [x for pair in some for x in pair]):
                out[app, name] = month
        return out

    def file_size(self) -> int:
        total = 0
        for tail in ("", "-wal"):
            try:
                total += (self.path.parent / (self.path.name + tail)).stat().st_size
            except OSError:
                pass
        return total


def with_walks(history: ph.History, thing: Optional[mc.Thing]) -> ph.History:
    """The history and what the walks through the market found afterwards: the cheapest offer of that day."""
    if thing is None or history.currency not in (0, mc.USD):
        return history
    last = history.days[-1][0] if history.days else 0
    points = {day: price for day, price in (*thing.past, (thing.day, thing.price)) if day > last and price > 0}
    if not points:
        return history
    return ph.History(mc.USD, (*history.days, *((day, price, 0) for day, price in sorted(points.items()))),
                      max(history.time, thing.day * float(DAY)))


def look(folder: Path, key: str) -> ph.History:
    """Everything the caches know about the past of one thing, in US dollars. Reads two files."""
    app, name = mk.split_key(key)
    try:
        history = Archive(folder).get(key)
        if not history.days:                    # the one price of a walk would look like all there is
            return ph.History()
        row = cache_store.load_entries(Path(folder) / mc.CACHE_FILE, mc.part_of(app), [name]).get(name)
        return with_walks(history, mc.from_row(app, name, row))
    except (OSError, ValueError, sqlite3.Error) as exc:
        dlog_warn("market", f"history: {exc}")
        return ph.History()


# -- what the windows show ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Status:
    state: str = OFF
    waits: str = ""             # with WAITING: why (LISTING, BUSY_INVENTORY … or "" after an error)
    done: int = 0
    total: int = 0
    seconds: float = 0.0        # left, a guess
    kept: int = 0               # histories
    size: int = 0               # of the file
    name: str = ""              # what it asks for now
    error: str = ""
    until: float = 0.0
    pause: float = 0.0          # between two questions right now; more than chosen after "too many requests"
    updated: float = 0.0


class MarketHistory:
    """One worker. The owner calls :meth:`tick` once a second; everything slow has a thread."""

    def __init__(self, folder: Callable[[], Path], settings: Any, *, own: Callable[[], Iterable[str]] = tuple,
                 changed: Callable[[], None] = lambda: None, save: Callable[[], None] = lambda: None,
                 busy: Callable[[], str] = lambda: "", client: Optional[mk.MarketClient] = None,
                 clock: Callable[[], float] = time.time, pause: Optional[Callable[[float], Any]] = None,
                 free: Callable[[Path], int] = lambda p: shutil.disk_usage(p).free) -> None:
        self._folder_of, self._settings, self._own, self._changed, self._save = folder, settings, own, changed, save
        self._busy, self.client, self._clock, self._free = busy, client or mk.OpenMarket(), clock, free
        self._stop = threading.Event()
        self._pause = pause or self._stop.wait
        self._lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None
        self._archive: Optional[Archive] = None
        self._closed = self.held = False
        self._retry_at = clock() + FIRST_DELAY
        self._extra, self._good = 1.0, 0        # how much slower than chosen; answers since the last "too many"
        self._speed: list[float] = []
        self.status = Status()

    @property
    def archive(self) -> Archive:
        """Follows the cache folder."""
        folder = Path(self._folder_of())
        if self._archive is None or self._archive.folder != folder:
            old, self._archive = self._archive, Archive(folder)
            if old is not None:
                old.close()
        return self._archive

    def options(self) -> dict[str, Any]:
        return options_from(self._settings)

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def _show(self, **more: Any) -> None:
        self.status = replace(self.status, **more)
        self._changed()

    def _due_before(self, opts: Mapping[str, Any]) -> int:
        """Things Steam was asked for before this moment are asked for again."""
        return int(self._clock() - opts["mh_days"] * DAY) if opts["mh_days"] else 1

    def _rest_state(self, opts: Mapping[str, Any]) -> str:
        return OFF if not opts["mh_on"] else PAUSED if opts["mh_paused"] else IDLE

    def refresh_status(self) -> None:
        """Counts what is there: not on the window's thread."""
        if self.running:
            return
        opts = self.options()
        try:
            total, done, kept, _size = self.archive.counts(self._due_before(opts))
            size = self.archive.file_size()
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("market", f"history: {exc}")
            return
        state = self._rest_state(opts)
        if state != IDLE or self.status.state != WAITING:
            self._show(state=state, waits="", error="")
        self._show(total=total, done=done, kept=kept, size=size)

    def look_up(self) -> None:
        threading.Thread(target=self.refresh_status, name="market-history-state", daemon=True).start()

    def estimate(self) -> Estimate:
        """Not on the window's thread."""
        st = self.status
        return estimate(Path(self._folder_of()) / mc.CACHE_FILE, self.options(), self._own(),
                        st.size / st.kept if st.kept >= 500 else 0.0)

    # -- buttons --------------------------------------------------------------------------------------
    def start(self) -> bool:
        """By hand: switches it on and goes on where it was."""
        if not self._settings.mh_on or self._settings.mh_paused:
            self._settings.mh_on, self._settings.mh_paused = True, False
            self._save()
        return self._begin()

    def pause(self) -> None:
        self._settings.mh_paused = True
        self._save()
        self._stop.set()
        if not self.running:
            self._show(state=PAUSED, waits="")

    def halt(self) -> None:
        """Ends what runs now ("Stop everything"); automatic starts are the owner's matter (``held``)."""
        self._stop.set()

    def options_changed(self) -> None:
        opts = self.options()
        if not opts["mh_on"] or opts["mh_paused"]:
            self._stop.set()
        self._retry_at = min(self._retry_at, self._clock())
        self.look_up()

    def delete(self) -> None:
        """Every history. Not on the window's thread; the caller has asked before."""
        if self._settings.mh_on and not self._settings.mh_paused:
            self._settings.mh_paused = True
            self._save()
        self._stop.set()
        thread = self._thread
        if thread is not None:
            thread.join(40.0)                   # a question to Steam may take that long
        self.archive.delete()
        self.status = Status(state=self._rest_state(self.options()))
        self._changed()

    def close(self, wait: float = 3.0) -> None:
        self._closed = True
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=wait)
        if self._archive is not None and not self.running:
            self._archive.close()

    def overview(self) -> dict[str, Any]:
        """For the table of all caches: like one row of :func:`cache_store.info`. Not on the window's thread."""
        try:
            archive = self.archive
            kept = archive.counts(1)[2]
            newest = archive._read("SELECT MAX(at) FROM things") if kept else []
            return {"rows": kept, "bytes": archive.file_size(), "updated_at": newest[0][0]} if kept else {}
        except (OSError, ValueError, sqlite3.Error):
            return {}

    # -- the clock ------------------------------------------------------------------------------------
    def tick(self) -> None:
        if self._closed:
            return
        s = self._settings
        if not s.mh_on or s.mh_paused or self.held:
            if self.running:
                self._stop.set()
        elif not self.running and self._clock() >= self._retry_at:
            self._begin()

    def _begin(self) -> bool:
        with self._lock:
            if self._closed or self.running:
                return False
            self._stop.clear()
            self._thread = threading.Thread(target=self._work, name="market-history", daemon=True)
            self._thread.start()
        return True

    # -- the work ---------------------------------------------------------------------------------------
    def _work(self) -> None:
        error = waits = ""
        try:
            waits = self._run()
        except Exception as exc:  # noqa: BLE001 - an odd answer must not end the program
            error = str(exc) if isinstance(exc, (mk.MarketError, OSError, sqlite3.Error)) else f"{exc.__class__.__name__}: {exc}"
            dlog_warn("market", f"history: {error}")
        wait = 1800.0 if error or waits in (FULL, NO_ROOM) else 300.0 if waits == NO_LIST else 3600.0
        self._retry_at = self._clock() + wait
        state = self._rest_state(self.options())
        self._show(state=WAITING if state == IDLE and (error or waits) else state, waits=waits if state == IDLE else "",
                   error=error, until=self._retry_at if error else 0.0, seconds=0.0, name="")

    def _wait_turn(self) -> bool:
        """The person's own inventory and the market catalog go first. False when it was stopped."""
        said = ""
        while not self._stop.is_set():
            who = self._busy()
            if not who:
                return True
            if who != said:
                said = who
                self._show(state=WAITING, waits=who, error="", until=0.0, name="")
            self._pause(2.0)
        return False

    def _sign(self, opts: Mapping[str, Any], own: Iterable[str], head: Mapping[str, Any]) -> str:
        """Changes when the list has to be made again."""
        about = [[opts[k] for k in ("mh_scope", "mh_only", "mh_skip", "mh_min_offers", "mh_min_price")], sorted(own),
                 head.get("things"), head.get("full")]
        return hashlib.sha256(json.dumps(about).encode()).hexdigest()

    def _list(self, opts: dict[str, Any]) -> bool:
        """Brings the list up to date with the catalog, the inventory and the options."""
        archive, path = self.archive, Path(self._folder_of()) / mc.CACHE_FILE
        own = frozenset(self._own())
        sign = self._sign(opts, own, cache_store.load_head(path))
        if archive.meta().get("sign") == sign:
            return True
        self._show(state=WAITING, waits=LISTING, error="", until=0.0, name="")
        wanted = picker(opts, own)
        return archive.put_list((row for row in listed(path) if wanted(*row)), own, sign, self._stop.is_set)

    def _run(self) -> str:
        """Until everything is there. Returns what it waits for."""
        self._extra = max(1.0, min(float(self.archive.meta().get("extra") or 1.0), 6.0)) if self.archive.there() else 1.0
        self._speed, odd = [], []
        while self._wait_turn():
            opts = self.options()
            if not self._list(opts):
                return ""
            archive, due = self.archive, self._due_before(opts)
            total, done, kept, _bytes = archive.counts(due)
            if not total:
                return NO_LIST
            some = archive.next(due, opts["mh_order"], opts["mh_own_first"])
            self._show(total=total, done=done, kept=kept, size=archive.file_size())
            if not some:
                dlog_info("market", f"history: complete, {kept} of {total} things have one")
                return ""
            if why := self._no_room(opts, archive):
                return why
            chosen = {k: v for k, v in opts.items() if k != "mh_pause"}
            for number, app, name in some:
                if not self._wait_turn():
                    return ""
                opts = self.options()
                if {k: v for k, v in opts.items() if k != "mh_pause"} != chosen:
                    break                       # another choice counts at once
                self._ask(number, app, name, opts, odd)
                if self._stop.is_set():
                    return ""
        return ""

    def _no_room(self, opts: Mapping[str, Any], archive: Archive) -> str:
        if archive.file_size() >= opts["mh_cap_gb"] * GB:
            return FULL
        try:
            return NO_ROOM if self._free(archive.path.parent) < opts["mh_min_free_gb"] * GB else ""
        except OSError:
            return ""

    def _ask(self, number: int, app: int, name: str, opts: dict[str, Any], odd: list[int]) -> None:
        """One thing. A strange answer for it alone counts as "has none"; several in a row are Steam's trouble."""
        began, limits, failures, archive = self._clock(), 0, 0, self.archive
        shown = mc._plain_name(app, name)
        self._progress(shown, opts)
        while True:
            give_way.breathe()
            try:
                history = ph.fetch(self.client, mk.market_key(app, name))
                break
            except mk.MarketError as exc:
                if exc.code == "limit":
                    limits += 1
                    self._slower(opts)
                    minutes = min(mc.REST_MOST, opts["mh_rest_minutes"] * 2 ** min(limits - 1, 8))
                    dlog_info("market", f"history: too many requests, going on in {minutes} min, {self._extra:.2f} times slower")
                    self._show(state=RESTING, error="", waits="", until=self._clock() + minutes * 60)
                    self._pause(minutes * 60)
                else:
                    failures += 1
                    if exc.code == "offline" and failures >= 5:
                        raise
                    if exc.code != "offline" and failures >= 2:
                        odd.append(number)
                        if len(odd) >= ODD_MOST:
                            raise
                        self._pause(self._gap(opts))
                        return
                    self._pause(30.0 * failures if exc.code == "offline" else 10.0)
            if self._stop.is_set() or not self._wait_turn():
                return
            self._progress(shown, opts)
            began = self._clock()
        history = replace(history, time=self._clock())
        for bad in odd:                         # Steam answers again, so it was them
            archive.put(bad, ph.History(time=self._clock()))
        extra = len(odd)
        odd.clear()
        size = archive.put(number, history, opts["mh_keep_days"])
        self._good += 1
        if self._good % 300 == 0 and self._extra > 1.0:
            self._extra = max(1.0, self._extra * 0.95)
            archive.set_meta(extra=round(self._extra, 3))
        self.status = replace(self.status, done=self.status.done + 1 + extra, kept=self.status.kept + (size > 0),
                              updated=self._clock())
        self._pause(self._gap(opts))
        self._speed = [*self._speed[-49:], min(120.0, self._clock() - began)]

    def _gap(self, opts: Mapping[str, Any]) -> float:
        return opts["mh_pause"] * (self._extra if opts["mh_adapt"] else 1.0)

    def _slower(self, opts: Mapping[str, Any]) -> None:
        if opts["mh_adapt"]:
            self._extra = min(6.0, self._extra * 1.25)
            self.archive.set_meta(extra=round(self._extra, 3))
        self._good = 0

    def _progress(self, name: str, opts: Mapping[str, Any]) -> None:
        st, gap = self.status, self._gap(opts)
        pace = max(gap, sum(self._speed) / len(self._speed)) if self._speed else gap + ANSWER_SECONDS
        self._show(state=RUNNING, waits="", error="", until=0.0, name=name, pause=gap,
                   seconds=max(0, st.total - st.done) * pace)
