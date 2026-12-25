"""The start in stages (v4.4.7): window, overview and running games first, everything big afterwards.

Reading the Steam catalog, renewing the sign-in in an invisible browser and the profile check used to
begin while the library was still being read. :class:`StartOrder` keeps them back until the overview is
filled and then does one after the other. It has no clock and no thread of its own: a window or an engine
calls :meth:`StartOrder.tick` about once a second.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Optional

from .debug_log import dlog_debug, dlog_warn

STAGED, TOGETHER = "staged", "together"
MODES = (STAGED, TOGETHER)
# v4.9.4: when the pages behind the overview are made: in a quiet moment, when they are opened, before the window shows
PAGES_QUIET, PAGES_NEEDED, PAGES_TOGETHER = "quiet", "needed", "together"
PAGES = (PAGES_QUIET, PAGES_NEEDED, PAGES_TOGETHER)
LIMITS = {"start_wait_seconds": (0, 120, 3), "start_pause_seconds": (0, 60, 2), "start_limit_seconds": (10, 600, 90),
          "start_pages_seconds": (0, 30, 1)}
STEP_MAX_SECONDS = 60.0      # a step that hangs must not keep the others back for ever


def normalize_mode(value: Any) -> str:
    return value if value in MODES else STAGED


def normalize_pages(value: Any) -> str:
    return value if value in PAGES else PAGES_QUIET


def clamp(key: str, value: Any) -> int:
    low, high, default = LIMITS[key]
    try:
        return max(low, min(high, int(float(str(value).replace(",", ".").strip()))))
    except (TypeError, ValueError, OverflowError):
        return default


@dataclass(frozen=True)
class Step:
    name: str
    run: Callable[[], Any]
    busy: Callable[[], bool] = lambda: False     # still at work: the next step waits


class StartOrder:
    def __init__(self, settings: Any, steps: Iterable[Step], clock: Callable[[], float] = time.monotonic) -> None:
        self.settings, self.clock = settings, clock
        self._left = list(steps)
        self._running: Optional[Step] = None
        self._began = clock()
        self._ready_at: Optional[float] = None      # when the overview was there
        self._step_at = 0.0
        self._next = 0.0

    @property
    def done(self) -> bool:
        return not self._left and self._running is None

    def holds(self, name: str) -> bool:
        """This part has not had its turn yet, so whoever wants to start it leaves that to the order."""
        return any(step.name == name for step in self._left)

    def tick(self, ready: bool) -> None:
        if self.done:
            return
        s, now = self.settings, self.clock()
        if s.start_order == TOGETHER:
            while self._left:
                self._begin(now)
            self._running = None
            return
        if self._ready_at is None:
            if not ready and now - self._began < s.start_limit_seconds:
                return
            self._ready_at, self._next = now, now + s.start_wait_seconds
            dlog_debug("start", f"overview {'there' if ready else 'still missing'} after {now - self._began:.1f}s")
        if self._running is not None:
            if self._running.busy() and now - self._step_at < STEP_MAX_SECONDS:
                return
            dlog_debug("start", f"{self._running.name}: {now - self._step_at:.1f}s")
            self._running, self._next = None, now + s.start_pause_seconds
        if self._left and now >= self._next:
            self._begin(now)

    def _begin(self, now: float) -> None:
        step = self._left.pop(0)
        self._running, self._step_at = step, now
        try:
            step.run()
        except Exception as exc:  # noqa: BLE001 - one broken part must not stop the ones behind it
            dlog_warn("start", f"{step.name}: {exc.__class__.__name__}: {exc}")
