"""Asks Steam for the level on a thread of its own and says when it has risen (v3.3.5) – no window in here.

The sums are in :mod:`steam_level`. What the missing cards cost is read by the desk of :mod:`card_buy`, which this one shares.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import card_buy as cb, config as cfg, hidden_games, kept, market as mk, steam_level as sl
from .debug_log import dlog_warn
from .give_way import breathe

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 90.0        # the start of the program has more important things to do
RETRY = 3600.0              # after an error
YOUNG = 600.0               # opening the page asks again after so long
NO_KEY, NO_ID, KEY, NET, PRIVATE = "nokey", "noid", sl.KEY, sl.NET, sl.PRIVATE
ERRORS = {NO_KEY: "fc_err_key", NO_ID: "lv_err_noid", KEY: "lv_err_key", NET: "lv_err_net", PRIVATE: "lv_err_private"}      # code: its text


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    now: sl.Standing = sl.Standing()
    at: float = 0.0             # when Steam answered last, 0 = never
    gained: int = 0             # XP of the last weeks
    days: int = 0               # … that are known
    error: str = ""
    running: bool = False


class LevelDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], cards: cb.Seat, *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 name: Callable[[int], str] = lambda appid: f"App {appid}",
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 fetch: Callable[..., sl.Standing] = sl.fetch, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.cards, self.log, self.post, self.changed = settings, tr, cards, log, post, changed
        self.desktop, self.phone, self.out, self.name, self.blocked = desktop, phone, out, name, blocked
        self._owner, self._fetch, self._clock = owner, fetch, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, sl.Book] = {}
        self._account = ""
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._asking = False
        self._loaded = False        # it is known whose book it is
        self._next: Optional[float] = None
        self._again = 0.0           # not before that by itself: the last look failed …
        self._hold = 0.0            # … nor after it was stopped, whatever option is changed
        self._error = ""
        self._seen = self._now()    # the options as they were last
        self.view = View()

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and self._asking

    @property
    def options(self) -> dict[str, Any]:
        return sl.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[sl.Book]:
        with self._lock:
            path = cfg.DATA_DIR / sl.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = sl.load(path), path
            return self._books.setdefault(self._account, sl.Book()) if self._account else None

    def _save(self) -> None:
        with self._lock:
            try:
                sl.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("level", f"{sl.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self._thread is not None or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        o = self.options
        if not o["lv_on"]:
            return
        if not self._loaded:
            self.wake()
            return
        at = self._clock()
        if at >= max(self._again, self._hold) and not 0 <= at - self.view.at < o["lv_hours"] * 3600:      # also when the clock was set back
            self._begin(False)

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), str(s.api_key or "").strip(), sl.options_from(s)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed: that must not lift "Stop everything"."""
        before, self._seen = self._seen, self._now()
        if before[0] != self._seen[0]:
            self.other_account()
        elif before != self._seen:
            self._again = 0.0               # not what was stopped by hand
            if self._next is not None:      # the first look after the start keeps its distance
                self._next = 0.0

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        self._thread = None
        with self._lock:
            self._account = ""
        self._error, self._loaded = "", False
        self._again, self._hold, self._next, self._seen = 0.0, 0.0, 0.0, self._now()
        self._show()

    def stop(self) -> None:
        """"Stop everything": the look ends, and the next one is not due half a minute later."""
        if self.running:
            self._hold = self._clock() + RETRY
        self._stop.set()

    def _old(self) -> bool:
        return not 0 <= self._clock() - self.view.at < YOUNG and self._clock() >= max(self._again, self._hold)

    @property
    def waking(self) -> bool:
        """``wake(True)`` has something to do or is still at it. Any thread: a phone asks before the program's thread gets to it."""
        return self._thread is not None or not self._loaded or self._old()

    def wake(self, look: bool = False) -> None:
        """Shows what was known last. ``look``: a page has been opened, so Steam is asked, too, unless that was just now."""
        if self._thread is not None:
            return
        if self._loaded:
            if look and self._old():
                self._begin(False)
            return
        s = dataclasses.replace(self._settings())

        def work() -> Callable[[], None]:
            account = self._owner(s)        # reads a file of Steam

            def done() -> None:
                with self._lock:
                    self._account = account
                self._loaded = True
                self._show()
                if look:
                    self.wake(True)
            return done

        self._run(work, False)

    def soon(self) -> None:
        """``wake(True)`` for any thread."""
        self.post(lambda: self.wake(True))

    def start(self, manual: bool = True) -> bool:
        """Ask Steam now, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        self._begin(manual)
        return True

    def _run(self, work: Callable[[], Callable[[], None]], asking: bool) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                done = work()
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry an address, so only the kind
                dlog_warn("level", exc.__class__.__name__)
                done = lambda: self._failed(NET, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread = None
                if not stop.is_set():
                    done()
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="steam-level", daemon=True)
        self._asking = asking
        thread.start()

    # -- one look ------------------------------------------------------------------------------------
    def _begin(self, manual: bool) -> None:
        s = dataclasses.replace(self._settings())
        gone = hidden_games.gone(s, hidden_games.TOOLS) | hidden_games.gone(s, hidden_games.PHONE)

        def work() -> Callable[[], None]:
            breathe()
            account = self._owner(s)
            if not account or not s.api_key.strip():
                return lambda: self._failed(NO_KEY if account else NO_ID, manual, account)
            try:
                standing = self._fetch(s.api_key, account, gone)
            except sl.LevelError as exc:
                code = exc.code
                return lambda: self._failed(code, manual, account)
            return lambda: self._done(account, standing, manual)

        self._run(work, True)
        self._show()

    def _failed(self, code: str, manual: bool, account: Optional[str] = None) -> None:
        t, before = self._tr(), self._error
        if account is not None:             # another SteamID in the settings: the level of the old one is not shown any longer
            with self._lock:
                self._account = account
            self._loaded = True
        self._error, self._again = code, self._clock() + RETRY
        if manual or code != before:
            self.log(f"{t('lv_title')}: {t(ERRORS[code])}")

    def _done(self, account: str, standing: sl.Standing, manual: bool) -> None:
        self._error, self._loaded = "", True
        with self._lock:
            self._account = account
            book = self._book()
            assert book is not None
            before, goal, old_goal = book.told, 0, book.goal
            o = self.options
            if o["lv_goal"] == sl.OWN:
                goal = o["lv_own"]
            book.learn(standing, self._clock())
            book.told = standing.level
            book.goal = goal if standing.level >= goal else 0       # a goal is only news once
            self._save()
        t = self._tr()
        if manual:
            self.log(f"{t('lv_title')}: {t('lv_log', level=standing.level, xp=f'{standing.xp:,}')}")
        there = bool(goal and before and before < goal <= standing.level and old_goal != goal)
        if o["lv_tell"] == sl.NONE or not before or standing.level <= before or o["lv_tell"] == sl.AT_GOAL and not there:
            return
        text = t("lv_there" if there else "lv_up", level=standing.level, more=standing.level - before)
        title = t("lv_title")
        self.log(f"🏅 {title}: {text}")
        if o["lv_desktop"]:
            self.desktop(title, text)
        if o["lv_phone"]:
            self.phone(title, text, text)
        self.out(title, text, text)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book = self._book() or sl.Book()
            gained, days = book.gained(self._clock())
            view = View(book.now, book.at, gained, days, self._error, self.running)
        if view != self.view:
            self.view = view
            self.changed()

    def deck(self) -> Optional[cb.Desk]:
        """The badges and prices, if they are of the account the level is of. Somebody else may be signed in at Steam's website:
        their badges say nothing about the way to our next level. Any thread."""
        desk = self.cards.get()
        with self._lock:
            return desk if desk is None or not self._account or desk.me == self._account else None

    def goal(self, wanted: int = 0) -> int:
        return sl.goal_from(self.view.now.level, self.options, wanted)

    def reached_on(self, goal: int) -> str:
        with self._lock:
            book = self._book()
            return book.reached_on(goal, self._clock()) if book is not None else ""

    def plan(self, place: str, wanted: int = 0) -> sl.Plan:
        """The way to the goal, without the hidden games of this place. Any thread."""
        s = self._settings()
        return sl.make_plan(self.view.now, self.goal(wanted), self.deck(), sl.options_from(s), hidden_games.gone(s, place), mk.app_ids(cb.options_from(s)["buy_skip_games"]))

    def with_more(self, place: str, xp: int) -> Optional[dict[str, Any]]:
        """v4.0.1, for the list of missing cards: where the level is, the way to the next one, and where so many XP more would end.
        ``None`` = the level is not known, or the cards are somebody else's. Any thread."""
        view = self.view
        if not view.at or self.deck() is None:
            return None
        now, plan = view.now, self.plan(place, view.now.level + 1)
        return {"level": now.level, "xp": now.xp, "next": plan.goal, "left": plan.need_xp, "badges": plan.need,
                "cost": plan.cost if plan.short <= 0 else None, "reaches": max(now.level, sl.level_at(now.xp + xp))}

    def rare(self, place: str) -> str:
        """The name of the game whose badge the fewest people have, "" = none or hidden."""
        appid = self.view.now.rare
        if not appid or appid in hidden_games.gone(self._settings(), place):
            return ""
        name, desk = self.name(appid), self.deck()
        if name == f"App {appid}":              # the badge of an event belongs to no game of the library (v3.7.5)
            name = desk.book.names.get(appid, "") if desk is not None else ""
        return name

    def ask_prices(self, place: str, wanted: int = 0, keys: Iterable[str] = ()) -> bool:
        """Reads the next sets nobody has asked the price of, or these. Without a list of badges that comes first."""
        desk = self.deck()
        if desk is None or desk.running:
            return False
        if not desk.book.badges_time:
            return desk.load()
        o, plan = self.options, self.plan(place, wanted)
        if plan.opened:
            self.post(lambda: self.start(False))        # a badge that was made since has raised the XP
        todo = [*plan.opened, *keys] if keys else list(plan.unpriced[:max(o["lv_sets"], len(plan.opened))])
        if not todo:
            return desk.load() if not desk.fresh else False
        return desk.ask_prices(todo, o["lv_badge"])

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``level_look``, ``level_prices`` and ``level_stop``."""
        t = self._tr()
        if action == "level_look":
            return {"ok": True, "message": t("lv_reading")} if self.running or self.start() else {"ok": False, "error": t("acc_busy")}
        if action == "level_prices":
            desk = self.deck()
            if desk is None:
                return {"ok": False, "error": t("free_need_cookies")}
            goal = body.get("goal")
            wanted = goal if isinstance(goal, int) and not isinstance(goal, bool) and goal > 0 else 0
            # Nothing left to ask is no trouble: the phone looks again and sees that all prices are there.
            return {"ok": True, "message": ""} if self.ask_prices(hidden_games.PHONE, wanted) or not desk.running else {"ok": False, "error": t("acc_busy")}
        if action == "level_stop":
            self.cards.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}
