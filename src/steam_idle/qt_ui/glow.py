"""Coloured light running around the window, the cards or the table.

Painted by Qt's software painter only (no graphics API, so no game overlay).
It stays cheap because only the thin frame is repainted, never the content
inside it, and it can pause while a list is being scrolled.
"""
from __future__ import annotations

import math
from typing import Callable

from PySide6.QtCore import QElapsedTimer, QPointF, QRect, QRectF, Qt, QTimer
from PySide6.QtGui import QBrush, QColor, QConicalGradient, QLinearGradient, QPainter, QPen, QRegion
from PySide6.QtWidgets import QWidget

from . import designs

SAMPLES = 96       # colour samples along one frame
SOFT_LAYERS = 4
LUT = 720

# frame in window coordinates, corner radius, light inside the frame (window) or outside (cards, table)
Target = tuple[QRect, float, bool]


def frame_samples(w: float, h: float, n: int = SAMPLES) -> list[tuple[float, float]]:
    """(conical gradient position, distance along the frame 0..1) for points evenly spread
    along a w×h frame. The light then runs at the same speed on long and short sides."""
    out = []
    total = 2 * (w + h)
    for i in range(n):
        d = i / n * total
        if d < w:
            x, y = d, 0.0
        elif d < w + h:
            x, y = w, d - w
        elif d < 2 * w + h:
            x, y = w - (d - w - h), h
        else:
            x, y = 0.0, h - (d - 2 * w - h)
        angle = math.atan2(h / 2 - y, x - w / 2) / (2 * math.pi) % 1.0   # counter-clockwise like Qt
        out.append((angle, i / n))
    out.sort()
    return out


class GlowOverlay(QWidget):
    def __init__(self, win: QWidget, targets: Callable[[], list[Target]], busy: Callable[[], bool]) -> None:
        super().__init__(win)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self._targets_of = targets
        self._busy = busy
        self._targets: list[Target] = []
        self._samples: dict[tuple[int, int], list[tuple[float, float]]] = {}
        self._region = QRegion()
        self.phase = 0.0
        self.frames = 0
        self._clock = QElapsedTimer()
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.tick)
        self.style_name, self.colors = "loop", [(102, 192, 244)]
        self.seconds, self.line, self.soft, self.strength, self.tail = 6.0, 2, 8, 1.0, 0.35
        self.reverse, self.pause_scroll, self.only_active = False, True, False
        self.hide()

    # -- options ----------------------------------------------------------------
    def configure(self, s) -> None:
        def num(value, low, high, default):
            try:
                return max(low, min(high, int(value)))
            except (TypeError, ValueError):
                return default
        self.style_name = s.qt_glow_style if s.qt_glow_style in designs.GLOW_STYLES else "loop"
        self.colors = designs.glow_palette(s)
        self.seconds = float(num(s.qt_glow_seconds, 1, 60, 6))
        self.line = num(s.qt_glow_width, 1, 8, 2)
        self.soft = num(s.qt_glow_soft, 0, 24, 8)
        self.strength = num(s.qt_glow_strength, 10, 100, 90) / 100.0
        self.tail = num(s.qt_glow_tail, 5, 100, 35) / 100.0
        self._build_lut()
        self.reverse = bool(s.qt_glow_reverse)
        self.pause_scroll = bool(s.qt_glow_pause_scroll)
        self.only_active = bool(s.qt_glow_only_active)
        on = s.qt_glow in designs.GLOW_TARGETS and s.qt_glow != "off"
        if not on:
            self._timer.stop()
            self.hide()
            return
        self.setGeometry(self.parentWidget().rect())
        self.refresh_targets(force=True)
        self.show()
        self.raise_()
        self._clock.start()
        # a still frame only needs to follow the layout, not to be repainted all the time
        interval = 250 if self.style_name == "static" else round(1000 / num(s.qt_glow_fps, 10, 120, 30))
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.start(interval)

    @property
    def running(self) -> bool:
        return self._timer.isActive()

    # -- geometry ---------------------------------------------------------------
    def refresh_targets(self, force: bool = False) -> None:
        targets = self._targets_of()
        if targets == self._targets and not force:
            return
        self._targets = targets
        reach = self.line + self.soft + 1
        region = QRegion()
        for rect, _radius, inside in targets:
            # outside: the table/card itself is never touched, so its content is not repainted
            grow, shrink = (0, reach) if inside else (reach, 0)
            region += QRegion(rect.adjusted(-grow, -grow, grow, grow)) - QRegion(
                rect.adjusted(shrink, shrink, -shrink, -shrink))
        self._region = region & QRegion(self.rect())
        self._samples.clear()
        # the mask keeps the overlay away from everything inside the frames
        self.setMask(self._region if not self._region.isEmpty() else QRegion(0, 0, 1, 1))
        self.update()

    # -- animation --------------------------------------------------------------
    def tick(self) -> None:
        win = self.window()
        dt = min(0.1, self._clock.restart() / 1000.0)   # no jump after a pause
        if win.isMinimized() or not win.isVisible():
            return
        self.refresh_targets()
        if self.style_name == "static" or (self.only_active and not win.isActiveWindow()):
            return
        if self.pause_scroll and self._busy():
            return
        self.phase = (self.phase + (-dt if self.reverse else dt) / self.seconds) % 1.0
        self.update(self._region)

    def paintEvent(self, _e) -> None:  # noqa: N802
        self.frames += 1
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        phase = 0.0 if self.style_name == "static" else self.phase
        for rect, radius, inside in self._targets:
            self._paint_frame(painter, rect, radius, inside, phase)

    def _color(self, pos: float, phase: float) -> QColor:
        if self.style_name == "pulse":   # the whole frame has one colour
            return self._lut[int(phase * LUT) % LUT]
        return self._lut[int((phase - pos) * LUT) % LUT]

    def _build_lut(self) -> None:
        """All colours of one lap, so that a frame only looks them up."""
        self._lut = []
        for i in range(LUT):
            u = i / LUT
            r, g, b, a = designs.glow_color(self.style_name, self.colors, 0.0, u, self.tail)
            self._lut.append(QColor(r, g, b, round(255 * a)))

    def _paint_frame(self, painter: QPainter, rect: QRect, radius: float, inside: bool, phase: float) -> None:
        half = self.line / 2 if inside else -self.line / 2
        path = QRectF(rect).adjusted(half, half, -half, -half)
        layers = [(self.strength * 0.13, self.line + 2 * self.soft * i / SOFT_LAYERS)
                  for i in range(SOFT_LAYERS if self.soft else 0, 0, -1)] + [(self.strength, float(self.line))]
        # straight sides: plain strips with a linear gradient (about ten times cheaper than
        # stroking the whole frame with a conical one)
        corner = math.ceil(max(radius, 0) + self.line + self.soft) + 1
        w, h = rect.width(), rect.height()
        if w <= 2 * corner or h <= 2 * corner:
            return
        total = 2.0 * (w + h)
        x0, x1, y0, y1 = rect.left() + corner, rect.left() + w - corner, rect.top() + corner, rect.top() + h - corner
        painter.setPen(Qt.PenStyle.NoPen)
        sides = (   # start and end point, distance along the frame at both ends, horizontal?, line position
            (QPointF(x0, 0), QPointF(x1, 0), corner, w - corner, True, path.top()),
            (QPointF(0, y0), QPointF(0, y1), w + corner, w + h - corner, False, path.right()),
            (QPointF(x1, 0), QPointF(x0, 0), w + h + corner, 2 * w + h - corner, True, path.bottom()),
            (QPointF(0, y1), QPointF(0, y0), 2 * w + h + corner, total - corner, False, path.left()),
        )
        for start, end, d0, d1, horizontal, line in sides:
            gradient = QLinearGradient(start, end)
            n = max(8, round(SAMPLES * (d1 - d0) / total))
            gradient.setStops([(i / n, self._color((d0 + (d1 - d0) * i / n) / total, phase)) for i in range(n + 1)])
            brush = QBrush(gradient)
            for opacity, width in layers:
                painter.setOpacity(opacity)
                strip = QRectF(x0, line - width / 2, x1 - x0, width) if horizontal \
                    else QRectF(line - width / 2, y0, width, y1 - y0)
                painter.fillRect(strip, brush)
        # rounded corners: the exact frame, but only inside the four small corner squares
        samples = self._samples.get((w, h))
        if samples is None:
            samples = self._samples[(w, h)] = frame_samples(w, h)
        gradient = QConicalGradient(QPointF(path.center()), 0.0)
        stops = [(angle, self._color(pos, phase)) for angle, pos in samples]
        gradient.setStops([(0.0, stops[0][1]), *stops, (1.0, stops[0][1])])
        brush = QBrush(gradient)
        grow = 0 if inside else self.line + self.soft + 1
        clip = QRegion()
        for x in (rect.left() - grow, x1):
            for y in (rect.top() - grow, y1):
                clip += QRegion(x, y, corner + grow, corner + grow)
        painter.save()
        painter.setClipRegion(clip)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        for opacity, width in layers:
            painter.setOpacity(opacity)
            painter.setPen(QPen(brush, width))
            painter.drawRoundedRect(path, radius, radius)
        painter.restore()
