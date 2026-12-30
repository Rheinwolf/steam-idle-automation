"""Keep the PC awake while it idles, and put it to sleep when everything is finished (v2.7.9).

Two switches that have nothing to do with each other:

* ``awake_…``: as long as a chosen function works, the PC does not fall asleep by itself. The person can always
  put it to sleep by hand, and the request is gone the moment the work ends.
* ``after_…``: when everything has finished by itself, the PC may sleep, hibernate or shut down. Off by default.
  First nobody may be at the PC and nothing else may need it, then a countdown runs in plain sight. Work that
  was stopped by hand is not "finished", and an open program with unsaved work can always refuse a shutdown.

Analogy: the last one in the office turns off the light, but calls "anybody still here?" first and waits.

No window and no system call in here: the system is :class:`pc_power_os.Power`, the window listens to ``View``.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, replace
from typing import Any, Callable, Mapping, Optional

from . import pc_power_os as pos
from .debug_log import dlog_info, dlog_warn
from .pc_power_os import HIBERNATE, SHUTDOWN, SLEEP

PARTS = ("playtime", "achievements", "free", "cards")
NONE = "none"
ACTIONS = (NONE, SLEEP, HIBERNATE, SHUTDOWN)

SWITCHES = {
    "awake_on": True,
    "awake_display": False,         # the screen stays on as well
    "awake_paused": True,           # also while something only waits (own game, schedule, internet, Steam)
    "awake_standby": False,         # also while "wait for new games" has nothing to do
    "awake_battery": False,         # also without mains
    "after_schedule": False,        # the end of a schedule's time counts as finished
    "after_respect": True,          # wait while another program keeps the PC awake
    "after_window": False,          # only between two hours
    "after_repeat": False,          # stays set after it has happened once
    "after_desktop": True,
    "after_phone": True,
}
LIMITS = {                          # default, lowest, highest
    "awake_battery_min": (30, 5, 100),
    "after_idle_minutes": (10, 0, 240),         # nobody at mouse and keyboard; 0 = do not look
    "after_countdown": (120, 30, 3600),         # seconds
    "after_snooze": (30, 5, 480),
    "after_from": (22, 0, 23),
    "after_to": (7, 0, 23),
}
LISTS = ("awake_parts", "after_parts")

# What a function is doing. A function that is not there at all has nothing to do.
BUSY, PAUSED, STANDBY = "busy", "paused", "standby"
SCHEDULE = "schedule"               # waits for its hours
ENDING = "ending"                   # was told to stop
SALE = "sale"                       # part: things are being listed on the market; its end switches nothing off, but nothing may cut it off either. Savegames that are being backed up count the same
LOADS = "loads"                     # part: Steam is downloading (v3.4.6). BUSY = its end counts like that of any other work, TEST = it only is in the way
TEST = "test"                       # test run or self-destruct mode: never a reason to sleep, but in the way

WAIT, COUNT = "wait", "count"
WHY_SNOOZE, WHY_HOURS, WHY_GAME, WHY_INPUT, WHY_OTHER = "snooze", "hours", "game", "input", "other"

GAP_SECONDS = 30.0                  # a longer hole between two ticks: the PC slept
BATTERY_SECONDS = 30.0
LOOK_SECONDS = 5.0                  # games, and everything that needs a tool of the system
OTHER_SECONDS = 10.0


def options_from(source: Any) -> dict[str, Any]:
    """All ``awake_*`` and ``after_*`` settings, checked. ``source`` = Settings or a dict."""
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
    for key in LISTS:
        value = get(key, list(PARTS))
        out[key] = [p for p in PARTS if p in value] if isinstance(value, (list, tuple)) else list(PARTS)
    action = get("after_action", NONE)
    out["after_action"] = action if action in ACTIONS else NONE
    return out


def in_hours(hour: int, start: int, end: int) -> bool:
    """22 to 7 goes over midnight; the same hour twice means all day."""
    return start == end or (start <= hour < end if start < end else hour >= start or hour < end)


def clock(seconds: float) -> str:
    n = max(0, int(seconds + 0.999))
    return f"{n // 3600}:{n // 60 % 60:02d}:{n % 60:02d}" if n >= 3600 else f"{n // 60}:{n % 60:02d}"


@dataclass(frozen=True)
class View:
    """What the window shows; ``until`` is on the clock of :func:`time.monotonic`."""
    phase: str = ""
    why: str = ""                   # what the PC waits for
    action: str = NONE
    until: float = 0.0              # end of the countdown or of the wait, 0 = nobody knows
    started: int = 0                # how often a countdown began: the window comes to the front once each time
    awake: bool = False
    battery: bool = False           # would keep the PC awake, but it runs on its battery
    can: Optional[frozenset] = None     # what this PC can do, None = not asked yet


class PowerDesk:
    """Everything here belongs to the program's thread: Windows ties the request to the thread that made it."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]], *,
                 work: Callable[[], Mapping[str, str]], playing: Callable[[], bool] = lambda: False,
                 save: Callable[..., None] = lambda **_kw: None, log: Callable[[str], None] = lambda _x: None,
                 post: Callable[[Callable[[], None]], None] = lambda fn: fn(),
                 changed: Callable[[View], None] = lambda _v: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str], None] = lambda _t, _x: None,
                 power: Optional[pos.Power] = None, clock: Callable[[], float] = time.monotonic,
                 hour: Callable[[], int] = lambda: time.localtime().tm_hour,
                 spawn: Optional[Callable[[Callable[[], None]], None]] = None) -> None:
        self._settings, self._tr, self._work, self._playing, self._save = settings, tr, work, playing, save
        self.log, self.post, self.changed, self.desktop, self.phone, self.out = log, post, changed, desktop, phone, out
        self.power = power if power is not None else pos.current()
        self._clock, self._hour = clock, hour
        self._spawn = spawn or (lambda fn: threading.Thread(target=fn, name="pc-power", daemon=True).start())
        self.window = False                 # somebody shows the countdown, see seen()
        self.view = View()
        self._worked: set[str] = set()      # has worked and was not stopped by hand
        self._by_plan: set[str] = set()     # stopped by the schedule
        self._last: Optional[float] = None
        self._forget()
        self._battery_at, self._battery_no = 0.0, False
        self._asked = False

    def _forget(self) -> None:
        self._phase, self._why, self._until, self._plan = "", "", 0.0, NONE
        self._since = self._woke = 0.0
        self._snoozed = 0.0
        self._deadline: Optional[float] = None
        self._seen = self._told = False
        self._look_at = self._other_at = 0.0
        self._game = self._other = False
        self._idle: Optional[float] = None

    # -- what the engine reports -----------------------------------------------------------------------------
    @property
    def due(self) -> bool:
        """Everything is finished and the PC is about to be put to sleep."""
        return bool(self._phase)

    def plan_stops(self, part: str) -> None:
        """The schedule is about to stop ``part``."""
        self._by_plan.add(part)

    def stopped(self, part: str) -> None:
        """``part`` did not finish, it was told to stop."""
        if part in self._by_plan:
            self._by_plan.discard(part)
            if options_from(self._settings())["after_schedule"]:
                self._worked.add(part)
                return
        self._worked.discard(part)

    def options_changed(self) -> None:
        self._asked = False
        self._battery_at = 0.0

    # -- once a second -----------------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._last is not None and now - self._last > GAP_SECONDS:
            # The PC slept. Whoever woke it up gets the full wait again.
            self._woke, self._deadline, self._battery_at, self._look_at, self._other_at = now, None, 0.0, 0.0, 0.0
        self._last = now
        o, states = options_from(self._settings()), dict(self._work())
        for part, state in states.items():
            if state == BUSY:
                self._worked.add(part)
            elif state == ENDING and part not in self._by_plan:
                self._worked.discard(part)
        if not self._asked:
            self._asked = True
            self._show(can=self.power.actions())
        self._after(now, o, states)
        self._keep_awake(now, o, states)
        self._show(phase=self._phase, why=self._why, action=o["after_action"], until=self._until)

    def _show(self, **values: Any) -> None:
        view = replace(self.view, **values)
        if view != self.view:
            self.view = view
            self.changed(view)

    # -- awake ---------------------------------------------------------------------------------------------------
    def _keep_awake(self, now: float, o: dict[str, Any], states: Mapping[str, str]) -> None:
        counts = {BUSY, ENDING, TEST} | ({PAUSED, SCHEDULE} if o["awake_paused"] else set()) \
            | ({STANDBY} if o["awake_standby"] else set())
        want = o["awake_on"] and any(state in counts and part in (*o["awake_parts"], SALE, LOADS) for part, state in states.items())
        if self._phase and o["after_action"] != SLEEP:
            want = True         # the PC must not doze off on the way to being switched off
        if want and now >= self._battery_at:
            self._battery_at = now + BATTERY_SECONDS
            left = self.power.battery()
            self._battery_no = left is not None and (not o["awake_battery"] or left < o["awake_battery_min"])
        awake = want and not self._battery_no
        if awake != self.view.awake:
            dlog_info("power", f"keep the PC awake: {awake} ({dict(states)})")
        self.power.keep(awake, o["awake_display"])
        self._show(awake=awake, battery=want and self._battery_no)

    # -- afterwards ------------------------------------------------------------------------------------------------
    def _after(self, now: float, o: dict[str, Any], states: Mapping[str, str]) -> None:
        parts, action = (*o["after_parts"], LOADS), o["after_action"]
        if action == NONE:
            if self._phase:
                self.cancel()
            return
        busy = {BUSY, PAUSED, ENDING} | (set() if o["after_schedule"] else {SCHEDULE})
        if any(state == TEST or (state in busy and part in parts) for part, state in states.items()):
            if self._phase:         # something began again: it will come back here by itself
                self._forget()
                if SALE in states or LOADS in states:   # except these, so the end of the work is not forgotten
                    self._worked = set(parts)
            return
        if not self._phase:
            if not self._worked & set(parts):
                return
            self._worked.clear()
            can = self.power.actions()
            self._show(can=can)
            if action not in can:
                self._say(self._tr()("pw_cannot", action=self._name(action)), o)
                return
            self._forget()
            self._phase, self._since, self._plan = WAIT, now, action
            dlog_info("power", f"everything finished, next: {action}")
        elif self._plan != action:      # chosen anew meanwhile: start over
            self._worked = set(parts)
            self._forget()
            return
        why, until = self._in_the_way(now, o)
        if why:
            self._phase, self._why, self._until, self._deadline = WAIT, why, until, None
            return
        if self._phase == WAIT or self._deadline is None:
            if self._phase == WAIT:
                self._seen = False
                self._show(started=self.view.started + 1)
            self._phase, self._why, self._until = COUNT, "", 0.0
            if self.window and not self._seen:
                return              # nobody could cancel yet
            self._deadline = self._until = now + o["after_countdown"]
            self._tell(o)
        elif now >= self._deadline:
            self._fire(o)

    def _in_the_way(self, now: float, o: dict[str, Any]) -> tuple[str, float]:
        """Why not yet, and until when if that is known."""
        if now < self._snoozed:
            return WHY_SNOOZE, self._snoozed
        if o["after_window"] and not in_hours(self._hour(), o["after_from"], o["after_to"]):
            return WHY_HOURS, 0.0
        if now >= self._look_at:
            self._look_at = now + LOOK_SECONDS
            self._game = self._playing()
            if self.power.slow and o["after_idle_minutes"]:
                self._idle = self.power.idle_seconds()
        if self._game:
            return WHY_GAME, 0.0
        if o["after_idle_minutes"]:
            idle = self._idle if self.power.slow else self.power.idle_seconds()
            if idle is None:                    # this system does not tell: count from the end of the work
                idle = now - self._since
            if self._woke:
                idle = min(idle, now - self._woke)
            left = o["after_idle_minutes"] * 60 - idle
            if left > 0:
                return WHY_INPUT, now + left
        if o["after_respect"]:
            if now >= self._other_at:
                self._other_at, self._other = now + OTHER_SECONDS, self.power.others()
            if self._other:
                return WHY_OTHER, 0.0
        return "", 0.0

    def _name(self, action: str) -> str:
        return self._tr()("after_action_" + action)

    def _say(self, text: str, o: dict[str, Any], phone: str = "") -> None:
        title = self._tr()("pw_title")
        self.log(text)
        if o["after_desktop"]:
            self.desktop(title, text)
        if o["after_phone"]:
            self.phone(title, phone or text)
        self.out(title, text)

    def _tell(self, o: dict[str, Any]) -> None:
        if self._told:          # once per finish, however often somebody touches the mouse
            return
        self._told = True
        t, text = self._tr(), self._tr()("pw_note", action=self._name(o["after_action"]), time=clock(o["after_countdown"]))
        self._say(text, o, f"{text} {t('pw_note_phone')}")

    def _fire(self, o: dict[str, Any]) -> None:
        action = o["after_action"]
        self._forget()
        self._worked.clear()
        self.log(self._tr()("pw_now", action=self._name(action)))
        if not o["after_repeat"]:
            self._save(after_action=NONE)
        self.power.keep(False)
        self._show(phase="", why="", until=0.0, awake=False)

        def work() -> None:
            try:
                self.power.do(action)
            except Exception as exc:  # noqa: BLE001 - whatever the system says, the program goes on
                dlog_warn("power", f"{action}: {exc.__class__.__name__}: {exc}")
                text = self._tr()("pw_failed", action=self._name(action), error=exc)
                self.post(lambda: self._say(text, o))

        self._spawn(work)

    # -- the buttons -----------------------------------------------------------------------------------------------
    def seen(self) -> None:
        """The window shows the countdown: from now on it counts."""
        self._seen = True

    def cancel(self) -> None:
        """Not this time. The next work that finishes may do it again."""
        self._worked.clear()
        if self._phase:
            self._forget()
            self.log(self._tr()("pw_cancelled"))
            self._show(phase="", why="", until=0.0)

    def snooze(self) -> None:
        if self._phase:
            self._snoozed = self._clock() + options_from(self._settings())["after_snooze"] * 60
            self._phase, self._why, self._until, self._deadline = WAIT, WHY_SNOOZE, self._snoozed, None
            self._show(phase=self._phase, why=self._why, until=self._until)

    def now(self) -> None:
        o = options_from(self._settings())
        if self._phase and o["after_action"] != NONE:
            self._fire(o)

    def rest(self) -> None:
        """Another account is being loaded or the program ends: hands off the PC."""
        self.cancel()
        self.power.keep(False)
        self._show(awake=False, battery=False)
