"""Snappier smooth scrolling for Qt Widgets tables and pages.

QFluentWidgets glides every mouse-wheel notch for 400 ms on a coarse 60 Hz
timer and adds acceleration on top. That looks soft but the list visibly
"drags behind" the wheel (Tobias, 21.12.). This engine uses a short,
configurable glide, ticks at the monitor's refresh rate on a precise timer and
keeps the step count a whole number (QFluentWidgets' own engine never empties
its queue when fps × duration is not an integer).
"""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import QDateTime, Qt

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets.common.smooth_scroll import FixedStepSmoothScrollEngine, SmoothMode

DEFAULT_MS = 120      # recommended glide per wheel notch
DEFAULT_FPS = 0       # 0 = the monitor's refresh rate


class PreciseScrollEngine(FixedStepSmoothScrollEngine):
    def __init__(self, widget, orient=Qt.Orientation.Vertical, duration_ms=DEFAULT_MS, fps=60,
                 acceleration=False) -> None:
        super().__init__(widget, orient)
        self.smoothMoveTimer.setTimerType(Qt.TimerType.PreciseTimer)
        self.configure(duration_ms, fps, acceleration)

    def configure(self, duration_ms: int, fps: int, acceleration: bool) -> None:
        self.fps = max(30, min(360, int(fps or 60)))
        self.duration = max(1, int(duration_ms))
        self.acceleration = 1 if acceleration else 0
        self.stepRatio = 1.0   # one notch = Qt's normal distance, no overshoot

    def wheelEvent(self, e, delta: int) -> None:  # noqa: N802
        now = QDateTime.currentMSecsSinceEpoch()
        self.scrollStamps.append(now)
        while now - self.scrollStamps[0] > 500:
            self.scrollStamps.popleft()
        ratio = min(len(self.scrollStamps) / 15, 1)
        self.lastWheelPos = e.position()
        self.lastWheelGlobalPos = e.globalPosition()
        self.stepsTotal = max(1, round(self.fps * self.duration / 1000))   # whole number of ticks
        delta = delta * self.stepRatio
        if self.acceleration > 0:
            delta += delta * self.acceleration * ratio
        self.stepsLeftQueue.append([delta, self.stepsTotal])
        if not self.smoothMoveTimer.isActive():
            self.smoothMoveTimer.start(max(1, round(1000 / self.fps)))


def screen_fps(widget) -> int:
    screen = widget.screen() if widget is not None else None
    rate = screen.refreshRate() if screen is not None else 60.0
    return int(round(rate)) if rate and rate > 1 else 60


def apply(scroll_delegate, widget, *, enabled: bool, duration_ms: int, fps: int, acceleration: bool) -> None:
    """Install/update the engine on a QFluentWidgets SmoothScrollDelegate."""
    real_fps = fps or screen_fps(widget)
    for smooth, orient in ((scroll_delegate.verticalSmoothScroll, Qt.Orientation.Vertical),
                           (scroll_delegate.horizonSmoothScroll, Qt.Orientation.Horizontal)):
        engine = smooth.fixedStepScrollEngine
        if not isinstance(engine, PreciseScrollEngine):
            engine = PreciseScrollEngine(widget, orient)
            smooth.fixedStepScrollEngine = engine
        engine.configure(duration_ms, real_fps, acceleration)
        smooth.setDynamicEngineEnabled(False)   # always our engine, also on 4K screens
        mode = SmoothMode.COSINE if enabled and duration_ms > 0 else SmoothMode.NO_SMOOTH
        smooth.setSmoothMode(mode)

