"""Watches Steam's downloads on a thread of its own (v3.4.6) – no window in here.

The rules are in :mod:`downloads`. Steam's files are only read. If the person wants it, idling steps aside while Steam holds a
download back because of it, and the PC stays awake until everything has been loaded (:mod:`pc_power`).
"""
from __future__ import annotations

import dataclasses
import datetime as _dt
import os
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, downloads as dl, folder_move, hidden_games, pc_power, play_detect
from .debug_log import dlog_warn
from .eta import format_eta_duration
from .library import library_folders
from .real_games import open_link
from .save_tools import NoSteam, SaveTools

START_SECONDS = 20.0            # Steam comes first
RETRY = 300.0                   # without Steam, or after a failure
TAIL = 64 * 1024                # so much of the end of Steam's log is read
NAMES = 5                       # so many games are named in one message
NO_STEAM, FAILED = "nosteam", "failed"
ERRORS = {NO_STEAM: "save_no_steam", FAILED: "dl_failed"}
LINK = "steam://open/downloads"


@dataclasses.dataclass(frozen=True)
class View:
    """What was read last. Never changed, so any thread may look at it."""
    items: tuple[dl.Item, ...] = ()
    done: tuple[dl.Done, ...] = ()
    rules: dl.Rules = dl.Rules()
    loaded: bool = False
    looked: float = 0.0
    way: bool = False           # idling makes way right now
    until: float = 0.0          # … at most until
    error: str = ""


@dataclasses.dataclass
class _Answer:
    apps: list[dl.App] = dataclasses.field(default_factory=list)
    rules: dl.Rules = dl.Rules()
    rate: Optional[float] = None
    others: bool = False        # a game runs that this program did not start
    doc: Optional[dict[str, Any]] = None
    error: str = ""


class _Reader:
    """Reads Steam's files, and only those that have changed. Belongs to the thread that is looking."""

    def __init__(self) -> None:
        self.known: dict[str, tuple[tuple[int, int], Optional[dl.App]]] = {}
        self.rules: tuple[tuple[int, int], dl.Rules] = ((0, 0), dl.Rules())

    @staticmethod
    def _stamp(path: Any) -> tuple[int, int]:
        info = os.stat(path)
        return info.st_mtime_ns, info.st_size

    def apps(self, steam: Path) -> list[dl.App]:
        out, known = [], {}
        for library in library_folders(steam):
            try:
                names = [e.path for e in os.scandir(library / "steamapps") if e.name.startswith("appmanifest_") and e.name.endswith(".acf")]
            except OSError:                     # a drive that was pulled out
                continue
            for name in sorted(names):
                try:
                    stamp = self._stamp(name)
                    old = self.known.get(name)
                    app = old[1] if old is not None and old[0] == stamp else dl.parse_app(Path(name).read_text(encoding="utf-8", errors="replace"))
                    if app is None and old is not None:
                        app = old[1]            # Steam is writing it at this moment
                except OSError:
                    continue
                known[name] = stamp, app
                if app is not None:
                    out.append(app)
        self.known = known
        return sorted(out, key=lambda a: not a.open)        # of a game that is being moved the open one counts

    def steam_rules(self, steam: Path) -> dl.Rules:
        path = steam / "config" / "config.vdf"
        try:
            stamp = self._stamp(path)
            if stamp != self.rules[0]:
                self.rules = stamp, dl.parse_rules(path.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            pass
        return self.rules[1]

    @staticmethod
    def rate(steam: Path, now: float) -> Optional[float]:
        try:
            with open(steam / "logs" / "content_log.txt", "rb") as f:
                f.seek(max(0, os.fstat(f.fileno()).st_size - TAIL))
                return dl.last_rate(f.read(TAIL).decode("utf-8", "replace"), now)
        except OSError:
            return None


class DownloadsDesk:
    """The thread only gets what it needs, everything else belongs to the program's thread."""

    def __init__(self, engine: Any, *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 ours: Callable[[], Iterable[int]] = lambda: (), pauses: Callable[[], None] = lambda: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None, phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None, blocked: Callable[[], bool] = lambda: False,
                 clock: Callable[[], float] = time.time) -> None:
        self.engine, self.log, self.post, self.changed = engine, log, post, changed
        self.ours, self.pauses = ours, pauses
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = SaveTools(engine)
        self.way = dl.Way()
        self.view = View()
        self._reader, self._watch = _Reader(), dl.Watch()
        self._doc: Optional[dict[str, Any]] = None
        self._unsaved: list[dl.Done] = []           # the file was in use, or the disk full
        self._home: Optional[Path] = None       # where that was read: the folder can move while the program runs
        self._thread: Optional[threading.Thread] = None
        self._again = False
        self._next = self._began = 0.0
        self._first = True
        self._on = False                        # it was watching by itself
        self._seen = self.options
        self._moved = self._stood = 0.0         # when something was loading last, and when idling held something back last
        self._other = 0.0                       # when something was loading last that nobody wants to hear of
        self._told_held = False
        self._batch: list[dl.Done] = []         # finished since the last "everything is here"

    @property
    def options(self) -> dict[str, Any]:
        return dl.options_from(self.engine.settings)

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the notes is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / dl.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self.way.over(self.options, self._clock()):      # not only after a look: a drive that does not answer must not hold the idling for ever
            self.make_way(False)
        if now < self._next or self._waits or self._thread is not None:
            return
        if self._first:
            self._first, self._next = False, now + START_SECONDS
            return
        o = self.options
        if not o["dl_on"]:
            self._next = now + 60
            if self._on or self.way.on:                     # what somebody looks up by hand stays on the page
                self._on = False
                self._rest()
            return
        self._on = True
        self._next = now + (RETRY if self.view.error else o["dl_every"] if self.view.items or self.way.on else o["dl_calm"])
        self._began = now
        self._look()

    def _rest(self) -> None:
        """Switched off: nothing is held back and nothing keeps the PC awake."""
        was, self._moved, self._stood = self.way.on, 0.0, 0.0
        self.way = dl.Way()
        if self.view.items or was:
            self._show(dataclasses.replace(self.view, items=(), way=False, until=0.0))
        if was:
            self.log(self.engine.t("dl_way_end"))
            self.pauses()

    def options_changed(self) -> None:
        o = self.options
        if o != self._seen:
            shorter, self._seen = o["dl_keep"] != self._seen["dl_keep"], o
            self._next = min(self._next, 0.0)
            if shorter and self._doc is not None:           # not only after the next download
                self._doc["done"] = dl.kept(self._doc["done"], o, self._clock())
                self.view = dataclasses.replace(self.view, done=tuple(self._doc["done"]))
            self.changed()

    def other_account(self) -> None:
        """Steam starts anew. The downloads belong to the PC, so the list stays."""
        self._thread, self._again, self._next = None, False, 0.0
        self._watch, self._told_held = dl.Watch(), False
        self._rest()

    def close(self) -> None:
        """Quitting. Every note is written at once, so nothing is left to do."""
        self._thread, self._again = None, False
        self.way = dl.Way()

    # -- the thread ----------------------------------------------------------------------------------
    def start(self) -> bool:
        """Somebody wants to know right now."""
        if self._waits:
            return False
        if self._thread is not None:
            self._again = True
        else:
            self._look()
        return True

    def wake(self) -> None:
        """A window or a phone looks at the list; read it unless it is fresh."""
        if self._thread is None and not self._waits and not 0 <= self._clock() - self.view.looked <= self.options["dl_every"]:
            self._look()

    def _look(self) -> None:
        ours, reader = frozenset(self.ours()), self._reader
        if self._home != self._path():
            self._home, self._doc = self._path(), None

        def body() -> None:
            try:
                answer = self._work(reader, ours)
            except NoSteam:
                answer = _Answer(error=NO_STEAM)
            except Exception as exc:  # noqa: BLE001 - whatever Steam has written there
                dlog_warn("downloads", f"{exc.__class__.__name__}: {exc}")
                answer = _Answer(error=FAILED)
            self.post(lambda: self._finish(thread, answer))

        thread = self._thread = threading.Thread(target=body, name="steam-downloads", daemon=True)
        thread.start()

    def _work(self, reader: _Reader, ours: frozenset[int]) -> _Answer:
        steam = self.tools.steam()
        apps = reader.apps(steam)
        some = any(a.open for a in apps)
        running = set() if play_detect.env_disabled() or not some else play_detect.running_appids()
        return _Answer(apps, reader.steam_rules(steam), reader.rate(steam, self._clock()) if some else None,
                       bool(running - ours - play_detect.DEFAULT_IGNORED - set(self.engine.settings.pause_ignore)), dl.load(self._path()) if self._doc is None else None)

    def _finish(self, thread: threading.Thread, a: _Answer) -> None:
        if self._thread is not thread:
            return                                  # another account, or quitting
        self._thread, now, o = None, self._clock(), self.options
        if a.error:
            if self.way.on:
                self.way.end()
                self.pauses()
            self._show(dataclasses.replace(self.view, items=(), looked=now, way=False, until=0.0, error=a.error))
            return
        if self._waits:                             # it looks again when the notes are in their place
            self._next = 0.0
            return
        if self._doc is None:
            self._doc = a.doc or dl.clean({})
        first = self._doc["seen"] is None
        seen = dict(self._doc["seen"] or {})
        items, new, news = self._watch.step(a.apps, a.rate, now, seen, first)
        self._doc["seen"] = seen
        done = tuple(self._doc["done"])
        if news:
            self._unsaved += new
            try:
                done = dl.save(self._path(), seen, self._unsaved, o, now)
                self._unsaved = []
            except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and goes along with the next one
                dlog_warn("downloads", f"save: {exc}")
                done = tuple(dl.kept([*sorted(new, key=lambda d: -d.at), *done], o, now))
            self._doc["done"] = list(done)
        # all of them: while Steam loads a tool that nobody wants to hear of, the games only wait for their turn
        every = dl.in_order(dl.held(items, a.rules, bool(self.ours()) or a.others, now))
        items = [x for x in every if dl.counts(x, o)]
        if any(x.state in (dl.RUNNING, dl.UNPACKING) for x in every):
            self._other = now
        if any(x.state in (dl.RUNNING, dl.UNPACKING) for x in items):
            self._moved = now
        if any(x.state == dl.HELD for x in items):
            self._stood = now
        self._step_aside(dl.awaited(items, a.rules, now), o, now, a.others)
        self._show(View(tuple(items), done, a.rules, True, now, self.way.on, self.way.until))
        if items or self.way.on:
            self._next = min(self._next, self._began + o["dl_every"])       # there is something to watch now
        if o["dl_on"]:
            self._report([d for d in new if dl.counts(d, o)], items, o)
        if self._again:
            self._again = False
            self._look()

    # -- idling makes way ----------------------------------------------------------------------------
    def _step_aside(self, items: list[dl.Item], o: Mapping[str, Any], now: float, others: bool) -> None:
        # without the watching nobody would see when it is time to go on
        what, t = self.way.step(items, o, now, self._moved, others or not self.ours() or not o["dl_on"], self._other), self.engine.t
        if what == "begin":
            self.log("⬇️ " + t("dl_way_begin", time=format_eta_duration(t, o["dl_yield_max"] * 60)))
        elif what:
            self.log("⬇️ " + t("dl_way_useless" if what == "useless" else "dl_way_end"))
        if what:
            self.pauses()

    def make_way(self, on: bool) -> None:
        """By hand, here or on the phone: idling steps aside now, or goes on."""
        if on == self.way.on:
            return
        o, now, t = self.options, self._clock(), self.engine.t
        if on:
            self.way.begin(o, now, True)
            self.log("⬇️ " + t("dl_way_begin", time=format_eta_duration(t, o["dl_yield_max"] * 60)))
        else:
            self.way.end(self.view.items)
            self.log("⬇️ " + t("dl_way_end"))
        self._show(dataclasses.replace(self.view, way=self.way.on, until=self.way.until))
        self.pauses()
        self._next = 0.0

    def power(self) -> str:
        """For :mod:`pc_power`: ``""`` = the downloads have nothing to say about sleeping."""
        o = self.options
        kind = o["dl_power"]
        if not o["dl_on"] or kind == dl.OFF or not self.view.loaded or not any(x.state != dl.PAUSED and not x.planned for x in self.view.items):
            return ""
        if any(x.state == dl.HELD for x in self.view.items) and self.ours():
            return ""                               # the idling that is in the way decides for itself about staying awake
        last = max(self._moved, self._stood)
        if not last or not 0 <= self._clock() - last < dl.GRACE:
            return ""                               # nothing comes: a PC that waits for ever helps nobody
        return pc_power.BUSY if kind == dl.ALONE and self._moved else pc_power.TEST

    # -- what is said --------------------------------------------------------------------------------
    def _report(self, new: list[dl.Done], items: list[dl.Item], o: Mapping[str, Any]) -> None:
        t = self.engine.t
        new = [d for d in new if d.got]                     # what was loaded while this program was closed is only noted
        for d in new:
            self.log("⬇️ " + t("dl_done_text", name=d.name, size=dl.size_text(d.size)))
        big = [d for d in new if d.size >= o["dl_min_mb"] * dl.MEGA]
        if o["dl_tell"] == dl.EACH:
            for d in big:
                self._tell(o, lambda place, d=d: t("dl_done_text", name=d.name, size=dl.size_text(d.size)) if d.appid not in hidden_games.gone(self.engine.settings, place) else "")
        elif o["dl_tell"] == dl.ALL:
            self._batch += big
            if self._batch and not any(x.state != dl.PAUSED and not x.planned for x in items):
                batch, self._batch = self._batch, []
                self._tell(o, lambda place: self._all_text(batch, place))
        if o["dl_tell"] != dl.ALL:
            self._batch = []
        waiting = [x for x in items if x.state == dl.HELD]
        if not waiting:
            self._told_held = False
        elif o["dl_held"] and not self._told_held and not self.way.on and self._clock() - self.way.since >= o["dl_held_after"] * 60:
            self._told_held = True
            self._tell(o, lambda place: self._held_text(waiting, place))

    def _all_text(self, batch: list[dl.Done], place: str) -> str:
        gone = hidden_games.gone(self.engine.settings, place)
        here = [d for d in batch if d.appid not in gone]
        return self.engine.t("dl_all_text", names=_names(d.name for d in here), size=dl.size_text(sum(d.size for d in here))) if here else ""

    def _held_text(self, items: list[dl.Item], place: str) -> str:
        gone = hidden_games.gone(self.engine.settings, place)
        here = [x for x in items if x.appid not in gone]
        return self.engine.t("dl_held_text", names=_names(x.name for x in here)) if here else ""

    def _tell(self, o: Mapping[str, Any], text: Callable[[str], str]) -> None:
        title, plain = self.engine.t("dl_title"), self.engine.t("dl_plain")
        here, away = text(hidden_games.TOOLS), text(hidden_games.PHONE)
        if here and o["dl_desktop"]:
            self.desktop(title, here)
        if away:
            if o["dl_phone"]:
                self.phone(title, away, plain)
            self.out(title, away, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def items(self, place: str) -> list[dl.Item]:
        """What is open, without the hidden games of this place. Any thread."""
        gone, o = hidden_games.gone(self.engine.settings, place), self.options
        return [x for x in self.view.items if x.appid not in gone and dl.counts(x, o)]

    def done(self, place: str) -> list[dl.Done]:
        gone, o = hidden_games.gone(self.engine.settings, place), self.options
        return [d for d in self.view.done if d.appid not in gone and dl.counts(d, o)]

    def bars(self, place: str) -> list[tuple[_dt.date, int]]:
        return dl.bars(self.done(place), _dt.date.fromtimestamp(self._clock()))

    def forget(self) -> None:
        try:
            dl.forget(self._path())
        except (OSError, RuntimeError, ValueError) as exc:
            dlog_warn("downloads", f"forget: {exc}")
            return
        self._unsaved = []
        if self._doc is not None:
            self._doc["done"] = []
        elif self._thread is not None:
            self._thread, self._reader = None, _Reader()    # it may have read the old list: another look
            self._next = 0.0
        self._show(dataclasses.replace(self.view, done=()))

    def open_steam(self) -> None:
        """Steam's own page with the downloads; there they are paused, sorted and allowed."""
        try:
            steam: Optional[Path] = self.tools.steam()
        except NoSteam:
            steam = None
        threading.Thread(target=lambda: open_link(LINK, steam), name="steam-link", daemon=True).start()

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``down_look``, and ``down_way`` with ``on``."""
        t = self.engine.t
        if action == "down_look":
            return {"ok": True, "message": ""} if self.start() else {"ok": False, "error": t("acc_busy")}
        if action != "down_way":
            return {"ok": False, "error": "unknown action"}
        if not isinstance(on := body.get("on"), bool):
            return {"ok": False, "error": "on is missing"}
        if self._waits:
            return {"ok": False, "error": t("acc_busy")}
        if on and not self.options["dl_on"]:
            return {"ok": False, "error": t("dl_off")}
        self.make_way(on)
        return {"ok": True, "message": t("dl_way_on" if on else "dl_way_end")}


def _names(names: Iterable[str]) -> str:
    known = list(names)
    return ", ".join(known[:NAMES]) + (" …" if len(known) > NAMES else "")


def sum_text(t: Any, desk: DownloadsDesk, items: list[dl.Item]) -> str:
    """``3 open · 12.0 GB of 45.0 GB · 35 MB/s · about 18 min left``"""
    if not items:
        return t("dl_none") if desk.view.loaded else ""
    s = dl.sums(items)
    out = [t("dl_open", n=s.games)]
    if s.need:
        out.append(t("dl_of", have=dl.size_text(s.have), need=dl.size_text(s.need)))
    if s.speed:
        out.append(dl.speed_text(s.speed, desk.options["dl_unit"]))
    if s.seconds >= 0:
        out.append(t("dl_left", time=format_eta_duration(t, s.seconds)))
    return " · ".join(out)


def status_text(t: Any, desk: DownloadsDesk, items: list[dl.Item]) -> str:
    """Why nothing is loading, and what Steam's own settings have to do with it."""
    view, out = desk.view, []
    if not desk.options["dl_on"]:
        out.append(t("dl_off"))
    if view.error:
        return " ".join([*out, t(ERRORS[view.error])])
    if not view.loaded:
        return " ".join(out) or t("dl_not_read")
    if view.way:
        out.append(t("dl_way_on") + " " + t("dl_way_until", time=time.strftime("%H:%M", time.localtime(view.until))))
    elif any(x.state == dl.HELD for x in items):
        out.append(t("dl_held_now"))
    out.append(t("dl_rule_yes" if view.rules.allow else "dl_rule_no"))
    if view.rules.window is not None:
        out.append(t("dl_rule_hours", start=f"{view.rules.window[0]}:00", end=f"{view.rules.window[1]}:00"))
    if view.rules.limit:
        out.append(t("dl_rule_limit", speed=dl.speed_text(view.rules.limit * 125, desk.options["dl_unit"])))
    return " ".join(out)


def done_text(t: Any, done: list[dl.Done]) -> str:
    """What was loaded, all together, and the biggest one."""
    if not done:
        return ""
    big = max(done, key=lambda d: d.size)
    return t("dl_done_sum", n=len(done), size=dl.size_text(sum(d.size for d in done)), name=big.name, big=dl.size_text(big.size))
