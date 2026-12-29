"""Reads the person's Steam Cloud and copies files from it, on a thread of its own (v3.5.3) – no window in here.

The rules are in :mod:`cloud_saves`. The first page of Steam names every game, so looking costs one question; the files of a game cost
one more, and every file its own download. The desk belongs to the engine without a window too.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import cleanup, cloud_saves as cs, config as cfg, folder_move, hidden_games, kept
from .card_farming import steamid_from_login_secure
from .debug_log import dlog_warn
from .freepackages import SteamWebSession
from .give_way import breathe
from .library import find_steam_folder
from .save_guard import moment
from .shot_guard import within
from .storage import human_size

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 170.0       # the start of the program has more important things to do
RETRY = 3 * 3600.0          # after an error: a missing login does not come back by itself
REST = 900.0                # Steam said "too many questions"
YOUNG = 600.0               # opening the page twice within ten minutes asks once
CLOSE_SECONDS = 10.0        # quitting waits this long for the file that is on its way
FILE_SECONDS = 0.2          # between two files; they do not come from the shop but from where Steam stores them
WRITE_SECONDS = 15.0        # the book of a large cloud is some MB: not after every single game
STUCK = 300.0               # so long without a sign of life: a drive in the network that is gone never answers
NAMES = 5                   # so many games are named in one message
OTHER, INSIDE, FULL, FAILED = "other", "inside", "full", "failed"
ERRORS = {cs.LOGIN: "paid_err_login", cs.PAGE: "cl_err_page", cs.NET: "paid_err_net", cs.LIMIT: "trophy_err_limit", OTHER: "paid_err_other", INSIDE: "ssg_inside",
          FULL: "cl_full", FAILED: "cl_failed"}
QUIET = {cs.NET, cs.LIMIT}  # passes by itself, so it is no message
LOOK, COPY, LIST = "look", "copy", "list"


@dataclasses.dataclass(frozen=True)
class Last:
    """How the last copying that fetched something, or was asked for, ended."""
    at: float = 0.0
    done: tuple[tuple[int, int], ...] = ()      # (game, files)
    size: int = 0
    same: int = 0
    big: int = 0
    problems: tuple[str, ...] = ()
    bad: tuple[int, ...] = ()

    @property
    def count(self) -> int:
        return sum(n for _a, n in self.done)


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    at: float = 0.0             # when Steam answered last
    error: str = ""
    detail: str = ""
    running: str = ""           # look, copy or list
    done: int = 0               # games
    total: int = 0
    appid: int = 0              # the game it is at
    last: Last = Last()
    turn: int = 0               # another number = another list


@dataclasses.dataclass
class _Answer:
    error: str = ""
    detail: str = ""
    at: float = 0.0             # Steam's list was read
    last: Optional[Last] = None
    stopped: bool = False


def session_of(s: cfg.Settings) -> Any:
    return SteamWebSession(s.free_sessionid, s.free_steam_login_secure)


def login_of(s: cfg.Settings) -> str:
    """Whose web login it is, "" = there is none."""
    return str(steamid_from_login_secure(s.free_steam_login_secure) or "") if s.free_sessionid.strip() else ""


def installed(s: cfg.Settings) -> frozenset[int]:
    steam = find_steam_folder(s.steam_path)
    return frozenset(cleanup.installed_appids(steam)) if steam is not None else frozenset()


class CloudDesk:
    """The books belong to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *, log: Callable[[str], None],
                 post: Callable[[Callable[[], None]], None], changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, session: Callable[[cfg.Settings], Any] = session_of, login: Callable[[cfg.Settings], str] = login_of,
                 owner: Callable[[Any], str] = kept.owner, there: Callable[[cfg.Settings], Collection[int]] = installed,
                 opener: Callable[[str], Any] = cs.open_file, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post, self.changed = settings, tr, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._session, self._login = desktop, phone, out, blocked, session, login
        self._owner, self._there, self._opener, self._clock = owner, there, opener, clock
        self._lock = threading.RLock()
        self._writing = threading.Lock()    # only for the file: a slow drive must not hold up the window
        self._path: Any = None
        self._books: dict[str, cs.Book] = {}
        self._account = ""
        self._loaded = False            # it is known whose book it is
        self._installed: Collection[int] = frozenset()
        self._files: dict[int, tuple[cs.CloudFile, ...]] = {}       # as Steam listed them last, for the window
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._doing, self._done, self._total, self._at_game = "", 0, 0, 0
        self._next: Optional[float] = None
        self._again = self._hold = self._rest = 0.0     # no look by itself before: after an error, after "stop", after "too many questions"
        self._alive = self._written = 0.0               # monotonic: the last sign of life of the thread, the last time the book went to the drive
        self._by_hand = False                           # the running one was asked for
        self._soon = self._missed = False               # a look is due, however young the last one is; … also after the one that is running
        self._error = self._detail = self._told = ""
        self._last = Last()
        self._turn = 0
        self.view = View()
        self._seen = self._now()

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), (s.free_sessionid, s.free_steam_login_secure), cs.options_from(s)

    @property
    def options(self) -> dict[str, Any]:
        return cs.options_from(self._settings())

    @property
    def running(self) -> bool:
        """Steam is being asked."""
        return self._thread is not None and bool(self._doing)

    @property
    def copying(self) -> bool:
        """Files are on their way: the PC should not be switched off now. A drive that never answers does not keep it on for ever."""
        return self._thread is not None and self._doing == COPY and not self._stuck

    @property
    def _stuck(self) -> bool:
        return time.monotonic() - self._alive > STUCK

    @property
    def resting(self) -> bool:
        return self._clock() < self._rest

    @property
    def _waits(self) -> bool:
        return self.blocked() or folder_move.MOVING.is_set()

    # -- the file, any thread ------------------------------------------------------------------------
    def _book(self) -> Optional[cs.Book]:
        with self._lock:
            path = cfg.DATA_DIR / cs.FILE           # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = cs.load(path), path
                self._turn += 1
            return self._books.setdefault(self._account, cs.Book()) if self._account else None

    def _keep(self, account: str, book: cs.Book, write: bool = True) -> None:
        """A finished piece of work goes to the others and to the drive."""
        mine = book.clone()
        with self._writing:
            with self._lock:
                if account == self._account and self._thread is not threading.current_thread():
                    return                          # given up long ago, and somebody else has written since
                if self._path != cfg.DATA_DIR / cs.FILE:
                    self._book()                    # the folder has just moved: what is there is read first
                self._books[account] = mine
                self._turn += 1
                if not write:
                    return
                self._written = time.monotonic()
                path, books = self._path, dict(self._books)     # a book in here is replaced, never changed
            try:
                cs.save(path, books)
            except (OSError, ValueError) as exc:
                dlog_warn("cloud", f"{cs.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if self.running:
            if self._stop.is_set() and self._stuck:
                self._thread, self._doing = None, ""    # it hangs and is no longer wanted: it must not block the next one
            self._show()                            # how far it is
            return
        if now < self._next or self._thread is not None or self._waits:
            return
        self._next = now + LOOK_SECONDS
        o = self.options
        if not o["cl_on"] or not self._login(self._settings()):
            return
        if not self._loaded:
            self.wake()
            return
        at = self._clock()
        # A look at the list, by hand or because a page was opened, copies nothing, and neither does one that was broken off
        since = self._through() if o["cl_copy"] else self.view.at
        if at >= max(self._again, self._hold, self._rest) and (self._soon or not 0 <= at - since < o["cl_days"] * cs.DAY):      # also when the clock was set back
            self._begin(COPY if o["cl_copy"] else LOOK, False)

    def _through(self) -> float:
        with self._lock:
            book = self._book()
            return book.through if book is not None else 0.0

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if before[0] != self._seen[0]:
            self.other_account()
            return
        if before != self._seen:
            self._again = 0.0                       # not the rest, that is Steam's wish, and not what was stopped by hand
            old, new = before[2], self._seen[2]
            if self.running and not self._by_hand and not (new["cl_on"] and (new["cl_copy"] or self._doing != COPY)):
                self._stop.set()                    # nobody wants what the program does by itself any more
            if new["cl_copy"] and any(old[k] != new[k] for k in ("cl_copy", "cl_dir", "cl_scope", "cl_games", "cl_hidden", "cl_file_mb")) or before[1] != self._seen[1]:
                self._soon = self._missed = True    # other files, or another place for them: not only in some days
            if self._next is not None:              # the first look after the start keeps its distance
                self._next = 0.0
            with self._lock:
                self._turn += 1                     # the same games, but another list
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                            # an answer on its way belongs to the other one
        self._thread = None
        with self._lock:
            self._account, self._files = "", {}
            self._turn += 1
        self._error = self._detail = self._told = self._doing = ""
        self._loaded, self._last, self._soon, self._again, self._hold, self._seen = False, Last(), False, 0.0, 0.0, self._now()
        if self._next is not None:
            self._next = 0.0
        self._show()

    def stop(self) -> None:
        """Ends after the question that is on its way; half a file is thrown away. The next look by itself takes its time."""
        if self.running:
            self._hold = self._clock() + RETRY
        self._stop.set()

    def close(self) -> None:
        """Quitting."""
        self._stop.set()
        thread = self._thread
        if thread is not None and self._doing == COPY:
            thread.join(CLOSE_SECONDS)

    # -- the thread ----------------------------------------------------------------------------------
    @property
    def waking(self) -> bool:
        """``wake(True)`` has something to do or is still at it. Any thread."""
        return self.running or not self._loaded or self._old()

    def _old(self) -> bool:
        at = self._clock()
        return (self._soon or not 0 <= at - self.view.at < YOUNG) and at >= max(self._again, self._hold, self._rest) and bool(self._login(self._settings()))

    def wake(self, look: bool = False) -> None:
        """Shows what was known last. ``look``: a page has been opened, so Steam is asked, too, unless that was just now."""
        if self._thread is not None:
            return
        if self._loaded:
            if look and self._old() and not self._waits:
                self._begin(LOOK, False)
            return
        s = dataclasses.replace(self._settings())

        def work(stop: threading.Event) -> Callable[[], None]:
            account, there = self._login(s) or self._owner(s), self._there(s)

            def done() -> None:
                if not stop.is_set():               # another account since
                    self._take(account, there)
                    self._show()
                    if look:
                        self.wake(True)
            return done

        self._run(work, "")

    def _take(self, account: str, there: Collection[int]) -> None:
        with self._lock:
            if account != self._account or there != self._installed:
                self._turn += 1
            if account != self._account:
                self._files = {}
            self._account, self._installed = account, there
        self._loaded = True

    def start(self) -> bool:
        """By hand: only the list."""
        return self._try(LOOK)

    def copy(self, games: Iterable[int] = ()) -> bool:
        """By hand: these games, whatever the options say about them; without any, every game that the options want and that has something new."""
        return self._try(COPY, frozenset(games))

    def show(self, appid: int) -> bool:
        """The window wants to see the files of one game."""
        return self._try(LIST, frozenset({appid}))

    def _try(self, what: str, games: frozenset[int] = frozenset()) -> bool:
        if self.running or self._waits or self.resting:
            return False
        self._begin(what, True, games)
        return True

    def _run(self, work: Callable[[threading.Event], Callable[[], None]], doing: str) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                done = work(stop)
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry an address, so only the kind
                dlog_warn("cloud", exc.__class__.__name__)
                failed = _Answer(FAILED, exc.__class__.__name__)
                done = lambda: None if stop.is_set() else self._finish(failed, doing, False)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                          # something newer has taken over
                self._thread, self._doing = None, ""
                done()
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="steam-cloud", daemon=True)
        self._doing = doing
        thread.start()

    def _begin(self, what: str, manual: bool, games: frozenset[int] = frozenset()) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        self._done = self._total = self._at_game = 0
        self._by_hand, self._alive = manual, time.monotonic()
        if what != LIST:
            self._missed = False

        def work(stop: threading.Event) -> Callable[[], None]:
            breathe()
            answer = self._work(s, o, what, games, stop)
            return lambda: self._finish(answer, what, manual)

        self._run(work, what)
        self._show()

    def _work(self, s: cfg.Settings, o: Mapping[str, Any], what: str, games: frozenset[int], stop: threading.Event) -> _Answer:
        login = self._login(s)
        if not login:
            return _Answer(cs.LOGIN)
        owner = self._owner(s)
        if owner and owner != login:
            return _Answer(OTHER)
        there = self._there(s)
        with self._lock:
            if stop.is_set():
                return _Answer(stopped=True)
            self._take(login, there)
            book = (self._book() or cs.Book()).clone()
        session, now, waits, answer = self._session(s), self._clock(), False, _Answer()

        def rest() -> bool:
            """Before every question but the first. ``True`` = it is over."""
            nonlocal waits
            self._sign(stop)
            over = stop.wait(o["cl_pause"]) if waits else stop.is_set()
            waits = True
            self._sign(stop)
            breathe()
            return over

        try:
            if what == LIST:
                self._list(session, next(iter(games)), now, rest, stop)
                return _Answer(stopped=stop.is_set())
            rest()
            found = cs.fetch_games(session)
            if stop.is_set():
                return _Answer(stopped=True)
            if not found and len(book.games) > 1:
                return _Answer(cs.PAGE)             # nobody empties a whole cloud over night: rather another page than nothing in it
            before, book.games, book.at = book.games, {g.appid: g for g in found}, now
            answer.at = now
            with self._lock:
                if not stop.is_set():
                    self._files = {a: f for a, f in self._files.items() if before.get(a) == book.games.get(a)}      # the others have changed since
            self._keep(login, book)
            if what == COPY:
                try:
                    self._copy(session, book, login, o, games, there, s, now, rest, stop, answer)
                finally:
                    self._keep(login, book)
        except cs.CloudError as exc:
            answer.error = exc.code
            dlog_warn("cloud", f"{exc.code} {exc}")
        answer.stopped = stop.is_set()
        return answer

    def _sign(self, stop: threading.Event) -> None:
        """A sign of life of the thread, unless it has been given up."""
        if self._stop is stop:
            self._alive = time.monotonic()

    def _list(self, session: Any, appid: int, now: float, rest: Callable[[], bool], stop: threading.Event) -> Optional[list[cs.CloudFile]]:
        if rest():
            return None
        files = cs.fetch_files(session, appid, now, rest)
        if files is not None:
            with self._lock:
                if stop.is_set():
                    return None                     # perhaps another account since
                self._files[appid] = tuple(files)
                self._turn += 1
        return files

    def _copy(self, session: Any, book: cs.Book, login: str, o: Mapping[str, Any], games: frozenset[int], there: Collection[int], s: cfg.Settings, now: float,
              rest: Callable[[], bool], stop: threading.Event, answer: _Answer) -> None:
        root, steam = cs.target(o), find_steam_folder(s.steam_path)
        if steam is not None and within(root, steam / "userdata"):
            answer.error = INSIDE
            return
        got = cs.Result()
        try:
            root.mkdir(parents=True, exist_ok=True)     # first the folder: with its drive pulled out every copy would look as if it were gone
            book.use(root)
            with self._lock:                            # what other accounts of this PC have in there
                taken = {f for a, b in self._books.items() if a != login and b.root == book.root for f in b.folders.values()}
            failed, left = 0, False

            def stopped() -> bool:
                self._sign(stop)
                return stop.is_set()

            hidden = frozenset() if o["cl_hidden"] else hidden_games.ids(s)
            todo = [g for g in book.games.values() if g.appid in games] if games else [
                g for g in book.games.values() if g.appid not in hidden and cs.wanted(o, g.appid, there) and book.due(g, o, now)]
            self._total = len(todo)
            # the small ones first: with a slow line most games are safe early
            for game in sorted(todo, key=lambda g: (g.size, g.name.casefold())):
                self._at_game = game.appid
                try:
                    files = self._list(session, game.appid, now, rest, stop)
                except cs.CloudError as exc:            # one page Steam cannot show must not keep all the games behind it from being copied
                    failed += 1
                    if exc.code not in (cs.PAGE, cs.NET) or failed >= cs.GIVE_UP or len(todo) == 1:
                        raise
                    got.problems.append(f"{game.name}: {exc}")
                    got.bad.add(game.appid)
                    self._done += 1
                    continue
                failed = 0
                if files is None:
                    left = True
                    break
                cs.copy_game(book, game, files, o, got, now=now, rest=lambda: stop.wait(FILE_SECONDS), stopped=stopped, opener=self._opener, account=login, taken=taken)
                self._keep(login, book, time.monotonic() - self._written >= WRITE_SECONDS)
                self._done += 1
                if got.full or stop.is_set():
                    left = True
                    break
            if not games and not left and not got.problems:
                book.through = now
            answer.error = FULL if got.full else ""
        except OSError as exc:                          # the target itself cannot be reached
            answer.error, answer.detail = FAILED, exc.strerror or exc.__class__.__name__
        finally:
            answer.last = Last(now, tuple(sorted(got.done.items(), key=lambda g: (-g[1], g[0]))), got.size, got.old, got.big, tuple(got.problems), tuple(sorted(got.bad)))

    def _finish(self, a: _Answer, what: str, manual: bool) -> None:
        if a.stopped and a.error != cs.LIMIT:
            a.error = ""
        if a.error:
            self._again = self._clock() + RETRY
            if a.error == cs.LIMIT:
                self._rest = self._clock() + REST
        elif what != LIST and not a.stopped:
            self._soon = self._missed or self._soon and what == LOOK and self.options["cl_copy"]      # a look has copied nothing
            if a.last is not None and a.last.problems:
                self._soon, self._again = True, self._clock() + RETRY
        before, self._error, self._detail = self._error, a.error, a.detail
        if a.last is not None and (manual or a.last.done or a.last.problems):
            self._last = a.last
        self._tell(a, what, manual, before)

    # -- what is said --------------------------------------------------------------------------------
    def _tell(self, a: _Answer, what: str, manual: bool, before: str) -> None:
        t, o, last = self._tr(), self.options, a.last or Last()
        title = t("cl_title")
        trouble = error_text(t, a.error, a.detail, o) if a.error else "\n".join(last.problems[:3])
        if a.last is not None and (last.count or manual):
            self.log(f"☁ {title}: " + result_text(t, last))
        elif manual and what == LOOK and not a.error and not a.stopped:
            self.log(f"{title}: {sum_text(t, self.rows(hidden_games.TOOLS))}")
        news = bool(trouble) and trouble != self._told
        if trouble and (manual or news and a.error != before):
            self.log(f"{title}: {trouble}")
        if what != COPY:
            return
        if a.error not in QUIET:
            self._told = trouble
        if manual or o["cl_tell"] == cs.NONE:
            return
        news = news and a.error not in QUIET
        names = self.names()
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            gone = hidden_games.gone(self._settings(), place)
            seen = [(names.get(g, f"App {g}"), n) for g, n in last.done if g not in gone]
            if news:
                text = plain = t("cl_plain_bad")        # the reason may hold a folder of this PC, so it does not leave it
                if place == hidden_games.TOOLS and not gone.intersection(last.bad):
                    text = trouble
            elif not seen or o["cl_tell"] != cs.EVERY:
                continue
            else:
                plain = t("cl_plain", n=sum(n for _g, n in seen))
                text = t("cl_saved", names=", ".join(f"{g} ({n})" for g, n in seen[:NAMES]) + (" …" if len(seen) > NAMES else ""))
            if place == hidden_games.TOOLS:
                if o["cl_desktop"]:
                    self.desktop(title, text)
                continue
            if o["cl_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book = self._book() if self._account else None
            doing = self._doing if self._thread is not None else ""
            view = View(book.at if book is not None else 0.0, self._error, self._detail, doing, self._done if doing else 0, self._total if doing else 0,
                        self._at_game if doing else 0, self._last, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def rows(self, place: str) -> list[cs.Row]:
        """The games without the hidden ones of this place. Any thread."""
        gone, o = hidden_games.gone(self._settings(), place), self.options
        with self._lock:
            book = self._book() if self._account else None
            return [r for r in cs.rows_of(book, o, self._installed) if r.appid not in gone] if book is not None else []

    def names(self) -> dict[int, str]:
        with self._lock:
            book = self._book() if self._account else None
            return {g.appid: g.name for g in book.games.values()} if book is not None else {}

    def files(self, appid: int) -> Optional[tuple[tuple[cs.CloudFile, bool], ...]]:
        """The files of one game as Steam listed them last, and whether this very version was copied. ``None`` = not asked yet."""
        with self._lock:
            files, book = self._files.get(appid), self._book() if self._account else None
            if files is None or book is None:
                return None
            copy = book.copies.get(appid) or cs.Copy()
            return tuple((f, copy.files.get(f.key, ("", ""))[0] == f.mark) for f in files)

    def folder(self, appid: int) -> Optional[Path]:
        """Where the copies of this game are."""
        with self._lock:
            book = self._book() if self._account else None
            return Path(book.root) / book.folders[appid] if book is not None and book.root and appid in book.folders else None

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``cloud_look``, ``cloud_save`` (``appid``: only this game) and ``cloud_stop``."""
        t = self._tr()
        if action == "cloud_stop":
            self.stop()
            return {"ok": True, "message": ""}
        if action not in ("cloud_look", "cloud_save"):
            return {"ok": False, "error": "unknown action"}
        appid = body.get("appid")
        only = [appid] if isinstance(appid, int) and not isinstance(appid, bool) and appid > 0 else []
        if only and only[0] not in {r.appid for r in self.rows(hidden_games.PHONE) if not r.gone}:
            return {"ok": False, "error": t("trophy_empty")}
        if self.start() if action == "cloud_look" else self.copy(only):
            return {"ok": True, "message": t("trophy_reading" if action == "cloud_look" else "cl_running")}
        return {"ok": False, "error": t("trophy_err_limit" if self.resting else "acc_busy")}


def error_text(t: Any, error: str, detail: str, o: Mapping[str, Any]) -> str:
    return t(ERRORS[error], detail=detail, folder=str(cs.target(o)), mb=o["cl_free_mb"])


def result_text(t: Any, last: Last) -> str:
    """``12 files copied (8.0 MB)``"""
    parts = [t("cl_result", n=last.count, size=human_size(last.size))]
    if last.same:
        parts.append(t("cl_same", n=last.same))
    if last.big:
        parts.append(t("cl_big", n=last.big))
    if last.problems:
        parts.append(t("asv_problems", n=len(last.problems)))
    return " · ".join(parts)


def status_text(t: Any, desk: CloudDesk) -> str:
    """How old the list is, how far it is, or what is wrong."""
    v, o = desk.view, desk.options
    if v.running:
        return t("cl_progress", done=v.done, total=v.total, name=desk.names().get(v.appid, "")) if v.running == COPY and v.total else t("trophy_reading")
    lines = [error_text(t, v.error, v.detail, o)] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    if v.last.at:
        lines.append(moment(v.last.at) + ": " + result_text(t, v.last))
    return "\n".join(lines)


def sum_text(t: Any, rows: Iterable[cs.Row]) -> str:
    rows = [r for r in rows if not r.gone]
    return t("cl_sum", games=len(rows), files=sum(r.count for r in rows), size=human_size(sum(r.size for r in rows)), copied=sum(r.fresh for r in rows)) if rows else ""
