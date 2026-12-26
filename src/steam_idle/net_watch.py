"""Internet outage (v4.8.9): what ran meanwhile, and whether it arrived at Steam afterwards.

Games keep running without the internet and Steam's client keeps achievements on the disk. Whether Steam's
server really counts the time is not documented, so nothing is taken for granted here: it is measured.

:class:`Meter` compares, per game, the minutes it ran here with the minutes Steam's server knows. Steam
reports late and in steps, so the gap between the two swings between "just reported" (small) and "about to
report" (large). Only the gap right after a report means something. When it is larger after an outage than
before, and by about the length of the outage, that time never arrived.

:class:`Report` is one outage with its check list. Plain logic without threads, files or Steam.
"""
from __future__ import annotations

import math
import threading
from collections import deque
from dataclasses import asdict, dataclass, field
from typing import Any, Iterable, Mapping, Optional

SWITCHES = {
    "net_watch": True,
    "net_compare": True,            # compare with Steam afterwards
    "net_catch_up": True,           # run or unlock again what did not arrive
    "net_note_back": True,          # tell when the internet is back
    "net_note_result": True,        # tell what the comparison found
    "net_board": True,              # the phone app shows the board once
    "net_desktop": True,
    "net_phone": True,
}
LIMITS = {                          # default, lowest, highest
    "net_check_minutes": (1, 1, 60),
    "net_compare_minutes": (120, 30, 720),      # so long Steam may take to report
    "net_min_minutes": (2, 0, 120),             # shorter outages stay in the log
}

OFFLINE, CHECKING, DONE = "offline", "checking", "done"
ARRIVED, WAITING, MISSING, UNSURE, SHORT = "arrived", "waiting", "missing", "unsure", "short"
GOOD, PARTLY = "good", "partly"         # verdict of a report, next to UNSURE

GAP_SECONDS = 120.0                 # a longer hole between two ticks: the PC slept, nothing ran
KEEP_SECONDS = 6 * 3600.0           # so long a report of Steam says something about the gap
SHORT_MINUTES = 5.0                 # shorter than this cannot be told apart from Steam's own steps
MOVES = 2                           # so often Steam has to report before missing time is called missing
MAX_NAMES = 5


def options_from(source: Any) -> dict[str, Any]:
    """All ``net_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    return out


# -- what Steam's server said last ------------------------------------------------------------------
_lock = threading.Lock()
_answers: "deque[tuple[str, dict[int, int]]]" = deque(maxlen=8)


def note_minutes(steam_id: str, minutes: Mapping[int, int]) -> None:
    """Every answer of the Web API with the hours of an account lands here, whoever asked (any thread)."""
    with _lock:
        _answers.append((str(steam_id).strip(), dict(minutes)))


def take_minutes() -> list[tuple[str, dict[int, int]]]:
    with _lock:
        out = list(_answers)
        _answers.clear()
    return out


class Meter:
    """How far Steam's number is behind the running time here, per game.

    Right after a report of Steam that gap is always the same number ``c``. Nobody sees the report itself, only
    that the number has risen between two answers, so ``c`` lies between the gap that number had at the answer
    before and the one it has now. Several reports narrow it down."""

    def __init__(self) -> None:
        self.ran: dict[int, float] = {}         # seconds since the program watches
        self.steam: dict[int, int] = {}
        self.at: dict[int, float] = {}          # seconds it had run at Steam's last answer
        self.rises: dict[int, "deque[tuple[float, float, float]]"] = {}     # unix time, c at least, c at most

    def tick(self, running: Iterable[int], seconds: float) -> None:
        if 0 < seconds <= GAP_SECONDS:
            for appid in running:
                self.ran[appid] = self.ran.get(appid, 0.0) + seconds

    def answer(self, steam: Mapping[int, int], now: float) -> None:
        """``now``: unix time."""
        for appid, seconds in self.ran.items():
            if appid not in steam:
                continue
            value, last = int(steam[appid]), self.steam.get(appid)
            if last is not None and value > last:
                row = self.rises.setdefault(appid, deque())
                row.append((now, self.at.get(appid, 0.0) / 60 - value, seconds / 60 - value))
                while row and now - row[0][0] > KEEP_SECONDS:
                    row.popleft()
            self.steam[appid], self.at[appid] = value, seconds

    def span(self, appid: int, since: float = 0.0) -> Optional[tuple[float, float, int]]:
        """``c`` at least, at most, and from how many reports; ``None`` until Steam has reported once."""
        row = [r for r in self.rises.get(appid, ()) if r[0] >= since]
        if not row:
            return None
        high = min(r[2] for r in row)
        return min(max(r[1] for r in row), high), high, len(row)

    # Only while a report is open: a restart of the program must not lose the thread.
    def state(self, appids: Iterable[int]) -> dict[str, dict[int, float]]:
        wanted = set(appids)
        return {key: {a: v for a, v in getattr(self, key).items() if a in wanted} for key in ("ran", "steam", "at")}

    def load(self, data: Any) -> None:
        try:
            ran, at = ({int(a): max(0.0, float(v)) for a, v in data[key].items()} for key in ("ran", "at"))
            steam = {int(a): int(v) for a, v in data["steam"].items()}
        except (TypeError, ValueError, KeyError, AttributeError, OverflowError):
            return
        self.ran, self.steam, self.at = ran, steam, at


@dataclass
class GameLine:
    name: str = ""
    seconds: float = 0.0            # ran without the internet
    before: Optional[tuple[float, float]] = None    # Meter.span before the outage
    after: Optional[tuple[float, float]] = None     # ... and since
    moves: int = 0                  # how often Steam reported since
    state: str = WAITING
    missing: int = 0                # minutes

    def judge(self, last_call: bool = False) -> None:
        minutes = self.seconds / 60
        self.missing = 0
        if minutes < SHORT_MINUTES:
            self.state = SHORT
            return
        if self.before is None or self.after is None:
            self.state = UNSURE if last_call or self.before is None else WAITING
            return
        least, most = self.after[0] - self.before[1], self.after[1] - self.before[0]
        room = max(min(5.0, minutes / 3), minutes * 0.03)
        if most <= (minutes / 2 if last_call else room):
            self.state = ARRIVED
        elif least > room and (self.moves >= MOVES or last_call):
            self.state, self.missing = MISSING, max(1, round(min(minutes, (least + most) / 2)))
        else:
            self.state = UNSURE if last_call else WAITING


@dataclass
class AchLine:
    name: str = ""
    count: int = 0                  # unlocked without the internet
    want: int = 0                   # so many the game has to have at Steam
    got: int = -1                   # so many Steam says, -1 = no answer yet
    state: str = WAITING

    def judge(self, last_call: bool = False) -> None:
        if self.got >= self.want:
            self.state = ARRIVED
        else:
            self.state = (UNSURE if self.got < 0 else MISSING) if last_call else WAITING


@dataclass
class Report:
    """One outage; several in a row that end before the comparison is through count as one."""
    id: int = 0
    start: int = 0
    end: int = 0
    seconds: float = 0.0            # without the internet, all parts together
    state: str = OFFLINE
    verdict: str = ""
    key: bool = True                # a Web API key is there, so Steam can be asked
    free: bool = False              # Free Packages had to wait
    caught_up: bool = False
    nudged: bool = False            # achievements Steam does not know yet were sent once more
    deadline: float = 0.0
    seen: bool = False              # marked as read: nobody needs to be told any more (v5.2.3)
    parts: list[int] = field(default_factory=list)      # starts of its outages in net_history
    games: dict[int, GameLine] = field(default_factory=dict)
    ach: dict[int, AchLine] = field(default_factory=dict)

    # -- while the line is dead -----------------------------------------------------------------
    def ran(self, names: Mapping[int, str], seconds: float) -> None:
        if not 0 < seconds <= GAP_SECONDS:
            return
        for appid, name in names.items():
            line = self.games.get(appid) or self.games.setdefault(appid, GameLine(name))
            line.seconds += seconds

    def unlocked(self, appid: int, name: str, count: int, want: int) -> None:
        line = self.ach.setdefault(appid, AchLine(name))
        line.count, line.want, line.state = line.count + count, max(line.want, want), WAITING

    def begin(self, meter: Meter) -> None:
        """The line works again. A second outage before the comparison is through keeps the gap of before."""
        for appid, line in self.games.items():
            span = meter.span(appid)
            if line.before is None and span is not None:
                line.before = span[:2]
            line.after, line.moves, line.state = None, 0, WAITING

    # -- comparison -----------------------------------------------------------------------------
    def steam_hours(self, meter: Meter, since: float) -> None:
        for appid, line in self.games.items():
            span = meter.span(appid, since)
            if span is not None:
                line.after, line.moves = span[:2], span[2]

    def steam_unlocks(self, counts: Mapping[int, tuple[int, int]]) -> None:
        for appid, line in self.ach.items():
            if appid in counts:
                line.got = int(counts[appid][0])

    def judge(self, now: float) -> bool:
        """``True`` = nothing left to wait for."""
        last_call = not self.key or now >= self.deadline
        lines: list[Any] = [*self.games.values(), *self.ach.values()]
        for line in lines:
            line.judge(last_call)
        if any(line.state == WAITING for line in lines):
            return False
        states = {line.state for line in lines}
        # Steam treats all games alike: one that proves the time arrived speaks for those nobody can check.
        self.verdict = PARTLY if MISSING in states else UNSURE if UNSURE in states and ARRIVED not in states else GOOD
        return True

    def lost(self) -> dict[int, int]:
        return {a: g.missing for a, g in self.games.items() if g.state == MISSING}

    def lost_unlocks(self) -> list[int]:
        """Games whose achievements Steam's server answered about, but not with the new ones."""
        return [a for a, line in self.ach.items() if 0 <= line.got < line.want]

    def numbers(self) -> dict[str, Any]:
        """The report in few numbers, for texts, the phone and the AI interface."""
        games, ach = list(self.games.values()), list(self.ach.values())

        def count(lines: list[Any], state: str) -> int:
            return sum(line.state == state for line in lines)

        ran = round(sum(g.seconds for g in games) / 60)
        missing = sum(g.missing for g in games if g.state == MISSING)
        return {
            "id": self.id, "start": self.start, "end": self.end, "seconds": int(self.seconds),
            "state": self.state, "verdict": self.verdict, "key": self.key, "free": self.free,
            "caught_up": self.caught_up, "games": len(games), "minutes": ran, "missing_minutes": min(missing, ran),
            **{f"games_{s}": count(games, s) for s in (ARRIVED, WAITING, MISSING, UNSURE, SHORT)},
            "ach": sum(a.count for a in ach),
            **{f"ach_{s}": sum(a.count for a in ach if a.state == s) for s in (ARRIVED, WAITING, MISSING, UNSURE)},
            "names": [g.name for g in games if g.state == MISSING][:MAX_NAMES],
            "nudged": self.nudged, "title": "net_" + (self.verdict or "checking"),
            "sub": f"net_{self.verdict}_sub" if self.verdict else "", "lines": self.lines(),
        }

    def lines(self) -> list[list[Any]]:
        """The check list as ``[mark, name of the text, number]``: PC and phone only have to translate it."""
        def total(state: str) -> int:
            return sum(a.count for a in self.ach.values() if a.state == state)

        states = [g.state for g in self.games.values()]
        out: list[list[Any]] = [["ok", "net_li_games", len(states)]]
        if states and set(states) == {SHORT}:
            out.append(["info", "net_li_time_short", 0])
        elif not self.key and states:
            out.append([UNSURE, "net_li_time_nokey", 0])
        else:
            if MISSING in states:
                out.append([MISSING, "net_li_time_missing", sum(g.missing for g in self.games.values())])
            if WAITING in states and self.state != OFFLINE:
                out.append([WAITING, "net_li_time_wait", states.count(WAITING)])
            if UNSURE in states:
                out.append([UNSURE, "net_li_time_unsure", states.count(UNSURE)])
            if ARRIVED in states and not {MISSING, WAITING, UNSURE} & set(states):
                out.append(["ok", "net_li_time_ok", 0])
        for state, mark, key in ((ARRIVED, "ok", "ok"), (WAITING, WAITING, "wait"), (MISSING, MISSING, "missing"),
                                 (UNSURE, UNSURE, "unsure")):
            if total(state):
                out.append([mark, "net_li_ach_" + key, total(state)])
        if self.caught_up:
            out.append(["info", "net_li_catch_up", 0])
        if self.free and self.state != OFFLINE:
            out.append(["ok", "net_li_free", 0])
        return out

    # -- net_watch.json -------------------------------------------------------------------------
    def data(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def load(cls, data: Any) -> Optional["Report"]:
        """Rubbish gives ``None``: an old check list is not worth an error."""
        if not isinstance(data, dict):
            return None
        try:
            report = cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__ and k not in ("games", "ach")})
            report.games = {int(a): _line(GameLine, row) for a, row in dict(data.get("games") or {}).items()}
            report.ach = {int(a): _line(AchLine, row) for a, row in dict(data.get("ach") or {}).items()}
            whole = [report.id, report.start, report.end, report.seconds, report.deadline]
            if report.state not in (OFFLINE, CHECKING, DONE) or not all(math.isfinite(float(n)) for n in whole):
                return None
            report.seen, report.parts = report.seen is True, [int(n) for n in report.parts]
            report.numbers()
        except (TypeError, ValueError, KeyError, AttributeError, OverflowError):
            return None
        return report


def _line(kind: Any, row: Any) -> Any:
    line = kind(**{k: v for k, v in row.items() if k in kind.__dataclass_fields__})
    for key in ("before", "after"):
        span = getattr(line, key, None)
        if span is not None:
            low, high = span
            setattr(line, key, (float(low), float(high)))
    return line
