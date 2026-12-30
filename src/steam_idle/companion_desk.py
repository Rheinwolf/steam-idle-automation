"""Starts the programs that belong to a game with it, and closes them when the game is over (v3.5.8) – no window in here.

The rules are in :mod:`companions`, starting and closing is done by :mod:`companion_run` in a thread for each program, so one on a dead
network drive holds up nobody. Steam says which game runs (:mod:`play_detect`); what this program idles is not playing. Paths and
arguments never stand in the log and never reach a phone.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import companion_run as run, companions as cp, config as cfg, folder_move, hidden_games, safe_store
from .debug_log import dlog_warn
from .play_detect import CHECK_SECONDS
from .save_guard_desk import can_watch

READ_SECONDS = 10.0             # so often the file is looked at again while somebody asks for the list


@dataclasses.dataclass(frozen=True)
class Row:
    id: str
    program: cp.Program
    state: str
    trouble: str = ""           # why it could not start, see companions.WHATS


class CompanionDesk:
    """Belongs to the program's thread. ``view``, ``past`` and ``states`` are never changed but replaced, so any thread may look at them.

    ``playing`` gives the games that run, or ``None`` when nobody can say right now: then everything stays as it is."""

    def __init__(self, engine: Any, playing: Callable[[], Optional[Iterable[int]]], *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, clock: Callable[[], float] = time.time,
                 thread: Optional[Callable[[Callable[[], None]], None]] = None) -> None:
        self.engine, self._playing, self.log, self.post, self.changed = engine, playing, log, post, changed
        self.desktop, self.phone, self._clock = desktop, phone, clock
        self._thread = thread or (lambda work: threading.Thread(target=work, name="companion", daemon=True).start())
        self._pc = cp.this_pc()
        self._doc: Optional[dict] = None            # the file as it is in memory
        self._dirty, self._read = False, -READ_SECONDS
        self._stamp: Any = None                     # what the file looked like when it was read or written last
        self._next = self._now = 0.0
        self._games: Optional[set[int]] = None      # what runs; None = nobody has looked yet
        self._runs: dict[str, cp.Run] = {}
        self._done: set[str] = set()                # had its turn with the game that runs now
        self._armed: dict[str, int] = {}            # starts when this game is over
        self._start: dict[str, tuple[float, int]] = {}      # program -> when it starts, and for which game
        self._end: dict[str, float] = {}            # program -> when it is closed, or its turn is over
        self._asked: set[str] = set()               # the person wants it closed now
        self._busy: dict[str, threading.Event] = {}         # a thread works on it; set = look no longer for its processes
        self._closing: set[str] = set()             # … and it is closing the program
        self._trouble: dict[str, str] = {}
        self._seen: dict[str, Any] = {}
        self.view: Mapping[str, cp.Program] = {}
        self.past: tuple[cp.Past, ...] = ()
        self.states: Mapping[str, str] = {}

    @property
    def options(self) -> dict[str, Any]:
        return cp.options_from(self.engine.settings)

    @property
    def loaded(self) -> bool:
        return self._doc is not None

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / cp.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        self._now = now
        if folder_move.MOVING.is_set():
            return
        if now >= self._next:
            self._next = now + CHECK_SECONDS
            if self._dirty:
                self._save()                        # the disk was full or locked the last time
            self._look(now)
        for key, (due, game) in list(self._start.items()):
            if now >= due and key not in self._busy:
                del self._start[key]
                self._launch(key, game)
        for key, due in list(self._end.items()):
            if now < due:
                continue
            if key in self._busy:
                self._busy[key].set()               # enough looked for: it goes on at once
                continue
            del self._end[key]
            self._done.discard(key)
            self._over(key)
        for key in self._asked - set(self._busy):
            self._asked.discard(key)
            self._now_close(key)
        self._publish(False)

    def _look(self, now: float) -> None:
        self._mine()
        if not self._dirty and self._stamp != self._look_at_file():
            self._fresh()                           # another PC with the same folder has changed something, and nobody has the list open here
        for key, mine in list(self._runs.items()):
            if key not in self._busy and not run.alive(mine.pids):
                self._forget(key)                   # the person has closed it
        if not self.view and not self._runs or not can_watch():
            self._games = None
            return
        found = self._playing()
        if found is None:
            return
        o = self.options
        playing = set(found) - set(o["comp_never"])
        first, self._games = self._games is None, playing
        for key, p in self.view.items():
            game = cp.wanted_by(p, playing)
            if p.when == cp.STOP:
                self._afterwards(key, p, game, o, now)
            elif game:
                self._end.pop(key, None)            # the next game wants it as well
                if first:                           # the game ran before anybody looked: no news
                    self._done.add(key)
                elif key not in self._done:
                    self._done.add(key)
                    if p.on and o["comp_on"] and (key not in self._runs or not self._runs[key].pids or key in self._closing):
                        self._start[key] = (now + p.wait, game)     # one that is just being closed starts again as soon as it is gone
            else:
                self._start.pop(key, None)
                if key in self._done or key in self._runs and self._runs[key].game:
                    self._done.add(key)
                    self._end.setdefault(key, now + o["comp_linger"])

    def _afterwards(self, key: str, p: cp.Program, game: int, o: Mapping[str, Any], now: float) -> None:
        if game:
            self._armed[key] = game
            self._start.pop(key, None)
        elif key in self._armed:
            before = self._armed.pop(key)
            if p.on and o["comp_on"]:
                self._start[key] = (now + o["comp_linger"] + p.wait, before)

    def _over(self, key: str) -> None:
        """The game is over: what was started for it is closed, if the person wants that."""
        mine, p = self._runs.get(key), self.view.get(key)
        if mine is None or not mine.game:           # started by hand, so it is closed by hand
            return
        if p is None or p.end == cp.LEAVE:
            self._forget(key)
        else:
            self._close(key, mine, p.end == cp.FORCE)

    # -- a thread for each program -------------------------------------------------------------------
    def _launch(self, key: str, game: int) -> None:
        p = self.view.get(key)
        if p is None or key in self._busy:
            return
        stop = self._busy[key] = threading.Event()
        open_: list[bool] = []

        def work() -> None:
            try:
                look()
            except Exception as exc:  # noqa: BLE001 - whatever it is, the program must not count as "being started" for ever
                dlog_warn("companions", f"start: {exc.__class__.__name__}")
                self.post((lambda: self._free(key, stop)) if open_ else lambda: self._started(key, game, cp.BROKEN, ()))

        def look() -> None:
            name = cp.process_of(p)
            before = run.called(name)
            if p.once and before:
                self.post(lambda: self._started(key, game, cp.THERE, ()))
                return
            try:
                number = run.launch(p)
            except run.CannotStart as exc:
                what = str(exc)
                self.post(lambda: self._started(key, game, what, ()))
                return
            open_.append(True)
            first = run.born(number) if number else None
            pids = {first} if first else set()
            self.post(lambda: self._started(key, game, cp.STARTED, tuple(pids)))
            for _ in range(int(run.FIND_SECONDS / run.LOOK_SECONDS) if name else 0):
                over = stop.wait(run.LOOK_SECONDS)
                new = {x for x in map(run.born, run.called(name) - before) if x}
                if not new <= pids:
                    pids |= new
                    self._found(key, tuple(sorted(pids)))
                if over:
                    break
            self.post(lambda: self._free(key, stop))
        try:
            self._thread(work)
        except RuntimeError as exc:                 # the system gives no more threads
            dlog_warn("companions", f"start: {exc}")
            self._started(key, game, cp.BROKEN, ())

    def _found(self, key: str, pids: tuple[run.Pid, ...]) -> None:
        self.post(lambda: self._track(key, pids))

    def _started(self, key: str, game: int, what: str, pids: tuple[run.Pid, ...]) -> None:
        if key not in self.view:                    # deleted in the meantime, what it has opened stays open
            if what != cp.STARTED:
                self._busy.pop(key, None)
            return
        if what == cp.STARTED:
            self._runs[key] = cp.Run(key, pids, game, int(self._clock()))
        else:
            self._busy.pop(key, None)
        if what in cp.BAD:
            self._trouble[key] = what
        else:
            self._trouble.pop(key, None)
        self._note(key, game, what)

    def _track(self, key: str, pids: tuple[run.Pid, ...]) -> None:
        if key in self._runs:
            self._runs[key] = dataclasses.replace(self._runs[key], pids=pids[:cp.PIDS_MAX])
            self._store()

    def _free(self, key: str, mine: threading.Event) -> None:
        """The thread has found what there is to find; now the program may be closed."""
        if self._busy.get(key) is mine:
            del self._busy[key]
            if key in self._runs and not self._runs[key].pids:
                self._forget(key)                   # a link or a shortcut: nobody knows what it has opened
            self._publish(False)

    def _close(self, key: str, mine: cp.Run, force: bool) -> None:
        stop, grace = threading.Event(), self.options["comp_grace"]
        self._busy[key] = stop
        self._closing.add(key)

        def work() -> None:
            try:
                what = run.close(mine.pids, grace, force)
            except Exception as exc:  # noqa: BLE001 - see _launch
                dlog_warn("companions", f"close: {exc.__class__.__name__}")
                what = cp.STAYS
            self.post(lambda: self._closed(key, mine, what))
        try:
            self._thread(work)
        except RuntimeError as exc:
            dlog_warn("companions", f"close: {exc}")
            self._closed(key, mine, cp.STAYS)

    def _closed(self, key: str, mine: cp.Run, what: str) -> None:
        self._busy.pop(key, None)
        self._closing.discard(key)
        if self._runs.get(key) is mine:
            del self._runs[key]
        if what:
            self._note(key, mine.game, what)
        else:
            self._store()
        self._publish()

    def _forget(self, key: str) -> None:
        if self._runs.pop(key, None) is not None:
            self._store()

    # -- what is said --------------------------------------------------------------------------------
    def _note(self, key: str, game: int, what: str) -> None:
        p, o = self.view.get(key), self.options
        name = p.name if p else "?"
        doc = self._mine()
        if o["comp_keep"]:
            at = max(int(self._clock()), doc.get("cleared", 0) + 1)      # in the very second in which the past was emptied, too
            doc["past"] = [*doc["past"], dataclasses.asdict(cp.Past(at, name, game, what))][-o["comp_keep"]:]
        self._store()
        t = self.engine.t
        text = f"{name}: {t('comp_what_' + what)}"
        gone = hidden_games.gone(self.engine.settings, hidden_games.TOOLS)
        title = next((g.name for g in self.engine.games or () if g.appid == game), "") if game not in gone else ""
        self.log(f"🧩 {t('comp_title')}: {text}" + (f" ({title})" if title else ""))
        if o["comp_tell"] == cp.ALL or o["comp_tell"] == cp.TROUBLE and what in cp.BAD:
            if o["comp_desktop"]:
                self.desktop(t("comp_title"), text)
            if o["comp_phone"]:
                self.phone(t("comp_title"), text, t("comp_plain"))
        self._publish()

    # -- the file ------------------------------------------------------------------------------------
    def _mine(self) -> dict:
        if self._doc is None:
            self._take(self._load())
            assert self._doc is not None
            for raw in self._doc["runs"].get(self._pc, []):
                r = cp.run_from(raw)
                if r is not None and r.id not in self._runs:
                    self._runs[r.id] = r            # from before the restart; if it is over by now, closing finds nothing
        return self._doc

    def _look_at_file(self) -> Any:
        try:
            seen = self._path().stat()
        except OSError:
            return None
        return seen.st_mtime_ns, seen.st_size, str(self._path())

    def _load(self) -> dict:
        stamp, doc = self._look_at_file(), cp.load(self._path())
        # another program has it open: what came back is the backup, so it is looked at again
        self._stamp = "locked" if safe_store.last_status(self._path()) == safe_store.STATUS_LOCKED else stamp
        return doc

    def _take(self, doc: dict) -> None:
        self._doc = doc
        self.view = {k: cp.program_from(raw) for k, raw in doc["programs"].items() if raw.get("file")}
        for held in (self._start, self._end, self._armed, self._trouble):
            for key in set(held) - set(self.view):
                if held is not self._end or key not in self._runs:
                    held.pop(key)       # type: ignore[attr-defined]

    def _store(self) -> None:
        """Written at once: a program that is still open after a power cut must not be forgotten."""
        doc = self._mine()
        mine = [dataclasses.asdict(r) for r in self._runs.values()]
        if mine:
            doc["runs"][self._pc] = mine
        else:
            doc["runs"].pop(self._pc, None)
        self._dirty = True
        if not folder_move.MOVING.is_set():
            self._save()
        self._publish()

    def _save(self) -> None:
        assert self._doc is not None
        try:
            self._take(cp.save(self._path(), self._doc, self._pc, self.options["comp_keep"]))
            self._dirty, self._stamp = False, self._look_at_file()
        except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and is tried again
            dlog_warn("companions", f"save: {exc.__class__.__name__}")

    def _state(self, key: str, p: cp.Program) -> str:
        if key in self._runs:
            return cp.RUNNING
        if key in self._start:
            return cp.WAITING
        if key in self._trouble:
            return cp.FAILED
        return cp.READY if p.on and self.options["comp_on"] else cp.OFF

    def _publish(self, past_too: bool = True) -> None:
        states, past = {k: self._state(k, p) for k, p in self.view.items()}, self.past
        if past_too and self._doc is not None:
            past = tuple(x for x in map(cp.past_from, self._doc["past"]) if x)
        look = (dict(self.view), states, past, dict(self._trouble))
        if look != self._seen.get("look"):
            self._seen["look"], self.states, self.past = look, states, past
            self.changed()

    def options_changed(self) -> None:
        o = self.options
        if o != self._seen.get("options"):
            if "options" in self._seen:
                self._next = 0.0
                if not o["comp_on"]:
                    self._start.clear()
                if self._doc is not None:
                    if len(self._doc["past"]) > o["comp_keep"]:
                        self._store()
                    self._publish()
            self._seen["options"] = o
            self.changed()                          # the settings say so even without a single program

    def close(self) -> None:
        """Quitting. What runs stays open: it belongs to the game, and the next start of this program looks after it."""
        for stop in self._busy.values():
            stop.set()
        if self._doc is not None and self._dirty and not folder_move.MOVING.is_set():
            self._save()

    # -- what the window asks for --------------------------------------------------------------------
    def wake(self) -> None:
        """Somebody looks at the list. Another PC may have written into the same folder, and a program may be gone."""
        if folder_move.MOVING.is_set():
            return
        self._mine()
        now = self._clock()
        if 0 <= now - self._read < READ_SECONDS:
            return
        self._fresh()
        self._publish()
        self._check(self.view)

    def _fresh(self) -> None:
        """Reads the file again, whatever is newer counts. Before every change: another PC may have changed the same program."""
        doc = self._mine()
        if folder_move.MOVING.is_set():
            return
        self._read = self._clock()
        mine = doc["runs"].get(self._pc)
        new = cp.combine(self._load(), doc)
        if mine is None:
            new["runs"].pop(self._pc, None)
        self._take(new)

    def _check(self, programs: Mapping[str, cp.Program]) -> None:
        def work() -> None:
            for key, p in programs.items():
                self._say_checked(key, p, run.there(p))
        if programs:
            self._thread(work)

    def _say_checked(self, key: str, p: cp.Program, bad: str) -> None:
        self.post(lambda: self._checked(key, p, bad))

    def _checked(self, key: str, p: cp.Program, bad: str) -> None:
        if self.view.get(key) != p:
            return
        if bad:
            self._trouble[key] = bad
        elif self._trouble.get(key) == cp.MISSING:
            del self._trouble[key]
        self._publish()

    def put(self, key: str, p: cp.Program) -> str:
        """Adds a program (``key`` empty) or changes one. Returns its key, "" = there are too many."""
        self._fresh()
        doc = self._mine()
        if not key and len(self.view) >= cp.PROGRAMS_MAX:
            return ""
        key, old = key or cp.new_id(), self.view.get(key)
        before = doc["programs"].get(key, {}).get("at", -1)         # also of one that was deleted
        raw = cp.raw_of(dataclasses.replace(p, at=max(int(self._clock()), before + 1)))      # also when the clock was put back
        doc["programs"][key] = cp.raw_of(cp.program_from(raw))
        self._trouble.pop(key, None)
        if old is None and self._games is not None and cp.wanted_by(p, self._games):
            self._done.add(key)                     # it was added in the middle of a game: from the next one on
        self._take(doc)
        self._store()
        self._check({key: self.view[key]})
        return key

    def edit(self, key: str, p: cp.Program) -> str:
        """:meth:`put` for the page of a program: whether it is switched on is not on that page, and somebody may have changed it since."""
        self._fresh()
        return self.put(key, dataclasses.replace(p, on=self.view[key].on) if key in self.view else p)

    def remove(self, key: str) -> None:
        """What it has opened stays open."""
        self._fresh()
        doc, old = self._mine(), self.view.get(key)
        if old is not None:
            doc["programs"][key] = {"at": max(int(self._clock()), old.at + 1)}
            self._runs.pop(key, None)
            self._take(doc)
            self._store()

    def set_on(self, key: str, on: bool) -> None:
        """Off = it starts no more. What runs is still closed after the game."""
        self._fresh()
        if key in self.view and self.view[key].on != on:
            self.put(key, dataclasses.replace(self.view[key], on=on))
            if not on:
                self._start.pop(key, None)
                self._publish()

    def set_game(self, key: str, appid: int, on: bool) -> None:
        """This program starts with this game, or no longer."""
        self._fresh()
        if key in self.view and self.view[key].fits(appid) != on:
            self.put(key, cp.with_game(self.view[key], appid, on))

    def start_now(self, key: str) -> None:
        """To try it out. It is closed by hand only."""
        self._mine()
        self._start.pop(key, None)
        if key not in self._runs:
            self._launch(key, 0)

    def end_now(self, key: str) -> None:
        if key in self._busy:                       # its processes are still being looked for
            self._busy[key].set()
            self._asked.add(key)
        else:
            self._now_close(key)

    def _now_close(self, key: str) -> None:
        if key in self._runs:
            self._close(key, self._runs[key], self.view[key].end == cp.FORCE if key in self.view else False)

    def clear_past(self) -> None:
        doc = self._mine()
        doc["past"], doc["cleared"] = [], max(int(self._clock()), *(x["at"] for x in doc["past"]), 0)
        self._store()

    # -- what the lists show, any thread -------------------------------------------------------------
    def rows(self) -> list[Row]:
        states, trouble = self.states, dict(self._trouble)
        return [Row(k, p, states.get(k, cp.READY), trouble.get(k, "") if states.get(k) == cp.FAILED else "") for k, p in cp.ordered(self.view)]

    def names(self) -> dict[int, str]:
        return {g.appid: g.name for g in self.engine.games or ()}

    def history(self, place: str) -> list[tuple[cp.Past, str]]:
        """The newest first, each with the name of its game; without what belongs to a hidden game."""
        gone, names = hidden_games.gone(self.engine.settings, place), self.names()
        return [(x, names.get(x.game, f"App {x.game}") if x.game else "") for x in reversed(self.past) if x.game not in gone]

    # -- what a phone may ask for --------------------------------------------------------------------
    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """``comp_set`` switches one program on or off. A phone never names a file, and it starts nothing."""
        on = body.get("on")
        if action != "comp_set":
            return {"ok": False, "error": "unknown action"}
        if not isinstance(on, bool):
            return {"ok": False, "error": "unknown state"}
        self._mine()
        key = body.get("id")
        if not isinstance(key, str) or key not in self.view:
            return {"ok": False, "error": "unknown program"}
        if folder_move.MOVING.is_set():
            return {"ok": False, "error": self.engine.t("acc_busy")}
        self.set_on(key, on)
        return {"ok": True, "message": ""}


STATES = {cp.RUNNING: "comp_state_running", cp.WAITING: "keys_state_waiting", cp.READY: "comp_state_ready", cp.OFF: "comp_state_off", cp.FAILED: "comp_what_broken"}


def state_text(t: Any, row: Row) -> str:
    return t("comp_what_" + row.trouble) if row.trouble else t(STATES[row.state])


def games_text(t: Any, p: cp.Program, names: Mapping[int, str], most: int = 3) -> str:
    """``All games``, ``All games but Alpha`` or ``Alpha, Beta and 4 more``."""
    def some(ids: Iterable[int]) -> str:
        found = sorted((names.get(a, f"App {a}") for a in ids), key=str.casefold)
        more = len(found) - most
        return ", ".join(found[:most]) + (" " + t("comp_more", n=more) if more > 0 else "")
    if p.games is None:
        return t("comp_games_but", games=some(p.never)) if p.never else t("plan_games_all")
    return some(set(p.games) - set(p.never)) or t("comp_games_none")


def sum_text(t: Any, desk: CompanionDesk) -> str:
    rows = desk.rows()
    if not rows:
        return t("comp_empty")
    return " · ".join([t("comp_sum", n=len(rows)), t("comp_sum_running", n=sum(r.state == cp.RUNNING for r in rows))])


def status_text(t: Any, desk: CompanionDesk) -> str:
    """Why nothing starts by itself."""
    if not can_watch():
        return t("comp_no_watch")
    return "" if desk.options["comp_on"] else t("comp_paused")
