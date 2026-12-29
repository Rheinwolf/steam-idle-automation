"""Asks Steam's shop on a thread of its own which games can no longer be bought, and says when one has vanished (v3.4.7) – no window in here.

The rules are in :mod:`gone_games`. No key and no login are needed. A library of thousands of games takes a few dozen questions a day,
with a pause after each of them; what was read stays when a look is stopped or fails.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, gone_games as gg, hidden_games, kept, wishlist
from .debug_log import dlog_warn
from .give_way import breathe
from .library import KIND_APP, KIND_FAMILY

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 210.0       # the start of the program has more important things to do
RETRY = 3600.0              # after an error
REST = 900.0                # after "too many questions", also for a look by hand
YOUNG = 600.0               # opening the page asks again after so long
LINES = 5                   # of a message
FAR = ("US", "GB")          # whether it is still sold elsewhere: the first of these that is not the own country
NO_GAMES = "nogames"
ERRORS = {NO_GAMES: "trophy_err_games", gg.NET: "lv_err_net", gg.LIMIT: "trophy_err_limit", gg.CHANGED: "gone_err_changed"}       # code: its text


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show of a look. Never changed, so any thread may read it."""
    at: float = 0.0             # the last look that got to its end, 0 = never
    error: str = ""
    running: bool = False
    done: int = 0               # games
    total: int = 0
    turn: int = 0               # another one as soon as something has changed


class GoneDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr_: Callable[[], Any], *, games: Callable[[], Optional[Iterable[Any]]],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 fetch: Callable[..., dict[int, gg.Offer]] = gg.fetch,
                 wishes: Callable[[str, str], Optional[list[wishlist.WishItem]]] = wishlist.fetch_wishlist,
                 clock: Callable[[], float] = time.time) -> None:
        """``games``: the library, ``None`` = not there yet."""
        self._settings, self._tr, self._games = settings, tr_, games
        self.log, self.post, self.changed = log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._fetch, self._wishes, self._clock = owner, fetch, wishes, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, gg.Book] = {}
        self._account = ""
        self._turn = 0
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._asking = False
        self._loaded = False        # it is known whose book it is
        self._next: Optional[float] = None
        self._again = 0.0           # not before that by itself: the last look failed …
        self._hold = 0.0            # … nor after it was stopped, whatever option is changed …
        self._rest = 0.0            # … and not by hand either: Steam has had enough
        self._asked = 0.0           # when the last look began
        self._soon = False          # a look is due, however young the last one is
        self._missed = False        # … also after the one that is running: it knew nothing of that yet (v3.5.1)
        self._error = ""
        self._done_games = self._total = 0
        self.view = View()
        self._seen = self._now()    # the options as they were last

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), self._country(s), gg.options_from(s)

    @staticmethod
    def _country(s: cfg.Settings) -> str:
        return s.wishlist_country or wishlist.default_country()

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and self._asking

    @property
    def options(self) -> dict[str, Any]:
        return gg.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[gg.Book]:
        with self._lock:
            path = cfg.DATA_DIR / gg.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = gg.load(path), path
                self._turn += 1
            return self._books.setdefault(self._account, gg.Book()) if self._account else None

    def _save(self) -> None:
        with self._lock:
            if self._path != cfg.DATA_DIR / gg.FILE:
                return                              # the folder has just moved: what is there is read first
            try:
                gg.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("gone", f"{gg.FILE}: {exc.__class__.__name__}")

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
        if not o["gone_on"] or self._games() is None:
            return
        if not self._loaded:
            self.wake()
            return
        at = self._clock()
        if at >= self._wait and (self._soon or not 0 <= at - self.view.at < o["gone_hours"] * 3600 or self._second_due(o, at)):       # also when the clock was set back
            self._begin(False)

    def _second_due(self, o: Mapping[str, Any], at: float) -> bool:
        """A game was missing, and it is time to see whether it still is. If the shop has no word about it, it is asked again an hour later."""
        if 0 <= at - self._asked < RETRY:
            return False
        with self._lock:
            book = self._book()
            first = book.second({*self._library(o), *(book.wished if o["gone_wishes"] else ())} - set(o["gone_skip"])) if book is not None else 0.0
        return bool(first) and not 0 <= at - first < o["gone_sure"] * 3600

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
            if before[1] != self._seen[1] or self._seen[2]["gone_wishes"] and not before[2]["gone_wishes"]:
                self._soon = self._missed = True            # another shop, or more to ask about: not only tomorrow
            if self._next is not None:      # the first look after the start keeps its distance
                self._next = 0.0
            self._turn += 1                 # the list may show others now, or in another order
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        self._thread = None
        with self._lock:
            self._account = ""
            self._turn += 1
        self._error, self._loaded, self._done_games, self._total = "", False, 0, 0
        self._again, self._hold, self._asked, self._seen = 0.0, 0.0, 0.0, self._now()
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
        return self._thread is not None or not self._loaded or self._old() and self._games() is not None

    def wake(self, look: bool = False) -> None:
        """Shows what was known last. ``look``: a page has been opened, so Steam is asked, too, unless that was just now."""
        if self._thread is not None:
            return
        if self._loaded:
            if look and self._old() and not self.blocked() and self._games() is not None:
                self._begin(False)
            return
        s = dataclasses.replace(self._settings())

        def work(stop: threading.Event) -> Callable[[], None]:
            account = self._owner(s)        # reads a file of Steam

            def done() -> None:
                self._take(account)
                self._show()
                if look and not stop.is_set():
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
        """Ask Steam now about every game, also while the automatic look is off."""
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
                dlog_warn("gone", exc.__class__.__name__)
                done = lambda: None if stop.is_set() else self._failed(gg.NET, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread = None
                done()                      # also after a stop: what was read until then counts
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="gone", daemon=True)
        self._asking = asking
        thread.start()

    # -- one look ------------------------------------------------------------------------------------
    def _library(self, o: Mapping[str, Any]) -> dict[int, Any]:
        """The games to ask about."""
        return {g.appid: g for g in self._games() or () if g.appid > 0
                and (o["gone_tools"] or g.kind != KIND_APP) and (o["gone_family"] or g.kind != KIND_FAMILY)}

    def _begin(self, manual: bool) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        there, games, country = bool(self._games()), self._library(o), self._country(s)
        skip = set(o["gone_skip"])
        self._asked = self._clock()
        self._done_games = self._total = 0
        self._missed = False

        def work(stop: threading.Event) -> Callable[[], None]:
            breathe()
            account = self._owner(s)
            if not there or not account:
                return lambda: self._failed(NO_GAMES, manual, account)
            wished = self._wished(account, s.api_key) if o["gone_wishes"] else None
            with self._lock:
                if stop.is_set():
                    return lambda: None
                self._take(account)
                book = self._book()
                assert book is not None
                book.move(country)
                if wished is not None or not o["gone_wishes"]:
                    book.wished = frozenset(wished or ())
                every = {*games, *book.wished}
                todo = book.due(every - skip, o, self._clock(), manual)
                self._total = len(todo)
            fresh, code = self._read(book, todo, account, country, o, stop)
            with self._lock:                        # also when it was stopped: what was read is not asked again
                if self._account != account:
                    return lambda: None
                if games:
                    book.tidy(every, self._clock())
                if not code and not stop.is_set():
                    book.at = self._clock()
                self._turn += 1
                self._save()
            return lambda: self._finished(fresh, manual, code, len(todo), stop.is_set())

        self._run(work, True)
        self._show()

    def _wished(self, account: str, key: str) -> Optional[list[int]]:
        """``None`` = Steam did not say, so the last known wishlist counts. An empty one may just as well be a private one."""
        found = self._wishes(account, key)
        return [w.appid for w in found] if found else None

    def _read(self, book: gg.Book, todo: list[int], account: str, country: str, o: Mapping[str, Any], stop: threading.Event) -> tuple[list[gg.News], str]:
        """What is new, and what went wrong. On the thread of the look."""
        fresh: list[gg.News] = []
        far = next(c for c in FAR if c != country)
        for n, start in enumerate(range(0, len(todo), o["gone_batch"])):
            if n and stop.wait(o["gone_pause"]) or stop.is_set():
                break
            breathe()
            try:
                found = self._fetch(todo[start:start + o["gone_batch"]], country)
                with self._lock:
                    if gg.hiccup(book, found):
                        return fresh, gg.CHANGED
                lost = [a for a, x in found.items() if x.state in (gg.UNSOLD, gg.PAGE)]
                if lost and o["gone_elsewhere"]:
                    if stop.wait(o["gone_pause"]):
                        break
                    for a, x in self._elsewhere(lost, far).items():
                        if x.state not in gg.LOST:          # its shop there says more about it than the one here
                            found[a] = gg.Offer(gg.REGION, x.kind, found[a].name or x.name)
            except gg.ShopError as exc:
                return fresh, exc.code
            if stop.is_set():
                break
            with self._lock:
                fresh += book.learn(found, self._clock(), o["gone_sure"] * 3600)
                self._done_games = min(len(todo), start + o["gone_batch"])
                self._turn += 1
        return fresh, ""

    def _elsewhere(self, lost: list[int], country: str) -> dict[int, gg.Offer]:
        try:
            return self._fetch(lost, country)
        except gg.ShopError as exc:
            if exc.code == gg.CHANGED:          # it says nothing about any of them: they are as gone there as here
                return {}
            raise

    def _failed(self, code: str, manual: bool, account: Optional[str] = None) -> None:
        t, before = self._tr(), self._error
        if account is not None:             # another SteamID in the settings: the games of the old one are not shown any longer
            self._take(account)
        self._error, self._again = code, self._clock() + RETRY
        if code == gg.LIMIT:
            self._rest = self._clock() + REST
        if manual or code != before:
            self.log(f"{t('gone_title')}: {t(ERRORS[code])}")

    def _finished(self, fresh: list[gg.News], manual: bool, code: str, asked: int, stopped: bool = False) -> None:
        if stopped and code != gg.LIMIT:            # its wish for a rest counts all the same
            pass
        elif code:
            self._failed(code, manual)
        else:
            self._error, self._soon = "", self._missed
            if manual:
                t = self._tr()
                self.log(f"{t('gone_title')}: {t('gone_log', games=asked, n=len(self.shelf(hidden_games.TOOLS).rows))}")
        self._tell(fresh)

    def _tell(self, fresh: list[gg.News]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        said = {(n.appid, n.kind) for n in fresh if o["gone_tell"] == gg.BOTH or o["gone_tell"] == n.kind}
        if not said:
            return
        title = t("gone_title")
        # what the options leave out is not said either, and no message names a hidden game
        here, away = ([n for n in self.shelf(place).news if (n.appid, n.kind) in said and n in fresh] for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"🪦 {title}: {t('gone_plain', n=len(here))}")
            if o["gone_desktop"]:
                self.desktop(title, self.message(here))
        if away:
            text, plain = self.message(away), t("gone_plain", n=len(away))
            if o["gone_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, news: list[gg.News]) -> str:
        t = self._tr()
        rows = [t("gone_new_" + (n.state if n.kind == gg.GONE else gg.BACK), game=self.name(n.appid)) for n in news[:LINES]]
        return "\n".join([*rows, *([t("trophy_more", n=len(news) - LINES)] if len(news) > LINES else [])])

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book = self._book() if self._account else None
            running = self.running
            view = View(book.at if book is not None else 0.0, self._error, running, self._done_games if running else 0, self._total if running else 0, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def shelf(self, place: str) -> gg.Shelf:
        """Without the hidden games of this place. Any thread."""
        s = self._settings()
        o, hidden = gg.options_from(s), hidden_games.gone(s, place)
        own = self._library(o)
        with self._lock:
            book = self._book() if self._account else None
            return gg.shelf(book, o, {a: g.name for a, g in own.items()}, {a: g.playtime_minutes for a, g in own.items()}, hidden) if book is not None else gg.Shelf()

    def name(self, appid: int) -> str:
        """The library's name of a game, else the one of the shop. Any thread."""
        for g in self._games() or ():
            if g.appid == appid:
                return g.name
        with self._lock:
            book = self._book() if self._account else None
            fact = book.facts.get(appid) if book is not None else None
        return fact.name if fact is not None and fact.name else f"App {appid}"

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``gone_look`` and ``gone_stop``."""
        t = self._tr()
        if action == "gone_look":
            if self.running or self.start():
                return {"ok": True, "message": t("trophy_reading")}
            return {"ok": False, "error": t("trophy_err_limit" if self.resting else "acc_busy")}
        if action == "gone_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}


def status_text(t: Any, desk: GoneDesk) -> str:
    """How old the list is, how far a look is, or what is wrong."""
    v = desk.view
    if v.running:
        return t("trophy_progress", done=v.done, total=v.total) if v.total else t("trophy_reading")
    lines = [t(ERRORS[v.error])] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    return " ".join(lines)


def sum_text(t: Any, c: gg.Shelf) -> str:
    """How many of how many, and what is not certain yet."""
    if not c.asked:
        return ""
    return " ".join([t("gone_sum", n=len(c.rows), all=c.asked), *([t("gone_waiting", n=c.waiting)] if c.waiting else [])])


def since_text(t: Any, r: gg.Row) -> str:
    """The day, or only the one before which it happened."""
    day = time.strftime("%Y-%m-%d", time.localtime(r.since or r.seen))
    return day if r.since else t("gone_before", date=day)
