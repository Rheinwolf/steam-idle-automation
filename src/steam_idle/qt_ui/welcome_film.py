"""The moving part of the welcome screen (v4.7.9): a camera in a little 3D room.

The room is a real 3D model (made with Blender), but the user's computer calculates none of it: every camera
position was rendered in advance and lies in ``assets/welcome/room.zip``. Here the pictures are only shown,
by Qt's software painter like the rest of the window (no Direct3D/OpenGL, so no game overlay wakes up).

* A *stop* is a thing in the room to look at. It has pictures from left to right, the mouse chooses one of them,
  so near and far things move against each other like in a real room.
* A *flight* leads from one stop to another one; it can also be played backwards.
* The monitor in the room is alive: for every picture the corners of its screen are known, and a mask of what
  stands in front of it, so :mod:`welcome_screen` can draw the user's own games and design into it.
"""
from __future__ import annotations

import json
import math
import sys
import threading
import zipfile
from collections import deque
from pathlib import Path
from typing import Callable, Optional

from PySide6.QtCore import QBuffer, QElapsedTimer, QIODevice, QPointF, QRect, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QImage, QImageReader, QLinearGradient, QPainter, QPixmap, QPolygonF, QRadialGradient, QTransform
from PySide6.QtWidgets import QWidget

from . import welcome_screen as screen
from .welcome_screen import STILL, Look, clamp01, ease, line

COVER = QSize(124, 186)
BOOT, OUT = 2.5, 1.6            # seconds: the monitor starts, then the camera backs out of it
CARD_SECONDS = .7               # the card slides in
SCENE_SECONDS = 6.5             # one scene of the introduction
FLIGHT_FPS = 24
ZOOM = 1.03                     # the picture is a little larger than the window and breathes
INTO = .8                       # so much of the monitor is seen when the camera is in it
# the introduction: text, stop, what the monitor shows meanwhile
SCENES = (("run", "monitor", screen.running), ("unlock", "shelf", screen.unlocked),
          ("grab", "chest", screen.post), ("relax", "cat", screen.evening))

CHEST = (.813, .64)             # the middle of the open chest in its pictures, as a part of width and height


def smooth(x: float) -> float:
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def find_pack() -> Optional[Path]:
    """``room.zip`` in the source tree or in the packed program."""
    places = [Path(__file__).resolve().parents[3]]
    base = getattr(sys, "_MEIPASS", None)
    if base:
        places.insert(0, Path(base))
    return next((f for p in places if (f := p / "assets" / "welcome" / "room.zip").is_file()), None)


class Pack:
    """The pictures of the film. ``film.json`` says what is in there."""

    def __init__(self, file: Path) -> None:
        self._zip = zipfile.ZipFile(file)
        about = json.loads(self._zip.read("film.json"))
        self.size = QSize(*about["size"])
        self.looks: dict[str, list[str]] = about["looks"]
        self.flights: dict[tuple[str, str], list[str]] = {}
        for way, names in about["flights"].items():
            a, b = way.split(">")
            self.flights[a, b] = names
            self.flights.setdefault((b, a), names[::-1])
        self.corners: dict[str, list[float]] = about["corners"]
        self._masks = set(about["masks"])
        self._last: tuple[str, Optional[QImage]] = ("", None)

    def close(self) -> None:
        self._zip.close()

    def picture(self, name: str) -> QImage:
        if self._last[0] != name:
            self._last = (name, QImage.fromData(self._zip.read(name + ".webp")))
        return self._last[1]

    def mask(self, name: str) -> Optional[QImage]:
        """Where the screen can be seen: grey values, white = nothing stands in front of it."""
        if name not in self._masks:
            return None
        return QImage.fromData(self._zip.read(f"mask/{name}.png")).convertToFormat(QImage.Format.Format_Grayscale8)

    def route(self, a: str, b: str) -> list[str]:
        """The pictures between two stops, over as few stops as possible."""
        came: dict[str, str] = {a: a}
        waiting = deque([a])
        while waiting and b not in came:
            here = waiting.popleft()
            for start, end in self.flights:
                if start == here and end not in came:
                    came[end] = here
                    waiting.append(end)
        if a == b or b not in came:
            return []
        stops = [b]
        while stops[-1] != a:
            stops.append(came[stops[-1]])
        stops.reverse()
        return [name for way in zip(stops, stops[1:]) for name in self.flights[way]]


def pack_problem() -> str:
    """Is the room in this program and can its pictures be read? ``""`` = yes. For the check of the packed program."""
    file = find_pack()
    if file is None:
        return "missing"
    try:
        pack = Pack(file)
        try:
            return "" if pack.picture(pack.looks["room"][0]).size() == pack.size else "unreadable"
        finally:
            pack.close()
    except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
        return f"broken ({exc})"


def read_cover(file: Path | bytes, size: QSize) -> Optional[QImage]:
    """The picture, already small and cut to ``size``; JPEG files are read small, which is much faster."""
    if isinstance(file, bytes):
        body = QBuffer()
        body.setData(file)
        body.open(QIODevice.OpenModeFlag.ReadOnly)
        reader = QImageReader(body)
    else:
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


class Film(QWidget):
    """``opened`` = the introduction is over, ``card_at`` = 0..1, how far the card has come in."""
    opened = Signal()
    card_at = Signal(float)
    _built = Signal(object)

    def __init__(self, parent, opts: dict, look: Look) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)
        self.setMouseTracking(True)
        self.opts, self.look = opts, look
        file = find_pack()
        self.pack = Pack(file) if file else None
        self.card = QRect()
        self.calm = not opts["welcome_animation"] or self.pack is None
        self.stop_name = "monitor"
        self.shows: Callable = screen.program   # what is on the monitor
        self.scene = -1                 # 0–3: a scene of the introduction
        self.now = self._scene_since = self._shown_since = 0.0
        self._skipped = 0.0
        self._over = False
        self._zoom_from, self._zoom_to, self._zoom_since, self._zoom_long = 1.0, 1.0, 0.0, OUT  # 1 = in the monitor
        self._route: list[str] = []
        self._route_at = self._route_speed = 0.0
        self._sight = self._sight_goal = .5             # 0 = from the left, 1 = from the right
        self._card_since: Optional[float] = None
        self._load_number = 0
        self._clock, self._work = QElapsedTimer(), QElapsedTimer()
        self.cost = 0.0                 # average milliseconds of one picture
        self._timer = QTimer(self)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.timeout.connect(self._tick)
        self._built.connect(self._take)

    # -- the way through ------------------------------------------------------------------------
    def begin(self) -> None:
        self._clock.start()
        if self.calm:
            self._zoom_from = self._zoom_to = 0.0
            self.stop_name = "room"
            self._finish()
            self.card_at.emit(1.0)
            self.update()
            return
        if self.opts["welcome_intro"]:
            self.shows = screen.boot
        else:
            self._zoom_from = self._zoom_to = 0.0
            self.stop_name = "room"
            self._after_boot()
        self._timer.start(round(1000 / self.opts["welcome_fps"]))

    @property
    def over(self) -> bool:
        return self._over

    def time(self) -> float:
        return self._clock.elapsed() / 1000 * self.opts["welcome_speed"] / 100 + self._skipped

    def skip(self) -> None:
        """A click in the opening or the introduction: straight to the questions."""
        if not self._over and not self.calm:
            self.now = self.time()
            self._to_questions()

    def stop(self) -> None:
        self._timer.stop()

    def _after_boot(self) -> None:
        if self.opts["welcome_tour"]:
            self.play_scene(0)
        else:
            self._to_questions()

    def play_scene(self, i: int) -> None:
        if i >= len(SCENES):
            self._to_questions()
            return
        _name, stop, self.shows = SCENES[i]
        self.scene, self._scene_since = i, self.now
        self._shown_since = self.now
        self.fly_to(stop)

    def _to_questions(self) -> None:
        self.scene = -1
        self.set_screen(screen.program)
        if self._zoom_to:
            self.zoom(0.0, .8)
        self.fly_to("room")
        self._card_since = self.now
        self._finish()

    def _finish(self) -> None:
        if not self._over:
            self._over = True
            self.opened.emit()

    def set_screen(self, shows: Callable) -> None:
        self.shows, self._shown_since = shows, self.now
        self.update()

    def set_look(self, look: Look) -> None:
        look.covers = look.covers or self.look.covers
        self.look = look
        self.update()

    def fly_to(self, stop: str) -> None:
        if self.pack is None or stop not in self.pack.looks or stop == self.stop_name:
            return
        if self.calm:
            self.stop_name = stop
        else:
            route = self.pack.route(self.stop_name, stop)
            if self._route:             # still on the way: from here on, not from the last stop
                here = self._route[min(int(self._route_at), len(self._route) - 1)]
                route = route[route.index(here):] if here in route else route
            hops = max(1.0, len(route) / 17)
            self._route, self._route_at = route, 0.0
            self._route_speed = FLIGHT_FPS * hops ** .7         # long ways a little faster
            self.stop_name = stop
        self.update()

    def zoom(self, to: float, seconds: float) -> None:
        self._zoom_from, self._zoom_to = self._zoom(), to
        self._zoom_since, self._zoom_long = self.now, seconds

    def _zoom(self) -> float:
        k = smooth((self.now - self._zoom_since) / self._zoom_long)
        return self._zoom_from + (self._zoom_to - self._zoom_from) * k

    def leave(self) -> None:
        """The program opens: the camera goes into the monitor."""
        self.set_screen(screen.opening)
        self.fly_to("monitor")
        if self.calm:
            self._zoom_from = self._zoom_to = 1.0
        else:
            self._leaving_at = self.now + len(self._route) / max(1.0, self._route_speed)

    _leaving_at: Optional[float] = None

    # -- time ---------------------------------------------------------------------------------
    def _tick(self) -> None:
        now = self.time()
        step, self.now = min(.1, max(0.0, now - self.now)), now
        if self.shows is screen.boot and self.scene < 0 and not self._over:
            if self._zoom_to and now >= BOOT:
                self.zoom(0.0, OUT)
            elif not self._zoom_to and now >= BOOT + OUT:
                self._after_boot()
        if self.scene >= 0 and now - self._scene_since >= SCENE_SECONDS:
            self.play_scene(self.scene + 1)
        if self._leaving_at is not None and now >= self._leaving_at:
            self._leaving_at = None
            self.zoom(1.0, 1.1)
        if self._route:
            self._route_at += step * self._route_speed
            if self._route_at >= len(self._route):
                self._route = []
                self._sight = .5
        else:
            self._sight += (self._sight_goal - self._sight) * min(1.0, step * 5)
        if self._card_since is not None:
            part = (now - self._card_since) / CARD_SECONDS
            self.card_at.emit(ease(part))
            if part >= 1:
                self._card_since = None
        self.update()

    def _pace(self, ms: float) -> None:
        """Never use more than about half of one processor core."""
        self.cost = ms if not self.cost else self.cost * .9 + ms * .1
        want = 1000 / self.opts["welcome_fps"]
        wait = round(min(66.0, max(want, self.cost * 1.8)))
        if abs(wait - self._timer.interval()) > 3 or wait < self._timer.interval() and wait == round(want):
            self._timer.setInterval(wait)

    def look_from(self, x: float) -> None:
        """The mouse is at ``x`` (0..1 of the width)."""
        if self.opts["welcome_camera"] and not self.calm:
            self._sight_goal = .35 + .5 * clamp01(x)     # never so far that things hide behind the card

    # -- pictures ---------------------------------------------------------------------------------
    def load(self, _kind: str, files: list) -> None:
        """Read the user's covers in the background."""
        self._load_number += 1
        threading.Thread(target=self._build, args=(self._load_number, list(files), self.devicePixelRatioF()), daemon=True).start()

    def _build(self, number: int, files: list, ratio: float) -> None:
        images = [img for f in files if (img := read_cover(f, COVER * ratio))]
        try:
            self._built.emit((number, images))
        except RuntimeError:            # the window was closed meanwhile
            pass

    def _take(self, result) -> None:
        number, images = result
        if number == self._load_number:
            self.look.covers = [QPixmap.fromImage(img) for img in images]
            self.update()

    def frame(self) -> str:
        """Name of the picture that belongs on the screen now."""
        if self._route:
            return self._route[min(int(self._route_at), len(self._route) - 1)]
        names = self.pack.looks[self.stop_name]
        return names[round(self._sight * (len(names) - 1))]

    # -- painting -----------------------------------------------------------------------------------
    def _view(self, name: str) -> QRectF:
        """The part of the picture that fills the window."""
        w, h = self.pack.size.width(), self.pack.size.height()
        ratio = self.width() / max(1, self.height())
        zoom = ZOOM + (0 if self.calm else .012 * math.sin(self.now * .5))
        vw, vh = (w / zoom, w / zoom / ratio) if w / h < ratio else (h / zoom * ratio, h / zoom)
        full = QRectF((w - vw) / 2, (h - vh) / 2, vw, vh)
        k = self._zoom()
        if k <= 0:
            return full
        c = self.pack.corners.get(name)
        if not c:
            return full
        xs, ys = c[0::2], c[1::2]
        iw = min((max(xs) - min(xs)), (max(ys) - min(ys)) * ratio) * INTO
        mx, my = sum(xs) / 4, sum(ys) / 4
        near = QRectF(mx - iw / 2, my - iw / ratio / 2, iw, iw / ratio)
        # the width shrinks evenly, the middle follows it
        size = full.width() * (near.width() / full.width()) ** k
        way = (full.width() - size) / max(1e-6, full.width() - near.width())
        middle = full.center() + (near.center() - full.center()) * way
        return QRectF(middle.x() - size / 2, middle.y() - size / ratio / 2, size, size / ratio)

    def paintEvent(self, _e) -> None:  # noqa: N802
        self._work.start()
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        p.setLayoutDirection(Qt.LayoutDirection.LeftToRight)     # the room is the same room in Arabic
        if self.pack is None:
            screen.backdrop(p, self.look, QRectF(self.rect()))
            return
        name = self.frame()
        view = self._view(name)
        p.drawImage(QRectF(self.rect()), self.pack.picture(name), view)
        self._paint_monitor(p, name, view)
        if self.scene >= 0:
            if SCENES[self.scene][0] == "grab" and not self._route:
                self._paint_gifts(p, view)
            self._paint_scene(p)
        if not self._over:
            line(p, self.look, QRectF(0, self.height() - 42, self.width(), 24), self.look.text("wel_skip"), 13,
                 QColor(255, 255, 255, round(150 * clamp01((self.now - 1.2) / .4))), QFont.Weight.Normal)
        p.end()
        if not self.calm:
            self._pace(self._work.nsecsElapsed() / 1e6)

    def _paint_monitor(self, p: QPainter, name: str, view: QRectF) -> None:
        corners, mask = self.pack.corners.get(name), self.pack.mask(name)
        if not corners or mask is None:
            return
        k = self.width() / view.width()
        quad = QPolygonF([QPointF((x - view.x()) * k, (y - view.y()) * k) for x, y in zip(corners[0::2], corners[1::2])])
        box = quad.boundingRect().toAlignedRect().adjusted(-1, -1, 1, 1).intersected(self.rect())
        if box.width() < 4 or box.height() < 4:
            return
        ratio = self.devicePixelRatioF()
        # first flat and about as large as it will be seen, then turned into the room
        s = screen.SCREEN
        scale = max(.3, min(4.0, quad.boundingRect().width() / s.width())) * ratio
        flat = QPixmap(round(s.width() * scale), round(s.height() * scale))
        q = QPainter(flat)
        q.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        q.scale(flat.width() / s.width(), flat.height() / s.height())
        q.translate(-s.topLeft())
        self.shows(q, self.look, STILL if self.calm else self.now - self._shown_since)
        q.end()
        patch = QImage(box.size() * ratio, QImage.Format.Format_ARGB32_Premultiplied)
        patch.setDevicePixelRatio(ratio)
        patch.fill(0)
        w, h = flat.width(), flat.height()
        turn = QTransform()
        if not QTransform.quadToQuad(QPolygonF([QPointF(0, 0), QPointF(w, 0), QPointF(w, h), QPointF(0, h)]),
                                     quad.translated(-box.x(), -box.y()), turn):
            return
        q = QPainter(patch)
        q.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        q.save()
        q.setTransform(turn, True)
        q.drawPixmap(0, 0, flat)
        q.restore()
        q.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
        part = QRectF(view.x() + box.x() / k, view.y() + box.y() / k, box.width() / k, box.height() / k)
        see = QImage(mask.constBits(), mask.width(), mask.height(), mask.bytesPerLine(), QImage.Format.Format_Alpha8)
        q.drawImage(QRectF(0, 0, box.width(), box.height()), see, part)
        q.end()
        p.drawImage(box.topLeft(), patch)

    def _paint_gifts(self, p: QPainter, view: QRectF) -> None:
        """The mail is here: games sail into the open chest, it lights up for each of them."""
        k = self.width() / view.width()
        w, h = self.pack.size.width(), self.pack.size.height()
        into = QPointF((CHEST[0] * w - view.x()) * k, (CHEST[1] * h - view.y()) * k)
        t = self.now - self._shown_since - 1.1
        size = self.height() * .2
        for i in range(8):
            part = (t - i * .45) / 1.3
            if not 0 < part < 1.35:
                continue
            if part >= 1:                       # it has arrived
                glow = QRadialGradient(into, size * .9)
                glow.setColorAt(0, QColor(236, 214, 255, round(190 * (1.35 - part) / .35)))
                glow.setColorAt(1, QColor(236, 214, 255, 0))
                p.fillRect(QRectF(into.x() - size, into.y() - size, size * 2, size * 2), glow)
                continue
            side = (-.34, .1, -.16, .16, -.26, .02, -.3, .08)[i] * self.width()
            fall = part * part * .55 + part * .45
            x = into.x() + side * (1 - smooth(part))
            y = -size + (into.y() + size) * fall - math.sin(part * math.pi) * self.height() * .06
            high = size * (1 - .62 * smooth((part - .55) / .45))
            p.save()
            p.setOpacity(clamp01((1 - part) / .12))
            p.translate(x, y)
            p.rotate((1 - part) * (24 if i % 2 else -24) + 8 * math.sin(part * 7 + i))
            screen.cover(p, self.look, i, QRectF(-high / 3, -high / 2, high * 2 / 3, high), high * .05)
            p.restore()

    def _paint_scene(self, p: QPainter) -> None:
        """The words of the introduction, on the quiet left side of the picture."""
        t = self.now - self._scene_since
        k = min(smooth((t - .45) / .5), 1 - smooth((t - SCENE_SECONDS + .45) / .4))
        if k <= 0:
            return
        w, h = self.width(), self.height()
        shadow = QLinearGradient(0, 0, w * .62, 0)
        shadow.setColorAt(0, QColor(6, 8, 22, round(215 * k)))
        shadow.setColorAt(.6, QColor(6, 8, 22, round(150 * k)))
        shadow.setColorAt(1, QColor(6, 8, 22, 0))
        p.fillRect(QRectF(0, 0, w * .62, h), shadow)
        name = SCENES[self.scene][0]
        left, wide = w * .05, w * .4
        right_to_left = Qt.AlignmentFlag.AlignRight if self.look.right_to_left else Qt.AlignmentFlag.AlignLeft
        flags = int(right_to_left | Qt.AlignmentFlag.AlignAbsolute | Qt.TextFlag.TextWordWrap)
        p.setOpacity(k)
        p.setPen(QColor("white"))
        slide = (1 - k) * 18
        p.setFont(screen.font(self.look, h * .058, QFont.Weight.Black))
        title = QRectF(left, h * .3 - slide, wide, h * .2)
        p.drawText(title, flags | int(Qt.AlignmentFlag.AlignBottom), self.look.text(screen.TITLES[self.scene]))
        p.fillRect(QRectF(left if not self.look.right_to_left else left + wide - 56, title.bottom() + 12, 56, 4), self.look.accent)
        p.setPen(QColor(226, 232, 248))
        p.setFont(screen.font(self.look, h * .0265, QFont.Weight.Normal))
        p.drawText(QRectF(left, title.bottom() + 30, wide, h * .36), flags | int(Qt.AlignmentFlag.AlignTop),
                   self.look.text("wel_text_" + name))
        for i in range(len(SCENES)):
            part = 1.0 if i < self.scene else clamp01(t / SCENE_SECONDS) if i == self.scene else 0.0
            bar = QRectF(left + i * 46, h * .9, 38, 4)
            screen.plate(p, bar, 2, QColor(255, 255, 255, 60))
            if part:
                screen.plate(p, QRectF(bar.x(), bar.y(), max(4.0, bar.width() * part), 4), 2, QColor("white"))
        p.setOpacity(1)
