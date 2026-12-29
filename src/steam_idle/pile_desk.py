"""Works out the pile of shame (v3.4.4) on a thread of its own, and says what was asked for – no window in here.

The rules are in :mod:`shame_pile`. Nothing is asked at Steam for this: the library is there already, and "last played" stands
on this PC. Only the playthrough times may come from IGDB, with the person's own key (:mod:`beat_times`).
"""
from __future__ import annotations

import dataclasses
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import beat_times, config as cfg, folder_move, hidden_games, play_diary, play_history, shame_pile as sp
from .debug_log import dlog_warn
from .diary_desk import hours
from .eta import format_eta_duration
from .library import read_last_played
from .rank_engine import played_now
from .save_tools import NoSteam, SaveTools

CHECK_SECONDS = 60.0
START_SECONDS = 120.0           # Steam and the library come first
LOOK_SECONDS = 6 * 3600.0       # in the background
STALE_SECONDS = 600.0           # so long a list is good enough for somebody who looks again
RETRY = 60.0                    # after a failure
NAMES = 5                       # so many games are named in one message


@dataclasses.dataclass(frozen=True)
class View:
    """What was read last. Never changed, so any thread may look at it; the options judge it when it is shown."""
    facts: tuple[sp.Fact, ...] = ()
    times: Mapping[int, beat_times.BeatTime] = dataclasses.field(default_factory=dict)
    own: Mapping[int, float] = dataclasses.field(default_factory=dict)
    marks: Mapping[int, str] = dataclasses.field(default_factory=dict)
    days: Mapping[str, list[int]] = dataclasses.field(default_factory=dict)
    loaded: bool = False
    running: bool = False
    looked: float = 0.0
    failed: bool = False
    beat_error: str = ""


class PileDesk:
    """Belongs to the program's thread; the thread only gets what it needs."""

    def __init__(self, engine: Any, *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None, phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None, blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self.log, self.post, self.changed = engine, log, post, changed
        self.desktop, self.phone, self.out, self.blocked, self._clock = desktop, phone, out, blocked, clock
        self.tools = SaveTools(engine)
        self._doc: Optional[dict] = None
        self._account = play_history.UNKNOWN
        self._dirty = False         # a note is only in memory: the file was in use, the disk full, or the folder on its way
        self._thread: Optional[threading.Thread] = None
        self._next = self._rest = 0.0
        self._first = True
        self._seen = self._now()    # the options as they were last
        self._redo = False          # something has changed while the thread was reading
        self.view = View()

    @property
    def options(self) -> dict[str, Any]:
        return sp.options_from(self.engine.settings)

    def _now(self) -> tuple[Any, ...]:
        """Which games IGDB is asked about, and all options."""
        s, o = self.engine.settings, self.options
        asks = o["pile_igdb"] and beat_times.has_key(s) and tuple(o[k] for k in ("pile_free", "pile_family", "pile_never"))
        return asks, o, beat_times.options_from(s)

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the notes is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / sp.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next or self._waits:
            return
        self._next = now + CHECK_SECONDS
        if self._first:
            self._first, self._next = False, now + START_SECONDS
            return
        if self._dirty:
            self._save()
        o, wall = self.options, self._clock()
        if self.view.failed and not self.view.loaded and self.engine.games:
            self.wake()                             # somebody asked before the library was there
        if not o["pile_on"]:
            return
        if not self.view.loaded or not 0 <= wall - self.view.looked < LOOK_SECONDS:
            if self.engine.games and not self._resting(wall):
                self.start()
            return
        self._report(o, wall)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if self._account != play_history.UNKNOWN and (play_history.account_of(self.engine.settings) or self._account) != self._account:
            self.other_account()
        if before != self._seen:
            self.changed()                          # the list follows at once
            if self._seen[0] and self._seen[0] != before[0] and self.view.loaded:
                self.start(True)                    # other games are in it now, and nobody has asked for their times yet

    def other_account(self) -> None:
        """Another person is signed in to Steam now, with a pile of their own."""
        self._last_chance()
        self._doc, self._account, self._thread, self._next, self._rest = None, play_history.UNKNOWN, None, 0.0, 0.0
        self._redo = False
        self._show(View())

    def close(self) -> None:
        """Quitting. Every note is written at once; what could not be written gets its last chance."""
        self._thread = None
        self._last_chance()

    def _last_chance(self) -> None:
        if self._dirty and self._doc is not None and not folder_move.MOVING.is_set():
            self._save()
        self._dirty = False

    # -- the file ------------------------------------------------------------------------------------
    def _mine(self) -> dict:
        """The notes of this person. The SteamID may only become known after the start."""
        now = play_history.account_of(self.engine.settings) or self._account
        if self._doc is None or now != self._account:
            if self._account not in (now, play_history.UNKNOWN):
                self.other_account()
            self._doc = sp.adopt(self._doc or sp.load(self._path()), now)
            self._account = now
        return self._doc["accounts"].setdefault(now, sp.empty())

    def _save(self) -> None:
        assert self._doc is not None
        try:
            self._doc, self._dirty = sp.save(self._path(), self._doc, self._account), False
        except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and is tried again
            self._dirty = True
            dlog_warn("pile", f"save: {exc}")

    def _notes(self) -> dict[str, Any]:
        mine = self._mine()
        return {"marks": {int(a): state for a, (state, _at) in mine["marks"].items() if state}, "days": dict(mine["days"])}

    def mark(self, appids: Iterable[int], state: str) -> None:
        """The person says what a game is; ``""`` = work it out again."""
        mine, now = self._mine(), self._clock()
        marks, at, day = mine["marks"], int(now), sp.today(now).isoformat()
        for appid in appids:
            old = marks.get(str(appid), [sp.AUTO, 0])
            if old[0] != state:
                marks[str(appid)] = [state, max(at, old[1] + 1)]        # also when the clock was put back
        if self.view.loaded and day in mine["days"]:            # the chart ends with the same number as the line above it
            o = self.options
            mine["days"][day] = sp.note(sp.sums(self._judge(dataclasses.replace(self.view, **self._notes()), o), o))
        self._dirty = True
        if not self._waits:
            self._save()
        self._show(dataclasses.replace(self.view, **self._notes()))

    # -- the thread ----------------------------------------------------------------------------------
    def _resting(self, now: float) -> bool:
        return now < self._rest <= now + RETRY

    def wake(self) -> None:
        """Somebody looks at the pile."""
        now = self._clock()
        if not self._resting(now) and (not self.view.loaded or not 0 <= now - self.view.looked <= STALE_SECONDS):
            self.start()

    def start(self, again: bool = False) -> bool:
        """``again``: something has changed, so a look that is under way comes too early for it and is followed by another one."""
        if self._thread is not None:
            self._redo = self._redo or again
            return False
        if self._waits:
            return False
        games = played_now(self.engine)
        if not games:                               # nothing to read yet; the next tick looks again
            self._show(dataclasses.replace(self.view, failed=not self.view.loaded))
            return False
        self._mine()
        o, settings, account = self.options, dataclasses.replace(self.engine.settings), self._account
        diary = getattr(self.engine, "diary", None)
        seen = diary.last_played() if diary is not None else {}

        def body() -> None:
            try:
                answer = self._work(o, settings, account, games, seen)
            except Exception as exc:  # noqa: BLE001 - the page then shows what it has
                dlog_warn("pile", f"{exc.__class__.__name__}: {exc}")
                answer = {"failed": True}
            self.post(lambda: self._finish(thread, answer, account))

        thread = self._thread = threading.Thread(target=body, name="shame-pile", daemon=True)
        self._show(dataclasses.replace(self.view, running=True))
        thread.start()
        return True

    def _played(self) -> dict[int, int]:
        """When Steam says a game was played last. Without Steam on this PC nobody knows, the hours are there all the same."""
        try:
            steam = self.tools.steam()
        except NoSteam:
            return {}
        account = self.tools.account(steam)
        return read_last_played(steam / "userdata" / str(account) / "config" / "localconfig.vdf") if account else {}

    def _work(self, o: Mapping[str, Any], settings: Any, account: str, games: list, seen: Mapping[int, int]) -> dict[str, Any]:
        play_history.flush()                        # what was idled a minute ago is not playing either
        found = sp.facts(games, self._played(), seen, play_history.load(cfg.DATA_DIR, account), self._clock())
        ids = [f.appid for f in found if sp.counts(f, o)]
        error = ""
        if o["pile_igdb"] and beat_times.has_key(settings):
            answer = beat_times.refresh(ids, cfg.CACHE_DIR, cfg.DATA_DIR, settings, show=False)     # asks only for what is not stored
            times, own, error = answer.times, answer.own, answer.error
        else:
            times, own = beat_times.load_cache(cfg.CACHE_DIR / beat_times.CACHE_FILE_NAME), beat_times.load_own(cfg.DATA_DIR / beat_times.OWN_FILE_NAME)
        return {"facts": found, "times": times, "own": own, "beat_error": error, "loaded": True, "failed": False}

    def _finish(self, thread: threading.Thread, answer: dict[str, Any], account: str) -> None:
        if self._thread is not thread:
            return                                  # another account, or quitting
        self._thread, now, again = None, self._clock(), self._redo
        self._redo = False
        mine = self._mine()
        if self._account != account:                # these hours are not of the person whose notes these are
            self._show(dataclasses.replace(self.view, running=False))
            self.start()
            return
        if answer["failed"]:
            self._rest = now + RETRY
            self._show(dataclasses.replace(self.view, running=False, failed=True))
            return
        view = dataclasses.replace(self.view, running=False, looked=now, **answer, **self._notes())
        o = self.options
        if not self._waits and o["pile_on"]:
            rows = self._judge(view, o)
            news, done = sp.news(rows, mine["done"], now)
            fresh = {"days": {**mine["days"], sp.today(now).isoformat(): sp.note(sp.sums(rows, o))}, "done": done}
            if any(mine[k] != v for k, v in fresh.items()):
                mine.update(fresh)
                self._save()
                view = dataclasses.replace(view, **self._notes())
            self._show(view)
            if o["pile_cheer"] and news:
                self._cheer(news)
        else:
            self._show(view)
        if again:
            self.start()

    # -- what is said --------------------------------------------------------------------------------
    def _cheer(self, news: list[sp.Row]) -> None:
        t, texts = self.engine.t, []
        for place in (hidden_games.TOOLS, hidden_games.PHONE):
            gone = hidden_games.gone(self.engine.settings, place)
            here = [r for r in news if r.appid not in gone]
            texts.append(t("pile_cheer_text", names=", ".join(f"{r.name} ({hours(t, r.fact.minutes)} h)" for r in here[:NAMES]) + (" …" if len(here) > NAMES else "")) if here else "")
        self._tell(*texts)

    def _report(self, o: Mapping[str, Any], wall: float) -> None:
        kind = o["pile_report"]
        if kind == play_diary.NONE or time.localtime(wall).tm_hour < o["pile_hour"]:
            return
        end = play_diary.report_span(kind, {"diary_day": 0}, wall)[1].isoformat()
        told = self._mine()["told"]
        if told.get(kind, "") >= end:
            return
        told[kind] = end
        self._save()
        self._tell(*(self.report(place) for place in (hidden_games.TOOLS, hidden_games.PHONE)))

    def report(self, place: str) -> str:
        """The numbers, and what to finish next."""
        t, rows = self.engine.t, self.rows(place)
        first = self.queue(rows)[:NAMES]
        text = sum_text(t, self, rows)
        return "\n".join([text, t("pile_report_next", names=", ".join(f"{r.name}{f' ({left_text(t, r)} h)' if r.left > 0 else ''}" for r in first))]) if first else text

    def _tell(self, text: str, away: str) -> None:
        """``away``: what leaves this PC."""
        o, t = self.options, self.engine.t
        title, plain = t("pile_title"), t("pile_plain")
        if text:
            self.log(f"📚 {title}: " + text.replace("\n", " · "))
            if o["pile_desktop"]:
                self.desktop(title, text)
        if away:
            if o["pile_phone"]:
                self.phone(title, away, plain)
            self.out(title, away, plain)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self, view: View) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def _judge(self, view: View, o: Mapping[str, Any]) -> list[sp.Row]:
        beat, now = sp.beat_options(self.engine.settings, o), self._clock()
        return [sp.judge(f, view.times, view.own, view.marks, beat, o, now) for f in view.facts if sp.counts(f, o)]

    def rows(self, place: str) -> list[sp.Row]:
        """Every game that counts, without the hidden ones of this place. Any thread."""
        gone = hidden_games.gone(self.engine.settings, place)
        return sorted((r for r in self._judge(self.view, self.options) if r.appid not in gone), key=lambda r: r.name.casefold())

    def queue(self, rows: Iterable[sp.Row]) -> list[sp.Row]:
        return sp.queue(rows, self.options, self._clock())

    def pace(self) -> sp.Pace:
        """How much is played in a week. Only a sum, so hidden games count."""
        o, view, diary, now = self.options, self.view, getattr(self.engine, "diary", None), self._clock()
        notes = diary.view if diary is not None and diary.options["diary_on"] else None
        found = play_history.merge_spans(x for s in play_diary.sessions(notes.runs, {**diary.options, "diary_never": []}) for x in s.spans) if notes is not None else []
        return sp.pace(o, found, notes.since if notes is not None else 0, sum(f.recent for f in view.facts), now)

    def trend(self) -> Optional[tuple[Any, int]]:
        return sp.trend(self.view.days, self.options, sp.today(self._clock()))

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``pile_look``, and ``pile_mark`` for one game that it can see."""
        t = self.engine.t
        if action == "pile_look":
            if not self.engine.games:
                self.start()
                return {"ok": False, "error": t("diary_failed")}
            if self._thread is not None or self.start():
                return {"ok": True, "message": ""}      # it is under way, whoever began it
            return {"ok": False, "error": t("acc_busy")}
        if action != "pile_mark":
            return {"ok": False, "error": "unknown action"}
        appid, state = body.get("appid"), body.get("state")
        if not isinstance(appid, int) or isinstance(appid, bool) or all(r.appid != appid for r in self.rows(hidden_games.PHONE)):
            return {"ok": False, "error": "unknown game"}
        if not isinstance(state, str) or state not in (sp.AUTO, *sp.MARKS):
            return {"ok": False, "error": "unknown state"}
        self.mark([appid], state)
        return {"ok": True, "message": ""}


def left_text(t: Any, r: sp.Row) -> str:
    """In hours: a game of 40 hours is not over after one day and 16 hours."""
    return f"{'~' if r.guess else ''}{hours(t, r.left)}" if r.left >= 0 else ""


def sum_text(t: Any, desk: PileDesk, rows: list[sp.Row]) -> str:
    """The pile in one line: how high, how long, and when it is gone at this pace."""
    s = sp.sums(rows, desk.options)
    if not s.pile:
        return t("pile_empty")
    out = [t("pile_sum", n=s.pile, time=f"{hours(t, s.left)} h" if s.left else "?")]
    if s.unknown:
        out.append(t("pile_unknown", n=s.unknown))
    if s.left:
        pace = desk.pace()
        until = sp.finish(s.left, pace)
        out.append(t("pile_pace_text", hours=hours(t, pace.minutes), time=format_eta_duration(t, until)) if until is not None else t("pile_pace_none"))
    if (trend := desk.trend()) is not None:
        out.append(t("pile_trend", date=trend[0].isoformat(), n=f"{trend[1]:+d}" if trend[1] else "±0"))
    return " · ".join(out)


def state_text(t: Any, r: sp.Row) -> str:
    return t("pile_state_" + r.state) + (" ✋" if r.by_hand else "")


def count_text(t: Any, rows: list[sp.Row], o: Mapping[str, Any]) -> str:
    """``Never touched: 120 · Left lying: 30 · …``, and how much of the library is finished."""
    s = sp.sums(rows, o)
    return " · ".join([*(f"{t('pile_state_' + x)}: {s.states[x]}" for x in sp.STATES if s.states[x]), t("pile_share", n=s.share)]) if rows else ""


def last_text(t: Any, r: sp.Row) -> str:
    """When the game was really played last."""
    f = r.fact
    if f.last:
        return time.strftime("%Y-%m-%d", time.localtime(f.last))
    return t("room_date_lately") if f.lately else t("room_date_idled") if f.hidden and f.minutes else t("room_date_none") if not f.minutes else "?"


def status_text(t: Any, desk: PileDesk) -> str:
    """What is going on, or what is missing."""
    view = desk.view
    if view.running:
        return t("pile_reading")
    if not view.loaded:
        return t("diary_failed") if view.failed else t("pile_not_read")
    if view.beat_error:
        return t("beat_err_" + view.beat_error)
    rows = [r for r in desk.rows(hidden_games.TOOLS) if sp.on_pile(r, desk.options)]
    return t("pile_no_times") if rows and all(r.need == 0 for r in rows) else ""
