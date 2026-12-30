"""Watches the mods from the Steam Workshop and copies them, on a thread of its own (v3.5.9) – no window in here.

The rules are in :mod:`mod_watch`. One round reads Steam's lists on this PC, asks Steam about up to a hundred mods per question, without a key and
without a login, and copies what the options want. The desk belongs to the engine without a window too.
"""
from __future__ import annotations

import dataclasses
import http.client
import threading
import time
import urllib.error
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, folder_move, hidden_games, media_library as ml, mod_watch as mw, storage
from .debug_log import dlog_warn
from .give_way import breathe
from .library import every_library_there, find_steam_folder, library_folders
from .media_tools import post_form
from .save_guard import moment
from .shot_guard import within
from .storage import human_size

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 200.0       # the start of the program has more important things to do
RETRY = 3600.0              # after an error
REST = 900.0                # Steam said "too many questions"
YOUNG = 600.0               # opening the page twice within ten minutes asks once
PAUSE = 1.0                 # between two questions
CLOSE_SECONDS = 10.0        # quitting waits this long for the mod that is on its way
WRITE_SECONDS = 15.0        # the book of a large collection is some MB: not after every single mod
STUCK = 300.0               # so long without a sign of life: a drive in the network that is gone never answers
LINES = 6                   # so many mods are named in one message
NET, LIMIT, PAGE, DOUBT, NO_STEAM, INSIDE, FULL, FAILED = "net", "limit", "page", "doubt", "nosteam", "inside", "full", "failed"
ERRORS = {NET: "paid_err_net", LIMIT: "trophy_err_limit", PAGE: "mods_err_page", DOUBT: "mods_err_doubt", NO_STEAM: "save_no_steam", INSIDE: "ssg_inside", FULL: "cl_full", FAILED: "mods_failed"}
QUIET = {NET, LIMIT, DOUBT}         # passes by itself, so it is no message
LOOK, COPY = "look", "copy"


@dataclasses.dataclass(frozen=True)
class Disk:
    """What Steam has on this PC."""
    steam: Optional[Path]
    items: tuple[ml.WorkshopItem, ...] = ()
    names: Mapping[int, str] = dataclasses.field(default_factory=dict)      # installed games
    played: Mapping[int, int] = dataclasses.field(default_factory=dict)     # when each of them was played last on this PC
    whole: bool = True              # every drive with games is there


@dataclasses.dataclass(frozen=True)
class Last:
    """How the last copying that did something, or was asked for, ended."""
    at: float = 0.0
    done: tuple[tuple[str, int], ...] = ()      # (mod, game)
    size: int = 0
    same: int = 0
    big: int = 0
    busy: int = 0
    problems: tuple[str, ...] = ()
    bad: tuple[int, ...] = ()


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    at: float = 0.0             # when Steam answered last
    error: str = ""
    detail: str = ""
    running: str = ""           # look or copy
    done: int = 0
    total: int = 0
    item: str = ""              # the mod that is being copied
    last: Last = Last()
    turn: int = 0               # another number = another list


@dataclasses.dataclass
class _Answer:
    error: str = ""
    detail: str = ""
    news: list[mw.News] = dataclasses.field(default_factory=list)
    last: Optional[Last] = None
    stopped: bool = False


class Trouble(Exception):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def read_disk(s: cfg.Settings) -> Disk:
    steam = find_steam_folder(s.steam_path)
    if steam is None:
        return Disk(None)
    names, played, whole = {}, {}, every_library_there(steam)
    for library in library_folders(steam):
        apps = library / "steamapps"
        if not apps.is_dir():
            whole = False
            continue
        for file in sorted(apps.glob("appmanifest_*.acf")):
            try:
                app = storage.parse_manifest(file.read_text(encoding="utf-8", errors="replace"), library)
            except OSError:
                continue
            if app is not None:
                names[app.appid], played[app.appid] = app.name, max(app.last_played, played.get(app.appid, 0))
    return Disk(steam, tuple(ml.scan_workshop(steam)), names, played, whole)


def ask(ids: list[str], post: Callable[[str, dict], Any]) -> dict[str, dict]:
    """What Steam says about up to a hundred mods. Raises :class:`Trouble`."""
    try:
        found = ml.parse_details(post(ml.DETAILS_URL, {"itemcount": str(len(ids)), **{f"publishedfileids[{n}]": i for n, i in enumerate(ids)}}))
    except urllib.error.HTTPError as exc:
        raise Trouble(LIMIT if exc.code in (403, 429) else NET) from None
    except (OSError, http.client.HTTPException):
        raise Trouble(NET) from None
    except (ValueError, TypeError, AttributeError):
        raise Trouble(PAGE) from None
    if not found:
        raise Trouble(PAGE)
    return {k: v for k, v in found.items() if k in set(ids)}


class ModDesk:
    """The book belongs to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], games: Callable[[], Optional[list]], *, log: Callable[[str], None],
                 post: Callable[[Callable[[], None]], None], changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, disk: Callable[[cfg.Settings], Disk] = read_disk, web: Callable[[str, dict], Any] = post_form,
                 host: str = "", clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._games, self.log, self.post, self.changed = settings, tr, games, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._read, self._web, self._host, self._clock = desktop, phone, out, blocked, disk, web, host, clock
        self._lock = threading.RLock()
        self._writing = threading.Lock()    # only for the file: a slow drive must not hold up the window
        self._path: Any = None
        self._pc = ""
        self._lost = False                  # there was no Steam folder yet when the book was opened, so it is the wrong one
        self._dirty = False                 # the book on the drive is older than the one in memory: the file was in use, or the drive full
        self._saver: Optional[threading.Thread] = None
        self._kept = mw.Book()
        self._disk = Disk(None)
        self._here: dict[str, mw.Here] = {}
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._doing, self._done, self._total, self._item = "", 0, 0, ""
        self._next: Optional[float] = None
        self._again = self._hold = self._rest = 0.0     # no look by itself before: after an error, after "stop", after "too many questions"
        self._alive = self._written = 0.0               # monotonic: the last sign of life of the thread, the last time the book went to the drive
        self._by_hand = False
        self._soon = False                              # other options: a round is due, however young the last one is
        self._error = self._detail = self._told = ""
        self._last = Last()
        self._turn = 0
        self.view = View()
        self._seen = self._now()

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return s.steam_path, mw.options_from(s)

    @property
    def options(self) -> dict[str, Any]:
        return mw.options_from(self._settings())

    @property
    def running(self) -> bool:
        return self._thread is not None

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
    def _book(self) -> mw.Book:
        with self._lock:
            pc = self._pc
            if not pc:
                steam = find_steam_folder(self._settings().steam_path)
                pc, self._lost = mw.place_id(steam, self._host), steam is None
            path = cfg.DATA_DIR / mw.FILE           # the folder can move while the program runs
            if (path, pc) != self._path:
                self._kept, self._pc, self._path = mw.load(path).get(pc, mw.Book()), pc, (path, pc)
                self._turn += 1
            return self._kept

    def _keep(self, book: mw.Book, write: bool = True) -> None:
        """A finished piece of work goes to the others and to the drive."""
        mine = book.clone()
        with self._writing:
            with self._lock:
                if self._thread is not threading.current_thread():
                    return                          # given up long ago, and somebody else has written since
                self._book()
                self._kept = mine
                self._turn += 1
                if not write:
                    return
                self._written = time.monotonic()
                path, pc = self._path
            self._save(path, pc, mine)

    def _save(self, path: Path, pc: str, book: mw.Book) -> None:
        self._dirty = True
        try:
            if mw.save(path, pc, book):
                self._dirty = False
            else:
                dlog_warn("mods", f"{mw.FILE}: in use")
        except (OSError, RuntimeError, ValueError) as exc:
            dlog_warn("mods", f"{mw.FILE}: {exc.__class__.__name__}")

    def _save_again(self) -> None:
        """Otherwise the next start of the program would know nothing of the last round: the same news once more, and copies nobody remembers."""
        with self._writing:
            with self._lock:
                self._book()
                (path, pc), mine = self._path, self._kept.clone()
            if self._dirty:
                self._save(path, pc, mine)

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
            self._show()                            # what was known last
        if self.running:
            if self._stop.is_set() and self._stuck:
                self._thread, self._doing = None, ""    # it hangs and is no longer wanted: it must not block the next one
            self._show()                            # how far it is
            return
        if now < self._next or self._waits:
            return
        self._next = now + LOOK_SECONDS
        if self._dirty and (self._saver is None or not self._saver.is_alive()):
            self._saver = threading.Thread(target=self._save_again, name="mods-save", daemon=True)
            self._saver.start()
        o = self.options
        if o["mods_on"] and self._due(o):
            self._begin(COPY if o["mods_copy"] else LOOK, False)

    def _due(self, o: Mapping[str, Any]) -> bool:
        at = self._clock()
        if at < max(self._again, self._hold, self._rest):
            return False
        with self._lock:
            book = self._book()
            # A look at the list, by hand or because a page was opened, copies nothing, and neither does a round that was broken off
            since = min(book.at, book.through) if o["mods_copy"] else book.at
            # also when the clock was set back. Steam may leave out the very mod whose second look is due: not every 30 seconds then
            return self._soon or not 0 <= at - since < o["mods_hours"] * 3600 or book.again(o, at) and at - book.at >= RETRY

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if before != self._seen:
            self._again = 0.0                       # not the rest, that is Steam's wish, and not what was stopped by hand
            old, new = before[1], self._seen[1]
            if self.running and not self._by_hand and not (new["mods_on"] and (new["mods_copy"] or self._doing != COPY)):
                self._stop.set()                    # nobody wants what the program does by itself any more
            if before[0] != self._seen[0]:
                self._stop.set()                    # another Steam folder
                with self._lock:
                    self._thread, self._doing, self._pc, self._disk, self._here = None, "", "", Disk(None), {}
                self._soon = True
            elif new["mods_copy"] and any(old[k] != new[k] for k in ("mods_copy", "mods_dir", "mods_scope", "mods_games", "mods_gone_only", "mods_hidden", "mods_skip", "mods_item_mb")):
                self._soon = True                   # other mods, or another place for them: not only in some hours
            if self._next is not None:              # the first look after the start keeps its distance
                self._next = 0.0
            with self._lock:
                self._turn += 1                     # the same mods, but another list
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now. Steam's folders stay the same, only the names of the library may be other ones."""
        self._again = self._hold = 0.0
        with self._lock:
            self._turn += 1
        self._show()

    def stop(self) -> None:
        """Ends after the question that is on its way; half a mod is thrown away. The next round by itself takes its time."""
        if self.running:
            self._hold = self._clock() + RETRY
        self._stop.set()

    def close(self) -> None:
        """Quitting."""
        self._stop.set()
        thread = self._thread
        if thread is not None and self._doing == COPY:
            thread.join(CLOSE_SECONDS)
        if self._dirty and not folder_move.MOVING.is_set() and (thread is None or not thread.is_alive()) and (self._saver is None or not self._saver.is_alive()):
            self._save_again()

    # -- the thread ----------------------------------------------------------------------------------
    def _old(self) -> bool:
        at = self._clock()
        with self._lock:
            return (not self._disk.steam or not 0 <= at - self._book().at < YOUNG) and at >= max(self._again, self._hold, self._rest)

    @property
    def waking(self) -> bool:
        """``wake`` has something to do or is still at it. Any thread."""
        return self.running or self._old() and not self._waits

    def wake(self) -> None:
        """A page has been opened: look again, unless that was just now."""
        if not self.running and self._old() and not self._waits:
            self._begin(LOOK, False)
            self._by_hand = True                    # somebody wants to see it, also while the automatic look is off
        self._show()

    def start(self) -> bool:
        """By hand: only the list."""
        return self._try(LOOK)

    def copy(self, items: Iterable[str] = ()) -> bool:
        """By hand: these mods, whatever the options say about them; without any, every one that the options want and that has something new."""
        return self._try(COPY, frozenset(items))

    def _try(self, what: str, items: frozenset[str] = frozenset()) -> bool:
        if self.running or self._waits or what == LOOK and self.resting:
            return False
        self._begin(what, True, items)
        return True

    def _begin(self, what: str, manual: bool, items: frozenset[str] = frozenset()) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        self._done, self._total, self._item = 0, 0, ""
        self._by_hand, self._alive = manual, time.monotonic()
        if not items and (what == COPY or not o["mods_copy"]):
            self._soon = False                      # an option that changes from now on asks for another round
        stop = self._stop = threading.Event()

        def body() -> None:
            try:
                answer = self._work(s, o, what, items, stop, manual)
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry a path, so only the kind
                dlog_warn("mods", exc.__class__.__name__)
                answer = _Answer(FAILED, exc.__class__.__name__)
            answer.stopped = stop.is_set()

            def finish() -> None:
                if self._thread is not thread:
                    return                          # something newer has taken over
                self._thread, self._doing = None, ""
                self._finish(answer, what, manual)
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="mods", daemon=True)
        self._doing = LOOK
        thread.start()
        self._show()

    def _sign(self, stop: threading.Event) -> bool:
        """A sign of life of the thread, unless it has been given up. ``True`` = it is over."""
        if self._stop is stop:
            self._alive = time.monotonic()
        return stop.is_set()

    def _work(self, s: cfg.Settings, o: Mapping[str, Any], what: str, items: frozenset[str], stop: threading.Event, manual: bool = True) -> _Answer:
        breathe()
        disk = self._read(s)
        if disk.steam is None:
            return _Answer(NO_STEAM)
        found, now, answer = mw.here(disk.items), self._clock(), _Answer()
        with self._lock:
            if self._sign(stop):
                return answer
            self._disk, self._here = disk, found
            if self._lost:
                self._pc = ""                       # Steam has been installed since, or its drive has been plugged in
            book = self._book().clone()
        book.look(found, now, disk.whole, disk.names)
        self._keep(book, False)
        # something that is still to be copied brings a round every hour; what Steam said is good for as long as the person wants
        young = what == COPY and not manual and 0 <= now - book.at < o["mods_hours"] * 3600 and not book.again(o, now) and all(f.asked for f in book.mods.values())
        if not items and not young and not self.resting:            # copying one mod by hand needs no answer of Steam
            answer.error = self._ask(book, o, stop, answer)
        if what == COPY and not stop.is_set():
            self._copy(s, o, book, disk, found, items, now, stop, answer)
        self._keep(book)
        return answer

    def _ask(self, book: mw.Book, o: Mapping[str, Any], stop: threading.Event, answer: _Answer) -> str:
        """What went wrong. Everything is asked first and learned at the end: only then it shows whether Steam can be believed."""
        ids, details = book.ask(), {}
        self._total = len(ids)
        for start in range(0, len(ids), ml.DETAILS_BATCH):
            if start and stop.wait(PAUSE) or self._sign(stop):
                return ""
            breathe()
            part = ids[start:start + ml.DETAILS_BATCH]
            try:
                details.update(ask(part, self._web))
            except Trouble as exc:
                return exc.code
            self._done = min(start + len(part), len(ids))
        if self._sign(stop):
            return ""
        now = self._clock()
        news = book.learn(details, o, now)
        if news is None:
            return DOUBT
        book.tidy(now)
        answer.news = news
        self._keep(book, False)
        return ""

    def _copy(self, s: cfg.Settings, o: Mapping[str, Any], book: mw.Book, disk: Disk, found: Mapping[str, mw.Here], items: frozenset[str], now: float, stop: threading.Event, answer: _Answer) -> None:
        root = mw.target(o)
        if any(within(root, library / "steamapps") for library in library_folders(disk.steam) if disk.steam is not None):
            answer.error = INSIDE
            return
        got = mw.Result()
        try:
            root.mkdir(parents=True, exist_ok=True)     # first the folder: with its drive pulled out every copy would look as if it were gone
            book.use(root)
            hidden = frozenset() if o["mods_hidden"] else hidden_games.ids(s)
            todo = [h for k, h in found.items() if k in book.mods and h.folder is not None and (k in items if items else mw.wanted(book, k, o, hidden))]
            names, self._done, self._total, self._doing = self.names(disk), 0, len(todo), COPY

            def step(item: str) -> None:
                self._item = item

            def kept() -> None:
                self._done += 1
                self._sign(stop)
                self._keep(book, time.monotonic() - self._written >= WRITE_SECONDS)

            _got, whole = mw.copy_all(book, todo, lambda a: names.get(a, f"App {a}"), o, now=now, stopped=lambda: self._sign(stop), step=step, kept=kept, out=got)
            if whole and not items and not got.problems and not got.busy and not got.full:
                book.through = now
            if got.full:
                answer.error = FULL
        except OSError as exc:                          # the target itself cannot be reached
            answer.error, answer.detail = FAILED, exc.strerror or exc.__class__.__name__
        finally:
            answer.last = Last(now, tuple((k, book.mods[k].appid) for k in got.done), got.size, got.same, got.big, got.busy, tuple(got.problems), tuple(sorted(got.bad)))

    def _finish(self, a: _Answer, what: str, manual: bool) -> None:
        if a.stopped and a.error != LIMIT:
            a.error = ""
        if a.error:
            self._again = self._clock() + RETRY
            if a.error == LIMIT:
                self._rest = self._clock() + REST
        if a.last is not None and (a.last.problems or a.last.busy):
            self._again = self._clock() + RETRY
        if what == COPY and (a.error or a.stopped or a.last is not None and (a.last.problems or a.last.busy)):
            self._soon = True                           # something is left over
        before, self._error, self._detail = self._error, a.error, a.detail
        if a.last is not None and (manual or a.last.done or a.last.problems):
            self._last = a.last
        self._tell_news(a.news)
        self._tell_copies(a, what, manual, before)

    # -- what is said --------------------------------------------------------------------------------
    def _tell_news(self, news: list[mw.News]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        said = [n for n in news if o["mods_tell"] in (mw.BOTH, n.kind) and n.appid not in o["mods_skip"]]
        said.sort(key=lambda n: n.kind != mw.GONE)
        title = t("mods_title")
        here, away = ([n for n in said if n.appid not in hidden_games.gone(s, place)] for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"🔧 {title}: {t('mods_plain', n=len(here))}")
            if o["mods_desktop"]:
                self.desktop(title, self.message(here))
        if away:
            text, plain = self.message(away), t("mods_plain", n=len(away))
            if o["mods_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, news: list[mw.News]) -> str:
        t, names = self._tr(), self.names()
        rows = [t("mods_new_" + n.kind, mod=n.title or n.item, game=names.get(n.appid, f"App {n.appid}")) for n in news[:LINES]]
        return "\n".join([*rows, *([t("trophy_more", n=len(news) - LINES)] if len(news) > LINES else [])])

    def _tell_copies(self, a: _Answer, what: str, manual: bool, before: str) -> None:
        t, s, o, last = self._tr(), self._settings(), self.options, a.last or Last()
        title = t("mods_title")
        trouble = error_text(t, a.error, a.detail, o) if a.error else "\n".join(last.problems[:3])
        if a.last is not None and (last.done or manual):
            self.log(f"🔧 {title}: {result_text(t, last)}")
        elif manual and not a.error and not a.stopped:
            self.log(f"{title}: {sum_text(t, self.rows(hidden_games.TOOLS))}")
        news = bool(trouble) and trouble != self._told
        if trouble and (manual or news and a.error != before):
            self.log(f"{title}: {trouble}")
        if what != COPY or a.error in QUIET:
            return
        self._told = trouble
        if not news or manual or not o["mods_copy"] or o["mods_tell"] == mw.NONE:
            return
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            text = plain = t("mods_plain_bad")          # the reason may hold a folder of this PC, so it does not leave it
            if place == hidden_games.TOOLS:
                if o["mods_desktop"]:
                    self.desktop(title, text if hidden_games.gone(s, place).intersection(last.bad) else trouble)
                continue
            if o["mods_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book, doing = self._book(), self._doing if self._thread is not None else ""
            view = View(book.at, self._error, self._detail, doing, self._done if doing else 0, self._total if doing else 0, self._item if doing == COPY else "", self._last, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def names(self, disk: Optional[Disk] = None) -> dict[int, str]:
        """Any thread."""
        out = dict((disk or self._disk).names)
        out.update({g.appid: g.name for g in self._games() or () if g.name})
        return out

    def rows(self, place: str) -> list[mw.Row]:
        """The mods without those of hidden games of this place. Any thread."""
        gone, o, names = hidden_games.gone(self._settings(), place), self.options, self.names()
        with self._lock:
            return mw.rows_of(self._book(), o, lambda a: names.get(a, f"App {a}"), self._disk.played, self._clock(), gone)

    def title(self, item: str) -> str:
        with self._lock:
            f = self._book().mods.get(item)
            return f.title or item if f is not None else ""

    def folder(self, item: str) -> Optional[Path]:
        """Where Steam keeps this mod."""
        with self._lock:
            h = self._here.get(item)
            return h.folder if h is not None else None

    def copy_folder(self, item: str) -> Optional[Path]:
        with self._lock:
            book = self._book()
            f = book.mods.get(item)
            return Path(book.root, *f.copy.path.split("/")) if f is not None and f.copy is not None and book.root else None

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``mods_look``, ``mods_save`` (``item``: only this mod) and ``mods_stop``."""
        t = self._tr()
        if action == "mods_stop":
            self.stop()
            return {"ok": True, "message": ""}
        if action not in ("mods_look", "mods_save"):
            return {"ok": False, "error": "unknown action"}
        item = body.get("item", "")
        if not isinstance(item, str):               # one mod was meant, not all of them
            return {"ok": False, "error": t("trophy_empty")}
        only = [item] if item else []
        if only and item not in {r.item for r in self.rows(hidden_games.PHONE) if r.files}:
            return {"ok": False, "error": t("trophy_empty")}
        if self.start() if action == "mods_look" else self.copy(only):
            return {"ok": True, "message": t("trophy_reading" if action == "mods_look" else "mods_running")}
        return {"ok": False, "error": t("trophy_err_limit" if action == "mods_look" and self.resting else "acc_busy")}


def error_text(t: Any, error: str, detail: str, o: Mapping[str, Any]) -> str:
    return t(ERRORS[error], detail=detail, folder=str(mw.target(o)), mb=o["mods_free_mb"])


def result_text(t: Any, last: Last) -> str:
    """``3 mods copied (1.2 GB)``"""
    return " · ".join([t("mods_result", n=len(last.done), size=human_size(last.size)), *([t("cl_big", n=last.big)] if last.big else []), *([t("mods_busy", n=last.busy)] if last.busy else []),
                       *([t("asv_problems", n=len(last.problems))] if last.problems else [])])


def status_text(t: Any, desk: ModDesk, away: bool = False) -> str:
    """How old the list is, how far it is, or what is wrong. ``away``: for a phone, without a folder of this PC."""
    v, o = desk.view, desk.options
    if v.running:
        return t("mods_progress", done=v.done, total=v.total, name=desk.title(v.item)) if v.running == COPY and v.total else t("trophy_reading")
    lines = [error_text(t, v.error, v.detail, o)] if v.error else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
    elif not v.error:
        lines.append(t("trophy_never"))
    if v.last.at:
        lines.append(moment(v.last.at) + ": " + result_text(t, v.last))
    return " ".join(lines)


def sum_text(t: Any, rows: Iterable[mw.Row]) -> str:
    """How many mods, how many of them gone or waiting for an update, and how many are safe."""
    every = list(rows)
    here = [r for r in every if r.files]
    return t("mods_sum", n=len(here), games=len({r.appid for r in here}), size=human_size(sum(r.size for r in here)), gone=sum(r.state == mw.GONE for r in every),
             copied=sum(r.copy == mw.GOOD_COPY for r in here)) if every else ""


def state_text(t: Any, r: mw.Row) -> str:
    """The state of one mod in words."""
    if r.state == mw.GONE and not r.sure:
        return t("mods_state_unsure")
    if r.state == mw.GONE and not r.files:
        return t("mods_state_lost")
    return t("mods_state_" + r.state)
