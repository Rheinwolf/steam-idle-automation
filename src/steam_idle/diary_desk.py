"""Keeps the diary of the games the person plays (v3.4.1): looks every ten seconds what runs, and says what was asked for.

The rules are in :mod:`play_diary`, no window in here. Steam says which game runs (:mod:`play_detect`); what this program
idles, or starts itself in the self-destruct mode, is not playing. Nothing here goes online.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, folder_move, hidden_games, play_detect, play_diary as pd, play_history
from .debug_log import dlog_warn
from .eta import format_eta_duration
from .rank_engine import played_now
from .save_guard_desk import can_watch
from .save_tools import SaveTools

SAVE_SECONDS = 300.0            # a crash costs no more than this
ASLEEP_SECONDS = 60.0           # no look for so long: the computer slept, or the program hung
SHOW_SECONDS = 60.0             # a running game moves the numbers once a minute
STALE_SECONDS = 600.0           # so long the hours of the library are good enough
RETRY = 60.0                    # after a failure
ACCOUNT_SECONDS = 60.0          # whose diary this is may only become known later
NAMES = 5                       # so many games are named in one message
RECENT = 8 * pd.DAY             # enough for the break and the daily limit


@dataclasses.dataclass(frozen=True)
class View:
    """What was noted. Never changed, so any thread may look at it."""
    runs: tuple[pd.Run, ...] = ()
    names: Mapping[int, str] = dataclasses.field(default_factory=dict)
    since: int = 0
    playing: tuple[tuple[int, int], ...] = ()       # (appid, since) of what runs now
    library: tuple[pd.Owned, ...] = ()
    idle_since: float = 0.0     # idling before that was never noted
    loaded: bool = False        # the hours of the library were read
    running: bool = False
    looked: float = 0.0
    failed: bool = False


class DiaryDesk:
    """Belongs to the program's thread; only the hours of the library are read on another one."""

    def __init__(self, engine: Any, playing: Callable[[], Iterable[int]], *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None, out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self._playing, self.log, self.post, self.changed = engine, playing, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = SaveTools(engine)
        self._doc: Optional[dict] = None            # the file as it is in memory
        self._account = ""
        self._open: dict[int, int] = {}             # what runs now -> when that began
        self._last = 0.0                            # the look before this one
        self._next = self._saved = self._shown = self._asked = self._rest = 0.0
        self._dirty = False
        self._break: tuple[int, int] = (0, 0)       # (since, minutes) that a break was asked for
        self._thread: Optional[threading.Thread] = None
        self._seen: dict[str, Any] = {}
        self.view = View()

    @property
    def options(self) -> dict[str, Any]:
        return pd.options_from(self.engine.settings)

    @property
    def running(self) -> bool:
        return self._thread is not None

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the diary is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / pd.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next or self._waits:
            return
        self._next = now + play_detect.CHECK_SECONDS
        o, wall = self.options, self._clock()
        self._read()
        if now - self._asked >= ACCOUNT_SECONDS or now < self._asked:
            self._asked = now
            self._whose()
        if self.view.failed and not self.view.loaded and self.engine.games:
            self.wake()                             # somebody asked before the library was there
        if not o["diary_on"]:
            self._end_all(o)
            return
        mine = self._mine()
        if not mine["since"] and can_watch():
            mine["since"], self._dirty = int(wall), True
            self._publish()
        before = set(self._open)
        self._note(set(self._playing()) - set(o["diary_never"]) if can_watch() else set(), wall)
        moved = before != set(self._open)
        if self._dirty and (moved or now - self._saved >= SAVE_SECONDS):
            self._save(o)
            self._saved = now
            self._publish()                         # maybe without what has become too old
        if moved or self._open and now - self._shown >= SHOW_SECONDS:
            self._shown = now
            self._publish()
        if self._open:
            self._remind(o, wall)
        self._report(o, wall)

    def _note(self, playing: set[int], wall: float) -> None:
        runs, names = self._mine()["runs"], self._doc["names"]                      # type: ignore[index]
        if self._last and not 0 <= wall - self._last <= ASLEEP_SECONDS:
            self._open = {}                         # nobody knows what happened in between
        self._last = wall
        self._open = {a: self._open.get(a, int(wall)) for a in sorted(playing)}
        name = self.tools.namer() if any(str(a) not in names for a in self._open) else None
        for appid, start in self._open.items():
            if int(wall) > start:
                runs[f"{start}-{appid}"] = int(wall)
                self._dirty = True
            if name is not None and str(appid) not in names and (text := name(appid)) != f"App {appid}":
                names[str(appid)] = text            # it stays known when it leaves the library

    def _end_all(self, o: Mapping[str, Any]) -> None:
        if self._open:
            self._open = {}
            self._publish()
        if self._dirty:
            self._save(o)
            self._publish()

    def options_changed(self) -> None:
        o = self.options
        if o != self._seen:
            if self._seen:
                if o["diary_keep"] != self._seen["diary_keep"]:
                    self._dirty = True
                self._next = 0.0
                self.changed()                      # what counts as a session is decided when it is shown
            self._seen = o

    def other_account(self) -> None:
        """Another person is signed in to Steam now, with a diary of their own."""
        if self._doc is not None and self._dirty and not folder_move.MOVING.is_set():
            self._save(self.options)
        self._doc, self._account, self._open, self._thread, self._next, self._break, self._rest = None, "", {}, None, 0.0, (0, 0), 0.0
        self._show(View())

    def close(self) -> None:
        """Quitting."""
        self._thread = None
        if self._doc is not None and self._dirty and not folder_move.MOVING.is_set():
            self._save(self.options)

    # -- the file ------------------------------------------------------------------------------------
    def _read(self) -> None:
        if self._doc is None:
            self._doc = pd.load(self._path())
            self._account = play_history.account_of(self.engine.settings) or play_history.UNKNOWN
            self._publish()

    def _whose(self) -> None:
        """The SteamID may only become known after the start: what was noted without it belongs to this person."""
        now = play_history.account_of(self.engine.settings)
        if not now or now == self._account:
            return                                  # Steam not being there for a moment changes nothing
        if self._account != play_history.UNKNOWN:
            self.other_account()
            self._read()
            return
        old = self._mine()
        self._account = now
        new = self._mine()
        for key, end in old["runs"].items():
            if end:
                new["runs"][key], old["runs"][key] = max(end, new["runs"].get(key, end)), 0      # 0: it does not come back from the disk
        if old["since"]:
            new["since"] = min(new["since"] or old["since"], old["since"])
        for key, value in old["told"].items():
            new["told"][key] = max(value, new["told"].get(key, ""))
        self._dirty = True
        self._publish()

    def _mine(self) -> dict:
        assert self._doc is not None
        return self._doc["accounts"].setdefault(self._account, {"since": 0, "runs": {}, "told": {}})

    def _save(self, o: Mapping[str, Any]) -> None:
        assert self._doc is not None
        try:
            self._doc, self._dirty = pd.save(self._path(), self._doc, o["diary_keep"], self._clock()), False
        except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and is tried again
            dlog_warn("diary", f"save: {exc}")

    def _publish(self) -> None:
        mine = self._mine()
        runs = tuple((key[1], key[0], end) for k, end in mine["runs"].items() if (key := pd.parse(k)) is not None and end > key[0])
        self._show(dataclasses.replace(self.view, runs=runs, names={int(k): v for k, v in self._doc["names"].items()},       # type: ignore[index]
                                       since=mine["since"], playing=tuple(sorted(self._open.items(), key=lambda x: x[1]))))

    def forget(self, keys: Iterable[str]) -> None:
        """The person takes sessions out of the diary. A game that runs right now is noted from here on."""
        self._read()
        runs = self._mine()["runs"]
        for key in keys:
            if key in runs:
                runs[key], self._dirty = 0, True
                start, appid = pd.parse(key)        # type: ignore[misc]
                if self._open.get(appid) == start:
                    self._open[appid] = max(int(self._clock()), start + 1)
        if self._dirty and not self._waits:
            self._save(self.options)
        self._publish()

    # -- the hours of the library --------------------------------------------------------------------
    def wake(self) -> None:
        """Somebody looks at the diary."""
        if not self._waits:
            self._read()
        now = self._clock()
        if now < self._rest <= now + RETRY:
            return                                  # it has just failed, and a phone asks every other second
        if not self.view.loaded or not 0 <= now - self.view.looked <= STALE_SECONDS:
            self.start()

    def start(self) -> bool:
        games = played_now(self.engine)
        if self._thread is not None or self._waits:
            return False
        if not games:                               # nothing to read yet: a phone need not ask again every other second
            self._show(dataclasses.replace(self.view, failed=not self.view.loaded))
            return False
        account = play_history.account_of(self.engine.settings)

        def body() -> None:
            try:
                play_history.flush()
                history = play_history.load(cfg.DATA_DIR, account)
                answer = {"library": pd.owned(games, history), "loaded": True, "failed": False,
                          "idle_since": min(filter(None, (history.since, history.log_from)), default=0.0)}
            except Exception as exc:  # noqa: BLE001 - the page then shows what it has
                dlog_warn("diary", f"{exc.__class__.__name__}: {exc}")
                answer = {"failed": True}
            self.post(lambda: self._finish(thread, answer))

        thread = self._thread = threading.Thread(target=body, name="play-diary", daemon=True)
        self._show(dataclasses.replace(self.view, running=True))
        thread.start()
        return True

    def _finish(self, thread: threading.Thread, answer: dict[str, Any]) -> None:
        if self._thread is thread:
            self._thread, now = None, self._clock()
            if answer["failed"]:
                self._rest = now + RETRY
            else:
                answer["looked"] = now
            self._show(dataclasses.replace(self.view, running=False, **answer))

    # -- what is said --------------------------------------------------------------------------------
    def _recent(self, wall: float) -> list[pd.Run]:
        return [(key[1], key[0], end) for k, end in self._mine()["runs"].items() if end > wall - RECENT and (key := pd.parse(k)) is not None]

    def _remind(self, o: Mapping[str, Any], wall: float) -> None:
        if not o["diary_break"] and not o["diary_limit"]:
            return
        t, runs = self.engine.t, self._recent(wall)
        if o["diary_break"]:
            since, seconds = pd.stretch(runs, o, wall)
            minutes, (told_since, told) = seconds // 60, self._break
            again = told_since == since and (not o["diary_break_again"] or minutes < told + o["diary_break_again"])
            if since and minutes >= o["diary_break"] and not again:
                self._break = (since, minutes)
                self._tell(t("diary_break_text", time=format_eta_duration(t, seconds)))
        if o["diary_limit"]:
            today, told = pd.day_of(wall, o["diary_day"]).isoformat(), self._mine()["told"]
            if told.get("limit") != today:
                seconds = pd.summary(pd.sessions(runs, {**o, "diary_min": 0}), "today", o, wall).seconds
                if seconds >= o["diary_limit"] * 60:
                    told["limit"], self._dirty = today, True
                    self._save(o)
                    self._tell(t("diary_limit_text", time=format_eta_duration(t, seconds)))

    def _report(self, o: Mapping[str, Any], wall: float) -> None:
        kind = o["diary_report"]
        if kind == pd.NONE or time.localtime(wall).tm_hour < o["diary_hour"]:
            return
        first, end = pd.report_span(kind, o, wall)
        told = self._mine()["told"]
        if told.get(kind, "") >= end.isoformat():
            return
        told[kind], self._dirty = end.isoformat(), True
        self._save(o)
        hour = o["diary_day"]
        texts = {}
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            found = self.sessions(place, o)
            sums = pd.between(found, pd.day_start(first, hour), pd.day_start(end, hour), hour)
            texts[place] = report_text(self.engine.t, kind, sums, self.name) if sums.seconds else ""
        if any(texts.values()):
            self._tell(texts[hidden_games.TOOLS], texts[hidden_games.PHONE], self.engine.t("diary_plain"))

    def _tell(self, text: str, away: Optional[str] = None, plain: str = "") -> None:
        """``away``: what leaves this PC, if that is not the same."""
        o, title = self.options, self.engine.t("diary_title")
        away = text if away is None else away
        if text:
            self.log(f"📔 {title}: " + text.replace("\n", " · "))
            if o["diary_desktop"]:
                self.desktop(title, text)
        if away:
            if o["diary_phone"]:
                self.phone(title, away, plain or away)
            self.out(title, away, plain or away)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def name(self, appid: int) -> str:
        return self.view.names.get(appid) or self.tools.namer()(appid)

    def sessions(self, place: str, o: Optional[Mapping[str, Any]] = None) -> list[pd.Session]:
        """Without the hidden games of this place. Any thread."""
        return pd.sessions(self.view.runs, o or self.options, hidden_games.gone(self.engine.settings, place))

    def last_played(self) -> dict[int, int]:
        """AppID -> when it was closed last, hidden games and those left out of the diary too: nobody sees this, it only counts."""
        out: dict[int, int] = {}
        for s in pd.sessions(self.view.runs, {**self.options, "diary_never": []}):
            out[s.appid] = max(out.get(s.appid, 0), s.end)
        return out

    def summary(self, period: str, place: str) -> pd.Summary:
        view, o = self.view, self.options
        return pd.summary(self.sessions(place, o), period, o, self._clock(), view.since)

    def library(self, place: str) -> list[pd.Owned]:
        gone = hidden_games.gone(self.engine.settings, place)
        return [g for g in self.view.library if g.appid not in gone]

    def playing(self, place: str) -> list[tuple[int, int]]:
        gone = {*hidden_games.gone(self.engine.settings, place), *self.options["diary_never"]}
        return [(a, since) for a, since in self.view.playing if a not in gone]

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``diary_look``, the hours of the library anew. It cannot delete anything."""
        if action != "diary_look":
            return {"ok": False, "error": "unknown action"}
        if not self.engine.games:
            self.start()
            return {"ok": False, "error": self.engine.t("diary_failed")}
        if not self.start():
            return {"ok": False, "error": self.engine.t("acc_busy")}
        return {"ok": True, "message": ""}


def report_text(t: Any, kind: str, s: pd.Summary, name: Callable[[int], str]) -> str:
    """``Last week: 9 h 12 min on 5 days. Hades (6 h 2 min), Portal 2 (3 h 10 min)``"""
    games = ", ".join(f"{name(g.appid)} ({format_eta_duration(t, g.seconds)})" for g in s.games[:NAMES]) + (" …" if len(s.games) > NAMES else "")
    return t("diary_report_text_" + kind, time=format_eta_duration(t, s.seconds), days=len(s.days)) + "\n" + games


def sum_text(t: Any, s: pd.Summary, period: str) -> str:
    """The numbers of one period in one line."""
    if not s.seconds:
        return t("diary_empty")
    out = [t("diary_sum", time=format_eta_duration(t, s.seconds)), t("diary_sum_days", n=len(s.days)) if period != "today" else "",
           t("diary_sum_longest", time=format_eta_duration(t, s.longest))]
    if s.before is not None:
        out.append(t("diary_sum_before", time=format_eta_duration(t, s.before) if s.before else "0"))
    return " · ".join(filter(None, out))


def library_text(t: Any, games: Iterable[pd.Owned], idle_since: float) -> str:
    """How much of Steam's hours was idled."""
    games = list(games)
    total, idled = sum(g.total for g in games), sum(g.idled for g in games)
    if not total:
        return ""
    text = t("diary_library", total=hours(t, total), idled=hours(t, idled), own=hours(t, total - idled))
    return text + (" " + t("diary_library_since", date=time.strftime("%Y-%m-%d", time.localtime(idle_since))) if idle_since else "")


def hours(t: Any, minutes: float) -> str:
    from .i18n import decimal_comma
    text = f"{minutes / 60:.1f}"
    return text.replace(".", ",") if decimal_comma(t.language) else text


def status_text(t: Any, desk: DiaryDesk, place: str = hidden_games.TOOLS) -> str:
    """The lines below the options and in the window."""
    view, out = desk.view, []
    if not desk.options["diary_on"]:
        out.append(t("diary_off"))
    elif not can_watch():
        out.append(t("diary_no_watch"))
    now = desk._clock()
    out += [t("diary_now", name=desk.name(a), at=time.strftime("%H:%M", time.localtime(since)), time=format_eta_duration(t, now - since)) for a, since in desk.playing(place)]
    if view.since:
        out.append(t("diary_since", date=time.strftime("%Y-%m-%d", time.localtime(view.since))))
    return "\n".join(out)
