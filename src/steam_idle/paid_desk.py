"""Looks after the purchase history (:mod:`paid_prices`) on a thread of its own and brings the news (v3.3.0) – no window in here."""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, kept, paid_prices as pp, price_target
from .card_farming import steamid_from_login_secure
from .debug_log import dlog_warn
from .freepackages import SteamWebSession
from .give_way import breathe
from .i18n import decimal_comma
from .stats_dashboard import money

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 130.0       # the start of the program has more important things to do
RETRY = 3 * 3600.0          # after an error: a missing login does not come back by itself
NEWS_SECONDS = 12 * 3600.0  # deadlines and today's prices of the games that can still be returned
LINES, LINES_PC = 8, 4      # games named in one message, and in the small one on the PC
OTHER = "other"             # the web login belongs to another account than the library
ERRORS = {pp.LOGIN: "paid_err_login", pp.PAGE: "paid_err_page", pp.NET: "paid_err_net", OTHER: "paid_err_other"}      # code: its text
TOLD_MAX = 2000

Money = Callable[[int, str], str]


def cash(t: Any, cents: int, currency: str) -> str:
    """``123456`` -> ``1.234,56 €`` or ``1,234.56 €``."""
    return money(cents / 100, currency or "EUR", decimal_comma(t.language))


@dataclasses.dataclass(frozen=True)
class News:
    kind: str                   # deadline, cheaper
    line: pp.Line
    until: float
    now: int = 0                # today's price in cents


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    lines: tuple[pp.Line, ...] = ()
    sum: pp.Sum = pp.Sum()
    prices: Mapping[int, tuple[int, bool, float]] = dataclasses.field(default_factory=dict)
    good: float = 0.0           # when Steam answered last
    full: bool = False          # read to the very first purchase
    error: str = ""
    running: bool = False

    @property
    def unknown(self) -> int:
        """Bought, not returned, and nobody knows which game it is."""
        return len({pp.key_of(x.name) for x in self.lines if x.kind == pp.BUY and x.appid is None and not x.back})


@dataclasses.dataclass(frozen=True)
class Facts:
    """One line with the hours of right now."""
    line: pp.Line
    hours: float = 0.0
    per_hour: Optional[float] = None
    until: float = 0.0          # Steam takes it back until then, 0 = no longer


def facts(view: View, minutes: Mapping[int, float], now: float) -> list[Facts]:
    out = []
    for x in view.lines:
        own = minutes.get(x.appid or 0, 0.0) if x.appid and not x.extra else 0.0
        price = view.prices.get(x.appid or 0)
        counts = price is not None and price[2] == x.at and not x.back and not x.extra and x.kind == pp.BUY
        per_hour = price_target.price_per_hour(price[0] / 100, own / 60) if counts and price is not None else None
        until = pp.refund_until(x.at, own, now) if x.kind == pp.BUY and x.appid and not x.back and not x.extra else 0.0
        out.append(Facts(x, own / 60, per_hour, until))
    return out


def per_hour_of_all(view: View, minutes: Mapping[int, float]) -> Optional[float]:
    """What an hour has cost on average, over the games whose price is known and that were played."""
    played = [(price[0], minutes.get(appid, 0.0)) for appid, price in view.prices.items() if minutes.get(appid, 0.0) > 0]
    hours = sum(m for _c, m in played) / 60
    return sum(c for c, _m in played) / 100 / hours if hours else None


def sentence(t: Callable[..., str], n: News) -> str:
    """One piece of news as a sentence."""
    day = time.strftime("%Y-%m-%d", time.localtime(n.until))
    if n.kind == pp.CHEAPER:
        return t("paid_line_cheaper", name=n.line.name, now=cash(t, n.now, n.line.currency), paid=cash(t, n.line.cents, n.line.currency), date=day)
    return t("paid_line_deadline", name=n.line.name, date=day)


def message(t: Callable[..., str], news: list[News], lines: int = LINES) -> str:
    rows = sorted(news, key=lambda n: (n.until, n.line.name.casefold()))
    mark = "• " if len(rows) > 1 else ""
    out = [mark + sentence(t, n) for n in rows[:lines]]
    if len(rows) > lines:
        out.append("• " + t("gw_more", n=len(rows) - lines))
    return "\n".join(out)


def ask_history(s: cfg.Settings, known: Iterable[str], stop: Callable[[], bool]) -> tuple[list[pp.Buy], bool]:
    return pp.fetch(SteamWebSession(s.free_sessionid, s.free_steam_login_secure), known, stop=stop)


def ask_prices(s: cfg.Settings, appids: list[int]) -> dict[int, price_target.StorePrice]:
    """Young prices out of the cache, the rest from Steam. No key, no login."""
    return price_target.refresh_prices(appids, cfg.CACHE_DIR, source=price_target.SOURCE_CURRENT, country=s.price_country, max_age=NEWS_SECONDS)


def _login_of(s: cfg.Settings) -> str:
    return str(steamid_from_login_secure(s.free_steam_login_secure) or "") if s.free_sessionid.strip() else ""


class PaidDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 games: Callable[[], Optional[list]], live: Callable[[], list], log: Callable[[str], None],
                 post: Callable[[Callable[[], None]], None], changed: Callable[[], None], again: Callable[[], None] = lambda: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False,
                 history: Callable[[cfg.Settings, Iterable[str], Callable[[], bool]], tuple[list[pp.Buy], bool]] = ask_history,
                 prices: Callable[[cfg.Settings, list[int]], Mapping[int, price_target.StorePrice]] = ask_prices,
                 login: Callable[[cfg.Settings], str] = _login_of, owner: Callable[[Any], str] = kept.owner,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._games, self._live = settings, tr, games, live
        self.log, self.post, self.changed, self.again, self.desktop, self.phone, self.out = log, post, changed, again, desktop, phone, out
        self.blocked, self._history, self._prices, self._login, self._owner, self._clock = blocked, history, prices, login, owner, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, pp.Book] = {}
        self._account = ""
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._last_try = self._last_news = 0.0
        self._error = ""
        self._cut = False           # the last look by itself was stopped before its end
        self._stale = True          # the options or the list by hand changed: count again
        self._library: Any = None   # the list of games the view was made with
        self.view = View()

    @property
    def running(self) -> bool:
        return self._thread is not None

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[pp.Book]:
        with self._lock:
            path = cfg.DATA_DIR / pp.FILE       # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = pp.load(path), path
            return self._books.get(self._account) if self._account else None

    def _save(self) -> None:
        with self._lock:
            try:
                pp.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("paid", f"{pp.FILE}: {exc.__class__.__name__}")

    def learn(self, games: Iterable[Any], s: Any) -> bool:
        """Works out the price of every game, for the targets and the refund guard too. Any thread, it reads files.
        ``True`` = the prices are others than before."""
        account, games, o = self._whose(s), list(games), pp.options_from(s)
        with self._lock:
            if account:
                self._account = account
            book = self._book()
            buys, hand, good, full = (list(book.buys), dict(book.hand), book.good, book.full) if book is not None else ([], {}, 0.0, False)
        names = pp.Names({g.appid: g.name for g in games}, hand)
        store: Mapping[int, price_target.StorePrice] = {}
        if buys:
            wanted = self._carts(buys, names)
            store = price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME, wanted) if wanted else {}

        def regular(appid: int) -> Optional[int]:
            entry = store.get(appid)
            return None if entry is None else entry.regular or entry.final

        lines, total = pp.lines_of(buys, names, regular, o), pp.total(buys, o)
        prices = pp.prices_of(lines, total.currency, o)
        pp.set_known(prices, o)
        with self._lock:
            before, self.view = self.view, View(tuple(lines), total, prices, good, full, self._error, self.running)
        return {a: p[0] for a, p in before.prices.items()} != {a: p[0] for a, p in prices.items()}

    def _whose(self, s: Any) -> str:
        try:
            return self._owner(s)
        except Exception as exc:  # noqa: BLE001 - tried again later
            dlog_warn("paid", f"owner: {exc.__class__.__name__}")
            return ""

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self.running or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        s, games = self._settings(), self._games()
        if not games:
            return
        o, at = pp.options_from(s), self._clock()
        if self._stale or games is not self._library and len(games) != len(self._library or ()):
            self._count(games)              # first, so the day of the last look is known
        elif o["paid_on"] and self._due(o, at):
            self._begin(False, True)
        elif o["paid_on"] and self.view.good and not 0 <= at - self._last_news < NEWS_SECONDS:
            self._begin(False, False)

    def _due(self, o: Mapping[str, Any], at: float) -> bool:
        rest = RETRY if self._error or self._cut else o["paid_days"] * pp.DAY
        return not 0 <= at - max(self._last_try, 0.0 if self._error else self.view.good) < rest     # also when the clock was set back

    def options_changed(self) -> None:
        self._error, self._last_try = "", 0.0
        self._stale, self._next = True, 0.0

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        with self._lock:
            self._account, self.view = "", View()
        self._last_news = 0.0
        pp.set_known({}, pp.options_from(self._settings()))
        self.options_changed()
        self.changed()

    def start(self) -> bool:
        """Ask Steam now, also while the automatic look is off."""
        if self.running or self.blocked() or not self._games():
            return False
        self._begin(True, True)
        return True

    def stop(self) -> None:
        self._stop.set()

    def _run(self, work: Callable[[threading.Event], Callable[[], None]], stopped: Callable[[], None] = lambda: None) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                done = work(stop)
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("paid", f"{exc.__class__.__name__}: {exc}")
                done = lambda: None  # noqa: E731

            def finish() -> None:
                self._thread = None
                stopped() if stop.is_set() else done()
                self._show()

            self.post(finish)

        self._thread = threading.Thread(target=body, name="paid-prices", daemon=True)
        self._thread.start()

    def _count(self, games: list) -> None:
        """Only work out again what is known."""
        s = dataclasses.replace(self._settings())
        self._stale, self._library = False, games

        def work(_stop: threading.Event) -> Callable[[], None]:
            other = self.learn(games, s)
            return lambda: self.again() if other and self._used() else None

        self._run(work)

    def _used(self) -> bool:
        from . import plans
        return price_target.SOURCE_PAID in plans.price_sources(self._settings())

    def _begin(self, manual: bool, read: bool) -> None:
        s, games, path = dataclasses.replace(self._settings()), self._games() or [], cfg.DATA_DIR
        self._stale, self._library = False, games
        at, before = self._clock(), (self._last_try, self._cut)
        self._last_news = at
        if read:
            self._last_try, self._cut = at, False
        minutes = self.minutes()

        def work(stop: threading.Event) -> Callable[[], None]:
            error, new, other = "", 0, False
            breathe()
            if read:
                error, new = self._read(s, stop, path)
            if stop.is_set() or path != cfg.DATA_DIR:
                return lambda: None
            if read and not error:
                self._cart_prices(games, s)
            other = self.learn(games, s)
            news = self._news(s, minutes) if pp.options_from(s)["paid_on"] else []
            return lambda: self._done(manual, read, error, new, other, news)

        def stopped() -> None:
            self._last_news = at - NEWS_SECONDS + RETRY     # nobody has heard the news of this look
            if read and self._last_try == at:       # nothing was read, so it does not count as a look
                self._last_try, self._cut = before if manual else (at, True)

        self._run(work, stopped)
        self._show()

    def _carts(self, buys: Iterable[pp.Buy], names: pp.Names) -> set[int]:
        """The games of purchases with more than one item: their normal prices tell how to share the sum out."""
        return {a for b in buys if len(b.items) > 1 and b.kind == pp.BUY for i in b.items if (a := names.find(i.name))}

    def _cart_prices(self, games: list, s: cfg.Settings) -> None:
        with self._lock:
            book = self._book()
            buys, hand = (list(book.buys), dict(book.hand)) if book is not None else ([], {})
        wanted = self._carts(buys, pp.Names({g.appid: g.name for g in games}, hand))
        if wanted and pp.options_from(s)["paid_split"] == pp.BY_PRICE:
            try:
                self._prices(s, sorted(wanted))
            except Exception as exc:  # noqa: BLE001 - then the sum is shared out evenly
                dlog_warn("paid", f"prices: {exc.__class__.__name__}")

    def _read(self, s: cfg.Settings, stop: threading.Event, path: Any) -> tuple[str, int]:
        """The purchase history into the book: (error, new purchases)."""
        account, login = self._whose(s), self._login(s)
        if not login:
            return pp.LOGIN, 0
        if account and login != account:
            return OTHER, 0
        with self._lock:
            self._account = login
            book = self._book()
            known = [b.id for b in book.buys] if book is not None and book.full else []
        try:
            buys, full = self._history(s, known, stop.is_set)
        except pp.HistoryError as exc:
            dlog_warn("paid", f"history: {exc.code} {exc}")
            return exc.code, 0
        except Exception as exc:  # noqa: BLE001 - tried again later
            dlog_warn("paid", f"history: {exc.__class__.__name__}")
            return pp.NET, 0
        if stop.is_set() or path != cfg.DATA_DIR:
            return pp.NET, 0
        with self._lock:
            book = self._book() or self._books.setdefault(login, pp.Book())
            new = book.take(buys, full, self._clock())
            self._save()
        return "", new

    def _done(self, manual: bool, read: bool, error: str, new: int, other: bool, news: list[News]) -> None:
        t, before = self._tr(), self._error
        if read:
            self._error = error
            if error:
                if manual or error != before:
                    self.log(f"{t('paid_title')}: {t(ERRORS[error])}")
            elif manual or new:
                self.log(f"{t('paid_title')}: {self.summary()}")
        self._tell(news)
        if other and self._used():
            self.again()

    # -- by hand -------------------------------------------------------------------------------------
    def assign(self, name: str, appid: Optional[int]) -> None:
        """This purchase is that game (0 = none of my games, ``None`` = find it again yourself)."""
        with self._lock:
            book = self._book()
            if book is None:
                return
            book.assign(name, appid)
            self._save()
        self._stale, self._next = True, 0.0
        if not self.running and self._games():
            self._count(self._games() or [])

    def by_hand(self, name: str) -> bool:
        with self._lock:
            book = self._book()
            return book is not None and pp.key_of(name) in book.hand

    # -- news ----------------------------------------------------------------------------------------
    def _news(self, s: cfg.Settings, minutes: Mapping[int, float]) -> list[News]:
        o, now = pp.options_from(s), self._clock()
        rows = [f for f in facts(self.view, minutes, now) if f.until]
        out = [News(pp.DEADLINE, f.line, f.until) for f in rows if pp.DEADLINE in o["paid_tell"] and f.until - now <= o["paid_tell_days"] * pp.DAY]
        exact = [f for f in rows if not f.line.guess and f.line.cents and f.line.currency == self.view.sum.currency]
        if exact and pp.CHEAPER in o["paid_tell"]:
            try:
                store = self._prices(s, sorted({f.line.appid or 0 for f in exact}))
            except Exception as exc:  # noqa: BLE001 - asked again with the next look
                dlog_warn("paid", f"prices: {exc.__class__.__name__}")
                store = {}
            for f in exact:
                entry = store.get(f.line.appid or 0)
                if entry is not None and entry.final and entry.currency == f.line.currency and entry.final * 100 <= f.line.cents * (100 - o["paid_cheaper"]):
                    out.append(News(pp.CHEAPER, f.line, f.until, entry.final))
        with self._lock:
            book = self._book()
            if book is None:
                return []
            told = set(book.told)
        return [n for n in out if f"{n.kind}:{n.line.id}" not in told]

    def _tell(self, news: list[News]) -> None:
        if not news:
            return
        with self._lock:                    # not before: a look that is stopped has told nobody
            book = self._book()
            if book is not None:
                book.told = [*book.told, *(f"{n.kind}:{n.line.id}" for n in news)][-TOLD_MAX:]
                self._save()
        t, s, o = self._tr(), self._settings(), pp.options_from(self._settings())
        title = t("paid_title")
        here, away = ([n for n in news if (n.line.appid or 0) not in hidden_games.gone(s, place)]     # no message names a hidden game
                      for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"🧾 {title}: " + " ".join(message(t, here).splitlines()))
            if o["paid_desktop"]:
                self.desktop(title, message(t, here, LINES_PC))
        if away:
            text, plain = message(t, away), t("paid_plain", n=len(away))
            if o["paid_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def minutes(self) -> dict[int, float]:
        """The playtime of every game, with what is running right now."""
        return {g.appid: float(g.playtime_minutes) for g in self._live() or []}

    def names(self) -> dict[int, str]:
        return {g.appid: g.name for g in self._live() or []}

    def _show(self) -> None:
        with self._lock:
            view = dataclasses.replace(self.view, error=self._error, running=self.running)
            other, self.view = view != self.view, view
        if other or not view.running:
            self.changed()

    def rows(self, place: str) -> list[Facts]:
        """The lines of the list without the hidden games of this place."""
        s = self._settings()
        gone = hidden_games.gone(s, place)
        return [f for f in facts(self.view, self.minutes(), self._clock()) if (f.line.appid or 0) not in gone]

    def summary(self) -> str:
        t, v = self._tr(), self.view
        return t("paid_sum", spent=cash(t, v.sum.spent, v.sum.currency), n=f"{len(v.prices):,}")

    def action(self, action: str) -> dict:
        """What a phone may ask for: ``paid_look``."""
        t = self._tr()
        if action != "paid_look":
            return {"ok": False, "error": "unknown action"}
        if not self.running and not self.start():
            return {"ok": False, "error": t("library_missing")}
        return {"ok": True, "message": t("paid_looking")}
