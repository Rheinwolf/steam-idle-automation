"""Asks Steam's shop on a thread of its own about the DLCs of the own games, and says when one is cheap or new (v3.4.9) – no window in here.

The rules are in :mod:`addons`. A look has two parts: which DLCs a game has changes rarely, so that is asked once a week; what they cost
is asked once a day. What was read stays when a look is stopped or fails.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import addons as ad, config as cfg, hidden_games, kept, wishlist
from .debug_log import dlog_warn
from .give_way import breathe
from .i18n import steam_language
from .library import KIND_FAMILY, NO_GAMES as NOT_GAMES
from .wish_desk import cash

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 270.0       # the start of the program has more important things to do
RETRY = 3600.0              # after an error
REST = 900.0                # after "too many questions", also for a look by hand
YOUNG = 600.0               # opening the page asks again after so long
LICENCES = 60.0             # … and reads anew what is on the account after so long
LINES = 5                   # of a message
NO_GAMES = "nogames"
ERRORS = {NO_GAMES: "trophy_err_games", ad.NET: "lv_err_net", ad.LIMIT: "trophy_err_limit", ad.CHANGED: "addon_err_changed"}       # code: its text


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show of a look. Never changed, so any thread may read it."""
    at: float = 0.0             # the last look that got to its end, 0 = never
    error: str = ""
    running: bool = False
    done: int = 0               # games and DLCs
    total: int = 0
    turn: int = 0               # another one as soon as something has changed


class AddonDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr_: Callable[[], Any], *, games: Callable[[], Optional[Iterable[Any]]],
                 owned: Callable[[], Optional[Collection[int]]],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 lists: Callable[..., dict[int, list[int]]] = ad.ask_lists, offers: Callable[..., dict[int, ad.Offer]] = ad.ask_offers,
                 clock: Callable[[], float] = time.time) -> None:
        """``games``: the library, ``None`` = not there yet. ``owned``: every AppID on the account, ``None`` = nobody knows; it reads files."""
        self._settings, self._tr, self._games, self._owned = settings, tr_, games, owned
        self.log, self.post, self.changed = log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._lists, self._offers, self._clock = owner, lists, offers, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, ad.Book] = {}
        self._account = ""
        self._turn = 0
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._asking = False
        self._loaded = False        # it is known whose book it is
        self._licences = 0.0        # when it was read what is on the account
        self._next: Optional[float] = None
        self._again = 0.0           # not before that by itself: the last look failed …
        self._hold = 0.0            # … nor after it was stopped, whatever option is changed …
        self._rest = 0.0            # … and not by hand either: Steam has had enough
        self._soon = False          # a look is due, however young the last one is
        self._missed = False        # … also after the one that is running: it knew nothing of that yet (v3.5.1)
        self._error = ""
        self._done = self._total = 0
        self.view = View()
        self._seen = self._now()    # the options as they were last

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), self._country(s), ad.options_from(s)

    @staticmethod
    def _country(s: cfg.Settings) -> str:
        return s.wishlist_country or wishlist.default_country()

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and self._asking

    @property
    def options(self) -> dict[str, Any]:
        return ad.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[ad.Book]:
        with self._lock:
            path = cfg.DATA_DIR / ad.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = ad.load(path), path
                self._turn += 1
            return self._books.setdefault(self._account, ad.Book()) if self._account else None

    def _save(self) -> None:
        with self._lock:
            if self._path != cfg.DATA_DIR / ad.FILE:
                return                              # the folder has just moved: what is there is read first
            try:
                ad.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("addons", f"{ad.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if self.running:
            self._show()                            # how far it is
            return
        if now < self._next or self._thread is not None or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        o = self.options
        if not o["addon_on"] or self._games() is None:
            return
        if not self._loaded:
            self.wake()
            return
        at = self._clock()
        if at >= self._wait and (self._soon or not 0 <= at - self.view.at < o["addon_hours"] * 3600):       # also when the clock was set back
            self._begin(False)

    @property
    def _wait(self) -> float:
        """No look by itself before that."""
        return max(self._again, self._hold, self._rest)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if before[0] != self._seen[0]:
            self.other_account()
            return
        if before != self._seen:
            self._again = 0.0               # not the rest, that is Steam's wish, and not what was stopped by hand
            if before[1] != self._seen[1] or self._seen[2]["addon_family"] and not before[2]["addon_family"] or self._seen[2]["addon_played"] < before[2]["addon_played"]:
                self._soon = self._missed = True            # other prices, or more games to ask about: not only tomorrow
            if self._next is not None:      # the first look after the start keeps its distance
                self._next = 0.0
            with self._lock:
                self._turn += 1             # the same DLCs, but another list
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        self._thread = None
        with self._lock:
            self._account = ""
            self._turn += 1
        self._error, self._loaded, self._done, self._total, self._licences = "", False, 0, 0, 0.0
        self._again, self._hold, self._seen = 0.0, 0.0, self._now()
        if self._next is not None:
            self._next = 0.0
        self._show()

    def stop(self) -> None:
        """The look ends after the question that is on its way, and the next one is not due half a minute later."""
        if self.running:
            self._hold = self._clock() + RETRY
        self._stop.set()

    def _old(self) -> bool:
        at = self._clock()
        return (self._soon or not 0 <= at - self.view.at < YOUNG) and at >= self._wait

    @property
    def waking(self) -> bool:
        """``wake(True)`` has something to do or is still at it. Any thread: a phone asks before the program's thread gets to it."""
        return self.running or not self._loaded or self._old() and self._games() is not None

    def wake(self, look: bool = False) -> None:
        """Shows what was known last. ``look``: a page has been opened, so Steam is asked, too, unless that was just now."""
        if self._thread is not None:
            return
        old = self._loaded and look and self._old() and not self.blocked() and self._games() is not None
        if old:
            self._begin(False)
            return
        if self._loaded and (not look or 0 <= self._clock() - self._licences < LICENCES):
            return
        s, loaded = dataclasses.replace(self._settings()), self._loaded

        def work(stop: threading.Event) -> Callable[[], None]:
            account = self._owner(s)        # reads a file of Steam
            owned = self._owned() if account else None

            def done() -> None:
                if stop.is_set():
                    return                  # another account since
                self._take(account)
                self._licences = self._clock()
                with self._lock:
                    book = self._book()
                    before = book.owned if book is not None else None
                    if book is not None:
                        book.know(owned)
                        self._turn += book.owned != before
                self._show()
                if look and not loaded:
                    self.wake(True)
            return done

        self._run(work, False)

    def _take(self, account: str) -> None:
        with self._lock:
            if account != self._account:
                self._turn += 1
            self._account = account
        self._loaded = True

    @property
    def resting(self) -> bool:
        """Steam has had enough questions, so nobody may ask for a while."""
        return self._clock() < self._rest

    def start(self, manual: bool = True) -> bool:
        """Ask Steam now about every missing DLC, also while the automatic look is off."""
        if self.running or self.blocked() or self.resting:
            return False
        self._begin(manual)
        return True

    def _run(self, work: Callable[[threading.Event], Callable[[], None]], asking: bool) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                done = work(stop)
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry an address, so only the kind
                dlog_warn("addons", exc.__class__.__name__)
                done = lambda: None if stop.is_set() else self._failed(ad.NET, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread = None
                done()                      # also after a stop: what was read until then counts
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="addons", daemon=True)
        self._asking = asking
        thread.start()

    # -- one look ------------------------------------------------------------------------------------
    def _library(self, o: Mapping[str, Any]) -> dict[int, Any]:
        """The games whose DLCs count."""
        return {g.appid: g for g in self._games() or () if g.appid > 0 and g.kind not in NOT_GAMES and (o["addon_family"] or g.kind != KIND_FAMILY)}

    def _begin(self, manual: bool) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        there, games, country = bool(self._games()), self._library(o), self._country(s)
        wanted = {a for a, g in games.items() if a not in o["addon_skip"] and g.playtime_minutes >= o["addon_played"] * 60}
        self._done = self._total = 0
        self._missed = False

        def work(stop: threading.Event) -> Callable[[], None]:
            breathe()
            account = self._owner(s)
            if not there or not account:
                return lambda: self._failed(NO_GAMES, manual, account)
            owned = self._owned()
            with self._lock:
                if stop.is_set():
                    return lambda: None
                self._take(account)
                self._licences = self._clock()
                book = self._book()
                assert book is not None
                book.move(country)
                first = not book.at
            fresh, code = self._read(book, wanted, owned, country, o, manual, stop)
            with self._lock:                        # also when it was stopped: what was read is not asked again
                if self._account != account:
                    return lambda: None
                if games:
                    book.tidy(games, self._clock())
                done = not code and not stop.is_set()
                if done:
                    book.at = self._clock()
                # what is cheap at the very first look was so before: noted, but not told
                cheap = [] if not done else ad.deals(book, self._shelf(book, ()).rows, o)
                quiet = first or book.owned is None         # without a list of licences this could be one that was bought long ago
                self._turn += 1
                self._save()
            return lambda: self._finished(fresh, [] if quiet else cheap, manual, code, stop.is_set())

        self._run(work, True)
        self._show()

    def _read(self, book: ad.Book, games: Collection[int], owned: Optional[Collection[int]], country: str, o: Mapping[str, Any], manual: bool,
              stop: threading.Event) -> tuple[list[ad.News], str]:
        """What is new, and what went wrong. On the thread of the look."""
        fresh: list[ad.News] = []
        size, language = o["addon_batch"], steam_language(self._settings().language)
        waits = False

        def rest() -> bool:
            """Before every question but the first. ``True`` = it is over."""
            nonlocal waits
            over = stop.wait(o["addon_pause"]) if waits else stop.is_set()
            waits = True
            breathe()
            return over

        with self._lock:
            todo = book.lists_due(games, o["addon_days"], self._clock(), manual)
            self._total = len(todo) + len(book.due(games, o["addon_hours"], self._clock(), manual))
        try:
            for start in range(0, len(todo), size):
                if rest():
                    return fresh, ""
                part = todo[start:start + size]
                found = self._lists(part, country)
                with self._lock:
                    if stop.is_set():
                        return fresh, ""
                    if ad.hiccup(book, part, found):
                        return fresh, ad.CHANGED
                    fresh += book.learn_lists(part, found, self._clock())
                    self._done += len(part)
                    self._turn += 1
            with self._lock:
                book.know(owned)
                prices = book.due(games, o["addon_hours"], self._clock(), manual)
                self._total = self._done + len(prices)
            for start in range(0, len(prices), size):
                if rest():
                    return fresh, ""
                part = prices[start:start + size]
                offers = self._offers(part, country, language)
                with self._lock:
                    if stop.is_set():
                        return fresh, ""
                    fresh += book.learn(offers, self._clock())
                    self._done += len(part)
                    self._turn += 1
        except ad.ShopError as exc:
            return fresh, exc.code
        return fresh, ""

    def _failed(self, code: str, manual: bool, account: Optional[str] = None) -> None:
        t, before = self._tr(), self._error
        if account is not None:             # another SteamID in the settings: the games of the old one are not shown any longer
            self._take(account)
        self._error, self._again = code, self._clock() + RETRY
        if code == ad.LIMIT:
            self._rest = self._clock() + REST
        if manual or code != before:
            self.log(f"{t('addon_title')}: {t(ERRORS[code])}")

    def _finished(self, fresh: list[ad.News], cheap: list[ad.Row], manual: bool, code: str, stopped: bool = False) -> None:
        if stopped and code != ad.LIMIT:            # its wish for a rest counts all the same
            pass
        elif code:
            self._failed(code, manual)
        else:
            self._error, self._soon = "", self._missed
            if manual:
                t, c = self._tr(), self.shelf(hidden_games.TOOLS)
                self.log(f"{t('addon_title')}: {t('addon_log', games=c.asked, n=len(c.rows), sale=len(c.sale))}")
        self._tell(fresh, cheap)

    def _tell(self, fresh: list[ad.News], cheap: list[ad.Row]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        want_new, want_sale = o["addon_tell"] in (ad.NEW, ad.BOTH), o["addon_tell"] in (ad.SALE, ad.BOTH)
        title, told = t("addon_title"), set(fresh)

        def said(place: str) -> tuple[int, list[str]]:
            """How many, and the first of them. What the options leave out is not said either, and no message names a hidden game."""
            c = self.shelf(place)
            there = {(r.appid, r.base) for r in c.rows}
            new = [r for n, r in c.news if n in told] if want_new else []
            twice = {(r.appid, r.base) for r in new}
            sale = [r for r in cheap if (r.appid, r.base) in there and (r.appid, r.base) not in twice] if want_sale else []
            # only the lines that are shown are written: a big sale brings hundreds
            return len(new) + len(sale), [self.sentence(r, c.currency, i < len(new)) for i, r in enumerate([*new, *sale][:LINES])]

        (here, lines), (away, far) = said(hidden_games.TOOLS), said(hidden_games.PHONE)
        if here:
            self.log(f"🧩 {title}: {t('addon_plain', n=here)}")
            if o["addon_desktop"]:
                self.desktop(title, self.message(lines, here))
        if away:
            text, plain = self.message(far, away), t("addon_plain", n=away)
            if o["addon_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, lines: list[str], n: int) -> str:
        return "\n".join([*lines, *([self._tr()("trophy_more", n=n - len(lines))] if n > len(lines) else [])])

    def sentence(self, r: ad.Row, currency: str, new: bool = False) -> str:
        """``Portal 2: The Final Hours – 1,99 € (−50 %)``"""
        t = self._tr()
        return t("addon_say_new" if new else "addon_say_sale", game=r.game, name=r.name, price=price_text(t, r, currency))

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book = self._book() if self._account else None
            running = self.running
            view = View(book.at if book is not None else 0.0, self._error, running, self._done if running else 0, self._total if running else 0, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def _shelf(self, book: ad.Book, hidden: Collection[int]) -> ad.Shelf:
        o = self.options
        own = self._library(o)
        return ad.shelf(book, o, {a: g.name for a, g in own.items()}, {a: g.playtime_minutes for a, g in own.items()}, self._clock(), hidden)

    def shelf(self, place: str) -> ad.Shelf:
        """Without the hidden games of this place. Any thread."""
        hidden = hidden_games.gone(self._settings(), place)
        with self._lock:
            book = self._book() if self._account else None
            return self._shelf(book, hidden) if book is not None else ad.Shelf()

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``addon_look`` and ``addon_stop``."""
        t = self._tr()
        if action == "addon_look":
            if self.running or self.start():
                return {"ok": True, "message": t("trophy_reading")}
            return {"ok": False, "error": t("trophy_err_limit" if self.resting else "acc_busy")}
        if action == "addon_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}


def price_text(t: Any, r: ad.Row, currency: str) -> str:
    """``4,99 € (−75 %)``, ``free``, or why there is no price."""
    if r.state in (ad.SOON, ad.OFF):
        return t("addon_state_" + r.state)
    return (cash(t, r.price, currency) if r.price else t("addon_state_free")) + (f" (−{r.cut} %)" if r.cut else "")


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp else ""


def status_text(t: Any, desk: AddonDesk) -> str:
    """How old the list is, how far a look is, or what is wrong."""
    v = desk.view
    if v.running:
        return t("addon_progress", done=v.done, total=v.total) if v.total else t("trophy_reading")
    lines = [t(ERRORS[v.error])] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    return " ".join(lines)


def sum_text(t: Any, c: ad.Shelf) -> str:
    """How many are missing, what all of them would cost, and whether the program knows at all what is there."""
    if not c.asked:
        return ""
    lines = [t("addon_sum", n=len(c.rows), games=sum(bool(g.left) for g in c.games), sale=len(c.sale))]
    if c.cost:
        lines.append(t("addon_sum_cost", price=cash(t, c.cost, c.currency)) if c.cost == c.full else
                     t("addon_sum_save", price=cash(t, c.cost, c.currency), full=cash(t, c.full, c.currency)))
    if not c.known:
        lines.append(t("addon_unsure"))
    return " ".join(lines)
