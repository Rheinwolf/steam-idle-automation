"""Tripwire (v4.3.7): notices by itself when Steam counts no playtime, or other hours than the app shows.

Every few minutes the desk asks Steam for its own number of every game and hands it to :class:`Watch`.
Three things can come out:

* ``all``   – several games run, but Steam's number moves for none of them,
* ``stall`` – Steam counts the others, but not these games,
* ``diff``  – the hours in the app are far from Steam's hours.

False alarms are the hard part. Steam reports late and in steps, so

* only time while a game really runs counts; a pause, a restart or a PC asleep starts the watch again,
* an alarm needs the full waiting time *and* several answers in a row,
* no answer from Steam is never "no playtime",
* the longest normal gap of this account is learned: when Steam catches up in one go, it was only late.

v5.2.4: what is known about every game is kept across a restart or an update of the program, a finished game
is compared to the minute (Steam is exact once a game has ended), and :meth:`Watch.cases` says how much is
missing and since when. The desk repairs what it can.

Plain logic without threads or Steam.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

ALL, STALL, DIFF, OK = "all", "stall", "diff", "ok"

SWITCHES = {
    "tripwire": True,
    "tripwire_stall": True,         # Steam counts no time
    "tripwire_diff": True,          # the app shows other hours than Steam
    "tripwire_learn": True,         # wait longer when Steam usually reports later
    "tripwire_recovered": True,     # say so when it is fine again
    "tripwire_desktop": True,
    "tripwire_phone": True,
    "tripwire_restart": True,       # v5.2.4: start a game again that Steam stopped counting
    "tripwire_catch_up": True,      # v5.2.4: count from Steam's number, so the missing time is played again
}
LIMITS = {                          # default, lowest, highest
    "tripwire_minutes": (120, 30, 1440),        # running time without a new minute from Steam
    "tripwire_diff_hours": (3.0, 0.5, 100.0),
    "tripwire_done_minutes": (30, 5, 600),      # the same for a game that has ended
    "tripwire_check_minutes": (10, 5, 120),
    "tripwire_confirm": (3, 1, 20),             # answers in a row
    "tripwire_repeat_hours": (24, 0, 720),      # 0 = tell only once
    "tripwire_tries": (2, 1, 20),               # restarts of one game before the app gives up
}
MAX_LEARNED = 360.0                 # minutes; a longer gap is never called normal
LEARN_FACTOR = 1.5
CAUGHT_UP = 0.7                     # so much of the running time has to arrive to call it "only late"
LOST_ANSWERS = 2                    # so many failed questions in a row start the watch again
KEEP_SECONDS = 1800.0               # so long the notes of the program before this one still hold
END_SECONDS = 1800.0                # Steam gets this long to book the last minutes of a finished game
GAVE_UP = "gave_up"
GAP_SECONDS = 120.0                 # a longer hole between two ticks: the PC slept or the app hung


def options_from(source: Any) -> dict[str, Any]:
    """All ``tripwire*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            number = float(get(key, default))
            if not math.isfinite(number):
                raise ValueError
        except (TypeError, ValueError, OverflowError):
            number = default
        number = max(low, min(high, number))
        out[key] = float(number) if isinstance(default, float) else int(number)
    out["tripwire_ignore"] = parse_ids(get("tripwire_ignore", []))
    return out


def parse_ids(value: Any) -> list[int]:
    if isinstance(value, str):
        value = value.replace(";", ",").replace(" ", ",").split(",")
    if not isinstance(value, (list, tuple, set)):
        return []
    return sorted({int(x) for x in value if not isinstance(x, bool) and str(x).strip().isdecimal() and int(x) > 0})


@dataclass(frozen=True)
class Finding:
    kind: str                       # all | stall | diff | ok
    appids: tuple[int, ...]
    minutes: int = 0                # all, stall: running time without a new minute
    hours: tuple[tuple[float, float], ...] = ()     # diff: (app, Steam) per game


@dataclass
class _Game:
    base: int                       # Steam's number when it last moved
    since: float = 0.0              # seconds the game has run since then
    misses: int = 0                 # answers in a row beyond the waiting time


@dataclass(frozen=True)
class Case:
    """One open problem with everything a person wants to know about it."""
    appid: int
    kind: str                       # all | stall | diff
    app: int                        # minutes
    steam: int
    running: bool
    stopped: int = 0                # unix time since when Steam counts nothing, about; 0 = it counts again

    @property
    def missing(self) -> int:
        """Minutes. Below zero Steam has more than the app shows."""
        return self.app - self.steam


@dataclass
class Watch:
    """What Steam said about the running games so far."""
    learned: float = 0.0            # longest normal gap in minutes
    told: dict[str, float] = field(default_factory=dict)    # "stall:570" -> unix time of the last message
    games: dict[int, _Game] = field(default_factory=dict)
    ran: set[int] = field(default_factory=set)              # games that ran here, for the comparison of hours
    over: dict[int, int] = field(default_factory=dict)      # answers in a row with wrong hours
    quiet: float = 0.0              # seconds since any game moved
    lost: int = 0
    reached: dict[int, tuple[float, float]] = field(default_factory=dict)   # hours in the app and when, until Steam agrees
    tries: dict[int, int] = field(default_factory=dict)     # repairs without a new minute from Steam
    moved: set[int] = field(default_factory=set)            # games that got new minutes with the last answer
    open: dict[int, str] = field(default_factory=dict)      # confirmed with the last answer
    last: dict[int, tuple[float, int]] = field(default_factory=dict)        # hours in the app, minutes at Steam
    at: float = 0.0                 # unix time of the last answer
    kept: dict[int, _Game] = field(default_factory=dict)    # from the program before this one
    kept_quiet: float = 0.0

    def limit(self, opts: Mapping[str, Any]) -> float:
        """Minutes without news that are still normal."""
        wait = float(opts["tripwire_minutes"])
        return max(wait, self.learned * LEARN_FACTOR) if opts["tripwire_learn"] else wait

    def restart(self) -> None:
        """Start waiting again: the PC slept, Steam was away, or the run changed."""
        self.quiet = 0.0
        for g in self.games.values():
            g.since, g.misses = 0.0, 0
        self.kept.clear()
        self.over.clear()

    def tick(self, running: Iterable[int], seconds: float) -> None:
        """``running``: games Steam has accepted and that run right now."""
        now = set(running)
        self.ran |= now
        for appid in set(self.games) - now:
            del self.games[appid]
        if not self.games:
            self.quiet = 0.0
        if seconds > GAP_SECONDS or seconds < 0:
            self.restart()
            return
        for g in self.games.values():
            g.since += seconds
        if self.games:
            self.quiet += seconds

    def no_answer(self) -> None:
        self.lost += 1
        for g in self.games.values():
            g.misses = 0
        if self.lost >= LOST_ANSWERS:
            self.restart()

    def answer(self, running: Iterable[int], steam: Mapping[int, int], shown: Mapping[int, float],
               opts: Mapping[str, Any], now: float, *, too_low: bool = True) -> list[Finding]:
        """``steam``: Steam's minutes, ``shown``: hours in the app, ``now``: unix time.
        ``too_low``: the app reads its library often enough that Steam may not be ahead either."""
        self.lost, self.at = 0, now
        ignore = set(opts["tripwire_ignore"])
        shown = self._reached(set(running), steam, shown, now)
        running = [a for a in running if a in steam and a not in ignore]
        limit = self.limit(opts) * 60
        late = self.quiet >= limit
        moved = self._moved(running, steam)
        self.moved = set(moved)
        for a in moved:
            self.tries.pop(a, None)
            self.told.pop(f"{GAVE_UP}:{a}", None)
        if moved and late:              # Steam reports again: the others get their full time, too
            for a in set(running) - set(moved):
                self.games[a].since, self.games[a].misses = 0.0, 0
        out: list[Finding] = []
        stalled = self._stalled(running, limit, opts["tripwire_confirm"])
        self.open = {}
        if opts["tripwire_stall"]:
            back = [a for a in moved if self.told.pop(f"{STALL}:{a}", None) is not None]
            if moved and self.told.pop(ALL, None) is not None:
                back = moved
            if back:
                out.append(Finding(OK, tuple(back)))
            everything = len(running) > 1 and self.quiet >= limit
            self.open = dict.fromkeys(stalled, ALL if everything else STALL)
            if stalled and everything:
                if self._news([ALL], opts, now):
                    out.append(Finding(ALL, tuple(running), int(self.quiet // 60)))
            elif stalled:
                ids = self._news([f"{STALL}:{a}" for a in stalled], opts, now)
                if ids:
                    out.append(Finding(STALL, tuple(ids), int(min(self.games[a].since for a in ids) // 60)))
        if opts["tripwire_diff"]:
            quiet = set(stalled) if opts["tripwire_stall"] else set()   # told already, and the same cause
            out += self._compare(set(running), steam, shown, opts, limit, now, quiet, ignore, too_low)
        return out

    def _reached(self, running: set[int], steam: Mapping[int, int], shown: Mapping[int, float],
                 now: float) -> dict[int, float]:
        """The hours the app believes in. A game that ended keeps its own until Steam has them, also after an update."""
        for a in running & set(shown):
            self.reached[a] = (shown[a], now)
        for a in set(self.reached) - running:
            hours, at = self.reached[a]
            if a not in steam:              # nothing to compare with
                del self.reached[a]
                continue
            self.reached[a] = (max(hours, shown.get(a, 0.0)), at)
        believed = {**shown, **{a: hours for a, (hours, _at) in self.reached.items()}}
        self.last = {a: (believed[a], int(steam[a])) for a in self.ran | running if a in believed and a in steam}
        return believed

    def _moved(self, running: list[int], steam: Mapping[int, int]) -> list[int]:
        moved = []
        for a in running:
            if a not in self.games and a in self.kept:
                self.games[a] = self.kept.pop(a)
                self.quiet, self.kept_quiet = max(self.quiet, self.kept_quiet), 0.0
            value, g = int(steam[a]), self.games.get(a)
            if g is None or value < g.base:
                self.games[a] = _Game(value)
            elif value > g.base:
                gap = g.since / 60
                if (value - g.base) >= CAUGHT_UP * gap and gap > self.learned:
                    self.learned = round(min(gap, MAX_LEARNED), 1)
                self.games[a] = _Game(value)
                moved.append(a)
        if moved:
            self.quiet = 0.0
        return moved

    def _stalled(self, running: list[int], limit: float, confirm: int) -> list[int]:
        for a in running:
            g = self.games[a]
            g.misses = g.misses + 1 if g.since >= limit else 0
        return [a for a in running if self.games[a].misses >= confirm]

    def _compare(self, running: set[int], steam: Mapping[int, int], shown: Mapping[int, float],
                 opts: Mapping[str, Any], limit: float, now: float, quiet: set[int], ignore: set[int],
                 too_low: bool) -> list[Finding]:
        far = max(float(opts["tripwire_diff_hours"]), limit / 3600)     # Steam may be this far behind while a game runs
        near = opts["tripwire_done_minutes"] / 60
        wrong, fine = [], []
        for a in sorted(self.ran - ignore - quiet):
            if a not in steam or a not in shown:
                continue
            gap, room = shown[a] - steam[a] / 60, far if a in running else near
            if a not in running and gap > room and now - self.reached.get(a, (0.0, 0.0))[1] < END_SECONDS:
                continue                # just ended
            if gap > room or (too_low and a in running and -gap > room):
                self.over[a] = self.over.get(a, 0) + 1
                if self.over[a] >= opts["tripwire_confirm"]:
                    wrong.append(a)
            else:
                self.over.pop(a, None)
                if a not in running:
                    self.reached.pop(a, None)
                if self.told.pop(f"{DIFF}:{a}", None) is not None:
                    fine.append(a)
        out = [Finding(OK, tuple(fine))] if fine else []
        self.open.update(dict.fromkeys(wrong, DIFF))
        fresh = self._news([f"{DIFF}:{a}" for a in wrong], opts, now)
        if fresh:
            out.append(Finding(DIFF, tuple(fresh), hours=tuple(
                (round(shown[a], 1), round(steam[a] / 60, 1)) for a in fresh)))
        return out

    def problems(self, running: Iterable[int]) -> tuple[int, ...]:
        """AppIDs with an open alarm."""
        now = set(running)
        if ALL in self.told and now:
            return tuple(sorted(now))
        ids = {int(k.partition(":")[2] or 0) for k in self.told if k.startswith((STALL + ":", DIFF + ":"))}
        return tuple(sorted(ids & (now | self.ran)))

    def cases(self, running: Iterable[int]) -> list[Case]:
        """The open alarms in numbers, the largest first."""
        now, out = set(running), []
        for a in self.problems(now):
            if a not in self.last:
                continue
            hours, steam = self.last[a]
            app = round(hours * 60)
            kind = ALL if ALL in self.told else STALL if f"{STALL}:{a}" in self.told else DIFF
            until = self.at if a in now else self.reached.get(a, (0.0, self.at))[1]
            silent = kind != DIFF or a not in now       # a running game with other hours counts again
            quiet = self.games[a].since if a in self.games else 0.0
            gone = max(quiet, (app - steam) * 60.0) if app > steam or kind != DIFF else 0.0
            out.append(Case(a, kind, app, steam, a in now, int(until - gone) if silent and gone else 0))
        return sorted(out, key=lambda c: (-c.missing, c.appid))

    def corrected(self, appid: int, minutes: int) -> None:
        """The app counts from ``minutes`` now, so nothing is missing any more."""
        self.reached[appid] = (minutes / 60, self.reached.get(appid, (0.0, self.at))[1])
        self.last[appid] = (minutes / 60, minutes)
        self.over.pop(appid, None)
        self.told.pop(f"{DIFF}:{appid}", None)

    def forget(self, appid: int) -> None:
        """This game is not watched any more."""
        for kind in (STALL, DIFF, GAVE_UP):
            self.told.pop(f"{kind}:{appid}", None)
        for notes in (self.reached, self.tries, self.over, self.last, self.open):
            notes.pop(appid, None)

    def gave_up(self, appids: Iterable[int], opts: Mapping[str, Any], now: float) -> list[int]:
        return self._news([f"{GAVE_UP}:{a}" for a in appids], opts, now)

    def _news(self, keys: list[str], opts: Mapping[str, Any], now: float) -> list[int]:
        """AppIDs (0 = all) to speak about now: new problems, and old ones once the repeat time is over."""
        repeat = opts["tripwire_repeat_hours"] * 3600
        fresh = []
        for key in keys:
            last = self.told.get(key)
            if last is None or (repeat and not 0 <= now - last < repeat):
                self.told[key] = now
                fresh.append(int(key.partition(":")[2] or 0))
        return fresh

    # -- tripwire.json: what was told and learned survives a restart of the app ----------------
    def state(self) -> dict[str, Any]:
        return {"learned": self.learned, "told": {k: int(v) for k, v in sorted(self.told.items())},
                "at": int(self.at), "quiet": round(max(self.quiet, self.kept_quiet)),
                "games": {str(a): [g.base, round(g.since), g.misses] for a, g in sorted({**self.kept, **self.games}.items())},
                "reached": {str(a): [round(h, 3), int(at)] for a, (h, at) in sorted(self.reached.items())},
                "tries": {str(a): n for a, n in sorted(self.tries.items())}}

    def load(self, data: Any, now: float) -> None:
        if not isinstance(data, dict):
            return
        if _number(data.get("learned")):
            self.learned = max(0.0, min(float(data["learned"]), MAX_LEARNED))
        old = now - 400 * 86400
        self.told = {str(k): float(v) for k, v in _table(data, "told") if _number(v) and old < v <= now + 60}
        self.tries = {int(k): int(v) for k, v in _table(data, "tries") if k.isdecimal() and _number(v) and v > 0}
        rows = {name: {int(k): v for k, v in _table(data, name) if k.isdecimal() and isinstance(v, list) and all(map(_number, v))}
                for name in ("reached", "games")}
        self.reached = {a: (float(v[0]), float(v[1])) for a, v in rows["reached"].items() if len(v) == 2 and old < v[1] <= now + 60}
        self.ran |= set(self.reached)
        at, quiet = data.get("at"), data.get("quiet")
        if _number(at) and 0 <= now - at <= KEEP_SECONDS:       # the games ran on while the program was replaced
            self.kept = {a: _Game(int(v[0]), max(0.0, float(v[1])), int(v[2])) for a, v in rows["games"].items() if len(v) == 3}
            self.kept_quiet = max(0.0, float(quiet)) if _number(quiet) and self.kept else 0.0


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _table(data: Mapping[str, Any], key: str) -> list[tuple[str, Any]]:
    value = data.get(key)
    return [(str(k), v) for k, v in value.items()] if isinstance(value, dict) else []
