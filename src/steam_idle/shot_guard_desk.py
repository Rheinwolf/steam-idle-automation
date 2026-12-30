"""Watches for new Steam screenshots and copies them on a thread of its own (v3.3.8) – no window in here.

The rules are in :mod:`shot_guard`. Three things make it look: a game was closed, the time set for it is over, the program was
started. A look costs one listing of Steam's folders and asks Steam nothing. The desk belongs to the engine without a window too.
"""
from __future__ import annotations

import base64
import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, folder_move, hidden_games, media_library as ml, play_detect, save_guard, shot_guard as sg
from .debug_log import dlog_warn
from .media_tools import MediaTools
from .save_guard_desk import can_watch
from .save_tools import NoSteam
from .storage import human_size

CLOSE_SECONDS = 10.0            # quitting waits this long for the picture that is being written
START_SECONDS = 45.0            # the first look after the start; Steam and the library come first
AGAIN_SECONDS = 10.0            # a picture was still being written
RETRY = 900.0                   # after a failure: a drive that was pulled out is not asked every few seconds
NO_STEAM, NO_ACCOUNT, INSIDE, FULL, FAILED = "nosteam", "account", "inside", "full", "failed"
ERRORS = {NO_STEAM: "save_no_steam", NO_ACCOUNT: "med_err_target", INSIDE: "ssg_inside", FULL: "ssg_full", FAILED: "ssg_failed"}
NAMES = 5                       # so many games are named in one message
THUMB_MAX = 40_000              # bytes of a small picture that may go to a phone


@dataclasses.dataclass(frozen=True)
class Last:
    """How the last look that found something, or was asked for, ended."""
    at: float = 0.0
    done: int = 0               # pictures that were copied
    same: int = 0               # … that already lay in the folder
    size: int = 0
    games: tuple[tuple[str, int], ...] = ()     # (game, pictures)
    problems: tuple[str, ...] = ()
    bad: tuple[str, ...] = ()   # the games they are about


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    rows: tuple[sg.Row, ...] = ()
    loaded: bool = False        # Steam's folders were read
    running: bool = False
    looked: float = 0.0
    last: Last = Last()
    error: str = ""
    detail: str = ""


@dataclasses.dataclass
class _Answer:
    """What the thread brings back."""
    shots: tuple[ml.Shot, ...] = ()
    rows: tuple[sg.Row, ...] = ()
    saved: frozenset[str] = frozenset()
    last: Optional[Last] = None
    fresh: int = 0
    error: str = ""
    detail: str = ""


class ShotDesk:
    """The thread only gets what it needs, everything else belongs to the program's thread."""

    def __init__(self, engine: Any, playing: Callable[[], Iterable[int]], *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self._playing, self.log, self.post, self.changed = engine, playing, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = MediaTools(engine)
        self.watch = save_guard.Watch()
        self.shots: tuple[ml.Shot, ...] = ()        # as they were read last, for the page of one game on the phone
        self.saved: frozenset[str] = frozenset()    # … and which of them have a copy
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._manual = self._copying = False
        self._reload = False
        self._fresh = False             # a picture was still being written, the look for it comes in a moment
        self._next = self._due = 0.0
        self._first = True
        self._writing = threading.Lock()        # one thread at a time copies and keeps the book
        self._seen: dict[str, Any] = {}
        self._told = ""                 # the trouble that was reported; the same one is not said again and again
        self.view = View()

    @property
    def options(self) -> dict[str, Any]:
        return sg.options_from(self.engine.settings)

    @property
    def running(self) -> bool:
        """Pictures are being copied, or looked for in order to copy them."""
        return self._thread is not None and self._copying

    @property
    def by_hand(self) -> bool:
        return self.running and self._manual

    @property
    def pending(self) -> bool:
        """Pictures are being copied or will be in a moment: the PC should not be switched off now."""
        return self.running or self.watch.leaves or self._fresh

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the book is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _book() -> Path:
        return Path(cfg.DATA_DIR) / sg.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next:
            return
        o = self.options
        if not o["ssg_on"]:
            self.watch.forget()
            self._fresh = False
            self._due, self._first = 0.0, False         # switched on later: it looks at once
            self._next = now + play_detect.CHECK_SECONDS
            return
        self._next = now + min(play_detect.CHECK_SECONDS, o["ssg_wait"])
        if self._first:
            self._first = False
            self._due = now + (START_SECONDS if o["ssg_start"] else o["ssg_every"] * 60 or float("inf"))
        due = now >= self._due
        if o["ssg_play"] and can_watch():
            self.watch.look(now, self._playing(), save_guard.options_from({"asv_on": True, "asv_wait": o["ssg_wait"]}))
            due = due or bool(self.watch.due)
        else:
            self.watch.forget()
        if due and self._thread is None and not self._waits:
            self.watch.take()
            self._due = now + o["ssg_every"] * 60 if o["ssg_every"] else float("inf")
            self._look(False)

    def options_changed(self) -> None:
        """Other options may want other pictures, or have them in another place: it looks at once."""
        o = self.options
        if o != self._seen:
            self._seen, self._next, self._due = o, 0.0, 0.0

    def other_account(self) -> None:
        """Another person is signed in to Steam now: these are not their pictures."""
        self.watch.forget()
        self._stop.set()
        self._thread, self._fresh = None, False
        self.shots, self.saved, self._due, self._told = (), frozenset(), 0.0, ""
        self._show(View())

    def stop(self) -> None:
        """"Stop everything": a run by hand ends after the picture it is at."""
        if self.by_hand:
            self._stop.set()

    def close(self) -> None:
        """Quitting: the picture that is being written is finished, no further one begins."""
        self._stop.set()
        thread = self._thread
        if thread is not None and self._copying:
            thread.join(CLOSE_SECONDS)

    # -- the thread ----------------------------------------------------------------------------------
    def wake(self) -> None:
        """Only reads the folders, for a window or a phone that wants to see the list."""
        if self._thread is not None:
            self._reload = True
            return
        self._look(True, copy=False)

    def start(self, again: bool = False) -> bool:
        """By hand: copies what has no copy yet; ``again`` = also those whose copy is no longer there."""
        if self._thread is not None and self._copying or self._waits:
            return False
        if self._thread is not None:
            self._stop.set()
            self._thread = None         # only the list was being read, that happens again now
        self._look(True, again=again)
        return True

    def _work(self, o: dict[str, Any], hidden: frozenset[int], stop: threading.Event, copy: bool, again: bool) -> _Answer:
        steam = self.tools.steam()
        account = self.tools.account(steam)
        if not account and not o["ssg_accounts"]:
            return _Answer(error=NO_ACCOUNT)
        report = self.tools.look(steam, 0 if o["ssg_accounts"] else account)
        name, root, path, now = self.tools.namer(), sg.target(o), self._book(), self._clock()
        book = sg.load(path)
        old = (book.root, book.since)
        if copy:
            book.use(root)
        elif book.root != str(root):
            book = sg.Book(since=book.since)
        answer = _Answer(shots=tuple(report.shots))
        if copy:
            if sg.within(root, steam / "userdata"):
                answer.error = INSIDE
            else:
                back = 0
                if again:               # first the folder: with its drive pulled out every copy would look as if it were gone
                    root.mkdir(parents=True, exist_ok=True)
                    back = book.forget_missing(map(sg.key_of, report.shots))
                if not book.since:
                    book.since = now
                shots, answer.fresh = sg.todo(report.shots, book, o, hidden, now)
                before = len(book.files)
                try:
                    got = sg.copy_all(shots, book, name, o, stopped=stop.is_set)
                finally:
                    if back or len(book.files) != before or (book.root, book.since) != old:
                        sg.save(path, book)         # also what was copied before something went wrong
                answer.last = Last(now, got.count, got.same, got.size, tuple(sorted(got.done.items(), key=lambda g: (-g[1], g[0]))),
                                   tuple(got.problems), tuple(sorted(got.bad)))
                answer.error = FULL if got.full else ""
        answer.rows = sg.rows_of(report.shots, book, name, None if o["ssg_accounts"] else (account,))
        answer.saved = frozenset(book.files)
        return answer

    def _look(self, manual: bool, *, copy: bool = True, again: bool = False) -> None:
        o, hidden, stop = self.options, hidden_games.ids(self.engine.settings), threading.Event()
        self._stop = stop

        def body() -> None:
            try:
                with self._writing:
                    answer = self._work(o, hidden, stop, copy, again)
            except NoSteam:
                answer = _Answer(error=NO_STEAM)
            except Exception as exc:  # noqa: BLE001 - the folder may be on a drive that is gone
                dlog_warn("screenshots", f"{exc.__class__.__name__}: {exc}")
                answer = _Answer(error=FAILED, detail=str(exc))
            self.post(lambda: self._finish(thread, answer, manual, copy))

        thread = self._thread = threading.Thread(target=body, name="shot-guard", daemon=True)
        self._manual, self._copying = manual, copy
        self._show(dataclasses.replace(self.view, running=copy))
        thread.start()

    def _finish(self, thread: threading.Thread, a: _Answer, manual: bool, copy: bool) -> None:
        if self._thread is not thread:
            return                          # something newer has taken over
        self._thread = None
        read = a.error not in (NO_STEAM, NO_ACCOUNT, FAILED)
        view = dataclasses.replace(self.view, running=False, looked=self._clock(), error=a.error if copy or not read else self.view.error, detail=a.detail)
        if read:
            self.shots, self.saved = a.shots, a.saved
            view = dataclasses.replace(view, rows=a.rows, loaded=True)
        if a.last is not None and (manual or a.last.done or a.last.problems):
            view = dataclasses.replace(view, last=a.last)
        if copy:
            self._fresh = False
            if a.error or a.last is not None and a.last.problems:
                self._due = min(self._due, self._next + RETRY)
            elif a.fresh:
                self._due, self._fresh = self._next + AGAIN_SECONDS, self.options["ssg_on"]
        self._show(view)
        if copy or a.error:
            self._tell(a, manual, copy)
        if self._reload:
            self._reload = False
            self.wake()

    # -- what is said --------------------------------------------------------------------------------
    def _tell(self, a: _Answer, manual: bool, copy: bool) -> None:
        t, o, last = self.engine.t, self.options, a.last or Last()
        title, trouble = t("ssg_title"), error_text(t, a.error, a.detail, o) if a.error else "\n".join(last.problems[:3])
        if last.done or manual and a.last is not None:
            self.log(f"📸 {title}: " + result_text(t, last))
        news = bool(trouble) and trouble != self._told
        if news or trouble and manual:
            self.log(trouble)
        if copy:
            self._told = trouble        # a list that could not be read is not the report of a copy that was not made
        if manual or o["ssg_tell"] == sg.NONE or not (news or last.done and o["ssg_tell"] == sg.EVERY):
            return
        name = self.tools.namer()
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            gone = set(map(str, hidden_games.gone(self.engine.settings, place)))
            seen = [(name(g), n) for g, n in last.games if g not in gone]
            if news:
                text = plain = t("ssg_plain_bad")       # the reason holds paths of this PC, so it does not leave it
                if place == hidden_games.TOOLS and not gone.intersection(last.bad):     # … and may name a game
                    text = trouble
            elif not seen:
                continue
            else:
                plain = t("ssg_plain", n=sum(n for _g, n in seen))
                text = t("ssg_saved", names=", ".join(f"{g} ({n})" for g, n in seen[:NAMES]) + (" …" if len(seen) > NAMES else ""))
            if place == hidden_games.TOOLS:
                if o["ssg_desktop"]:
                    self.desktop(title, text)
                continue
            if o["ssg_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def rows(self, place: str) -> list[sg.Row]:
        """The list without the hidden games of this place. Any thread."""
        gone = set(map(str, hidden_games.gone(self.engine.settings, place)))
        return [r for r in self.view.rows if r.game not in gone]

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``shots_look`` (the list) and ``shots_save``."""
        if action == "shots_look":
            self.wake()
            return {"ok": True, "message": ""}
        if action != "shots_save":
            return {"ok": False, "error": "unknown action"}
        if not self.start():
            return {"ok": False, "error": self.engine.t("acc_busy")}
        return {"ok": True, "message": self.engine.t("ssg_running")}


def small_picture(shot: ml.Shot) -> str:
    """Steam's own small copy as base64, "" if there is none or it is suspiciously large."""
    if shot.thumb is None:
        return ""
    try:
        with open(shot.thumb, "rb") as f:
            data = f.read(THUMB_MAX + 1)
    except OSError:
        return ""
    return base64.b64encode(data).decode("ascii") if 0 < len(data) <= THUMB_MAX else ""


def error_text(t: Any, error: str, detail: str, o: Mapping[str, Any]) -> str:
    key = "ssg_no_room" if error == FULL and not o["ssg_free_mb"] else ERRORS[error]
    return t(key, detail=detail, folder=str(sg.target(dict(o))), mb=o["ssg_free_mb"])


def result_text(t: Any, last: Last) -> str:
    """``12 screenshots copied (8.0 MB)``"""
    parts = [t("ssg_result", n=last.done, size=human_size(last.size))]
    if last.same:
        parts.append(t("ssg_already", n=last.same))
    if last.problems:
        parts.append(t("asv_problems", n=len(last.problems)))
    return " · ".join(parts)


def status_text(t: Any, view: View, o: Mapping[str, Any]) -> str:
    """The lines below the options and on the page."""
    out = []
    if view.running:
        out.append(t("ssg_running"))
    elif view.error:
        out.append(error_text(t, view.error, view.detail, o))
    if o["ssg_on"] and not view.running:
        if not (o["ssg_every"] or o["ssg_play"] and can_watch()):
            out.append(t("ssg_only_start" if o["ssg_start"] else "ssg_never"))
        elif o["ssg_play"] and not can_watch():
            out.append(t("ssg_cannot"))
    if view.last.at:
        out.append(save_guard.moment(view.last.at) + ": " + result_text(t, view.last))
    if view.loaded and view.rows:
        out.append(t("ssg_sum", shots=sum(r.shots for r in view.rows), saved=sum(r.saved for r in view.rows)))
    out.append(t("ssg_goes", folder=str(sg.target(dict(o)))))
    return "\n".join(out)
