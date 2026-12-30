"""Looks after Steam's launch options (v3.5.0) on a thread of its own – no window in here.

The rules are in :mod:`launch_options`. Nothing is asked at Steam, everything stands in one file on this PC. That file is only
written while Steam is closed: a running Steam would put its own version over it. Until then a change waits.
"""
from __future__ import annotations

import dataclasses
import sys
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cleanup, config as cfg, folder_move, hidden_games, launch_options as lo
from .debug_log import dlog_warn
from .rank_engine import played_now
from .save_tools import NoSteam, SaveTools

CHECK_SECONDS = 5.0
START_SECONDS = 90.0            # Steam and the library come first
STEAM_SECONDS = 15.0            # so often the list of programs is read while a change waits
STALE_SECONDS = 60.0            # so long a look is good enough for somebody who opens the page
RETRY = 60.0                    # after a failure
NAMES = 5                       # so many games are named in one message
NOSTEAM, NOACCOUNT = "nosteam", "noaccount"
READ, WRITE = "read", "write"


@dataclasses.dataclass(frozen=True)
class View:
    """What was read last. Never changed, so any thread may look at it."""
    options: Mapping[int, str] = dataclasses.field(default_factory=dict)
    planned: Mapping[int, str] = dataclasses.field(default_factory=dict)
    history: tuple[lo.Change, ...] = ()
    lost: Mapping[int, str] = dataclasses.field(default_factory=dict)
    looked: float = 0.0
    running: bool = False
    error: str = ""


class LaunchDesk:
    """Belongs to the program's thread; the thread only gets what it needs."""

    def __init__(self, engine: Any, *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None, blocked: Callable[[], bool] = lambda: False,
                 closed: Optional[Callable[[], bool]] = None, clock: Callable[[], float] = time.time, platform: str = sys.platform) -> None:
        self.engine, self.log, self.post, self.changed = engine, log, post, changed
        self.desktop, self.blocked, self._clock, self.platform = desktop, blocked, clock, platform
        self.closed = closed or (lambda: cleanup.steam_is_closed())
        self.tools = SaveTools(engine)
        self._account = 0
        self._book = lo.Book()
        self._thread: Optional[threading.Thread] = None
        self._next = self._ask = self._rest = 0.0
        self._first = True
        self._told_busy = False
        self._waiting: list[tuple[int, str]] = []     # wanted before the file was read for the first time
        self._seen = self._now()
        self.view = View()

    @property
    def options(self) -> dict[str, Any]:
        return lo.options_from(self.engine.settings)

    def _now(self) -> tuple[Any, ...]:
        s = self.engine.settings
        return (s.steam_id.strip(), s.steam_path), self.options

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the notes is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / lo.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next or self._waits:
            return
        self._next = now + CHECK_SECONDS
        if self._first:
            self._first, self._next = False, now + START_SECONDS
            return
        o, wall = self.options, self._clock()
        if self._thread is not None or self._resting(wall):
            return
        if o["lo_on"] and not 0 <= wall - self.view.looked < o["lo_minutes"] * 60:
            self._start(READ)                       # also while a change waits: Steam can run for days (v3.5.1)
        elif self._book.planned and o["lo_auto"] and now >= self._ask:
            self._ask = now + STEAM_SECONDS
            self._start(WRITE, quiet=True)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if before[0] != self._seen[0]:
            self.other_account()
        elif before != self._seen:
            self.changed()

    def other_account(self) -> None:
        """Another person is signed in to Steam now, with options of their own."""
        self._account, self._book, self._thread, self._waiting = 0, lo.Book(), None, []
        self._next = self._ask = self._rest = 0.0
        self._show(View())

    def close(self) -> None:
        """Quitting. Every note is written at once, so nothing is left to do."""
        self._thread = None

    # -- the thread ----------------------------------------------------------------------------------
    def _resting(self, now: float) -> bool:
        return now < self._rest <= now + RETRY

    def wake(self) -> None:
        """Somebody looks at the list."""
        now = self._clock()
        if not self._resting(now) and not 0 < now - self.view.looked <= STALE_SECONDS:
            self._start(READ)

    def start(self) -> bool:
        """Read Steam's file now."""
        return self._start(READ)

    def write(self) -> bool:
        """The person wants the waiting changes in the file now."""
        return bool(self._book.planned) and self._start(WRITE)

    def _start(self, kind: str, quiet: bool = False) -> bool:
        """``quiet``: nobody has pressed anything, so a running Steam is not worth a word."""
        if self._thread is not None or self._waits:
            return False
        wanted, account = dict(self._book.planned) if kind == WRITE else {}, self._account
        o = self.options

        def body() -> None:
            try:
                answer = self._work(wanted, account, o, o["lo_wait"] if quiet else 0)
            except lo.LaunchError as exc:
                answer = {"error": exc.code}
                if exc.code not in (lo.RUNNING, lo.NOFILE):
                    dlog_warn("launch", f"{exc}")
            except Exception as exc:  # noqa: BLE001 - the page then shows what it has
                dlog_warn("launch", f"{exc.__class__.__name__}: {exc}")
                answer = {"error": lo.CHANGED_FILE}
            self.post(lambda: self._finish(thread, answer, wanted, quiet))

        thread = self._thread = threading.Thread(target=body, name="launch-options", daemon=True)
        if not quiet:
            self._show(dataclasses.replace(self.view, running=True))
        thread.start()
        return True

    def _work(self, wanted: Mapping[int, str], account: int, o: Mapping[str, Any], wait: float) -> dict[str, Any]:
        try:
            steam = self.tools.steam()
        except NoSteam:
            raise lo.LaunchError(NOSTEAM) from None
        now = self.tools.account(steam)
        if not now:
            raise lo.LaunchError(NOACCOUNT)
        path = lo.config_path(steam, now)
        out: dict[str, Any] = {"account": now, "error": ""}
        if wanted and now == account:
            if not self.closed():
                raise lo.LaunchError(lo.RUNNING)
            if wait:                                # Steam writes its file as the last thing it does
                time.sleep(wait)
            if self._thread is not threading.current_thread() or self._waits or not self.closed():
                raise lo.LaunchError(lo.RUNNING)
            out["seen"] = lo.read_file(path)        # what others did comes before what is done now
            out["before"] = lo.write_file(path, wanted, Path(cfg.DATA_DIR) / lo.BACKUPS, o["lo_backups"])
        else:
            out["seen"] = lo.read_file(path)
            if account != now:
                out["book"] = lo.load(self._path()).get(str(now), lo.Book())
        return out

    def _finish(self, thread: threading.Thread, answer: dict[str, Any], wanted: Mapping[int, str], quiet: bool) -> None:
        if self._thread is not thread:
            return                                  # another account, or quitting
        self._thread, now = None, self._clock()
        if answer["error"]:
            if answer["error"] != lo.RUNNING:
                self._rest = now + RETRY
            elif quiet:
                return                              # looks again soon
            self._show(dataclasses.replace(self.view, running=False, error=answer["error"], looked=self.view.looked))
            return
        o = self.options
        if "book" in answer:
            self._account, self._book = answer["account"], answer["book"]
        book = self._book
        found = lo.notice(book, answer["seen"], now, o["lo_notice"])
        if "before" in answer:
            lo.written(book, answer["before"], wanted, now)
            self.log("🚀 " + self.engine.t("lo_written", n=len(wanted), names=self._names(wanted)))
        lo.prune(book, o["lo_keep"], now)
        early, self._waiting = self._waiting, []
        if early:
            self._plan(early)
        if found or early or "before" in answer or "book" in answer:
            self._save()
        self._publish(error="", running=False, looked=now)
        lost = lo.lost_together(found, book.last) if o["lo_notice"] else []
        if lost:
            self._say_lost(lost, o)

    def _names(self, appids: Iterable[int]) -> str:
        gone, games = hidden_games.gone(self.engine.settings, hidden_games.TOOLS), {g.appid: g.name for g in self.engine.games or ()}
        names = [games.get(a, f"App {a}") for a in appids if a not in gone]
        return ", ".join(names[:NAMES]) + (" …" if len(names) > NAMES else "")

    def _say_lost(self, lost: list[lo.Change], o: Mapping[str, Any]) -> None:
        t = self.engine.t
        text = t("lo_lost_text", n=len(lost), names=self._names(c.appid for c in lost))
        self.log("🚀 " + text)
        if o["lo_desktop"]:
            self.desktop(t("lo_title"), text)

    # -- the notes -----------------------------------------------------------------------------------
    def _save(self) -> None:
        if self._account and not self._waits:
            try:
                lo.save(self._path(), str(self._account), self._book)
            except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and goes along with the next note
                dlog_warn("launch", f"save: {exc}")

    def _plan(self, wanted: Iterable[tuple[int, str]]) -> None:
        for appid, text in wanted:
            self._book.planned.pop(appid, None)
            if text != self._book.last.get(appid, ""):
                self._book.planned[appid] = text

    def plan(self, wanted: Mapping[int, str]) -> None:
        """These games shall have these launch options. They are written as soon as Steam is closed."""
        fresh = [(a, lo.tidy(text)) for a, text in wanted.items()]
        if not self._account:                       # nobody knows yet whose options these are
            self._waiting += fresh
            self._start(READ)
            return
        self._plan(fresh)
        self._save()
        self._ask = self._rest = 0.0
        self._publish(error="")

    def change(self, appids: Iterable[int], how: str, text: str) -> None:
        """The same change for several games."""
        book = self._book
        self.plan({a: lo.change(book.planned.get(a, book.last.get(a, "")), how, text) for a in appids})

    def drop(self, appids: Optional[Iterable[int]] = None) -> None:
        """Forget waiting changes, all of them without a list."""
        self.plan({a: self._book.last.get(a, "") for a in (list(self._book.planned) if appids is None else list(appids))})

    def bring_back(self) -> None:
        """What was lost outside of this program."""
        self.plan(lo.missing(self._book))

    def _publish(self, **more: Any) -> None:
        book = self._book
        self._show(dataclasses.replace(self.view, options=dict(book.last), planned=dict(book.planned), history=tuple(book.history), lost=lo.missing(book), **more))

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def rows(self, place: str) -> list[lo.Row]:
        """Every game of the library, and what else has options. Without the hidden ones of this place. Any thread."""
        view, o, gone = self.view, self.options, hidden_games.gone(self.engine.settings, place)
        dates = {c.appid: c.at for c in view.history}
        games = {g.appid: (g.name, g.playtime_minutes) for g in played_now(self.engine)}

        def row(appid: int, name: str, minutes: int, foreign: bool) -> lo.Row:
            text, planned = view.options.get(appid, ""), view.planned.get(appid)
            return lo.Row(appid, name, text, planned, minutes, lo.hints(text if planned is None else planned, self.platform) if o["lo_hints"] else (), dates.get(appid, 0.0), foreign)
        out = [row(a, name, minutes, False) for a, (name, minutes) in games.items() if a not in gone]
        if o["lo_tools"] or not games:
            out += [row(a, f"App {a}", 0, True) for a in sorted({*view.options, *view.planned} - set(games) - gone)]
        order = {lo.HOURS: lambda r: (-r.minutes, r.name.casefold()), lo.CHANGED: lambda r: (-r.changed, r.name.casefold())}.get(o["lo_order"], lambda r: r.name.casefold())
        return sorted(out, key=order)

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: only another look."""
        if action != "launch_look":
            return {"ok": False, "error": "unknown action"}
        if self._thread is not None or self.start():
            return {"ok": True, "message": ""}
        return {"ok": False, "error": self.engine.t("acc_busy")}


# -- the lists of the page --------------------------------------------------------------------------------
WITH, WAITING, ODD, ALL = SHOWN = ("set", "planned", "odd", "all")


def fits(row: lo.Row, show: str) -> bool:
    return {WITH: bool(row.text or row.planned), WAITING: row.planned is not None, ODD: bool(row.hints)}.get(show, True)


def sum_text(t: Any, desk: LaunchDesk, rows: list[lo.Row]) -> str:
    """``23 of 412 games have launch options · 2 changes wait …``"""
    view = desk.view
    if not view.looked:
        return ""
    out = [t("lo_sum", n=sum(bool(r.text) for r in rows if not r.foreign), all=sum(not r.foreign for r in rows))]
    if rows and any(not r.foreign for r in rows) and not desk.options["lo_tools"]:
        seen = {r.appid for r in rows} | hidden_games.gone(desk.engine.settings, hidden_games.TOOLS)
        if other := len(set(view.options) - seen):
            out.append(t("lo_other", n=other))
    return " · ".join(out)


def err_text(t: Any, code: str) -> str:
    return t("save_no_steam" if code == NOSTEAM else "lo_err_" + code)


def state_text(t: Any, desk: LaunchDesk) -> str:
    """What is going on, what is missing, or what a waiting change waits for."""
    view, out = desk.view, []
    if view.running:
        return t("lo_reading")
    if view.error:
        out.append(err_text(t, view.error))
    elif not view.looked:
        out.append(t("lo_not_read"))
    if view.planned and view.error != lo.RUNNING:
        out.append(t("lo_waits" if desk.options["lo_auto"] else "lo_waits_hand", n=len(view.planned)))
    if view.lost:
        out.append(t("lo_lost", n=len(view.lost)))
    return "\n".join(out)
