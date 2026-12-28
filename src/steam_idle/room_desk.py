"""Watches the drives with Steam games and works out what could go, on a thread of its own (v3.4.0) – no window in here.

The rules are in :mod:`room_guard`. A look in the background only asks the system how much is free; the list of the games is
read when a drive is nearly full or somebody wants to see it. Nothing here goes online, and nothing is ever deleted.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, folder_move, hidden_games, play_detect, play_history, room_guard as rg, storage
from .debug_log import dlog_warn
from .library import library_folders, read_last_played
from .rank_engine import played_now
from .save_tools import NoSteam, SaveTools
from .storage import human_size

SETTLE_SECONDS = 10.0           # after an option was changed; a number is typed digit by digit
STALE_SECONDS = 600.0           # so long a list is good enough for somebody who looks again
RETRY = 900.0                   # after a stop or a failure: a phone that keeps asking does not start it over and over
START_SECONDS = 90.0            # the first look after the start; Steam and the library come first
NO_STEAM, FAILED, STOPPED = "nosteam", "failed", "stopped"
ERRORS = {NO_STEAM: "save_no_steam", FAILED: "room_failed"}
NAMES = 4                       # so many games are named in one message


class Stopped(Exception):
    """Somebody pressed "Stop everything"."""


@dataclasses.dataclass(frozen=True)
class View:
    """What was read last. Never changed, so any thread may look at it."""
    places: tuple[rg.Place, ...] = ()
    items: tuple[rg.Item, ...] = ()
    left: Mapping[str, int] = dataclasses.field(default_factory=dict)
    loaded: bool = False        # the games were read
    running: bool = False       # … or are being read
    looked: float = 0.0         # when the games were read
    error: str = ""
    detail: str = ""


@dataclasses.dataclass
class _Answer:
    """What the thread brings back."""
    places: tuple[rg.Place, ...] = ()
    games: Optional[tuple[tuple[rg.Item, ...], dict[str, int]]] = None
    news: tuple[rg.Place, ...] = ()
    notes: Optional[dict[str, float]] = None
    error: str = ""
    detail: str = ""


class RoomDesk:
    """The thread only gets what it needs, everything else belongs to the program's thread."""

    def __init__(self, engine: Any, *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 store: Callable[[list[int]], None] = lambda _ids: None, desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self.log, self.post, self.changed, self.store = engine, log, post, changed, store
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = SaveTools(engine)
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._full = False              # the games are being read, not only the free space
        self._again = False
        self._next = self._rest = 0.0   # when to look again, and until when only by hand
        self._first = True
        self._soon = False
        self._seen: dict[str, Any] = {}
        self.view = View()

    @property
    def options(self) -> dict[str, Any]:
        return rg.options_from(self.engine.settings)

    @property
    def running(self) -> bool:
        """The games are being read because somebody asked for it."""
        return self._thread is not None and self._full

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the notes is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._soon:
            self._soon, self._next = False, now + SETTLE_SECONDS
        if now < self._next:
            return
        o = self.options
        if not o["room_on"]:
            self._first = False                 # switched on later: it looks at once
            self._next = now + 60
            return
        if self._first:
            self._first, self._next = False, now + START_SECONDS
            return
        if self._thread is None and not self._waits:
            self._next = now + o["room_every"] * 60
            self._look(False)

    def options_changed(self) -> None:
        """Other limits may mean another message; the list follows them without a new look."""
        o = self.options
        if o != self._seen:
            if self._seen:
                self._soon = True
                self.changed()
            self._seen = o

    def other_account(self) -> None:
        """Another person is signed in to Steam now: when this one played what says nothing any more."""
        self._stop.set()
        self._thread, self._again, self._next, self._rest = None, False, 0.0, 0.0
        self._show(View())

    def stop(self) -> None:
        """"Stop everything", and quitting."""
        self._again = False
        self._rest = self._clock() + RETRY
        self._stop.set()

    # -- the thread ----------------------------------------------------------------------------------
    def start(self) -> bool:
        """By hand: read everything again."""
        if self.running or self._waits:
            return False
        self._rest = 0.0
        if self._thread is not None:            # only the free space is being asked for; the list comes right after it
            self._again = True
            self._show(dataclasses.replace(self.view, running=True))
            return True
        self._look(True)
        return True

    def wake(self, by_hand: bool = False) -> None:
        """A phone or a window wants to see the list: read it unless it is there and still good. ``by_hand``: somebody has just
        opened the page, so a stop from before does not count any more."""
        now = self._clock()
        if not by_hand and now < self._rest <= now + RETRY:
            return
        if not self.view.loaded or not 0 <= now - self.view.looked <= STALE_SECONDS:
            self.start()

    def reread(self) -> None:
        """A game is gone: what is being read right now may still have it."""
        if self.running:
            self._again = True
        else:
            self.start()

    @property
    def trouble(self) -> str:
        """Why there is no list, for the phone; ``""`` also while it is on its way."""
        view = self.view
        return view.error or (STOPPED if not view.loaded and not view.running and self._clock() < self._rest else "")

    def _work(self, o: dict[str, Any], games: list, seen: Mapping[int, int], stop: threading.Event, full: bool) -> _Answer:
        steam, now = self.tools.steam(), self._clock()
        found = rg.places(library_folders(steam))
        answer = _Answer(found)
        if o["room_on"] and not full:
            news, answer.notes = rg.due(found, rg.load(self._book()), o, now)
            answer.news = tuple(news)
        if not (full or answer.news):
            return answer

        def size_of(path: Path) -> int:
            if stop.is_set():
                raise Stopped
            return storage.folder_size(path)

        account = self.tools.account(steam)
        played = read_last_played(steam / "userdata" / str(account) / "config" / "localconfig.vdf") if account else {}
        if o["room_real"]:
            play_history.flush()                # what was idled a minute ago is not playing either
        history = play_history.load(cfg.DATA_DIR, play_history.account_of(self.engine.settings)) if o["room_real"] else None
        answer.games = rg.read(storage.scan(steam, size_of=size_of), found, games, played, history, play_detect.running_appids(), now, seen if o["room_real"] else {})
        return answer

    @staticmethod
    def _book() -> Path:
        return Path(cfg.DATA_DIR) / rg.FILE_NAME

    def _look(self, full: bool) -> None:
        o, games, stop = self.options, played_now(self.engine), threading.Event()
        diary = getattr(self.engine, "diary", None)
        seen = diary.last_played() if diary is not None else {}
        self._stop = stop

        def body() -> None:
            try:
                answer = self._work(o, games, seen, stop, full)
            except Stopped:
                answer = _Answer()
            except NoSteam:
                answer = _Answer(error=NO_STEAM)
            except Exception as exc:  # noqa: BLE001 - a drive may be pulled out while it is read
                dlog_warn("room", f"{exc.__class__.__name__}: {exc}")
                answer = _Answer(error=FAILED, detail=str(exc))
            self.post(lambda: self._finish(thread, answer, full))

        thread = self._thread = threading.Thread(target=body, name="room-guard", daemon=True)
        self._full = full
        if full:
            self._show(dataclasses.replace(self.view, running=True))
        thread.start()

    def _finish(self, thread: threading.Thread, a: _Answer, full: bool) -> None:
        if self._thread is not thread:
            return                              # something newer has taken over
        self._thread = None
        view = dataclasses.replace(self.view, running=False, places=a.places or self.view.places)
        if a.error:
            self._rest = self._clock() + RETRY
        if full or not a.error:
            view = dataclasses.replace(view, error=a.error, detail=a.detail)
        if a.games is not None:
            view = dataclasses.replace(view, items=a.games[0], left=a.games[1], loaded=True, looked=self._clock())
        self._show(view)
        if a.notes is not None and not self._waits and self.options["room_on"]:     # maybe switched off meanwhile
            self._tell(a.news, a.notes)
        if self._again:
            self._again = False
            self._look(True)

    # -- what is said --------------------------------------------------------------------------------
    def _tell(self, news: tuple[rg.Place, ...], notes: dict[str, float]) -> None:
        now = self._clock()
        try:
            old = rg.load(self._book())
            new = {**notes, **{p.path: now for p in news}}
            if new != old:
                rg.save(self._book(), new)
        except (OSError, RuntimeError, ValueError) as exc:
            dlog_warn("room", f"note: {exc}")
        if not news:
            return
        o, t = self.options, self.engine.t
        title, paths = t("room_title"), {p.path for p in news}
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            text = "\n".join(message(t, p) for p in self.plans(place) if p.place.path in paths)
            if place == hidden_games.TOOLS:
                self.log(f"💽 {title}: " + text.replace("\n", " · "))
                if o["room_desktop"]:
                    self.desktop(title, text)
                continue
            plain = t("room_plain")
            if o["room_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def plans(self, place: str) -> list[rg.Plan]:
        """Every drive with its games, the one with the least room first. Hidden games of this place are not in it. Any thread."""
        view, o, gone, now = self.view, self.options, hidden_games.gone(self.engine.settings, place), self._clock()
        items = [g for g in view.items if g.appid not in gone]
        found = [rg.plan(p, items, view.left.get(p.path, 0), o, now) for p in view.places]
        return sorted(found, key=lambda p: (p.skip, not p.low, p.place.free, p.place.label))

    def backups(self) -> Optional[dict[int, float]]:
        """AppID -> the newest backup of its savegames, None = not read yet."""
        view = self.engine.save_guard.view
        return {r.appid: r.last for r in view.rows} if view.loaded else None

    def keep(self, appids: Iterable[int], on: bool = True) -> None:
        """Never suggest these games, or do it again."""
        never = set(self.options["room_never"])
        self.store(sorted(never | set(appids) if on else never - set(appids)))
        self.options_changed()
        self.changed()

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``room_look`` and ``room_keep``. A game is only ever uninstalled at the PC."""
        t = self.engine.t
        if action == "room_look":
            if not self.start():
                return {"ok": False, "error": t("acc_busy")}
            return {"ok": True, "message": t("room_reading")}
        if action != "room_keep":
            return {"ok": False, "error": "unknown action"}
        appid, on = body.get("appid"), body.get("on")
        known = {g.appid for p in self.plans(hidden_games.PHONE) for g in p.items}
        if not isinstance(appid, int) or isinstance(appid, bool) or appid not in known or not isinstance(on, bool):
            return {"ok": False, "error": "unknown game"}
        self.keep([appid], on)
        return {"ok": True, "message": ""}


def message(t: Any, p: rg.Plan) -> str:
    """``D: has only 12.3 GB left. This could go: Big Game (80.0 GB), Other (45.0 GB).``"""
    out = [t("room_low", drive=p.place.label, free=human_size(p.place.free))]
    if p.picks:
        out.append(t("room_could", names=", ".join(f"{g.name} ({human_size(g.size)})" for g in p.picks[:NAMES]) + (" …" if len(p.picks) > NAMES else "")))
    return " ".join(out)


def plan_text(t: Any, p: rg.Plan) -> str:
    """What the suggestions come to, one line for each drive."""
    drive = t("room_drive", drive=p.place.label.rstrip(":"), free=human_size(p.place.free), total=human_size(p.place.total))
    if not p.need:
        return f"{drive} · {t('room_fine', goal=human_size(p.goal))}"
    out = [drive, t("room_need", need=human_size(p.need), goal=human_size(p.goal))]
    if p.left:
        out.append(t("room_left", size=human_size(p.left)))
    if p.picks:
        out.append(t("room_picks", n=len(p.picks), size=human_size(p.gain)))
    if not p.enough:
        out.append(t("room_short", size=human_size(p.need - p.gain - p.left)))
    return " · ".join(out)


def status_text(t: Any, view: View, plans: list[rg.Plan], o: Mapping[str, Any]) -> str:
    """The lines below the options and in the window."""
    out = []
    if view.running:
        out.append(t("room_reading"))
    elif view.error:
        out.append(t(ERRORS[view.error], detail=view.detail))
    if view.loaded:
        out += [plan_text(t, p) for p in plans if not p.skip]
    elif not view.running and not view.error:
        out.append(t("room_not_read"))
    return "\n".join(out)


def state_text(t: Any, g: rg.Item) -> str:
    return t("room_pick") if g.pick else t("room_keep_" + g.keep) if g.keep else ""
