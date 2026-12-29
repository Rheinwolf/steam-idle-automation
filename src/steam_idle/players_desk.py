"""Asks Steam on a thread of its own how many people are playing the games of the library, and says when one wakes up (v3.5.2) – no window in here.

The rules are in :mod:`players_now`. No key and no login are needed. Steam answers for one game per question, so a big library is not
asked in one go: a look by itself takes a handful of games, those with the oldest answers first, and the next handful follows a quarter
of an hour later. What was read stays when a look is stopped or fails.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, players_now as pn
from .debug_log import dlog_warn
from .give_way import breathe
from .library import KIND_APP, KIND_FAMILY
from .trophies_desk import count

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 270.0       # the start of the program has more important things to do
GAP = 900.0                 # between two handfuls
RETRY = 3600.0              # after an error
REST = 900.0                # after "too many questions", also for a look by hand
YOUNG = 600.0               # nobody needs an answer newer than that
STRIKES = 3                 # so many questions in a row without an answer: the line is down, not one game
SAVE_EVERY = 100            # answers; a look by hand over a big library takes hours
LINES = 5                   # of a message
NO_GAMES = "nogames"
ERRORS = {NO_GAMES: "trophy_err_games", pn.NET: "lv_err_net", pn.LIMIT: "trophy_err_limit", pn.CHANGED: "players_err_changed"}       # code: its text


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show of a look. Never changed, so any thread may read it."""
    at: float = 0.0             # the last answer, 0 = never
    error: str = ""
    running: bool = False
    done: int = 0               # games
    total: int = 0
    turn: int = 0               # another one as soon as something has changed


class PlayersDesk:
    """The book belongs to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr_: Callable[[], Any], *, games: Callable[[], Optional[Iterable[Any]]],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 ours: Callable[[], Collection[int]] = lambda: (),
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False,
                 fetch: Callable[[int], Optional[int]] = pn.fetch, clock: Callable[[], float] = time.time) -> None:
        """``games``: the library, ``None`` = not there yet. ``ours``: the games this PC is running right now."""
        self._settings, self._tr, self._games, self._ours = settings, tr_, games, ours
        self.log, self.post, self.changed = log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._fetch, self._clock = fetch, clock
        self._lock = threading.RLock()
        self._file = threading.Lock()       # one writer at a time, and nobody else waits for the disk
        self._path: Any = None
        self._kept = pn.Book()
        self._turn = 0
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._again = 0.0           # not before that by itself: the last look failed …
        self._hold = 0.0            # … nor after it was stopped, whatever option is changed …
        self._rest = 0.0            # … and not by hand either: Steam has had enough
        self._asked = 0.0           # when the last look ended
        self._error = ""
        self._done_games = self._total = 0
        self._manual = False        # the look that is running was started by hand or by opening a page
        self._mute: set[int] = set()        # Steam had no answer about these last time
        self._here: frozenset[int] = frozenset()       # what this PC runs, for the thread of the look
        self.view = View()
        self._seen = self.options   # the options as they were last

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None

    @property
    def options(self) -> dict[str, Any]:
        return pn.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> pn.Book:
        with self._lock:
            path = cfg.DATA_DIR / pn.FILE           # the folder can move while the program runs
            if path != self._path:
                self._kept, self._path = pn.load(path), path
                self._turn += 1
            return self._kept

    def _save(self) -> None:
        with self._file:
            with self._lock:
                path = self._path
                if path is None or path != cfg.DATA_DIR / pn.FILE:
                    return                          # the folder has just moved: what is there is read first
                book = pn.Book(self._kept.at, dict(self._kept.facts), list(self._kept.news))
            try:
                pn.save(path, book)                 # a big library takes most of a second: the window must not wait for it (v3.5.4)
            except (OSError, ValueError) as exc:
                dlog_warn("players", f"{pn.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if self._error == NO_GAMES and self._games():
            self._error, self._again = "", 0.0      # the library is there now, so that is no trouble any more
            self._show()
        if self.running:
            self._here = frozenset(self._ours())
            self._show()                            # how far it is
            return
        if now < self._next or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        o = self.options
        if not o["players_on"] or not self._games():
            return
        at = self._clock()
        if at >= self._wait and not 0 <= at - self._asked < GAP and self._due(o, at):       # also when the clock was set back
            self._begin(False)

    def _due(self, o: Mapping[str, Any], at: float, age: Optional[float] = None) -> list[int]:
        with self._lock:
            return self._book().due({a: g for a, g in self._library(o).items() if a not in o["players_skip"]}, o, at, age, self._mute)

    @property
    def _wait(self) -> float:
        """No look by itself before that."""
        return max(self._again, self._hold, self._rest)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self.options
        if before != self._seen:
            self._again = 0.0               # not the rest, that is Steam's wish, and not what was stopped by hand
            if self._next is not None:      # the first look after the start keeps its distance
                self._next = 0.0
            if self.running and before["players_on"] and not self._seen["players_on"] and not self._manual:
                self._stop.set()            # switched off: what goes on by itself ends now, not after the last game
            self._turn += 1                 # the list may show others now, or in another order
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now. The numbers are the same for everybody, only the library is another one."""
        self._stop.set()
        self._thread = None
        self._turn += 1
        self._error, self._done_games, self._total = "", 0, 0
        self._again = self._hold = self._asked = 0.0
        if self._next is not None:
            self._next = 0.0
        self._show()

    def stop(self) -> None:
        """The look ends after the question that is on its way, and the next one is not due half a minute later."""
        if self.running:
            self._hold = self._clock() + RETRY
        self._stop.set()

    def close(self) -> None:
        """The program ends, and the thread of the look with it: what was read since the last time goes to the file now."""
        busy = self.running
        self.stop()
        if busy:
            self._save()

    def _old(self) -> bool:
        """Opening the page is worth a look."""
        at = self._clock()
        return at >= self._wait and not 0 <= at - self._asked < YOUNG and bool(self._games()) and bool(self._due(self.options, at))

    @property
    def waking(self) -> bool:
        """``wake`` has something to do or is still at it. Any thread: a phone asks before the program's thread gets to it."""
        return self.running or self._old()

    def wake(self) -> None:
        """A page has been opened: the next handful is asked now if it is due anyway. What was known last is there at once."""
        self._book()
        if not self.running and not self.blocked() and self._old():
            self._begin(False)
            self._manual = True             # somebody wants to see it, also while the automatic look is off
        self._show()

    @property
    def resting(self) -> bool:
        """Steam has had enough questions, so nobody may ask for a while."""
        return self._clock() < self._rest

    def start(self, manual: bool = True) -> bool:
        """Ask Steam now about every game that has no brand-new answer, also while the automatic look is off."""
        if self.running or self.blocked() or self.resting:
            return False
        self._begin(manual)
        return True

    # -- one look ------------------------------------------------------------------------------------
    def _library(self, o: Mapping[str, Any]) -> dict[int, Any]:
        """The games to ask about. Any thread."""
        return {g.appid: g for g in self._games() or () if g.appid > 0 and (o["players_tools"] or g.kind != KIND_APP)
                and (o["players_family"] or g.kind != KIND_FAMILY) and (not o["players_played"] or g.playtime_minutes > 0)}

    def _begin(self, manual: bool) -> None:
        o, at = self.options, self._clock()
        self._manual = manual
        if not self._games():
            self._failed(NO_GAMES, manual)
            self._show()
            return
        every = {g.appid for g in self._games() or ()}
        todo = self._due(o, at, YOUNG) if manual else self._due(o, at)[:o["players_batch"]]
        self._here = frozenset(self._ours())
        self._done_games, self._total = 0, len(todo)
        stop = self._stop = threading.Event()

        def body() -> None:
            fresh: list[pn.News] = []
            try:
                code = self._read(todo, o, stop, fresh)
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("players", exc.__class__.__name__)
                code = pn.NET
            with self._lock:                        # also when it was stopped: what was read is not asked again
                self._book().tidy(every, self._clock())
                self._turn += 1
            self._save()

            def finish() -> None:
                if self._thread is not thread:
                    return                          # something newer has taken over
                self._thread = None
                self._finished(fresh, manual, code, stop.is_set())
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="players", daemon=True)
        thread.start()
        self._show()

    def _read(self, todo: list[int], o: Mapping[str, Any], stop: threading.Event, fresh: list[pn.News]) -> str:
        """What went wrong. On the thread of the look."""
        strikes, code, got = 0, "", False
        for number, appid in enumerate(todo):
            if number and stop.wait(o["players_pause"]) or stop.is_set():
                return ""
            breathe()
            try:
                n = self._fetch(appid)
            except pn.PlayersError as exc:
                strikes, code = strikes + 1, exc.code
                if code != pn.LIMIT:
                    with self._lock:
                        self._mute.add(appid)       # three of them at the front would end every look before it began
                if code == pn.LIMIT or strikes >= STRIKES:
                    return code
                continue
            strikes, got = 0, True
            if stop.is_set():
                return ""
            with self._lock:
                news = self._book().learn(appid, n, self._clock(), o, appid in self._here)
                self._mute.discard(appid)
                self._done_games = number + 1
                self._turn += 1
            if (number + 1) % SAVE_EVERY == 0:
                self._save()
            if news is not None:
                fresh.append(news)
        return "" if got else code

    def _failed(self, code: str, manual: bool) -> None:
        t, before = self._tr(), self._error
        self._error, self._again = code, self._clock() + RETRY
        if code == pn.LIMIT:
            self._rest = self._clock() + REST
        if manual or code != before:
            self.log(f"{t('players_title')}: {t(ERRORS[code])}")

    def _finished(self, fresh: list[pn.News], manual: bool, code: str, stopped: bool) -> None:
        self._asked = self._clock()
        if code and not (stopped and code != pn.LIMIT):         # its wish for a rest counts all the same
            self._failed(code, manual)
        elif not stopped:
            self._error = ""
            if manual:
                t = self._tr()
                self.log(f"{t('players_title')}: {sum_text(t, self.shelf(hidden_games.TOOLS))}")
        self._tell(fresh)

    def _tell(self, fresh: list[pn.News]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        said = [n for n in fresh if o["players_tell"] in (pn.BOTH, n.kind)]
        if not said:
            return
        title = t("players_title")
        # no message names a hidden game, nor one the options leave out
        names = self._library(o)
        here, away = ([n for n in said if n.appid in names and n.appid not in o["players_skip"] and n.appid not in hidden_games.gone(s, place)] for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"👥 {title}: {t('players_plain', n=len(here))}")
            if o["players_desktop"]:
                self.desktop(title, self.message(here))
        if away:
            text, plain = self.message(away), t("players_plain", n=len(away))
            if o["players_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, news: list[pn.News]) -> str:
        t = self._tr()
        rows = [t("players_new_" + n.kind, game=self.name(n.appid), n=count(t, n.n), usual=count(t, n.usual)) for n in news[:LINES]]
        return "\n".join([*rows, *([t("trophy_more", n=len(news) - LINES)] if len(news) > LINES else [])])

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            running, book = self.running, self._book()
            view = View(max((f.at for f in book.facts.values()), default=0.0), self._error, running, self._done_games if running else 0, self._total if running else 0, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def shelf(self, place: str) -> pn.Shelf:
        """Without the hidden games of this place. Any thread."""
        s = self._settings()
        o, hidden = pn.options_from(s), hidden_games.gone(s, place)
        own = self._library(o)
        with self._lock:
            return pn.shelf(self._book(), o, {a: g.name for a, g in own.items()}, {a: g.playtime_minutes for a, g in own.items()}, self._clock(), hidden)

    def name(self, appid: int) -> str:
        """Any thread."""
        return self.names([appid])[appid]

    def names(self, appids: Iterable[int]) -> dict[int, str]:
        """For a list in one go: a library can have thousands of games. Any thread."""
        out = {a: f"App {a}" for a in appids}
        out.update({g.appid: g.name for g in self._games() or () if g.appid in out and g.name})
        return out

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``players_look`` and ``players_stop``."""
        t = self._tr()
        if action == "players_look":
            if not self._games():
                return {"ok": False, "error": t("trophy_err_games")}
            if self.running or self.start():
                return {"ok": True, "message": t("trophy_reading")}
            return {"ok": False, "error": t("trophy_err_limit" if self.resting else "acc_busy")}
        if action == "players_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}


def status_text(t: Any, desk: PlayersDesk) -> str:
    """How old the numbers are, how far a look is, or what is wrong."""
    v = desk.view
    if v.running:
        return t("trophy_progress", done=v.done, total=v.total) if v.total else t("trophy_reading")
    lines = [t(ERRORS[v.error])] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    return " ".join(lines)


def sum_text(t: Any, c: pn.Shelf) -> str:
    """How many people, in how many games, and in how many of them nobody."""
    if not c.rows:
        return ""
    alone, empty = c.count(pn.ALONE), c.count(pn.EMPTY)
    return " ".join([t("players_sum", players=count(t, c.players), n=count(t, len(c.rows))), *([t("players_sum_empty", n=count(t, empty))] if empty else []),
                     *([t("players_sum_alone", n=count(t, alone))] if alone else []), *([t("players_waiting", n=count(t, c.waiting))] if c.waiting else [])])


def change_text(row: pn.Row) -> str:
    return "" if row.change is None else "±0 %" if not row.change else f"{row.change:+d} %".replace("-", "−")
