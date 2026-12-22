"""The moving part of the welcome screen (v4.3.0): a camera in a small painted room.

It starts inside the monitor, which boots, and backs out into the room. Every page of the introduction looks
at another corner of it, and at the end it goes back into the monitor, where the chosen window opens.
Drawn by Qt's software painter only, like the rest of the window (no Direct3D/OpenGL, so no game overlay
wakes up). What never moves is painted once per camera position; when a computer is too slow for the wanted
frame rate, the rate goes down by itself.
"""
from __future__ import annotations

import threading
from dataclasses import replace
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QElapsedTimer, QPointF, QRect, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QImage, QImageReader, QPainter, QPixmap, QRegion, QTransform
from PySide6.QtWidgets import QWidget

from . import welcome_room as room
from .welcome_room import STILL, Look, clamp01, ease, line

OUT_FROM, OUT_SECONDS, PANEL_FROM, OPENING = 2.5, 1.7, 3.5, 4.3      # seconds of the opening
COVER = QSize(124, 186)
TRAVEL = 1.25               # seconds of a camera move
WHOLE = (1.0, 590.0, 250.0)
CENTER = (room.SCREEN.center().x(), room.SCREEN.center().y())
# zoom and the point the camera looks at, for each page of the introduction
SHOTS = ((1.5, *CENTER), (1.42, 860.0, 235.0), (1.1, 640.0, 230.0), WHOLE)
EVENING = {-2: .06, -1: .24, 0: .5, 1: .66, 2: .82, 3: 1.0}         # how dark it is on which page
CAT = QRectF(100, 268, 124, 66)


def _read(file: Path, size: QSize) -> QImage | None:
    """The picture, already small and cut to ``size``; JPEG files are read small, which is much faster."""
    reader = QImageReader(str(file))
    reader.setDecideFormatFromContent(True)
    have = reader.size()
    if have.isValid() and have.width() > 0 and have.height() > 0:
        reader.setScaledSize(have.scaled(size, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
    img = reader.read()
    if img.isNull():
        return None
    if img.size() != size:
        img = img.scaled(size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
        img = img.copy(QRect((img.width() - size.width()) // 2, (img.height() - size.height()) // 2,
                             size.width(), size.height()))
    return img


def smooth(x: float) -> float:
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def night_now(hour: float) -> float:
    """0 = day, 1 = night, for the option that follows the real clock."""
    return smooth((7.5 - hour) / 2) if hour < 12 else smooth((hour - 17) / 4)


class Stage(QWidget):
    """``opened`` = the opening is over, ``panel_at`` = 0..1, how far the bar has come in."""
    opened = Signal()
    panel_at = Signal(float)
    _built = Signal(object)

    def __init__(self, parent, opts: dict, look: Look) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)
        self.opts, self.look = opts, look
        self.panel = QRect()
        self.page = -2                  # 0–3: a page of the introduction, -2 and -1: the choices
        self.page_since = 0.0
        self.leaving = False
        self.calm = not opts["welcome_animation"]
        self.intro = bool(opts["welcome_intro"]) and not self.calm
        self.now = 0.0
        self._skipped = 0.0
        self._done = False
        self._came_from = self._goal = WHOLE
        self._moved_at = -9.0
        self.night = self._night_goal()
        self._woken = -9.0
        self._base: tuple[QPixmap, QPixmap] | None = None       # day and night, the whole room
        self._view: tuple[tuple, QPixmap, QPixmap] | None = None        # the same, sharp for one camera
        self._load_number = 0
        self._clock = QElapsedTimer()
        self._work = QElapsedTimer()
        self.cost = 0.0                 # average milliseconds of one picture
        self._timer = QTimer(self)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.timeout.connect(self._tick)
        self._built.connect(self._take)

    # -- start ------------------------------------------------------------------------------
    def begin(self) -> None:
        self._clock.start()
        if self.calm:
            self._finish()
            self.panel_at.emit(1.0)
            self.update()
            return
        if not self.intro:
            self._skipped = PANEL_FROM
        self._timer.start(round(1000 / self.opts["welcome_fps"]))

    def skip(self) -> None:
        if not self._done and not self.calm:
            self._skipped += max(0.0, OPENING - self.time())

    def stop(self) -> None:
        self._timer.stop()

    @property
    def over(self) -> bool:
        return self._done

    def time(self) -> float:
        return self._clock.elapsed() / 1000 * self.opts["welcome_speed"] / 100 + self._skipped

    def _finish(self) -> None:
        if not self._done:
            self._done = True
            self.opened.emit()

    def _tick(self) -> None:
        now = self.time()
        step, self.now = min(.1, max(0.0, now - self.now)), now
        goal = self._night_goal()
        self.night += max(-step * .3, min(step * .3, goal - self.night))
        if not self._done:
            self.panel_at.emit(ease((now - PANEL_FROM) / .8))
            self.update()
            if now >= OPENING:
                self._finish()
            return
        # the bar is a still picture on top: only its round corners touch the moving part
        self.update(QRegion(self.rect()) - QRegion(self.panel.adjusted(26, 0, -26, 0)) - QRegion(self.panel.adjusted(0, 26, 0, -26)))

    def _pace(self, ms: float) -> None:
        """Never use more than about half of one processor core."""
        self.cost = ms if not self.cost else self.cost * .9 + ms * .1
        want = 1000 / self.opts["welcome_fps"]
        wait = round(min(66.0, max(want, self.cost * 1.8)))
        if abs(wait - self._timer.interval()) > 3 or wait < self._timer.interval() and wait == round(want):
            self._timer.setInterval(wait)

    # -- contents -----------------------------------------------------------------------------
    def set_look(self, look: Look) -> None:
        self.look = replace(look, covers=look.covers or self.look.covers)
        self._base = self._view = None
        self.update()

    def set_page(self, page: int) -> None:
        self.page, self.page_since = page, self.now
        self._go(self._screen_shot() if self.leaving else SHOTS[page] if page >= 0 and self.opts["welcome_camera"] else WHOLE)
        if self.calm:
            self.night = self._night_goal()
        self.update()

    def poke(self, at: QPointF) -> bool:
        """A click on the cat wakes it for a moment."""
        spot = self._matrix(self._camera()).inverted()[0].map(at)
        if self.opts["welcome_cat"] == "none" or self.calm or not CAT.contains(spot):
            return False
        self._woken = self.now
        return True

    def resizeEvent(self, _e) -> None:  # noqa: N802
        self._base = self._view = None

    def load(self, _kind: str, files: list[Path]) -> None:
        """Read the pictures in the background."""
        self._load_number += 1
        threading.Thread(target=self._build, args=(self._load_number, list(files), self.devicePixelRatioF()), daemon=True).start()

    def _build(self, number: int, files: list[Path], ratio: float) -> None:
        images = [img for f in files if (img := _read(f, COVER * ratio))]
        try:
            self._built.emit((number, images))
        except RuntimeError:            # the window was closed meanwhile
            pass

    def _take(self, result) -> None:
        number, images = result
        if number == self._load_number:
            self.look = replace(self.look, covers=[QPixmap.fromImage(img) for img in images])
            self.update()

    # -- time of day --------------------------------------------------------------------------
    def _night_goal(self) -> float:
        kind = self.opts["welcome_time"]
        if kind == "clock":
            now = datetime.now()
            return night_now(now.hour + now.minute / 60)
        return {"day": 0.0, "night": 1.0}.get(kind, EVENING[self.page])

    def _hours(self) -> float:
        if self.opts["welcome_time"] == "clock":
            now = datetime.now()
            return now.hour + now.minute / 60
        return 16.6 + self.night * 6.4

    # -- camera -----------------------------------------------------------------------------------
    def _screen_shot(self) -> tuple[float, float, float]:
        """So near that the monitor fills the window."""
        s = room.SCREEN
        return max(self.width() / s.width(), self.height() / s.height()) / self._fit() * 1.01, *CENTER

    def _fit(self) -> float:
        return max(self.width() / room.ROOM.width(), self.height() / room.ROOM.height())

    def _go(self, goal: tuple[float, float, float]) -> None:
        if goal != self._goal:
            self._came_from, self._goal, self._moved_at = self._camera(), goal, self.now

    def _camera(self) -> tuple[float, float, float]:
        if self.calm:
            return self._goal
        if not self._done and self.intro:
            a, b, k = self._screen_shot(), WHOLE, smooth((self.now - OUT_FROM) / OUT_SECONDS)
        else:
            a, b, k = self._came_from, self._goal, smooth((self.now - self._moved_at) / TRAVEL)
        if k >= 1:
            return b
        zoom = a[0] * (b[0] / a[0]) ** k
        # the point follows the zoom, otherwise the picture seems to swing
        way = k if abs(a[0] - b[0]) < .01 else (1 / zoom - 1 / a[0]) / (1 / b[0] - 1 / a[0])
        return zoom, a[1] + (b[1] - a[1]) * way, a[2] + (b[2] - a[2]) * way

    def _matrix(self, camera: tuple[float, float, float]) -> QTransform:
        zoom, x, y = camera
        w, h, s = self.width(), self.height(), self._fit() * zoom
        inside = clamp01((zoom - 1.6) / 1.2)                 # in the monitor the bar does not count
        middle = (self.panel.y() or h) / 2 * (1 - inside) + h / 2 * inside
        left = max(w - room.ROOM.width() * s, min(0.0, w / 2 - x * s))
        top = max(h - room.ROOM.height() * s, min(0.0, middle - y * s))
        return QTransform(s, 0, 0, s, left, top)

    # -- painting -----------------------------------------------------------------------------------
    def _still(self, matrix: QTransform, size: QSize) -> tuple[QPixmap, QPixmap]:
        """The furniture by day and by night."""
        ratio, out = self.devicePixelRatioF(), []
        for night in (False, True):
            pix = QPixmap(size * ratio)
            pix.setDevicePixelRatio(ratio)
            p = QPainter(pix)
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.setTransform(matrix, True)
            room.furniture(p, self.look)
            if night:
                p.fillRect(QRectF(-200, -200, 1600, 1200), QColor(8, 10, 28, 150))
            p.setOpacity(1.0 if night else .45)
            room.lights(p, self.look)
            p.end()
            out.append(pix)
        return out[0], out[1]

    def paintEvent(self, _e) -> None:  # noqa: N802
        self._work.start()
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        p.setLayoutDirection(Qt.LayoutDirection.LeftToRight)     # the room is the same room in Arabic
        camera = self._camera()
        matrix, moving = self._matrix(camera), camera != self._goal or not self._done
        if moving:
            fit = self._fit()
            whole = QSize(round(room.ROOM.width() * fit), round(room.ROOM.height() * fit))
            self._base = self._base or self._still(QTransform.fromScale(fit, fit), whole)
            day, dark = self._base
            target = matrix.mapRect(QRectF(0, 0, room.ROOM.width(), room.ROOM.height()))
        else:
            if not self._view or self._view[0] != camera:
                self._view = (camera, *self._still(matrix, self.size()))
            _camera, day, dark = self._view
            target = QRectF(self.rect())
        source = QRectF(day.rect())
        if self.night < 1:
            p.drawPixmap(target, day, source)
        if self.night > 0:
            p.setOpacity(self.night)
            p.drawPixmap(target, dark, source)
            p.setOpacity(1)
        p.save()
        p.setTransform(matrix, True)
        self._paint_room(p)
        p.restore()
        if not self._done and self.intro:
            k = clamp01((self.now - 1.2) / .4) * (1 - clamp01((self.now - OUT_FROM) / .4))
            line(p, self.look, QRectF(0, self.height() - 46, self.width(), 24), self.look.text("wel_skip"), 13,
                 QColor(255, 255, 255, round(130 * k)), QFont.Weight.Normal)
        p.end()
        if not self.calm and self._done:
            self._pace(self._work.nsecsElapsed() / 1e6)

    def _paint_room(self, p: QPainter) -> None:
        look, page, now = self.look, self.page, self.now
        t = STILL if self.calm else now - self.page_since
        room.view(p, self.night, 0 if self.calm else now)
        cat = self.opts["welcome_cat"]
        if cat != "none":
            awake = 0.0 if self.calm else clamp01(min(now - self._woken, 2.4 - (now - self._woken)) / .15)
            if page == 2 and not self.calm:                      # who is flying there?
                awake = max(awake, clamp01(min(t - 1.0, 2.6 - t) / .15))
            room.cat(p, 0 if self.calm else now, self.night, awake, cat)
            if awake <= 0:
                room.snore(p, look, STILL if self.calm else now)
        room.clock(p, look, self._hours() + (0 if self.calm or page else min(t, 30) * .5))
        room.games(p, look, room.OWNED + (room.SLOTS if page > 2 else room.delivered(t) if page == 2 else 0))
        if page < 1:
            room.web(p)
        else:
            room.cups(p, look, t if page == 1 else STILL)
        room.computer(p, look, 0 if self.calm else now)
        if not self.calm:
            room.steam(p, now)
        lamp = clamp01((self.night - .3) / .2)
        room.lamp(p, lamp * (1 - clamp01((t - 2.6) / .3)) if page == 3 else lamp)
        room.phone(p, look, clamp01((t - 2.0) / .3) if page == 3 else 0.0)
        p.save()
        p.setClipRect(room.SCREEN, Qt.ClipOperation.IntersectClip)
        if self.leaving:
            room.opening(p, look, now)
        elif page >= 0:
            room.SCREENS[page](p, look, t)
        elif not self._done and self.intro and now < OUT_FROM + OUT_SECONDS * .6:
            room.boot(p, look, now)
        else:
            room.program(p, look, now)
        p.restore()
        if page == 2:
            room.drone(p, look, t)
