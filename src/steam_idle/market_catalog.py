"""Everything there is on the Steam market in ``steam_cache.db`` (v4.7.6), about 460,000 things of 250 games.

Asked for without any login, one page of 100 things after the other, sorted by name: whatever Steam thinks
of so many questions, it has no account to hold it against. The place is written down after every page, so
a walk of several hours can be stopped at any time. While the inventory talks to Steam the walk waits, and
after "too many requests" it rests for minutes.

Nothing is ever deleted: a thing that is no longer offered keeps its last price and the day it was seen. A
changed price is added to the old ones, so every walk makes the history of the whole market a little longer.

Document ``market_catalog``: ``games`` (AppID -> name, things, when it was read through), one map ``i:<AppID>``
per game (market name -> :func:`to_row`) and a head with the place of the walk. Prices are US dollars in
hundredths, because Steam tells nothing else without a login; ``rates`` turns them into the own currency.
"""
from __future__ import annotations

import json
import re
import threading
import time
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import cache_manager as cm, cache_store, give_way, market as mk
from .debug_log import dlog_info, dlog_warn

DOC = "market_catalog"
CACHE_FILE = DOC + ".json"
GAMES = "games"
PAGE = 100                      # Steam gives no more at once
USD = 1
DAY = 86400
FIRST = (753, 730, 440, 570)    # cards and the big games first, then by number
GUESS_THINGS, GUESS_GAMES = 460_000, 250        # for the bar, before the numbers are known
LIST_PAGE = "/market/search"    # names every game with a market
SCOPES = ("all", "steam", "games")              # everything | cards, backgrounds … | only things of games
ORDERS = ("dear", "cheap", "offers", "name")
FIRST_DELAY = 90.0
REST_MOST = 120                 # minutes after "too many requests" at most
EVERY = (1, 3, 7, 14, 30, 60, 90, 180, 365)     # days between two walks
WALK_BYTES, WALK_SECONDS = 500_000_000, 7 * 3600        # one walk through everything, measured (24 Dec 2026)
RATE_DAYS = 3
RATE_THING = "440:Mann Co. Supply Crate Key"    # always offered, for more than two dollars

LIMITS = {"mkt_pause": (5, 3, 60), "mkt_rest_minutes": (5, 1, 60), "mkt_days": (7, 1, 365), "mkt_points": (60, 0, 1000),
          "mkt_results": (1000, 100, 20_000)}
SWITCHES = {"mkt_on": False, "mkt_paused": False, "mkt_auto": True, "mkt_convert": True}

OFF, IDLE, RUNNING, PAUSED, RESTING, WAITING = "off", "idle", "running", "paused", "resting", "waiting"


def options_from(settings: Any) -> dict[str, Any]:
    """The checked options; whatever makes no sense becomes the recommended value."""
    out: dict[str, Any] = {}
    for key, (default, low, high) in LIMITS.items():
        out[key] = max(low, min(mk.to_number(getattr(settings, key, default), default), high))
    out["mkt_days"] = min(EVERY, key=lambda n: abs(n - out["mkt_days"]))
    out.update({key: bool(getattr(settings, key, default)) for key, default in SWITCHES.items()})
    scope, order = getattr(settings, "mkt_scope", SCOPES[0]), getattr(settings, "mkt_order", ORDERS[0])
    out["mkt_scope"] = scope if scope in SCOPES else SCOPES[0]
    out["mkt_order"] = order if order in ORDERS else ORDERS[0]
    for key in ("mkt_only", "mkt_skip"):
        out[key] = ", ".join(str(n) for n in sorted(mk.app_ids(getattr(settings, key, ""))))
    return out


# -- rows ----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Thing:
    app: int
    hash_name: str
    name: str
    type: str = ""
    price: int = 0              # cheapest offer in US cents, 0 = nobody offers it
    offers: int = 0
    day: int = 0                # when Steam said so
    past: tuple[tuple[int, int], ...] = ()      # (day, price) of the earlier walks

    @property
    def market_key(self) -> str:
        return mk.market_key(self.app, self.hash_name)

    @property
    def game_appid(self) -> int:
        """Steam's own things carry the number of their game in front."""
        found = re.match(r"(\d+)-", self.hash_name) if self.app == mk.STEAM_APP else None
        return int(found[1]) if found else self.app


def _plain_name(app: int, hash_name: str) -> str:
    return re.sub(r"^\d+-", "", hash_name) if app == mk.STEAM_APP else hash_name


def to_row(thing: Thing) -> list:
    """Name (0 = the same as on the market), type, price, offers, day and the earlier prices in one flat list."""
    name = 0 if thing.name == _plain_name(thing.app, thing.hash_name) else thing.name
    return [name, thing.type, thing.price, thing.offers, thing.day, [n for point in thing.past for n in point]]


def from_row(app: int, hash_name: str, row: Any) -> Optional[Thing]:
    if not isinstance(row, list) or len(row) != 6 or not isinstance(row[5], list) \
            or not all(type(n) is int for n in (*row[2:5], *row[5])):
        return None
    return Thing(app, hash_name, str(row[0]) if row[0] else _plain_name(app, hash_name), str(row[1] or ""),
                 row[2], row[3], row[4], tuple(zip(row[5][::2], row[5][1::2])))


def parse_thing(app: int, raw: Any, day: int) -> Optional[Thing]:
    about = raw.get("asset_description") if isinstance(raw, dict) else None
    hash_name = str(raw.get("strHash") or "") if isinstance(raw, dict) else ""
    if not hash_name or mk.to_number(raw.get("eCurrency"), USD) != USD:
        return None
    about = about if isinstance(about, dict) else {}
    return Thing(app, hash_name, str(about.get("name") or _plain_name(app, hash_name))[:200], str(about.get("type") or "")[:120],
                 mk.parse_money(raw.get("strMinSellSubtotal")) or 0, max(0, mk.to_number(raw.get("cSellOrders"), 0)), day)


def renewed(old: Optional[Thing], new: Thing, points: int) -> Thing:
    """``new`` with the earlier prices. A walk that finds the same price adds nothing."""
    if old is None or not points:
        return new
    past = old.past
    if old.price and old.price != new.price and old.day < new.day:
        past = (*past, (old.day, old.price))
    # nobody offers it right now: the last price is still worth knowing
    return replace(new, price=new.price or old.price, past=past[-points:])


def parse_games(page: str) -> dict[int, str]:
    """Every game with a market, from the data Steam packs into the search page.

    Only those have a cover ("img"); the page also names 10,000 games whose cards belong to Steam's own market.
    """
    text = page.replace('\\\\"', '"').replace('\\"', '"')
    out = {}
    for number, name in re.findall(r'"(\d+)":\{"appid":\1,"name":"((?:[^"\\]|\\.)*)","img"', text):
        try:
            out[int(number)] = str(json.loads(f'"{name}"'))
        except ValueError:
            out[int(number)] = name
    return out


def part_of(app: int) -> str:
    return f"i:{app}"


# -- searching -------------------------------------------------------------------------------------
def games_of(path: Path) -> dict[int, tuple[str, int, float]]:
    """AppID -> name, things, when it was read through."""
    out = {}
    for key, text in cache_store.iter_map(path, GAMES):
        row = json.loads(text)
        if key.isdigit() and isinstance(row, list) and len(row) == 3:
            out[int(key)] = (str(row[0]), int(row[1]), float(row[2]))
    return out


def search(path: Path, words: str, app: int = 0, order: str = ORDERS[0], limit: int = 1000) -> tuple[list[Thing], int]:
    """The hits (every word has to be in the name, the type or the market name) and how many there are."""
    sql_order = {"dear": "CAST(json_extract(value,'$[2]') AS INTEGER) DESC",
                 "cheap": "CAST(json_extract(value,'$[2]') AS INTEGER)=0, CAST(json_extract(value,'$[2]') AS INTEGER)",
                 "offers": "CAST(json_extract(value,'$[3]') AS INTEGER) DESC", "name": "key"}[order]
    rows, total = cache_store.find_rows(path, part_of(app) if app else "i:", words.split(), sql_order, limit, prefix=not app)
    out = []
    for part, key, text in rows:
        thing = from_row(int(part[2:]), key, json.loads(text))
        if thing is not None:
            out.append(thing)
    return out, total


# -- what the windows show ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Status:
    state: str = OFF
    open: bool = False          # a walk is unfinished
    game: str = ""
    done: int = 0               # things of this walk
    total: int = 0
    seconds: float = 0.0        # left, a guess
    things: int = 0
    games: int = 0
    updated: float = 0.0
    full: float = 0.0
    error: str = ""
    until: float = 0.0          # when it goes on after a rest or an error
    app: int = 0                # the game it is at, number ``nth`` of ``wanted``
    nth: int = 0
    wanted: int = 0
    waits: bool = False         # the person's own inventory is being read, this goes on afterwards


class MarketCatalog:
    """One worker. The owner calls :meth:`tick` once a second; everything slow has a thread."""

    def __init__(self, path: Callable[[], Path], settings: Any, *, changed: Callable[[], None] = lambda: None,
                 save: Callable[[], None] = lambda: None, busy: Callable[[], bool] = lambda: False,
                 currency: Callable[[], int] = lambda: 0,
                 client: Optional[mk.MarketClient] = None, clock: Callable[[], float] = time.time,
                 pause: Optional[Callable[[float], Any]] = None) -> None:
        self._path_of, self._settings, self._changed, self._save = path, settings, changed, save
        self._busy, self._currency, self.client, self._clock = busy, currency, client or mk.OpenMarket(), clock
        self._stop = threading.Event()
        self._pause = pause or self._stop.wait
        self._lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None
        self._path: Optional[Path] = None
        self._head: dict[str, Any] = {}
        self._games: dict[int, tuple[str, int, float]] = {}
        self._gen = 0
        self._closed = self.held = False
        self._retry_at = clock() + FIRST_DELAY
        self._speed: list[float] = []
        self.status = Status()

    # -- options and state -------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return options_from(self._settings)

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def _stamp(self, key: str) -> float:
        value = self._head.get(key)
        return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0

    def _read_head(self) -> None:
        """What the file says; again after the folder moved or the cache was emptied."""
        path = self._path_of()
        self._head, self._games, self._path = cache_store.load_head(path), games_of(path), path

    def _show(self, **more: Any) -> None:
        self.status = replace(self.status, **{**dict(
            open=bool(self._stamp("began")), things=mk.to_number(self._head.get("things"), 0),
            games=sum(1 for _name, n, _at in self._games.values() if n), updated=self._stamp("t"),
            full=self._stamp("full")), **more})
        self._changed()

    def refresh_status(self) -> None:
        """Reads the file the first time: not on the window's thread."""
        if self.running:
            return
        if self._path != self._path_of():
            self._read_head()
        opts = self.options()
        self._show(state=OFF if not opts["mkt_on"] else PAUSED if opts["mkt_paused"] else
                   WAITING if self.status.error else IDLE)

    def look_up(self) -> None:
        threading.Thread(target=self.refresh_status, name="market-state", daemon=True).start()

    def rate(self, currency: int) -> Optional[float]:
        """How much of ``currency`` a US dollar is."""
        if currency == USD:
            return 1.0
        rates = self._head.get("rates")
        found = rates.get(str(currency)) if isinstance(rates, dict) else None
        return float(found[0]) if isinstance(found, list) and len(found) == 2 and found[0] else None

    # -- buttons -----------------------------------------------------------------------------------
    def start(self, fresh: bool = False) -> bool:
        """By hand: switches it on and goes on with an unfinished walk or begins a new one."""
        if not self._settings.mkt_on or self._settings.mkt_paused:
            self._settings.mkt_on, self._settings.mkt_paused = True, False
            self._save()
        return self._begin(True, fresh)

    def pause(self) -> None:
        """Stops until somebody presses start; the place is kept."""
        self._settings.mkt_paused = True
        self._save()
        self._stop.set()
        if not self.running:
            self._show(state=PAUSED)

    def halt(self) -> None:
        """Ends what runs now ("Stop everything"); automatic starts are the owner's matter (``held``)."""
        self._stop.set()

    def options_changed(self) -> None:
        opts = self.options()
        if not opts["mkt_on"] or opts["mkt_paused"]:
            self._stop.set()
        self._retry_at = min(self._retry_at, self._clock())
        self.look_up()

    def forget(self) -> None:
        """The cache is being emptied: nothing that still runs may write into it or begin again by itself."""
        if self._settings.mkt_on and not self._settings.mkt_paused:
            self._settings.mkt_paused = True
            self._save()
        with self._lock:
            self._gen += 1
        self._stop.set()
        self._path, self._head, self._games = None, {}, {}
        self.status = Status(state=PAUSED if self._settings.mkt_on else OFF)

    def close(self, wait: float = 3.0) -> None:
        self._closed = True
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=wait)

    # -- the clock -----------------------------------------------------------------------------------
    def tick(self) -> None:
        opts = self.options()
        if self._closed:
            return
        if not opts["mkt_on"] or opts["mkt_paused"] or self.held:
            if self.running:
                self._stop.set()
        elif not self.running and self._clock() >= self._retry_at:
            self._retry_at = self._clock() + 60.0
            if self._path != self._path_of() or self._due(opts) or self._rate_old(opts):
                self._begin(False)

    def _due(self, opts: dict[str, Any]) -> bool:
        """An unfinished walk always goes on, a new one starts by the rule of the cache overview."""
        if self._stamp("began"):
            return True
        if not self._stamp("full"):
            return True
        rule = cm.rule_for(getattr(self._settings, "cache_refresh", {}) or {}, DOC)
        if rule.unit == cm.UNIT_NEVER or not opts["mkt_auto"] and rule.unit == cm.UNIT_AUTO:
            return False
        span = cm.interval_seconds(DOC, rule) or opts["mkt_days"] * DAY
        return self._clock() - self._stamp("full") >= span

    def _begin(self, by_hand: bool, fresh: bool = False) -> bool:
        with self._lock:
            if self._closed or self.running:
                return False
            self._stop.clear()
            self._thread = threading.Thread(target=self._work, args=(by_hand, fresh, self._gen), name="market-catalog",
                                            daemon=True)
            self._thread.start()
        return True

    # -- the work --------------------------------------------------------------------------------------
    def _work(self, by_hand: bool, fresh: bool, gen: int) -> None:
        opts, error = self.options(), ""
        try:
            if self._path != self._path_of():
                self._read_head()
            if by_hand or self._due(opts):
                self._walk(gen, fresh)
            if not self._stop.is_set() and gen == self._gen and self._rate_old(opts):
                self._look_up_rate(gen)
        except Exception as exc:  # noqa: BLE001 - an odd answer must not end the program
            error = str(exc) if isinstance(exc, (mk.MarketError, OSError)) else f"{exc.__class__.__name__}: {exc}"
            dlog_warn("market", f"catalog: {error}")
        self._retry_at = self._clock() + (1800.0 if error else 60.0)
        if gen != self._gen:
            self._path = None
            self._changed()
            return
        opts = self.options()
        self._show(state=OFF if not opts["mkt_on"] else PAUSED if opts["mkt_paused"] else WAITING if error else IDLE,
                   error=error, until=self._retry_at if error else 0.0, seconds=0.0, game="", waits=False)

    def _write(self, parts: dict[str, dict], head: dict[str, Any], gen: int) -> None:
        with self._lock:                                # never after the cache was emptied
            if gen != self._gen:
                return
            self._head.update(head)
            cache_store.write_rows(self._path or self._path_of(), parts, None, {"version": 1, **head})

    def _ask(self, work: Callable[[], Any]) -> Any:
        """One question with patience; ``None`` = stopped meanwhile."""
        failures = 0
        while not self._stop.is_set():
            while self._busy() and not self._stop.is_set():     # the person's own inventory goes first
                if not self.status.waits:
                    dlog_info("market", "catalog: waits for the inventory")
                    self._show(state=RUNNING, waits=True, error="", until=0.0)
                self._pause(2.0)
            if self.status.waits or self.status.state == RESTING:       # v4.8.0: say that it goes on
                dlog_info("market", "catalog: goes on")
                self._show(state=RUNNING, waits=False, error="", until=0.0)
            give_way.breathe()
            try:
                return work()
            except mk.MarketError as exc:
                failures += 1
                if exc.code != "limit" and failures >= 5:
                    raise
                minutes = min(REST_MOST, self.options()["mkt_rest_minutes"] * 2 ** min(failures - 1, 8)) if exc.code == "limit" \
                    else failures
                dlog_info("market", f"catalog: {exc.code}, going on in {minutes} min")
                self._show(state=RESTING, error="" if exc.code == "limit" else str(exc),
                           until=self._clock() + minutes * 60)
                self._pause(minutes * 60)
        return None

    def _wanted(self, opts: dict[str, Any]) -> list[int]:
        only, skip = mk.app_ids(opts["mkt_only"]), mk.app_ids(opts["mkt_skip"])
        apps = [a for a in self._games if a not in skip and (not only or a in only) and (
            opts["mkt_scope"] == "all" or (a == mk.STEAM_APP) == (opts["mkt_scope"] == "steam"))]
        return sorted(apps, key=lambda a: (FIRST.index(a) if a in FIRST else len(FIRST), a))

    def _walk(self, gen: int, fresh: bool) -> None:
        began = self._stamp("began")
        if fresh or not began:
            began = round(self._clock(), 1)
            self._write({GAMES: {}}, {"began": began, "app": 0, "pos": 0}, gen)
        self._speed = []
        self._show(state=RUNNING, error="", done=0, total=GUESS_THINGS, seconds=0.0, game="", waits=False)
        # v4.8.0: a walk that goes on knows its games already and continues where it was
        if not (self._stamp("app") or any(at >= began for _name, _n, at in self._games.values())) and not self._list(gen):
            return
        while not self._stop.is_set() and gen == self._gen:
            opts = self.options()               # again for every game: another choice counts at once
            left = [a for a in self._wanted(opts) if self._games[a][2] < began]
            if not left:
                break
            if self._rate_old(opts):
                self._look_up_rate(gen)
            app = self._head.get("app") if self._head.get("app") in left else left[0]
            if not self._game(app, began, gen):
                return
        if self._stop.is_set() or gen != self._gen:
            return
        now = round(self._clock(), 1)
        self._write({}, {"began": 0, "app": 0, "pos": 0, "full": now, "t": now}, gen)
        dlog_info("market", f"catalog: {self._head.get('things')} things of {len(self._games)} games")

    def _list(self, gen: int) -> bool:
        """Which games have a market. False when it was stopped."""
        page = self._ask(lambda: self.client._send(LIST_PAGE, {"appid": 730, "l": "english"})[0])
        if page is None:
            return False
        named = parse_games(page)
        if not named and not self._games:
            raise mk.MarketError("unknown", "no list of games")
        named.setdefault(mk.STEAM_APP, "Steam")
        self._games = {**self._games, **{a: (name, *self._games.get(a, ("", 0, 0.0))[1:]) for a, name in named.items()}}
        self._write({GAMES: {str(a): list(row) for a, row in self._games.items()}}, {}, gen)
        return True

    def _game(self, app: int, began: float, gen: int) -> bool:
        """Every page of one game. False when it was stopped."""
        name, part = self._games[app][0], part_of(app)
        pos = mk.to_number(self._head.get("pos"), 0) if self._head.get("app") == app else 0
        path, last, empty = self._path or self._path_of(), self._clock(), 0
        self._write({part: {}}, {"app": app, "pos": pos}, gen)
        self._progress(app, pos, began, self.options())         # the name of the game, before its first answer
        while True:
            opts = self.options()
            data = self._ask(lambda: self.client._ask("/market/actions", "Search", {
                "appid": app, "start": pos, "count": PAGE, "sort": 1, "direction": 1}))        # noqa: B023 - used right here
            if self._stop.is_set() or gen != self._gen:
                return False
            rows = data.get("results") if isinstance(data, dict) else None
            rows = rows if isinstance(rows, list) else []
            total = max(0, mk.to_number(data.get("total_count"), 0)) if isinstance(data, dict) else 0
            if not rows and pos < total and empty < 3:       # an empty page in the middle is a hiccup, not the end
                empty += 1
                pos += PAGE * (empty == 3)
                self._pause(opts["mkt_pause"] * empty)
                continue
            now, empty = self._clock(), 0
            found = {x.hash_name: x for x in (parse_thing(app, raw, int(now // DAY)) for raw in rows) if x is not None}
            had = cache_store.load_entries(path, part, found)
            made = {h: to_row(renewed(from_row(app, h, had.get(h)), x, opts["mkt_points"])) for h, x in found.items()}
            pos += len(rows)
            done = pos >= total or not rows
            self._games[app] = (name, total, round(now, 1) if done else self._games[app][2])
            things = mk.to_number(self._head.get("things"), 0) + len([h for h in made if h not in had])
            parts: dict[str, dict] = {part: {h: row for h, row in made.items() if row != had.get(h)}}
            if done or pos <= PAGE:
                parts[GAMES] = {str(app): list(self._games[app])}
            self._write(parts, {"pos": 0 if done else pos, "app": 0 if done else app, "things": things, "t": round(now, 1)}, gen)
            self._speed = [*self._speed[-29:], min(60.0, now - last)]
            last = now
            self._progress(app, 0 if done else pos, began, opts)
            self._pause(opts["mkt_pause"])
            if done:
                return True

    def _progress(self, app: int, pos: int, began: float, opts: dict[str, Any]) -> None:
        apps = self._wanted(opts)
        known = [self._games[a][1] for a in apps if self._games[a][1]]
        guess = 0 if len(known) == len(apps) else max(100, (GUESS_THINGS - sum(known)) // max(1, GUESS_GAMES - len(known)))
        total = sum(self._games[a][1] or guess for a in apps)
        done = pos + sum(self._games[a][1] for a in apps if self._games[a][2] >= began)
        pages = (total - done) / PAGE + sum(1 for a in apps if self._games[a][2] < began) / 2      # half a page is lost per game
        pace = sum(self._speed[1:] or self._speed) / max(1, len(self._speed[1:] or self._speed)) or opts["mkt_pause"]
        read = sum(1 for a in apps if self._games[a][2] >= began)
        self._show(state=RUNNING, error="", game=self._games[app][0], done=done, total=total, seconds=max(0.0, pages * pace),
                   app=app, nth=min(read + (self._games[app][2] < began), len(apps)), wanted=len(apps))

    # -- the own currency ------------------------------------------------------------------------------
    def _rate_old(self, opts: dict[str, Any]) -> bool:
        currency, rates = self._currency(), self._head.get("rates") or {}
        old = rates.get(str(currency))
        return bool(opts["mkt_convert"] and currency not in (0, USD)) \
            and not (isinstance(old, list) and self._clock() - old[1] < RATE_DAYS * DAY)

    def _look_up_rate(self, gen: int) -> None:
        """One thing asked for in both currencies tells Steam's own rate."""
        currency, pair = self._currency(), []
        for number in (USD, currency):
            price = self._ask(lambda: self.client.price(RATE_THING, number))       # noqa: B023 - used right here
            if price is None:
                return
            pair.append(price.lowest or 0)
            self._pause(self.options()["mkt_pause"])
        # without an answer the old rate stays, and nobody asks again before the next look is due
        rates, old = dict(self._head.get("rates") or {}), self.rate(currency) or 0
        rates[str(currency)] = [round(pair[1] / pair[0], 5) if all(pair) else old, round(self._clock())]
        self._write({}, {"rates": rates}, gen)
