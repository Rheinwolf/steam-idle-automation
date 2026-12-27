"""Smooth scrolling for Qt Widgets tables and pages (rebuilt in v1.7.2).

Up to v1.7.1 a glide was a fixed number of timer ticks. When painting was slow the ticks came
late, so every glide took longer than planned and the list "hung"; a second notch started a
second glide on top of the first. Fine steps of touchpads and free-spinning wheels went past
the glide altogether.

Now a list has one position and one target. The wheel only moves the target; on every frame the
position covers the part of the way that belongs to the time that really passed. A late frame
therefore never makes the glide longer, and turning on just moves the target further away.

Analogy: a dog on an elastic lead. However often you change direction, there is only one dog,
and it always takes the shortest way to you.
"""
from __future__ import annotations

import contextlib
import io
import math
import time
from collections import deque
from typing import Callable, Optional

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QAbstractItemView

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets.common.smooth_scroll import SmoothMode

DEFAULT_MS = 120      # recommended glide per wheel notch
DEFAULT_FPS = 0       # 0 = the monitor's refresh rate
STYLES = ("direct", "soft")   # starts at full speed and fades out | also starts gently
NOTCH = 120           # angle of one notch of a normal wheel
SETTLE_MS = 160       # after fine steps: this long without a new one, then the list snaps to a row
LONGEST_FRAME = 0.1   # a longer standstill does not count as time of the glide


class GlideEngine(QObject):
    """Moves one scroll bar. Takes the place of QFluentWidgets' two engines."""
    stopped = Signal()

    def __init__(self, widget, orient=Qt.Orientation.Vertical, clock=time.perf_counter) -> None:
        super().__init__(widget)
        self.zoom: Optional[Callable[[float], None]] = None    # Ctrl + wheel, in notches
        self.widget, self.orient, self._clock = widget, orient, clock
        self.enabled, self.duration, self.wanted_fps, self.fps = True, DEFAULT_MS, DEFAULT_FPS, 60
        self.acceleration, self.style = False, STYLES[0]
        self.snap_px = 0             # row height: every glide ends on a whole row
        self.rows_per_notch = 3
        self.moving = False
        self._pos = self._target = self._speed = 0.0
        self._shown = 0              # the value set last; another value means somebody else moved the list
        self._last = self._due = 0.0
        self._notches: deque[float] = deque()
        self._timer = QTimer(self, singleShot=True)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.timeout.connect(self._frame)
        self._settle = QTimer(self, singleShot=True, interval=SETTLE_MS)
        self._settle.timeout.connect(self._to_row)
        if orient == Qt.Orientation.Vertical:
            self._bar().valueChanged.connect(self._moved)

    def setSmoothMode(self, _mode) -> None:  # noqa: N802 (called by QFluentWidgets)
        """The way of moving comes from :meth:`configure`."""

    def configure(self, *, enabled: bool, duration_ms: int, fps: int, acceleration: bool, style: str = STYLES[0],
                  snap_px: int = 0, rows_per_notch: int = 3) -> None:
        self.duration = max(0, int(duration_ms))
        self.enabled = bool(enabled) and self.duration > 0
        self.wanted_fps = int(fps or 0)
        self.fps = self._real_fps()
        self.acceleration = bool(acceleration)
        self.style = style if style in STYLES else STYLES[0]
        self.snap_px = max(0, int(snap_px))
        self.rows_per_notch = max(1, int(rows_per_notch))

    def _real_fps(self) -> int:
        return max(30, min(360, self.wanted_fps or screen_fps(self.widget)))

    # -- the wheel ----------------------------------------------------------------------------
    def _bar(self):
        return self.widget.verticalScrollBar() if self.orient == Qt.Orientation.Vertical \
            else self.widget.horizontalScrollBar()

    def _per_item(self) -> bool:
        return isinstance(self.widget, QAbstractItemView) and self.orient == Qt.Orientation.Vertical \
            and self.widget.verticalScrollMode() == QAbstractItemView.ScrollMode.ScrollPerItem

    def _step(self) -> float:
        """Way of one notch in units of the scroll bar."""
        if self._per_item():
            return float(self.rows_per_notch)
        return float(self.rows_per_notch * self.snap_px) if self.snap_px else float(NOTCH)

    def handle(self, e) -> None:
        """A wheel event of the list."""
        turn = e.angleDelta().y() or e.angleDelta().x()
        if not turn:
            return
        if self.zoom is not None and e.modifiers() & Qt.KeyboardModifier.ControlModifier:
            self.zoom(turn / NOTCH)
            return
        bar = self._bar()
        whole = turn % NOTCH == 0
        # Only a mouse wheel turned notch by notch goes from row to row at once.
        row = self.snap_px if whole and self.orient == Qt.Orientation.Vertical and not self._per_item() else 0
        notches = turn / NOTCH * self._boost(whole)
        # without a glide a fine wheel moves less than one unit per step: the rest is kept for the next one
        kept = not self.enabled and abs(self._target - bar.value()) <= 0.5
        base = self._target if self.moving or kept else float(bar.value())
        if row:
            target = round(base / row) * row - round(notches * self.rows_per_notch) * row
        else:
            target = base - notches * self._step()
        self._settle.stop()
        self.glide_to(target)
        if not whole and self.snap_px and self.orient == Qt.Orientation.Vertical:
            self._settle.start()

    def _boost(self, whole: bool) -> float:
        now = self._clock()
        self._notches.append(now)
        while now - self._notches[0] > 0.5:
            self._notches.popleft()
        return 1 + min(len(self._notches) / 15, 1) if self.acceleration and whole else 1.0

    def _to_row(self) -> None:
        row, bar = self.snap_px, self._bar()
        base = self._target if self.moving else bar.value()
        if row and bar.minimum() < base < bar.maximum() and not self._per_item():
            self.glide_to(round(base / row) * row)

    def _moved(self, value: int) -> None:
        """Somebody else moved the list, e.g. by dragging the bar (v3.0.5): once it rests it goes to a whole row."""
        if self.snap_px and not self.moving and value % self.snap_px and not self._per_item():
            self._settle.start()

    # -- moving -------------------------------------------------------------------------------
    def glide_to(self, target: float) -> None:
        bar = self._bar()
        target = max(float(bar.minimum()), min(float(bar.maximum()), float(target)))
        if not self.enabled:
            self._target = target
            bar.setValue(round(target))
            return
        if not self.moving:
            if round(target) == bar.value():
                return
            self._pos, self._speed, self._shown = float(bar.value()), 0.0, bar.value()
            self.fps = self._real_fps()          # the window may be on another monitor now
            now = self._clock()
            self._last, self._due = now - 1 / self.fps, now
            self.moving = True
            self._target = target
            self._frame()                        # the first step comes at once, not one frame later
        else:
            self._target = target

    def _frame(self) -> None:
        if not self.moving:
            return
        bar, now = self._bar(), self._clock()
        if bar.value() != self._shown:           # the bar was dragged, a key was pressed, other rows came
            self.stop()
            if self.orient == Qt.Orientation.Vertical:
                self._moved(bar.value())     # and from there to a whole row
            return
        passed, self._last = min(LONGEST_FRAME, max(0.0, now - self._last)), now
        self._target = max(float(bar.minimum()), min(float(bar.maximum()), self._target))
        self._advance(passed)
        if abs(self._target - self._pos) < 0.5:
            bar.setValue(round(self._target))
            self.stop()
            return
        self._shown = round(self._pos)
        bar.setValue(self._shown)
        self._due = max(self._due + 1 / self.fps, now)       # keeps the beat, but never catches up lost frames
        self._timer.start(max(1, int((self._due - self._clock()) * 1000)))

    def _advance(self, passed: float) -> None:
        """``duration`` covers 99 % of the way."""
        length = self.duration / 1000
        if self.style == "soft":                 # critically damped spring: no jerk, no overshoot
            pull = 6.64 / length
            away = self._pos - self._target
            part = (self._speed + pull * away) * passed
            fade = math.exp(-pull * passed)
            self._speed = (self._speed - pull * part) * fade
            self._pos = self._target + (away + part) * fade
        else:
            self._pos = self._target + (self._pos - self._target) * math.exp(-4.61 * passed / length)

    def stop(self) -> None:
        """Stay where the list is now."""
        self._timer.stop()
        if self.moving:
            self.moving = False
            self.stopped.emit()


def engine_of(delegate) -> Optional[GlideEngine]:
    engine = delegate.verticalSmoothScroll.fixedStepScrollEngine
    return engine if isinstance(engine, GlideEngine) else None


def is_moving(delegate) -> bool:
    engine = delegate.verticalSmoothScroll.fixedStepScrollEngine
    return engine.moving if isinstance(engine, GlideEngine) else bool(engine.stepsLeftQueue)


def screen_fps(widget) -> int:
    screen = widget.screen() if widget is not None else None
    rate = screen.refreshRate() if screen is not None else 60.0
    return int(round(rate)) if rate and rate > 1 else 60


def apply(scroll_delegate, widget, *, enabled: bool, duration_ms: int, fps: int, acceleration: bool,
          style: str = STYLES[0], snap_px: int = 0, rows_per_notch: int = 3) -> None:
    """Install or update the engine on a QFluentWidgets SmoothScrollDelegate.

    ``snap_px`` > 0 (a table's row height): every scroll ends on a whole row, so no
    row is left cut in half – the Tk feel. Without a glide the table scrolls per item.
    """
    if isinstance(widget, QAbstractItemView):
        per_item = bool(snap_px) and not (enabled and duration_ms > 0)
        widget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerItem if per_item
                                     else QAbstractItemView.ScrollMode.ScrollPerPixel)
    for smooth, orient in ((scroll_delegate.verticalSmoothScroll, Qt.Orientation.Vertical),
                           (scroll_delegate.horizonSmoothScroll, Qt.Orientation.Horizontal)):
        engine = smooth.fixedStepScrollEngine
        if not isinstance(engine, GlideEngine):
            engine = GlideEngine(widget, orient)
            smooth.fixedStepScrollEngine = engine
            smooth.wheelEvent = engine.handle     # also touchpads and free-spinning wheels
        engine.configure(enabled=enabled, duration_ms=duration_ms, fps=fps, acceleration=acceleration, style=style,
                         snap_px=snap_px if orient == Qt.Orientation.Vertical else 0, rows_per_notch=rows_per_notch)
        smooth.setDynamicEngineEnabled(False)
        smooth.setSmoothMode(SmoothMode.COSINE if engine.enabled else SmoothMode.NO_SMOOTH)
