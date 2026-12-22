"""The moving part of the welcome screen (v4.2.7): opening, wall of games, big words, scenes.

Drawn by Qt's software painter only, like the rest of the window (no Direct3D/OpenGL, so no game
overlay wakes up). Pictures are read and put together once, in a thread; a frame then only copies
finished strips. When a computer is too slow for the wanted frame rate, the rate goes down by itself.
"""
from __future__ import annotations

import math
import threading
from pathlib import Path

from PySide6.QtCore import QElapsedTimer, QPointF, QRect, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import (QColor, QFont, QFontMetricsF, QImage, QImageReader, QLinearGradient, QPainter, QPainterPath,
                           QPen, QPixmap, QRadialGradient, QRegion)
from PySide6.QtWidgets import QWidget

from .welcome_scenes import SCENES, STILL, WORDS, Look, alpha, clamp01, ease, font, gamepad, pop

NAME = "Steam Idle Automation"
OPENING = 3.8               # seconds until the choices are there
WALL_FROM, PANEL_FROM, WORDS_FROM = 1.9, 2.75, 3.0
TILT = -10.0                # degrees
GAP = 14
SIZES = {"tall": (150, 225), "wide": (236, 110)}
SINGLE_SECONDS, FADE = 6.0, 1.2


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


def _drawn(i: int, w: int, h: int, colors: list[QColor]) -> QImage:
    """A made-up game box for computers without any pictures."""
    img = QImage(w, h, QImage.Format.Format_RGB32)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    g = QLinearGradient(0, 0, w, h)
    g.setColorAt(0, colors[i % len(colors)].darker(125))
    g.setColorAt(1, colors[(i + 1) % len(colors)].darker(330))
    p.fillRect(img.rect(), g)
    p.setPen(QPen(QColor(255, 255, 255, 26), max(2, w / 40)))
    for k in range(3):
        r = w * (.32 + .22 * k)
        p.drawEllipse(QPointF(w * (.2 + .6 * (i % 2)), h * .3), r, r)
    gamepad(p, QPointF(w / 2, h * .55), min(w, h) * .5, QColor(255, 255, 255, 170))
    p.end()
    return img


class Stage(QWidget):
    """``opened`` = the opening is over, ``panel_at`` = 0..1, how far the panel has come in."""
    opened = Signal()
    panel_at = Signal(float)
    _built = Signal(object)

    def __init__(self, parent, opts: dict, look: Look, icon: QPixmap) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)
        self.opts, self.look, self.icon = opts, look, icon
        self.colors = ("#1b2838", "#0e141b")
        self.dark = True
        self.panel = QRect()
        self.page = -1                  # 0–3: a scene of the introduction, -1: the choices
        self.page_since = 0.0
        self.leaving = False
        self.calm = not opts["welcome_animation"]
        self.intro = bool(opts["welcome_intro"]) and not self.calm
        self.now = 0.0
        self._skipped = 0.0
        self._last = 0
        self._drift = 0.0
        self._done = False
        self._strips: list[QPixmap] = []
        self._strips_since = 0.0
        self._slides: list[tuple[QPixmap, QPixmap]] = []
        self._kind = "tall"
        self._back = self._shade = self._edge = QPixmap()
        self._words: list[tuple[QPixmap, QPixmap]] = []
        self._word_box = QRectF()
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
        self._drift += step * (5.0 if self.leaving else 1.0)
        if not self._done:
            self.panel_at.emit(ease((now - PANEL_FROM) / .8))
            self.update()
            if now >= OPENING:
                self._finish()
            return
        # the panel is a still picture on top: only its round corners touch the moving part
        inner = self.panel.adjusted(26, 26, -26, -26)
        self.update(QRegion(self.rect()) - QRegion(inner.adjusted(-26, 0, 26, 0)) - QRegion(inner.adjusted(0, -26, 0, 26)))

    def _pace(self, ms: float) -> None:
        """Never use more than about half of one processor core."""
        self.cost = ms if not self.cost else self.cost * .9 + ms * .1
        want = 1000 / self.opts["welcome_fps"]
        wait = round(min(66.0, max(want, self.cost * 1.8)))
        if abs(wait - self._timer.interval()) > 3 or wait < self._timer.interval() and wait == round(want):
            self._timer.setInterval(wait)

    # -- contents -----------------------------------------------------------------------------
    def set_look(self, look: Look, colors: tuple[str, str], dark: bool) -> None:
        look.covers = look.covers or self.look.covers
        self.look, self.colors, self.dark = look, colors, dark
        self._bake()
        self.update()

    def set_page(self, page: int) -> None:
        self.page, self.page_since = page, self.now
        self.update()

    def set_texts(self) -> None:
        self._bake_words()
        self.update()

    def resizeEvent(self, _e) -> None:  # noqa: N802
        self._bake()

    def load(self, kind: str, files: list[Path]) -> None:
        """Read and arrange the pictures in the background."""
        self._load_number += 1
        ratio, area = self.devicePixelRatioF(), self._right()
        args = (self._load_number, kind, list(files), ratio, area.width(), area.height(), [QColor(c) for c in self.look.glow])
        threading.Thread(target=self._build, args=args, daemon=True).start()

    def _build(self, number: int, kind: str, files: list[Path], ratio: float, width: float, height: float,
               colors: list[QColor]) -> None:
        try:
            single = self.opts["welcome_style"] == "single" and bool(files)
            result = self._build_slides(files, ratio, width, height) if single else None
            small = "tall" if kind == "hero" else kind
            tw, th = SIZES[small]
            images = [img for f in files if (img := _read(f, QSize(round(tw * ratio), round(th * ratio))))]
            strips = [] if single else self._build_strips(images, tw, th, ratio, width, height, colors)
            self._built.emit((number, small, strips, result or [], images[:12], ratio))
        except RuntimeError:            # the window was closed meanwhile
            pass

    def _build_strips(self, images, tw: int, th: int, ratio: float, width: float, height: float, colors) -> list[QImage]:
        if self.opts["welcome_style"] == "colors":
            return []
        if not images:
            images = [_drawn(i, round(tw * ratio), round(th * ratio), colors) for i in range(12)]
        reach = math.hypot(width, height)
        columns = math.ceil(reach * .96 / (tw + GAP)) + 1
        rows = max(math.ceil(reach / (th + GAP)) + 1, math.ceil(len(images) / columns))
        out = []
        for c in range(columns):
            strip = QImage(round(tw * ratio), round(rows * (th + GAP) * ratio), QImage.Format.Format_ARGB32_Premultiplied)
            strip.setDevicePixelRatio(ratio)
            strip.fill(0)
            p = QPainter(strip)
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            for r in range(rows):
                box = QRectF(0, r * (th + GAP), tw, th)
                path = QPainterPath()
                path.addRoundedRect(box.adjusted(.5, .5, -.5, -.5), 10, 10)
                # neighbours never show the same game, also when there are only a few pictures
                img = images[(r * columns + c + r * 3) % len(images)]
                p.save()
                p.setClipPath(path)
                p.drawImage(box, img)
                p.restore()
                p.setPen(QPen(QColor(255, 255, 255, 34), 1))
                p.drawPath(path)
            p.end()
            out.append(strip)
        return out

    @staticmethod
    def _build_slides(files: list[Path], ratio: float, width: float, height: float) -> list[tuple[QImage, QImage]]:
        """A soft, large version as background and the sharp picture on top of it."""
        out = []
        for f in files[:14]:
            reader = QImageReader(str(f))
            reader.setDecideFormatFromContent(True)
            img = reader.read()
            if img.isNull():
                continue
            big = QSize(round(width * 1.12), round(height * 1.12))
            if img.height() >= height * .8:         # large enough to fill the area by itself
                back = _read(f, big * ratio)
                front = QImage()
            else:
                tiny = _read(f, QSize(max(8, big.width() // 28), max(8, big.height() // 28)))
                back = tiny and tiny.scaled(big, Qt.AspectRatioMode.IgnoreAspectRatio,
                                            Qt.TransformationMode.SmoothTransformation)
                room = QSize(round(width * .74 * ratio), round(height * .5 * ratio))
                front = img.scaled(room, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
                front.setDevicePixelRatio(ratio)
            if back is not None:
                out.append((back.convertToFormat(QImage.Format.Format_RGB32), front))
        return out

    def _take(self, result) -> None:
        number, kind, strips, slides, small, ratio = result
        if number != self._load_number:
            return
        self._kind = kind
        self._strips = [QPixmap.fromImage(s) for s in strips]
        self._slides = [(QPixmap.fromImage(b), QPixmap.fromImage(f)) for b, f in slides]
        covers = []
        for img in small:
            pix = QPixmap.fromImage(img)
            pix.setDevicePixelRatio(ratio)
            covers.append(pix)
        self.look.covers = covers
        self._strips_since = max(self.now, WALL_FROM if self.intro else 0.0)
        self.update()

    # -- things that are drawn once --------------------------------------------------------------
    def _right(self) -> QRectF:
        """The part beside the panel."""
        return QRectF(self.panel.right() + 1, 0, self.width() - self.panel.right() - 1, self.height())

    def _sheet(self, w: float, h: float, clear: bool = True) -> QPixmap:
        r = self.devicePixelRatioF()
        pix = QPixmap(max(1, math.ceil(w * r)), max(1, math.ceil(h * r)))
        pix.setDevicePixelRatio(r)
        if clear:
            pix.fill(Qt.GlobalColor.transparent)
        return pix

    def _bake(self) -> None:
        w, h = self.width(), self.height()
        if w < 10 or h < 10:
            return
        self._back = self._sheet(w, h, clear=False)
        p = QPainter(self._back)
        g = QLinearGradient(0, 0, w, h)
        g.setColorAt(0, QColor(self.colors[0]))
        g.setColorAt(1, QColor(self.colors[1]))
        p.fillRect(self.rect(), g)
        strength = .34 if self.dark else .28
        for i, (x, y, r) in enumerate(((.95, .05, .62), (.45, 1.0, .6), (.08, .1, .45))):
            glow = QRadialGradient(w * x, h * y, w * r)
            glow.setColorAt(0, alpha(self.look.glow[i % len(self.look.glow)], strength))
            glow.setColorAt(1, alpha(self.look.glow[i % len(self.look.glow)], 0))
            p.fillRect(self.rect(), glow)
        p.end()
        # the pictures fade out where the panel begins
        self._edge = self._sheet(90, h)
        p = QPainter(self._edge)
        p.drawPixmap(60 - self.panel.right(), 0, self._back)
        p.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
        g = QLinearGradient(0, 0, 90, 0)
        g.setColorAt(.3, QColor(0, 0, 0, 255))
        g.setColorAt(1, QColor(0, 0, 0, 0))
        p.fillRect(QRectF(0, 0, 90, h), g)
        p.end()
        # darker below the words and next to the panel, so that both stay readable on any picture
        self._shade = self._sheet(w, h)
        p = QPainter(self._shade)
        base = QColor("#05070c")
        p.fillRect(self.rect(), alpha(base, self.opts["welcome_dim"] / 100))
        g = QLinearGradient(0, h * .3, 0, h)
        g.setColorAt(0, alpha(base, 0))
        g.setColorAt(1, alpha(base, .82))
        p.fillRect(self.rect(), g)
        g = QLinearGradient(self.panel.right() - 60, 0, self.panel.right() + 190, 0)
        g.setColorAt(0, alpha(base, .6))
        g.setColorAt(1, alpha(base, 0))
        p.fillRect(self.rect(), g)
        p.end()
        self._bake_words()

    def _bake_words(self) -> None:
        area = self._right()
        room = area.width() - 84
        if room < 50:
            return
        texts = [self.look.text(k).upper() for k in WORDS]
        f = font(self.look, 100, QFont.Weight.Black)
        widest = max(QFontMetricsF(f).horizontalAdvance(x) for x in texts)
        px = min(66.0, 100 * room / max(1.0, widest), self.height() * .1)
        f.setPixelSize(max(12, int(px)))
        high = QFontMetricsF(f).height() * .92
        self._words = []
        for text in texts:
            pair = []
            path = QPainterPath()
            path.addText(0, 0, f, text)
            box = path.boundingRect()
            path.translate(8 - box.x(), high * .98)      # room for the dots on capital letters
            for bright in (False, True):
                pix = self._sheet(box.width() + 24, high * 1.3)
                p = QPainter(pix)
                p.setRenderHint(QPainter.RenderHint.Antialiasing)
                if bright:
                    g = QLinearGradient(0, 0, box.width(), 0)
                    g.setColorAt(0, QColor("white"))
                    g.setColorAt(.55, QColor("white"))
                    g.setColorAt(1, self.look.accent.lighter(135))
                    p.fillPath(path, g)
                else:
                    p.fillPath(path, QColor(255, 255, 255, 46))
                p.end()
                pair.append(pix)
            self._words.append((pair[0], pair[1]))
        total = high * len(texts)
        self._word_box = QRectF(area.x() + 34, area.bottom() - 34 - total, room + 24, total)

    # -- drawing ------------------------------------------------------------------------------------
    def paintEvent(self, e) -> None:  # noqa: N802
        self._work.start()
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform
                         | QPainter.RenderHint.TextAntialiasing)
        p.drawPixmap(0, 0, self._back)
        now, right = self.now, self._right()
        start = 1.0 if self._done else ease((now - WALL_FROM) / 1.0)
        if self._slides:
            self._paint_slides(p, right, start)
        elif self._strips:
            self._paint_wall(p, right)
        elif not self.calm:
            self._paint_lights(p, start)
        if self._done:
            p.drawPixmap(self.panel.right() - 60, 0, self._edge)
        if start > 0:
            p.setOpacity(start)
            p.drawPixmap(0, 0, self._shade)
            p.setOpacity(1)
        if self._done or now >= WORDS_FROM:
            if self.page >= 0:
                self._paint_scene(p, right)
            self._paint_words(p)
        if not self._done and self.intro:
            self._paint_opening(p)
        p.end()
        if self._timer.isActive() and self._done and e.region().boundingRect().width() > self.width() // 2:
            self._pace(self._work.nsecsElapsed() / 1e6)

    def _paint_wall(self, p: QPainter, right: QRectF) -> None:
        tw, th = SIZES[self._kind]
        p.save()
        p.setClipRect(right.adjusted(-60, 0, 0, 0) if self._done else self.rect(), Qt.ClipOperation.IntersectClip)
        p.translate(right.center())
        p.rotate(TILT)
        reach = math.hypot(right.width(), right.height()) / 2
        x = -len(self._strips) * (tw + GAP) / 2
        for i, strip in enumerate(self._strips):
            r = strip.devicePixelRatio()
            high = strip.height() / r
            come = 1.0 if self.calm else ease((self.now - self._strips_since - i * .09) / .95)
            up = i % 2 == 0
            y = (self._drift * (13 + i % 3 * 4) + i * 71) % high
            y = -reach - (y if up else high - y)
            away = (1 - come) * (reach * 2 + high) * (1 if up else -1)      # one half comes from below, one from above
            while come > 0 and y < reach:
                if -reach - high < y + away < reach:
                    p.drawPixmap(QPointF(x, y + away), strip)
                y += high
            x += tw + GAP
        p.restore()

    def _paint_slides(self, p: QPainter, right: QRectF, start: float) -> None:
        n = len(self._slides)
        at = max(0.0, self._drift) / SINGLE_SECONDS
        i, part = int(at) % n, at % 1.0
        fade = clamp01((part - (1 - FADE / SINGLE_SECONDS)) / (FADE / SINGLE_SECONDS)) if n > 1 else 0.0
        p.save()
        p.setClipRect(right.adjusted(-60, 0, 0, 0) if self._done else self.rect(), Qt.ClipOperation.IntersectClip)
        for k, a, age in ((i, 1.0, part), ((i + 1) % n, fade, part - 1)):
            if a <= 0:
                continue
            back, front = self._slides[k]
            p.setOpacity(start * a)
            zoom = 1.06 + .05 * (age if n > 1 else 0)
            w, h = right.width() * 1.02 * zoom, right.height() * zoom
            c = right.center()
            p.drawPixmap(QRectF(c.x() - w / 2, c.y() - h / 2, w, h), back, QRectF(back.rect()))
            if not front.isNull():
                r = front.devicePixelRatio()
                fw, fh = front.width() / r, front.height() / r
                p.drawPixmap(QPointF(c.x() - fw / 2, right.height() * .30 - fh / 2 - age * 10), front)
        p.restore()

    def _paint_lights(self, p: QPainter, start: float) -> None:
        w, h = self.width(), self.height()
        for i, color in enumerate(self.look.glow):
            a = self._drift * (.21 + .06 * i) + i * 2.1
            c = QPointF(w * (.66 + .26 * math.sin(a)), h * (.45 + .4 * math.cos(a * .83)))
            g = QRadialGradient(c, h * .55)
            g.setColorAt(0, alpha(color, .55 * start))
            g.setColorAt(1, alpha(color, 0))
            p.fillRect(QRectF(c.x() - h * .55, c.y() - h * .55, h * 1.1, h * 1.1), g)

    def _paint_words(self, p: QPainter) -> None:
        if not self._words or not self.opts["welcome_words"]:
            return
        box, high = self._word_box, self._word_box.height() / len(self._words)
        every = self.opts["welcome_word_seconds"]
        turn = max(0.0, self.now - OPENING) / every
        for i, (ghost, bright) in enumerate(self._words):
            come = 1.0 if self._done and self.now > OPENING + 1 or self.calm \
                else ease((self.now - WORDS_FROM - i * .11) / .6)
            if come <= 0:
                continue
            at = QPointF(box.x() + (1 - come) * 90, box.y() + (i - .2) * high)
            p.setOpacity(come)
            p.drawPixmap(at, ghost)
            if self.page >= 0:
                lit, light = i == self.page, 1.0
                wipe = 1.0 if self.calm else ease((self.now - self.page_since) / .6)
            elif self.calm:
                lit, light, wipe = True, 1.0, 1.0
            else:
                part = turn % 1.0
                lit = int(turn) % len(self._words) == i
                wipe = ease(part * every / .55)
                light = 1 - clamp01((part * every - (every - .4)) / .4)
            if lit:
                r = bright.devicePixelRatio()
                w, h = bright.width() / r, bright.height() / r
                p.setOpacity(come * light)
                p.drawPixmap(QRectF(at.x(), at.y(), w * wipe, h), bright, QRectF(0, 0, bright.width() * wipe, bright.height()))
        p.setOpacity(1)

    def scene_box(self) -> QRectF:
        area = self._right()
        return QRectF(area.x() + 30, 48, area.width() - 60, max(150.0, self._word_box.y() - 48 - 18))

    def _paint_scene(self, p: QPainter, right: QRectF) -> None:
        t = STILL if self.calm else self.now - self.page_since
        p.setOpacity(1.0 if self.calm else clamp01(t / .35))
        p.fillRect(right, QColor(6, 9, 15, 130))
        p.save()
        p.setClipRect(right, Qt.ClipOperation.IntersectClip)
        SCENES[self.page](p, self.scene_box(), t, self.look)
        p.restore()
        p.setOpacity(1)

    def _paint_opening(self, p: QPainter) -> None:
        now, c = self.now, QPointF(self.width() / 2, self.height() / 2 - 40)
        away = clamp01((now - 2.15) / .6)
        if away >= 1:
            return
        p.save()
        p.setOpacity(1 - away)
        p.translate(c)
        p.scale(1 + .5 * away * away, 1 + .5 * away * away)
        for i, color in enumerate(self.look.glow):       # rings of light
            k = (now - .3 - i * .16) / 1.2
            if 0 < k < 1:
                p.setPen(QPen(alpha(color, (1 - k) * .9), 7 * (1 - k) + 1))
                p.setBrush(Qt.BrushStyle.NoBrush)
                p.drawEllipse(QPointF(0, -34), 60 + 330 * ease(k), 60 + 330 * ease(k))
        size = 124 * pop(now / .65)
        if size > 1 and not self.icon.isNull():
            p.drawPixmap(QRectF(-size / 2, -34 - size / 2, size, size), self.icon, QRectF(self.icon.rect()))
        f = font(self.look, min(52.0, self.width() / 20), QFont.Weight.Black)
        p.setFont(f)
        m = QFontMetricsF(f)
        x = -m.horizontalAdvance(NAME) / 2
        for i, ch in enumerate(NAME):
            k = ease((now - .5 - i * .032) / .5)
            if k > 0 and ch != " ":
                p.setPen(alpha(QColor("white") if self.dark else QColor("#1c2430"), k))
                p.drawText(QPointF(x, 92 + (1 - k) * 34), ch)
            x += m.horizontalAdvance(ch)
        k = ease((now - 1.2) / .5)
        if k > 0:
            f = font(self.look, 20, QFont.Weight.Medium)
            p.setFont(f)
            p.setPen(alpha(self.look.accent.lighter(115) if self.dark else self.look.accent.darker(130), k))
            p.drawText(QRectF(-self.width() / 2, 112 + (1 - k) * 12, self.width(), 34),
                       int(Qt.AlignmentFlag.AlignCenter), self.look.text("wel_subtitle"))
        p.restore()
        k = ease((now - 1.0) / .4) * (1 - away)
        if k > 0:
            p.setFont(font(self.look, 13, QFont.Weight.Normal))
            p.setPen(QColor(255, 255, 255, round(120 * k)) if self.dark else QColor(0, 0, 0, round(130 * k)))
            p.drawText(QRectF(0, self.height() - 46, self.width(), 24), int(Qt.AlignmentFlag.AlignCenter),
                       self.look.text("wel_skip"))
