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
        self.snap_px = 0          # row height: the glide always ends on a whole row (like Tk)
        self.rows_per_notch = 3
        self._target: float | None = None
        self.configure(duration_ms, fps, acceleration)

    def configure(self, duration_ms: int, fps: int, acceleration: bool, *, snap_px: int = 0,
                  rows_per_notch: int = 3) -> None:
        self.fps = max(30, min(360, int(fps or 60)))
        self.duration = max(1, int(duration_ms))
        self.acceleration = 1 if acceleration else 0
        self.stepRatio = 1.0   # one notch = Qt's normal distance, no overshoot
        self.snap_px = max(0, int(snap_px))
        self.rows_per_notch = max(1, int(rows_per_notch))

    def _bar(self):
        return self.widget.verticalScrollBar() if self.orient == Qt.Orientation.Vertical \
            else self.widget.horizontalScrollBar()

    def _snapped_delta(self, delta: int) -> float:
        """Wheel delta that lands exactly on a row boundary, N rows per notch."""
        bar, row = self._bar(), self.snap_px
        base = bar.value() if not self.stepsLeftQueue or self._target is None else self._target
        notches = delta / 120.0
        target = round(base / row) * row - notches * self.rows_per_notch * row
        target = max(bar.minimum(), min(bar.maximum(), target))
        self._target = target
        return base - target   # positive = up, as the wheel reports it

    def wheelEvent(self, e, delta: int) -> None:  # noqa: N802
        now = QDateTime.currentMSecsSinceEpoch()
        self.scrollStamps.append(now)
        while now - self.scrollStamps[0] > 500:
            self.scrollStamps.popleft()
        ratio = min(len(self.scrollStamps) / 15, 1)
        self.lastWheelPos = e.position()
        self.lastWheelGlobalPos = e.globalPosition()
        self.stepsTotal = max(1, round(self.fps * self.duration / 1000))   # whole number of ticks
        if self.snap_px and self.orient == Qt.Orientation.Vertical:
            delta = self._snapped_delta(delta * (1 + self.acceleration * ratio))
            if not delta:
                return
        else:
            delta = delta * self.stepRatio
            if self.acceleration > 0:
                delta += delta * self.acceleration * ratio
        self.stepsLeftQueue.append([delta, self.stepsTotal])
        if not self.smoothMoveTimer.isActive():
            self.smoothMoveTimer.start(max(1, round(1000 / self.fps)))


    def _smoothMove(self) -> None:  # noqa: N802
        super()._smoothMove()
        if not self.stepsLeftQueue and self.snap_px and self._target is not None:
            self._bar().setValue(int(self._target))   # rounding of the ticks: land exactly
            self._target = None


def screen_fps(widget) -> int:
    screen = widget.screen() if widget is not None else None
    rate = screen.refreshRate() if screen is not None else 60.0
    return int(round(rate)) if rate and rate > 1 else 60


def apply(scroll_delegate, widget, *, enabled: bool, duration_ms: int, fps: int, acceleration: bool,
          snap_px: int = 0, rows_per_notch: int = 3) -> None:
    """Install/update the engine on a QFluentWidgets SmoothScrollDelegate.

    ``snap_px`` > 0 (a table's row height): every scroll ends on a whole row, so no
    row is left cut in half – the Tk feel. Without a glide the table scrolls per item.
    """
    real_fps = fps or screen_fps(widget)
    from PySide6.QtWidgets import QAbstractItemView
    if isinstance(widget, QAbstractItemView):
        per_item = bool(snap_px) and not (enabled and duration_ms > 0)
        widget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerItem if per_item
                                     else QAbstractItemView.ScrollMode.ScrollPerPixel)
    for smooth, orient in ((scroll_delegate.verticalSmoothScroll, Qt.Orientation.Vertical),
                           (scroll_delegate.horizonSmoothScroll, Qt.Orientation.Horizontal)):
        engine = smooth.fixedStepScrollEngine
        if not isinstance(engine, PreciseScrollEngine):
            engine = PreciseScrollEngine(widget, orient)
            smooth.fixedStepScrollEngine = engine
        engine.configure(duration_ms, real_fps, acceleration, snap_px=snap_px, rows_per_notch=rows_per_notch)
        smooth.setDynamicEngineEnabled(False)   # always our engine, also on 4K screens
        mode = SmoothMode.COSINE if enabled and duration_ms > 0 else SmoothMode.NO_SMOOTH
        smooth.setSmoothMode(mode)

