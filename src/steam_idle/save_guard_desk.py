"""Watches which games are played and backs up their savegames on a thread of its own (v3.3.4) – no window in here.

The rules are in :mod:`save_guard`, the work with the files in :mod:`save_tools`. The desk belongs to the engine without a
window as well, so a server on a gaming PC protects the savegames too.
"""
from __future__ import annotations

import dataclasses
import sys
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import folder_move, hidden_games, ludusavi, play_detect, save_guard as sg, savegames
from .debug_log import dlog_warn
from .save_tools import BackupRun, NoSteam, SaveTools
from .storage import human_size

CLOSE_SECONDS = 20.0            # quitting waits this long for a file that is being written
NO_STEAM, FAILED = "nosteam", "failed"
ERRORS = {NO_STEAM: "save_no_steam", FAILED: "asv_failed"}
NAMES = 5                       # so many games are named in one message


@dataclasses.dataclass(frozen=True)
class Last:
    """How the last look ended."""
    at: float = 0.0
    done: int = 0               # games that were backed up
    same: int = 0               # games without a change
    none: int = 0               # games without savegames on this PC
    size: int = 0
    problems: tuple[str, ...] = ()
    bad: tuple[int, ...] = ()   # the games they are about


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    rows: tuple[sg.Row, ...] = ()
    loaded: bool = False        # the folder with the backups was read
    running: bool = False
    playing: tuple[int, ...] = ()
    last: Last = Last()
    error: str = ""
    detail: str = ""


def can_watch() -> bool:
    """Does Steam say on this system which game is running?"""
    return (sys.platform == "win32" or sys.platform.startswith("linux")) and not play_detect.env_disabled()


class GuardDesk:
    """The thread only gets what it needs, everything else belongs to the program's thread."""

    def __init__(self, engine: Any, playing: Callable[[], Iterable[int]], *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self._playing, self.log, self.post, self.changed = engine, playing, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = SaveTools(engine)
        self.watch = sg.Watch()
        self.backups: tuple[savegames.Backup, ...] = ()        # as they were read last, for the Savegames page
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._working = False           # files are being packed, not only the list read
        self._manual = False            # … because somebody pressed the button
        self._reload = False
        self._next = 0.0
        self._loaded = False
        self._last = Last()
        self._error = self._detail = ""
        self._without: set[int] = set()     # said once: nothing to back up for this game
        self.view = View()

    @property
    def running(self) -> bool:
        """Savegames are being packed."""
        return self._thread is not None and self._working

    @property
    def by_hand(self) -> bool:
        """A run that somebody started: "stop everything" may end it."""
        return self.running and self._manual

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder of the backups is on its way to another place: a copy made now would stay behind."""
        return self.blocked() or folder_move.MOVING.is_set()

    @property
    def pending(self) -> bool:
        """Savegames are being packed or will be in a moment: the PC should not be switched off now."""
        return self.running or self.watch.leaves

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next:
            return
        o = sg.options_from(self.engine.settings)
        if not o["asv_on"] or not can_watch():
            if not self.watch.idle:
                self.watch.forget()
                self._show()
            self._next = now + play_detect.CHECK_SECONDS
            return
        self._next = now + min(play_detect.CHECK_SECONDS, o["asv_wait"])
        before = set(self.watch.playing)
        due = self.watch.look(now, self._playing(), o)
        if before != set(self.watch.playing):
            self._show()
        if due and self._thread is None and not self._waits:
            self._begin(self.watch.take(), savegames.TAG_AUTO)

    def options_changed(self) -> None:
        self._next = 0.0

    def other_account(self) -> None:
        """Another person is signed in to Steam now: a game that has just ended was not theirs."""
        self.watch.forget()
        self._without.clear()
        self._show()

    def stop(self) -> None:
        """"Stop everything": a run by hand ends after the game it is at. The copy of a game just played is made all the same."""
        if self.by_hand:
            self._stop.set()

    def close(self) -> None:
        """Quitting: the file that is being written is finished, no further game begins."""
        self._stop.set()
        thread = self._thread
        if thread is not None and self._working:
            thread.join(CLOSE_SECONDS)

    # -- the thread ----------------------------------------------------------------------------------
    def wake(self) -> None:
        """Reads the folder with the backups, for a window or a phone that wants to see the list."""
        if self._thread is not None:
            self._reload = True
            return
        root = self.tools.folder()
        self._run(lambda _stop: (savegames.list_backups(root), None, ""), False, False)

    def start(self, appids: Optional[Iterable[int]] = None) -> bool:
        """By hand: every game on this PC whose savegames have changed, or only these."""
        if self.running or self._waits:
            return False
        if self._thread is not None:
            self._thread = None         # only the list was being read, it is read again afterwards
        self._begin(None if appids is None else set(appids), savegames.TAG_MANUAL)
        return True

    def _begin(self, appids: Optional[set[int]], tag: str) -> None:
        o, root = sg.options_from(self.engine.settings), self.tools.folder()

        def work(stop: threading.Event) -> tuple[list, Optional[Last], str]:
            try:
                last, without = self._back_up(appids, tag, o, root, stop)
            except NoSteam:
                return savegames.list_backups(root), None, NO_STEAM
            if appids is not None:
                self.post(lambda: self._nothing(without))
            return sg.clean(root, savegames.list_backups(root), o, self._clock()), last, ""

        self._run(work, True, tag == savegames.TAG_MANUAL)

    def _back_up(self, appids: Optional[set[int]], tag: str, o: dict[str, Any], root: Path, stop: threading.Event) -> tuple[Last, set[int]]:
        """Worker: packs what differs from the newest backup."""
        if appids is None or any(map(ludusavi.is_own, appids)):         # a game that is not from Steam is only found among all
            saves = [s for s in self.tools.find().saves if appids is None or s.appid in appids]
        else:
            saves = self.tools.find_only(appids)
        registry = bool(self.engine.settings.savegame_ludusavi_registry)
        total, same, bad = BackupRun(), 0, []
        for save in saves:
            if stop.is_set():
                break
            old = sg.newest(root, save.appid, save.account)
            if old is not None and savegames.same_as(save, old, registry=registry):
                same += 1
                continue
            auto = tag == savegames.TAG_AUTO
            run = self.tools.back_up([save], tag, keep=o["asv_keep"] if auto else None, max_mb=o["asv_max_mb"] if auto else 0)
            total.done += run.done
            total.size += run.size
            total.problems += run.problems
            bad += [save.appid] if run.problems else []
        without = (appids or set()) - {s.appid for s in saves}
        return Last(self._clock(), total.done, same, len(without), total.size, tuple(total.problems), tuple(bad)), without

    def _run(self, work: Callable[[threading.Event], tuple[list, Optional[Last], str]], packing: bool, manual: bool) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            answer: Optional[tuple[list, Optional[Last], str]] = None
            try:
                answer = work(stop)
            except Exception as exc:  # noqa: BLE001 - the folder may be on a drive that is gone
                dlog_warn("savegames", f"{exc.__class__.__name__}: {exc}")
                detail = str(exc)

            def finish() -> None:
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread = None
                if answer is None:
                    self._error, self._detail = FAILED, detail
                    self.log(self.engine.t("asv_failed", detail=detail))
                    self._tell(Last(self._clock(), problems=(self.engine.t("asv_failed", detail=detail),)), manual)
                else:
                    (backups, last, self._error), self._detail = answer, ""
                    self.backups, self._loaded = tuple(backups), True
                    if last is not None:
                        self._last = last
                        self._tell(last, manual)
                    elif self._error:
                        self.log(self.engine.t(ERRORS[self._error]))
                self._show()
                if self._reload:
                    self._reload = False
                    self.wake()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="save-guard", daemon=True)
        self._working, self._manual = packing, manual
        thread.start()
        self._show()

    # -- what is said --------------------------------------------------------------------------------
    def _nothing(self, appids: set[int]) -> None:
        name = self.tools.namer()
        for appid in sorted(appids - self._without):
            self.log(self.engine.t("asv_nothing", name=name(appid)))
        self._without |= appids

    def _tell(self, last: Last, manual: bool) -> None:
        t, o = self.engine.t, sg.options_from(self.engine.settings)
        title = t("asv_title")
        if last.done or manual:
            self.log(f"💾 {title}: " + result_text(t, last))
        if manual or o["asv_tell"] == sg.NONE or not (last.problems or (last.done and o["asv_tell"] == sg.EVERY)):
            return
        fresh = [r for r in sg.rows_of(self.backups, self.tools.namer()) if r.copies[0].tag == savegames.TAG_AUTO][:last.done]
        plain = t("asv_plain_bad" if last.problems else "asv_plain", n=len(last.problems) or last.done)
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            gone = hidden_games.gone(self.engine.settings, place)
            names = [r.name for r in fresh if r.appid not in gone]
            text = "\n".join(last.problems[:3]) if last.problems else t("asv_saved", names=", ".join(names[:NAMES]) + (" …" if len(names) > NAMES else ""))
            if last.problems and gone.intersection(last.bad):
                text = plain                # it names a hidden game
            if not last.problems and not names:
                continue
            if place == hidden_games.TOOLS:
                if o["asv_desktop"]:
                    self.desktop(title, text)
                continue
            if o["asv_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        view = View(sg.rows_of(self.backups, self.tools.namer()), self._loaded, self.running, tuple(sorted(self.watch.playing)), self._last, self._error, self._detail)
        if view != self.view:
            self.view = view
            self.changed()

    def rows(self, place: str) -> list[sg.Row]:
        """The list without the hidden games of this place. Any thread."""
        gone = hidden_games.gone(self.engine.settings, place)
        return [r for r in self.view.rows if r.appid not in gone]

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``saves_look`` (the list), ``saves_all`` and ``saves_one``."""
        t = self.engine.t
        if action == "saves_look":
            self.wake()
            return {"ok": True, "message": ""}
        if action not in ("saves_all", "saves_one"):
            return {"ok": False, "error": "unknown action"}
        appid = body.get("appid")
        if action == "saves_one" and (not isinstance(appid, int) or isinstance(appid, bool) or appid <= 0):
            return {"ok": False, "error": "unknown game"}
        if not self.start([appid] if action == "saves_one" else None):
            return {"ok": False, "error": t("acc_busy")}
        return {"ok": True, "message": t("asv_running")}


def result_text(t: Any, last: Last) -> str:
    """``3 games backed up (12.0 MB), 40 unchanged``"""
    text = t("asv_result", n=last.done, size=human_size(last.size), same=last.same)
    return text + (" · " + t("asv_problems", n=len(last.problems)) if last.problems else "")


def status_text(t: Any, view: View, on: bool, name: Callable[[int], str]) -> str:
    """The line below the options and in the window."""
    out = []
    if view.running:
        out.append(t("asv_running"))
    elif view.error:
        out.append(t(ERRORS[view.error], detail=view.detail))
    if on and not can_watch():
        out.append(t("asv_cannot"))
    elif on:
        out.append(t("asv_playing", names=", ".join(name(a) for a in view.playing)) if view.playing else t("asv_waits"))
    if view.last.at:
        out.append(sg.moment(view.last.at) + ": " + result_text(t, view.last))
    return "\n".join(out)
