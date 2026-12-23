"""Coloured light running around the window, the cards or the table.

Painted by Qt's software painter only (no graphics API, so no game overlay). Two things keep it cheap,
at 70 pictures a second on a big screen as well:

* The light of a whole lap is painted once, on a long strip ("tape"). A picture only copies a piece of
  it, a few pixels further along each time.
* What lies under the light is kept as a small picture of its own. Without it, Qt would paint every
  widget the frame touches again for each picture, and that is the whole menu on the left.

Analogy: a film strip pulled past a window, instead of a new painting for every picture.
"""
from __future__ import annotations

import math
from typing import Callable, Optional

from PySide6.QtCore import QElapsedTimer, QEvent, QPoint, QPointF, QRect, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QImage, QLinearGradient, QPainter, QPen, QPixmap, QRegion, QTransform
from PySide6.QtWidgets import QWidget

from . import designs

SOFT_LAYERS = 4
LUT = 2048
NOSE = 6           # the head of the comet fades in over that many pixels: no hard edge that jumps along
REST_MS = 250      # how often a resting light looks whether it may go on
LAYOUT_MS = 60     # how often the places of the frames are checked
GROUND_MS = 50     # what lies under the light is taken again at most this often …
GROUND_MAX_MS = 1500   # … and at least this often, should a change have gone unnoticed

# frame in window coordinates, corner radius, light inside the frame (window) or outside (cards, table)
Target = tuple[QRect, float, bool]
_FORMAT = QImage.Format.Format_ARGB32_Premultiplied


def layers(line: float, soft: float, strength: float) -> list[tuple[float, float]]:
    """(opacity, width) of the strokes that make up the light: a bright line in a soft shine."""
    return [(strength * 0.13, line + 2 * soft * i / SOFT_LAYERS)
            for i in range(SOFT_LAYERS if soft else 0, 0, -1)] + [(strength, float(line))]


def piece(start: int, count: int, length: int) -> list[tuple[int, int, int]]:
    """``count`` pixels of a closed tape from ``start`` on: (offset in the piece, place on the tape, pixels)."""
    out, done = [], 0
    while done < count and length > 0:
        at = (start + done) % length
        n = min(count - done, length - at)
        out.append((done, at, n))
        done += n
    return out


class Tape:
    """The light of one whole lap around a frame, for all four sides."""

    def __init__(self, w: int, h: int, radius: float, inside: bool, ratio: float, colors: QImage, nose: int,
                 forward: bool, strokes: list[tuple[float, float]]) -> None:
        self.ratio, self.inside = ratio, inside
        line = strokes[-1][1]
        self.thick = math.ceil(max(width for _o, width in strokes) / 2 + line / 2)     # what of the light is seen
        self.corner = math.ceil(max(radius, 0)) + (self.thick + 1 if inside else 1)
        self.w, self.h = w, h
        self.length = max(1, round(2 * (w + h) * ratio))
        lap = colors.scaled(self.length, 1, Qt.AspectRatioMode.IgnoreAspectRatio,
                            Qt.TransformationMode.SmoothTransformation).convertToFormat(_FORMAT)
        if nose:        # colour 0 of the table is the head: it is at the far end of the tape, or first if reversed
            p = QPainter(lap)
            p.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
            n = min(round(nose * ratio), self.length // 4)
            for i in range(n):
                p.fillRect(self.length - 1 - i if forward else i, 0, 1, 1, QColor(0, 0, 0, 255 * (i + 1) // (n + 1)))
            p.end()
        self.lap = lap
        band = QImage(self.length, max(1, round(self.thick * ratio)), _FORMAT)
        band.fill(Qt.GlobalColor.transparent)
        p = QPainter(band)
        for opacity, width in strokes:
            # the line sits at the edge of the frame; of the shine only one half is seen
            deep = line / 2 + width / 2
            p.setOpacity(opacity)
            top = 0.0 if inside else self.thick - deep
            p.drawImage(QRectF(0, top * ratio, self.length, deep * ratio), lap, QRectF(0, 0, self.length, 1))
        p.end()
        self.sides = []
        for angle in (0, 90, 180, 270):         # top, right, bottom, left
            pix = QPixmap.fromImage(band if not angle else band.transformed(QTransform().rotate(angle)))
            pix.setDevicePixelRatio(ratio)
            self.sides.append(pix)
        self.masks = corner_masks(self, radius, strokes)

    def paint(self, painter: QPainter, rect: QRect, offset: int) -> None:
        c, t, w, h, r = self.corner, self.thick, self.w, self.h, self.ratio
        if w <= 2 * c or h <= 2 * c:
            return
        out = 0 if self.inside else t
        left, top = rect.left(), rect.top()
        wide, high = round((w - 2 * c) * r), round((h - 2 * c) * r)
        places = (  # first point on the screen, start on the tape, pixels, lies flat?
            (left + c, top - out, round(c * r) - offset, wide, True),
            (left + w - t + out, top + c, round((w + c) * r) - offset, high, False),
            (left + c, top + h - t + out, offset - round((2 * w + h - c) * r), wide, True),
            (left - out, top + c, offset - round((2 * (w + h) - c) * r), high, False))
        for pix, (x, y, start, count, flat) in zip(self.sides, places):
            for shift, at, n in piece(start, count, self.length):
                if flat:
                    painter.drawPixmap(QPointF(x + shift / r, y), pix, QRectF(at, 0, n, pix.height()))
                else:
                    painter.drawPixmap(QPointF(x, y + shift / r), pix, QRectF(0, at, pix.width(), n))

        def color(d: float) -> QColor:
            return self.lap.pixelColor((round(d * r) - offset) % self.length, 0)
        paint_corners(painter, self, rect, color)


def corner_masks(tape, radius: float, strokes: list[tuple[float, float]]) -> list[QImage]:
    """The rounded corners, clockwise from the top left one: only how strong the light is, without colour."""
    out, r = [], tape.ratio
    size = tape.corner + (0 if tape.inside else tape.thick)
    half = strokes[-1][1] / 2 * (1 if tape.inside else -1)
    grow = 0 if tape.inside else tape.thick
    for x, y in ((-grow, -grow), (tape.w - tape.corner, -grow), (tape.w - tape.corner, tape.h - tape.corner),
                 (-grow, tape.h - tape.corner)):
        img = QImage(max(1, math.ceil(size * r)), max(1, math.ceil(size * r)), _FORMAT)
        img.setDevicePixelRatio(r)
        img.fill(Qt.GlobalColor.transparent)
        p = QPainter(img)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.translate(-x, -y)
        path = QRectF(0, 0, tape.w, tape.h).adjusted(half, half, -half, -half)
        for opacity, width in strokes:
            p.setOpacity(opacity)
            p.setPen(QPen(QColor(255, 255, 255), width))
            p.drawRoundedRect(path, radius, radius)
        p.end()
        out.append(img)
    return out


def paint_corners(painter: QPainter, tape, rect: QRect, color: Callable[[float], QColor]) -> None:
    c, w, h = tape.corner, tape.w, tape.h
    grow = 0 if tape.inside else tape.thick
    size = c + grow
    left, top = rect.left(), rect.top()
    around = 2 * (w + h)
    spots = (   # place, distance along the frame at the corner, where the light comes in and goes out
        (left - grow, top - grow, 0, (0, 1), (1, 0)),
        (left + w - c, top - grow, w, (0, 0), (1, 1)),
        (left + w - c, top + h - c, w + h, (1, 0), (0, 1)),
        (left - grow, top + h - c, 2 * w + h, (1, 1), (0, 0)))
    for mask, (x, y, d, a, b) in zip(tape.masks, spots):
        grad = QLinearGradient(QPointF(a[0] * size, a[1] * size), QPointF(b[0] * size, b[1] * size))
        for i in range(7):
            grad.setColorAt(i / 6, color((d - c + 2 * c * i / 6) % around))
        img = QImage(mask.size(), _FORMAT)
        img.setDevicePixelRatio(tape.ratio)
        img.fill(Qt.GlobalColor.transparent)
        p = QPainter(img)
        p.fillRect(QRectF(0, 0, size + 1, size + 1), grad)
        p.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
        p.drawImage(QPointF(0, 0), mask)
        p.end()
        painter.drawImage(QPointF(x, y), img)


class GlowOverlay(QWidget):
    def __init__(self, win: QWidget, targets: Callable[[], list[Target]], busy: Callable[[], bool]) -> None:
        super().__init__(win)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
        # it paints what lies under it as well: Qt does not have to ask those widgets for every picture
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self._targets_of = targets
        self._busy = busy
        self._targets: list[Target] = []
        self._tapes: dict[tuple, Tape] = {}
        self._region = QRegion()
        self._ground: list[tuple[QRect, QPixmap]] = []     # what lies under the light
        self._watched: list[QWidget] = []                  # widgets the frame touches
        self._taking = False
        self._stale = True
        self.phase = 0.0
        self.frames = self.grounds = 0
        self._clock, self._layout_age, self._ground_age = QElapsedTimer(), QElapsedTimer(), QElapsedTimer()
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.tick)
        self._interval = 33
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
        self.reverse = bool(s.qt_glow_reverse)
        self.pause_scroll = bool(s.qt_glow_pause_scroll)
        self.only_active = bool(s.qt_glow_only_active)
        on = s.qt_glow in designs.GLOW_TARGETS and s.qt_glow != "off"
        self._tapes.clear()
        if not on:
            self._timer.stop()
            self._ground = []
            self._watch([])
            self.hide()
            return
        self._build_lut()
        self.setGeometry(self.parentWidget().rect())
        self.refresh_targets(force=True)
        self.show()
        self.raise_()
        self._clock.start()
        # a still frame only needs to follow the layout, not to be repainted all the time
        self._interval = REST_MS if self.style_name == "static" else round(1000 / num(s.qt_glow_fps, 10, 120, 30))
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.start(self._interval)

    @property
    def running(self) -> bool:
        return self._timer.isActive()

    # -- geometry ---------------------------------------------------------------
    def refresh_targets(self, force: bool = False) -> None:
        self._layout_age.start()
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
        self._ground = []
        self._stale = True
        shapes = {(rect.width(), rect.height()) for rect, _r, _i in targets}
        self._tapes = {key: tape for key, tape in self._tapes.items() if key[:2] in shapes}
        # the mask keeps the overlay away from everything inside the frames
        self.setMask(self._region if not self._region.isEmpty() else QRegion(0, 0, 1, 1))
        self.update()

    # -- what lies under the light ------------------------------------------------
    def eventFilter(self, _widget, e) -> bool:  # noqa: N802
        if not self._taking and e.type() in (QEvent.Type.Paint, QEvent.Type.Move, QEvent.Type.Show, QEvent.Type.Hide):
            self._stale = True
        return False

    def _watch(self, widgets: list[QWidget]) -> None:
        old, new = {id(w): w for w in self._watched}, {id(w): w for w in widgets}
        for key, widget in old.items():
            if key not in new:
                try:
                    widget.removeEventFilter(self)
                except RuntimeError:        # deleted meanwhile
                    pass
        for key, widget in new.items():
            if key not in old:
                widget.installEventFilter(self)
        self._watched = widgets

    def _touched(self) -> list[QWidget]:
        """Every visible widget the frames run across."""
        out: list[QWidget] = []

        def look(parent: QWidget, at: QPoint) -> None:
            for child in parent.children():
                if child is self or not isinstance(child, QWidget) or child.isWindow() or not child.isVisible():
                    continue
                place = child.geometry().translated(at)
                if self._region.intersects(place):
                    out.append(child)
                    look(child, place.topLeft())
        look(self.window(), QPoint(0, 0))
        return out

    def take_ground(self) -> None:
        """Keep a picture of the window under the light, without the light."""
        win, ratio = self.window(), self.devicePixelRatioF()
        ground = []
        self._taking = True
        # an opaque widget hides what lies under it, for this picture as well
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, False)
        try:
            for rect in self._region:
                pix = QPixmap(math.ceil(rect.width() * ratio), math.ceil(rect.height() * ratio))
                pix.setDevicePixelRatio(ratio)
                pix.fill(Qt.GlobalColor.transparent)
                win.render(pix, QPoint(0, 0), QRegion(rect), QWidget.RenderFlag.DrawChildren)
                ground.append((QRect(rect), pix))
        finally:
            self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
            self._taking = False
        self._ground = ground
        self._stale = False
        self._ground_age.start()
        self.grounds += 1
        self._watch(self._touched())

    def _ground_due(self) -> bool:
        age = self._ground_age.elapsed() if self._ground_age.isValid() else GROUND_MAX_MS
        return not self._ground or age >= (GROUND_MS if self._stale else GROUND_MAX_MS)

    # -- animation --------------------------------------------------------------
    def _rest(self, on: bool) -> None:
        interval = max(REST_MS, self._interval) if on else self._interval
        if self._timer.interval() != interval:
            self._timer.setInterval(interval)

    def tick(self) -> None:
        win = self.window()
        dt = min(0.1, self._clock.restart() / 1000.0)   # no jump after a pause
        handle = win.windowHandle()
        if win.isMinimized() or not win.isVisible() or (handle is not None and not handle.isExposed()):
            self._rest(True)
            return
        if not self._layout_age.isValid() or self._layout_age.elapsed() >= LAYOUT_MS:
            self.refresh_targets()
        still = self.style_name == "static" or (self.only_active and not win.isActiveWindow())
        self._rest(still)
        fresh = self._ground_due()
        if fresh:
            self.take_ground()
        if not still and not (self.pause_scroll and self._busy()):
            self.phase = (self.phase + (-dt if self.reverse else dt) / self.seconds) % 1.0
        elif not fresh:
            return
        self.update(self._region)

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self._taking:
            return
        self.frames += 1
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        if self._ground:
            for rect, pix in self._ground:
                painter.drawPixmap(rect.topLeft(), pix)
        else:       # the first picture comes with the next tick
            painter.fillRect(self.rect(), self.window().palette().window())
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        phase = 0.0 if self.style_name == "static" else self.phase
        for rect, radius, inside in self._targets:
            tape = self._tape(rect.width(), rect.height(), radius, inside)
            if self.style_name == "pulse":      # the whole frame has one colour
                self._paint_plain(painter, rect, tape, self._lut[int(phase * LUT) % LUT])
            else:
                tape.paint(painter, rect, round(phase * tape.length))

    def _tape(self, w: int, h: int, radius: float, inside: bool) -> Tape:
        ratio = self.devicePixelRatioF()
        key = (w, h, radius, inside, ratio)
        tape = self._tapes.get(key)
        if tape is None:
            tape = self._tapes[key] = Tape(w, h, radius, inside, ratio, self._colors,
                                           NOSE if self.style_name == "comet" else 0, not self.reverse,
                                           layers(self.line, self.soft, self.strength))
        return tape

    def _build_lut(self) -> None:
        """All colours of one lap: as a list for a frame in one colour, as a line of pixels for the tapes."""
        self._lut = []
        for i in range(LUT):
            r, g, b, a = designs.glow_color(self.style_name, self.colors, 0.0, i / LUT, self.tail)
            self._lut.append(QColor(r, g, b, round(255 * a)))
        row = self._lut if self.reverse else self._lut[::-1]       # what is behind the head lies against the run
        self._colors = QImage(LUT, 1, QImage.Format.Format_ARGB32)
        for i, color in enumerate(row):
            self._colors.setPixelColor(i, 0, color)

    def _paint_plain(self, painter: QPainter, rect: QRect, tape: Tape, color: QColor) -> None:
        c, line = tape.corner, self.line
        if rect.width() <= 2 * c or rect.height() <= 2 * c:
            return
        x, y, w, h = rect.left(), rect.top(), rect.width(), rect.height()
        for opacity, width in layers(self.line, self.soft, self.strength):
            deep = line / 2 + width / 2
            out = 0.0 if tape.inside else deep
            painter.setOpacity(opacity)
            for strip in (QRectF(x + c, y - out, w - 2 * c, deep), QRectF(x + c, y + h - deep + out, w - 2 * c, deep),
                          QRectF(x - out, y + c, deep, h - 2 * c), QRectF(x + w - deep + out, y + c, deep, h - 2 * c)):
                painter.fillRect(strip, color)
        painter.setOpacity(1.0)
        paint_corners(painter, tape, rect, lambda _d: color)
