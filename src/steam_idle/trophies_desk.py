"""Asks Steam for the unlocked achievements on a thread of its own and says when a rare one has come (v3.4.3) – no window in here.

The rules are in :mod:`trophies`. A library of thousands of games needs many questions, so there is a pause after each of them, only
games in which something has changed are asked about, and what was read stays when a look is stopped or fails.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, kept, play_history, trophies as tr
from .debug_log import dlog_warn
from .give_way import breathe
from .i18n import decimal_comma, steam_language

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 150.0       # the start of the program has more important things to do
RETRY = 3600.0              # after an error
REST = 900.0                # after "too many questions", also for a look by hand
SILENT = 3                  # so many games that answered before say nothing any more: the profile is private now
YOUNG = 600.0               # opening the page asks again after so long
SAVE_EVERY = 10             # questions between two times the file is written
LINES = 5                   # of a message
NO_KEY, NO_ID, NO_GAMES = "nokey", "noid", "nogames"
ERRORS = {NO_KEY: "fc_err_key", NO_ID: "lv_err_noid", NO_GAMES: "trophy_err_games", tr.KEY: "lv_err_key", tr.NET: "lv_err_net",
          tr.LIMIT: "trophy_err_limit", tr.CHANGED: "trophy_err_changed", tr.PRIVATE: "trophy_err_private"}      # code: its text


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show of a look. Never changed, so any thread may read it."""
    at: float = 0.0             # the last look that got to its end, 0 = never
    error: str = ""
    running: bool = False
    done: int = 0               # games
    total: int = 0
    turn: int = 0               # another one as soon as the cabinet has changed


def percent_text(t: Any, percent: float) -> str:
    """``0.4 %`` as the language writes it, and never a flat zero for something that somebody has."""
    text = f"{max(0.1, percent):.1f}"
    return ("< " if percent < 0.1 else "") + (text.replace(".", ",") if decimal_comma(t.language) else text) + " %"


def count(t: Any, n: int) -> str:
    return f"{n:,}".replace(",", ".") if decimal_comma(t.language) else f"{n:,}"


class TrophyDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr_: Callable[[], Any], *,
                 games: Callable[[], Optional[Iterable[Any]]], ticked: Callable[[], Iterable[int]],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 unlocks: Callable[[str], Iterable[int]] = lambda account: play_history.load(cfg.DATA_DIR, account).runs[play_history.ACH],
                 fetch: Callable[..., dict[int, tr.Sheet]] = tr.fetch, clock: Callable[[], float] = time.time) -> None:
        """``games``: the library, ``None`` = not there yet. ``ticked``: games the achievements mode has finished.
        ``unlocks``: games in which it ever ran, from the play history."""
        self._settings, self._tr, self._games, self._ticked = settings, tr_, games, ticked
        self.log, self.post, self.changed = log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._unlocks, self._fetch, self._clock = owner, unlocks, fetch, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._books: dict[str, tr.Book] = {}
        self._account = ""
        self._ran: frozenset[int] = frozenset()     # games the achievements mode ran in
        self._names: dict[int, str] = {}
        self._named: Any = None     # … from this library
        self._kept: dict[str, tuple[Any, tr.Cabinet]] = {}      # the last answer for each place
        self._turn = 0
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._asking = False
        self._loaded = False        # it is known whose book it is
        self._next: Optional[float] = None
        self._again = 0.0           # not before that by itself: the last look failed …
        self._hold = 0.0            # … nor after it was stopped, whatever option is changed …
        self._rest = 0.0            # … and not by hand either: Steam has had enough
        self._error = ""
        self._done_games = self._total = 0
        self.view = View()
        self._seen = self._now()    # the options as they were last

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), s.api_key, tr.options_from(s)

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and self._asking

    @property
    def options(self) -> dict[str, Any]:
        return tr.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[tr.Book]:
        with self._lock:
            path = cfg.DATA_DIR / tr.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = tr.load(path), path
                self._turn += 1
            return self._books.setdefault(self._account, tr.Book()) if self._account else None

    def _save(self) -> None:
        with self._lock:
            if self._path != cfg.DATA_DIR / tr.FILE:
                return                              # the folder has just moved: what is there is read first
            try:
                tr.save(self._path, self._books)
            except OSError as exc:
                dlog_warn("trophies", f"{tr.FILE}: {exc.__class__.__name__}")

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
        if not o["trophy_on"] or self._games() is None:
            return
        if not self._loaded:
            self.wake()
            return
        at = self._clock()
        if at >= self._wait and not 0 <= at - self.view.at < o["trophy_hours"] * 3600:      # also when the clock was set back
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
            if self._next is not None:      # the first look after the start keeps its distance
                self._next = 0.0
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        self._thread = None
        with self._lock:
            self._account, self._ran = "", frozenset()
            self._turn += 1
        self._error, self._loaded, self._done_games, self._total = "", False, 0, 0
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
        return not 0 <= at - self.view.at < YOUNG and at >= self._wait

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
            ran = self._history(account)

            def done() -> None:
                self._take(account, ran)
                self._show()
                if look and not stop.is_set():
                    self.wake(True)
            return done

        self._run(work, False)

    def _history(self, account: str) -> frozenset[int]:
        try:
            return frozenset(self._unlocks(account)) if account else frozenset()
        except Exception as exc:  # noqa: BLE001 - without it only the finished games are known
            dlog_warn("trophies", f"history: {exc.__class__.__name__}")
            return frozenset()

    def _take(self, account: str, ran: frozenset[int]) -> None:
        with self._lock:
            if account != self._account or ran != self._ran:
                self._turn += 1
            self._account, self._ran = account, ran
        self._loaded = True

    @property
    def resting(self) -> bool:
        """Steam has had enough questions, so nobody may ask for a while."""
        return self._clock() < self._rest

    def start(self, manual: bool = True) -> bool:
        """Ask Steam now, also while the automatic look is off."""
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
                dlog_warn("trophies", exc.__class__.__name__)
                done = lambda: None if stop.is_set() else self._failed(tr.NET, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread = None
                done()                      # also after a stop: what was read until then counts
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="trophies", daemon=True)
        self._asking = asking
        thread.start()

    # -- one look ------------------------------------------------------------------------------------
    def _begin(self, manual: bool) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        rows = self._games()
        # A game borrowed from the family has achievements of its own on this account, so it counts as well.
        games = {g.appid: g for g in rows or [] if g.has_stats and g.appid > 0}
        self._done_games = self._total = 0
        language = steam_language(self._tr().language)

        def work(stop: threading.Event) -> Callable[[], None]:
            breathe()
            account = self._owner(s)
            if not rows or not account or not s.api_key.strip():
                code = NO_ID if not account else NO_KEY if not s.api_key.strip() else NO_GAMES
                return lambda: self._failed(code, manual, account)
            ran = self._history(account)
            with self._lock:
                if stop.is_set():
                    return lambda: None
                self._take(account, ran)
                book = self._book()
                assert book is not None
                at = self._clock()
                counts = {a: g.achievements_unlocked if g.achievements_unlocked or g.achievements_total is not None else None for a, g in games.items()}
                # What was played lately may have more than the library knows of. By itself that is asked once in the time between two looks.
                every = {a for a, g in games.items() if g.recent_minutes > 0
                         and (manual or (known := book.games.get(a)) is None or not 0 <= at - known.at < o["trophy_hours"] * 3600)}
                # Not in the book after a complete look and all its hours are of the last two weeks: it is new here.
                begun = {a for a, g in games.items() if 0 < g.playtime_minutes <= g.recent_minutes} if book.at else set()
                before = {a for a, g in book.games.items() if g.unlocked}
                book.speak(language)
                todo = book.due(counts, o["trophy_days"], at, every)
                self._total = len(todo)
            fresh, answered, code = self._read(book, todo, counts, begun, s.api_key, account, language, o, stop)
            # Steam never says anything about some games. A look that only had those left is no private profile.
            if not code and not stop.is_set() and todo and not answered and (not before or len(before.intersection(todo)) >= SILENT):
                code = tr.PRIVATE
            with self._lock:                        # also when it was stopped: what was read is not asked again
                if self._account != account:
                    return lambda: None
                book.tidy(games or None, self._helpers(ran))
                if not code and not stop.is_set():
                    book.at = self._clock()
                    book.note_empty({a: games[a].achievements_total or 0 for a, n in counts.items() if n == 0}, book.at)
                self._turn += 1
                self._save()
            return lambda: self._finished(fresh, manual, code, len(todo), stop.is_set())

        self._run(work, True)
        self._show()

    def _read(self, book: tr.Book, todo: list[int], counts: Mapping[int, Optional[int]], begun: Collection[int], key: str, account: str, language: str, o: Mapping[str, Any],
              stop: threading.Event) -> tuple[list[tr.Trophy], int, str]:
        """The new ones, how many games Steam answered for, and what went wrong. On the thread of the look."""
        fresh: list[tr.Trophy] = []
        answered = 0
        for n, start in enumerate(range(0, len(todo), o["trophy_batch"])):
            if n and stop.wait(o["trophy_pause"]) or stop.is_set():
                break
            breathe()
            try:
                found = self._fetch(key, account, todo[start:start + o["trophy_batch"]], language)
            except tr.TrophyError as exc:
                return fresh, answered, exc.code
            if stop.is_set():
                break
            with self._lock:
                fresh += book.learn(found, counts, self._clock(), begun)
                answered += len(found)
                self._done_games = min(len(todo), start + o["trophy_batch"])
                self._turn += 1
                if n % SAVE_EVERY == SAVE_EVERY - 1:
                    self._save()
        return fresh, answered, ""

    def _failed(self, code: str, manual: bool, account: Optional[str] = None) -> None:
        t, before = self._tr(), self._error
        if account is not None:             # another SteamID in the settings: the cabinet of the old one is not shown any longer
            self._take(account, self._ran if account == self._account else frozenset())
        self._error, self._again = code, self._clock() + RETRY
        if code == tr.LIMIT:
            self._rest = self._clock() + REST
        if manual or code != before:
            self.log(f"{t('trophy_title')}: {t(ERRORS[code])}")

    def _finished(self, fresh: list[tr.Trophy], manual: bool, code: str, asked: int, stopped: bool = False) -> None:
        if stopped and code != tr.LIMIT:            # its wish for a rest counts all the same
            pass
        elif code:
            self._failed(code, manual)
        else:
            self._error = ""
            if manual:
                t, c = self._tr(), self.cabinet(hidden_games.TOOLS)
                self.log(f"{t('trophy_title')}: {t('trophy_log', games=asked, n=count(t, c.unlocked))}")
        self._tell(fresh)

    def _tell(self, fresh: list[tr.Trophy]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        news = tr.worth_telling(fresh, o, self.helped)
        if not news:
            return
        title = t("trophy_title")
        here, away = (hidden_games.shown(news, s, place) for place in (hidden_games.TOOLS, hidden_games.PHONE))   # no message names a hidden game
        if here:
            self.log(f"🏆 {title}: {t('trophy_plain', n=len(here))}")
            if o["trophy_desktop"]:
                self.desktop(title, self.message(here))
        if away:
            text, plain = self.message(away), t("trophy_plain", n=len(away))
            if o["trophy_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, news: list[tr.Trophy]) -> str:
        t = self._tr()
        rows = [t("trophy_new", name=x.name, game=self.name(x.appid), percent=percent_text(t, x.percent)) for x in news[:LINES]]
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

    def _helpers(self, ran: Iterable[int]) -> frozenset[int]:
        return frozenset(ran) | frozenset(self._ticked())

    @property
    def helped(self) -> frozenset[int]:
        """Games this program has unlocked something in, as far as it remembers."""
        return self._helpers(self._ran)

    def cabinet(self, place: str, options: Optional[Mapping[str, Any]] = None) -> tr.Cabinet:
        """Without the hidden games of this place. Any thread."""
        s = self._settings()
        o, gone = options or tr.options_from(s), hidden_games.gone(s, place)
        with self._lock:
            book, helped = self._book() if self._account else None, self.helped
            key = (self._turn, self._account, repr(o), gone, helped)
            slot = f"{place} {o['trophy_own']}"      # the phone may ask for both
            if self._kept.get(slot, (None,))[0] != key:
                self._kept[slot] = (key, tr.cabinet(book, o, gone, helped) if book is not None else tr.Cabinet())
            return self._kept[slot][1]

    def name(self, appid: int) -> str:
        """The library's name of a game. Any thread."""
        games = self._games()
        with self._lock:
            if games is not None and games is not self._named:
                self._names.update({g.appid: g.name for g in games})
                self._named = games
            return self._names.get(appid, f"App {appid}")

    def text(self, x: tr.Trophy) -> str:
        """What had to be done for it; that of a hidden one only if the person wants to read it."""
        return self._tr()("trophy_hidden") if x.hidden and not self.options["trophy_secret"] else x.text

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``trophy_look`` and ``trophy_stop``."""
        t = self._tr()
        if action == "trophy_look":
            if self.running or self.start():
                return {"ok": True, "message": t("trophy_reading")}
            return {"ok": False, "error": t("trophy_err_limit" if self.resting else "acc_busy")}
        if action == "trophy_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}


def status_text(t: Any, desk: TrophyDesk) -> str:
    """How old the cabinet is, how far a look is, or what is wrong."""
    v = desk.view
    if v.running:
        return t("trophy_progress", done=v.done, total=v.total) if v.total else t("trophy_reading")
    lines = [t(ERRORS[v.error])] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    return " ".join(lines)


def sum_text(t: Any, c: tr.Cabinet) -> str:
    if not c.unlocked:
        return ""
    return t("trophy_sum", n=count(t, c.unlocked), points=count(t, c.points), games=count(t, len(c.games)), perfect=count(t, c.perfect))


def step_names(t: Any) -> list[str]:
    """What the steps of :data:`trophies.STEPS` are called."""
    limits = [f"{int(x)} %" for x in tr.STEPS]
    return [t("trophy_step_first", b=limits[0]), *(t("trophy_step", a=a, b=b) for a, b in zip(limits, limits[1:]))]
