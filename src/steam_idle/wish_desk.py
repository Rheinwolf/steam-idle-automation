"""Looks at the wishlist on a thread of its own and brings the offers that fit (v3.3.3) – no window in here.

The rules are in :mod:`wish_prices`, Steam's answers in :mod:`wishlist`. The desk belongs to the engine without a window
as well, so a server reports offers too.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, kept, price_target, wish_prices as wp, wishlist
from .debug_log import dlog_warn
from .give_way import breathe
from .i18n import decimal_comma, steam_language
from .stats_dashboard import money

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 60.0        # the start of the program has more important things to do
RETRY = 3600.0              # after an error or a look that was stopped
LINES, LINES_PC = 8, 4      # games named in one message, and in the small one on the PC
LINKS = 3                   # so many offers still come with their address
NET, EMPTY, NO_ID = "net", "empty", "noid"
ERRORS = {NET: "wish_error", EMPTY: "wish_empty", NO_ID: "wish_no_steamid"}     # code: its text


def cash(t: Any, cents: int, currency: str) -> str:
    """``1999`` -> ``19,99 €`` or ``19.99 €``."""
    return money(cents / 100, currency or "EUR", decimal_comma(t.language))


@dataclasses.dataclass(frozen=True)
class WishResult:
    """What one look has found, for the window."""
    items: list = dataclasses.field(default_factory=list)
    deals: list = dataclasses.field(default_factory=list)
    error: str = ""
    fetched: float = 0.0        # when Steam said so, 0 = just now


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    rows: tuple[wp.Row, ...] = ()
    good: float = 0.0           # when Steam answered last
    error: str = ""
    running: bool = False

    @property
    def sale(self) -> int:
        return sum(r.item.on_sale for r in self.rows)

    @property
    def fits(self) -> int:
        return sum(bool(r.why) for r in self.rows)


def offer(row: wp.Row) -> str:
    """``4,99€ (−75 %)``, the price as Steam writes it."""
    return row.item.price_text + (f" (−{row.item.discount_pct} %)" if row.item.on_sale else "")


def moment(stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))


def sentence(t: Callable[..., str], row: wp.Row, soon: bool = False) -> str:
    """One offer as a sentence. ``soon``: it is the reminder that it ends."""
    item, name = row.item, row.item.display_name
    if soon:
        return t("wp_line_ends", name=name, price=offer(row), date=moment(item.discount_end))
    if row.why == wp.WISH:
        text = t("wp_line_wish", name=name, price=offer(row), wish=cash(t, row.wish.most, row.wish.currency))
    elif row.why in (wp.NEW, wp.LOW):
        text = t("wp_line_" + row.why, name=name, price=offer(row))
    else:
        text = t("wp_line_deal", name=name, price=offer(row), was=item.original_text or "–")
    return text + (" · " + t("wp_until", date=moment(item.discount_end)) if item.discount_end else "")


def message(t: Callable[..., str], news: list[tuple[wp.Row, bool]], links: bool = False, lines: int = LINES) -> str:
    out = []
    for row, soon in news[:lines]:
        out.append(("• " if len(news) > 1 else "") + sentence(t, row, soon))
        if links and len(news) <= LINKS:
            out.append(row.item.url)
    if len(news) > lines:
        out.append("• " + t("gw_more", n=len(news) - lines))
    return "\n".join(out)


def ask_low(appids: list[int], s: cfg.Settings, country: str) -> Mapping[int, price_target.Low]:
    return price_target.fetch_lowest_prices(appids, s.itad_key, country)


class WishDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 found: Callable[[WishResult], None] = lambda _res: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 lows: Callable[..., Mapping[int, price_target.Low]] = ask_low, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post, self.changed, self.found = settings, tr, log, post, changed, found
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._lows, self._clock = owner, lows, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, wp.Book] = {}
        self._account = ""
        self._items: list[wishlist.WishItem] = []
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._loaded = False        # the list of the last time was read
        self._again = 0.0           # not before that: the last look failed
        self._asking = False
        self._good = 0.0
        self._error = ""
        self.view = View()

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and self._asking

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[wp.Book]:
        with self._lock:
            path = cfg.DATA_DIR / wp.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = wp.load(path), path
            if not self._account:
                return None
            book = self._books.get(self._account)
            if book is None:        # v3.3.2 and older remembered what was reported in a file for everybody
                book = self._books[self._account] = wp.Book(told={} if self._books else wishlist.load_alerts(cfg.DATA_DIR / wishlist.ALERTS_FILE))
            return book

    def _save(self) -> None:
        with self._lock:
            try:
                wp.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("wishlist", f"{wp.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self._thread is not None or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        if not self._loaded:
            self.wake()
            return
        s, at = self._settings(), self._clock()
        if s.wishlist_check_hours <= 0:
            return
        if not 0 <= at - self._good < s.wishlist_check_hours * 3600 and at >= self._again:       # also when the clock was set back
            self._begin(False)
        else:
            self._tell([])

    def options_changed(self) -> None:
        self._again, self._next = 0.0, 0.0
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        with self._lock:
            self._account = ""
        self._thread = None                 # nobody waits for it, or its end would count as a look of the new one
        self._items, self._good, self._error, self._loaded = [], 0.0, "", False
        self.options_changed()

    def stop(self) -> None:
        self._stop.set()

    def wake(self) -> None:
        """Shows the list of the last time before Steam is asked. Reading it takes a moment, so not on this thread."""
        if self._loaded or self._thread is not None:
            return
        s = dataclasses.replace(self._settings())

        def work(stop: threading.Event) -> Callable[[], None]:
            account = self._owner(s)
            old = kept.load_wishlist(account)
            with self._lock:
                if stop.is_set():
                    return lambda: None
                self._account = account
                self._book()
            return lambda: self._take(old.items, old.fetched)

        self._run(work, False)

    def start(self, manual: bool = True) -> bool:
        """Ask Steam now, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        self._stop.set()                    # reading the old list is of no use any more
        self._begin(manual)
        return True

    def _run(self, work: Callable[[threading.Event], Callable[[], None]], asking: bool, stopped: Callable[[], None] = lambda: None) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                done = work(stop)
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("wishlist", f"{exc.__class__.__name__}: {exc}")
                done = lambda: self._failed(NET, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                  # a newer look has taken over
                self._thread = None
                stopped() if stop.is_set() else done()
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="wishlist", daemon=True)
        self._asking = asking
        thread.start()

    def _take(self, items: Iterable[wishlist.WishItem], good: float) -> None:
        self._items, self._good, self._loaded = wishlist.sort_items(list(items)), good, True

    # -- one look ------------------------------------------------------------------------------------
    def _begin(self, manual: bool) -> None:
        s, t, folder = dataclasses.replace(self._settings()), self._tr(), cfg.DATA_DIR
        country, language, at = s.wishlist_country or wishlist.default_country(), steam_language(t.language), self._clock()

        def work(stop: threading.Event) -> Callable[[], None]:
            breathe()
            account = self._owner(s)
            if not account:
                return lambda: self._failed(NO_ID, manual)
            wish = wishlist.fetch_wishlist(account, s.api_key)
            if not wish:
                return lambda: self._failed(NET if wish is None else EMPTY, manual)
            prices = wishlist.fetch_prices([w.appid for w in wish], country, language, sleep=stop.wait, stopped=stop.is_set)
            if not prices and not stop.is_set():
                return lambda: self._failed(NET, manual)
            if stop.is_set() or folder != cfg.DATA_DIR:
                return lambda: None
            items = wishlist.merge(wish, prices)
            names = {i.appid: i.name for i in kept.load_wishlist(account).items}
            for item in items:
                item.name = item.name or names.get(item.appid, "")      # Steam gave no answer for this one
            self._learn(account, items, country, s, at, stop)
            kept.save_wishlist(account, items, at)
            return lambda: self._done(items, at, manual)

        def stopped() -> None:
            self._again = self._clock() + RETRY     # a look that was stopped does not count, but it does not begin again at once either

        self._run(work, True, stopped)
        self._show()

    def _learn(self, account: str, items: list[wishlist.WishItem], country: str, s: cfg.Settings, at: float, stop: threading.Event) -> None:
        """Worker: the prices of today and the lowest ones into the book."""
        other = {}
        if country == (s.price_country or "DE").upper():      # the cache of the other prices is for one country
            other = price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME, [i.appid for i in items])
        with self._lock:
            if stop.is_set():                   # another person has signed in meanwhile
                return
            self._account = account
            book = self._book()
            if book is None:
                return
            book.learn(items, country, at, other)
            asked = book.ask_low(at) if s.itad_key.strip() else []
        for start in range(0, len(asked), price_target.ITAD_BATCH):        # one question each: a part without an answer is asked again next time
            part = asked[start:start + price_target.ITAD_BATCH]
            try:
                found = self._lows(part, s, country)
            except Exception as exc:  # noqa: BLE001 - asked again with the next look
                dlog_warn("wishlist", f"lowest prices: {exc.__class__.__name__}")
                break
            if found:
                with self._lock:
                    book.lows(part, found, at)
        with self._lock:
            self._save()

    def _failed(self, code: str, manual: bool) -> None:
        t, before = self._tr(), self._error
        self._error, self._again = code, self._clock() + RETRY
        if manual or code != before:
            self.log(f"{t('wish_title')}: {t(ERRORS[code])}")
        self.found(WishResult(error=t(ERRORS[code])))

    def _done(self, items: list[wishlist.WishItem], at: float, manual: bool) -> None:
        self._take(items, at)
        self._error = ""
        rows = self._rows()
        with self._lock:
            book = self._book()
            if book is None:
                return
            book.told = wp.still_told(rows, book.told)
            deals = wp.new_deals(rows, book.told)
        if manual or deals:
            self.log(self._tr()("wish_checked", total=len(rows), sale=sum(r.item.on_sale for r in rows), new=len(deals)))
        self._tell(deals)
        self.found(WishResult(self._items, [r.item for r in deals], fetched=at))

    # -- news ----------------------------------------------------------------------------------------
    def _tell(self, deals: list[wp.Row]) -> None:
        s, now = self._settings(), self._clock()
        o, auto = wp.options_from(s), s.wishlist_check_hours > 0
        with self._lock:
            book = self._book()
            if book is None:
                return
            soon = wp.ending(self._rows(), book.ends, o["wp_ends"], now) if auto else []
            if not deals and not soon:
                return
            for row in deals:
                book.told[row.appid] = row.item.final_cents or 0
            for row in soon:
                book.ends[row.appid] = row.item.discount_end
            book.ends = {a: end for a, end in book.ends.items() if end > now}
            self._save()
        said = {r.appid for r in deals}         # one line for a game, and its end is part of it
        news = [(r, False) for r in deals] + [(r, True) for r in soon if r.appid not in said]
        t = self._tr()
        title = t("wish_title")
        here, away = ([n for n in news if n[0].appid not in hidden_games.gone(s, place)] for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"💝 {title}: " + " ".join(message(t, here).splitlines()))
            if auto and o["wp_desktop"]:
                self.desktop(title, message(t, here, lines=LINES_PC))
        if away and auto:
            text, plain = message(t, away, True), t("wp_plain", n=len(away))      # ``plain``: for ways on which no names may travel
            if o["wp_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _rows(self) -> list[wp.Row]:
        with self._lock:
            book = self._book()
            return wp.rows_of(self._items, book, self._settings(), self._clock()) if book is not None else []

    def _show(self) -> None:
        view = View(tuple(self._rows()) if self._loaded else (), self._good, self._error, self.running)
        if view != self.view:
            self.view = view
            self.changed()

    def rows(self, place: str) -> list[wp.Row]:
        """The list without the hidden games of this place. Any thread."""
        gone = hidden_games.gone(self._settings(), place)
        return [r for r in self.view.rows if r.appid not in gone]

    def currency(self) -> str:
        """What the prices of the list are in."""
        return self.known_currency() or "EUR"

    def known_currency(self) -> str:
        """"" = no game of the list has a price yet."""
        return next((r.currency for r in self.view.rows if r.item.final_text), "")

    def set_wish(self, appid: int, wish: wp.Wish) -> bool:
        """The program's thread: what is wished for this game from now on, an empty wish takes it back."""
        if all(r.appid != appid for r in self.view.rows):
            return False
        with self._lock:
            book = self._book()
            if book is None:
                return False
            if wish.empty:
                book.wishes.pop(appid, None)
            else:
                book.wishes[appid] = dataclasses.replace(wish, currency=wish.currency or self.known_currency()) if wish.most else wish
            book.told.pop(appid, None)          # a new wish is news again when it fits
            self._save()
        self._show()
        return True

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``wish_look`` and ``wish_set``."""
        t = self._tr()
        if action == "wish_look":
            if not self.running and not self.start():
                return {"ok": False, "error": t("acc_busy")}
            return {"ok": True, "message": t("wish_loading")}
        if action == "wish_set":
            appid = body.get("appid")
            if not isinstance(appid, int) or isinstance(appid, bool) or not self.set_wish(appid, wp.wish_from({**body, "currency": ""})):
                return {"ok": False, "error": "unknown game"}
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}
