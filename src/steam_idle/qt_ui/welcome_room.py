"""The room of the welcome screen, painted by hand (v4.4.4): a computer that works while nobody is there.

Everything has a fixed place in a room of ``ROOM`` size; :mod:`welcome_stage` moves the camera. Each part is
a function of its own time ``t`` in seconds, so it can be drawn at any moment, also as a still picture
(``STILL``) when animations are switched off. Painting only: no timers in here.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable

from PySide6.QtCore import QPointF, QRectF, QSizeF, Qt
from PySide6.QtGui import (QColor, QFont, QFontMetricsF, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap,
                           QPolygonF, QRadialGradient)

STILL = 60.0            # every scene has shown everything by then
GOLD = QColor("#ffcf4a")


@dataclass
class Look:
    accent: QColor
    glow: list[QColor]
    font: QFont
    covers: list[QPixmap] = field(default_factory=list)
    text: Callable[..., str] = lambda key, **_kw: key
    comma: bool = False             # 1,5 instead of 1.5
    classic: bool = False           # which window the monitor shows
    screen: tuple[str, str] = ("#1b2838", "#0e141b")
    dark: bool = True
    icon: QPixmap = field(default_factory=QPixmap)


def clamp01(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def ease(x: float) -> float:
    """Fast start, soft landing."""
    return 1 - (1 - clamp01(x)) ** 3


def pop(x: float) -> float:
    """Shoots a little over the mark and comes back."""
    x = clamp01(x) - 1
    return 1 + 2.7 * x ** 3 + 1.7 * x ** 2


def alpha(color: QColor, a: float) -> QColor:
    out = QColor(color)
    out.setAlphaF(clamp01(a) * color.alphaF())
    return out


def font(look: Look, px: float, weight=QFont.Weight.DemiBold) -> QFont:
    f = QFont(look.font)
    f.setPixelSize(max(6, round(px)))
    f.setWeight(weight)
    return f


def line(p: QPainter, look: Look, box: QRectF, text: str, px: float, color: QColor,
         weight=QFont.Weight.DemiBold, flags=Qt.AlignmentFlag.AlignCenter) -> None:
    """One line of text that always fits: long languages get smaller letters."""
    f = font(look, px, weight)
    wide = QFontMetricsF(f).horizontalAdvance(text)
    if wide > box.width() > 0:
        f.setPixelSize(max(8, int(px * box.width() / wide)))
    p.setFont(f)
    p.setPen(color)
    p.drawText(box, int(flags | Qt.TextFlag.TextSingleLine), text)


def plate(p: QPainter, box: QRectF, radius: float, fill: QColor, edge: QColor | None = None) -> None:
    p.setPen(QPen(edge, 1.2) if edge else Qt.PenStyle.NoPen)
    p.setBrush(fill)
    p.drawRoundedRect(box, radius, radius)


def cover(p: QPainter, look: Look, i: int, box: QRectF, round_: float = 12) -> None:
    """Picture ``i`` of the library, cut to the box; without pictures a coloured card."""
    path = QPainterPath()
    path.addRoundedRect(box, round_, round_)
    p.save()
    p.setClipPath(path, Qt.ClipOperation.IntersectClip)
    if look.covers:
        pix = look.covers[i % len(look.covers)]
        w, h = pix.width() / pix.devicePixelRatio(), pix.height() / pix.devicePixelRatio()
        k = max(box.width() / w, box.height() / h)
        part = QRectF((w - box.width() / k) / 2, (h - box.height() / k) / 2, box.width() / k, box.height() / k)
        r = pix.devicePixelRatio()
        p.drawPixmap(box, pix, QRectF(part.x() * r, part.y() * r, part.width() * r, part.height() * r))
    else:
        g = QLinearGradient(box.topLeft(), box.bottomRight())
        g.setColorAt(0, look.glow[i % len(look.glow)])
        g.setColorAt(1, look.glow[(i + 1) % len(look.glow)].darker(260))
        p.fillRect(box, g)
        gamepad(p, box.center(), box.width() * .5, QColor(255, 255, 255, 150))
    p.restore()


def gamepad(p: QPainter, c: QPointF, w: float, color: QColor) -> None:
    h = w * .58
    body = QPainterPath()
    body.addRoundedRect(QRectF(c.x() - w / 2, c.y() - h / 2, w, h), h * .48, h * .48)
    holes = QPainterPath()
    x, y, a, b = c.x() - w * .24, c.y(), w * .035, w * .1
    holes.addRect(QRectF(x - a, y - b, 2 * a, 2 * b))
    holes.addRect(QRectF(x - b, y - a, 2 * b, 2 * a))
    holes.setFillRule(Qt.FillRule.WindingFill)
    holes.addEllipse(QPointF(c.x() + w * .19, y + w * .06), w * .045, w * .045)
    holes.addEllipse(QPointF(c.x() + w * .3, y - w * .05), w * .045, w * .045)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(color)
    p.drawPath(body.subtracted(holes))


def star(c: QPointF, r: float, points: int = 5, turn: float = 0.0, inner: float = .45) -> QPolygonF:
    out = QPolygonF()
    for i in range(points * 2):
        a = turn - math.pi / 2 + i * math.pi / points
        k = r if i % 2 == 0 else r * inner
        out.append(QPointF(c.x() + k * math.cos(a), c.y() + k * math.sin(a)))
    return out


def tick(p: QPainter, c: QPointF, r: float, part: float, color: QColor) -> None:
    """A check mark that draws itself."""
    a, b, d = (QPointF(c.x() + x * r, c.y() + y * r) for x, y in ((-.45, .02), (-.1, .36), (.5, -.36)))
    p.setPen(QPen(color, r * .24, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
    p.setBrush(Qt.BrushStyle.NoBrush)
    first, second = clamp01(part / .35), clamp01((part - .35) / .65)
    path = QPainterPath(a)
    path.lineTo(a + (b - a) * first)
    if second > 0:
        path.lineTo(b + (d - b) * second)
    p.drawPath(path)


def number(look: Look, value: float, digits: int = 1) -> str:
    text = f"{value:.{digits}f}"
    return text.replace(".", ",") if look.comma else text


# -- places ---------------------------------------------------------------------------------
ROOM = QSizeF(1180, 720)
GLASS = QRectF(70, 70, 262, 256)
SCREEN = QRectF(432, 148, 372, 222)
SILL, DESK, UPPER, LOWER, FLOOR = 332.0, 428.0, 176.0, 284.0, 590.0
SHELF = QRectF(884, 0, 262, 0)
CASE = QSizeF(46, 68)
SLOTS = 5
OWNED = 2                       # games on the shelf before the free ones arrive
CLOCK = QPointF(618, 78)
NAME = "Steam Idle Automation"
FLIGHT, FIRST_FLIGHT = 2.3, .5
CUP, FIRST_CUP = .75, .7


def mix(a: QColor | str, b: QColor | str, k: float) -> QColor:
    a, b, k = QColor(a), QColor(b), clamp01(k)
    return QColor(*(round(x + (y - x) * k) for x, y in ((a.red(), b.red()), (a.green(), b.green()), (a.blue(), b.blue()))))


def flat(p: QPainter, color, pen: QPen | Qt.PenStyle = Qt.PenStyle.NoPen) -> None:
    p.setPen(pen)
    p.setBrush(color)


def shade(box: QRectF, top: QColor, bottom: QColor) -> QLinearGradient:
    g = QLinearGradient(box.topLeft(), box.bottomLeft())
    g.setColorAt(0, top)
    g.setColorAt(1, bottom)
    return g


# -- things that never move (painted once) ------------------------------------------------------
def furniture(p: QPainter, look: Look) -> None:
    wall = mix("#39435a" if look.dark else "#f3e7d6", look.accent, .20)
    wood = QColor("#8a5a3c" if look.dark else "#c98f5f")
    line_ = QColor(255, 255, 255, 12) if look.dark else QColor(120, 80, 40, 16)
    everything = QRectF(-200, -200, ROOM.width() + 400, ROOM.height() + 400)
    p.fillRect(everything, shade(everything, wall.lighter(108), wall.darker(122)))
    for x in range(-190, 1400, 44):                             # wallpaper
        p.fillRect(QRectF(x, -200, 15, FLOOR + 200), line_)
    floor = QRectF(-200, FLOOR, ROOM.width() + 400, 400)
    p.fillRect(floor, shade(floor, wood.darker(135), wood.darker(190)))
    p.fillRect(QRectF(-200, FLOOR - 16, ROOM.width() + 400, 16), wall.lighter(135))
    # radiator: the reason why the cat lives here
    metal = mix("#dfe4ea", wall, .35)
    for i in range(11):
        box = QRectF(98 + i * 19, 384, 14, 150)
        flat(p, shade(box, metal, metal.darker(125)))
        p.drawRoundedRect(box, 6, 6)
    p.fillRect(QRectF(92, 396, 220, 7), metal.darker(112))
    p.fillRect(QRectF(92, 512, 220, 7), metal.darker(120))
    # shelves
    for y in (UPPER, LOWER):
        p.fillRect(QRectF(SHELF.x(), y + 11, SHELF.width(), 6), QColor(0, 0, 0, 45))
        board = QRectF(SHELF.x() - 6, y, SHELF.width() + 12, 11)
        flat(p, shade(board, wood.lighter(118), wood.darker(112)))
        p.drawRoundedRect(board, 3, 3)
    # desk with drawers
    p.fillRect(QRectF(380, DESK + 18, 664, 10), QColor(0, 0, 0, 60))
    top = QRectF(364, DESK, 698, 18)
    for x in (392, 1018):
        p.fillRect(QRectF(x, DESK + 18, 16, FLOOR - DESK), wood.darker(160))
    chest = QRectF(884, DESK + 18, 134, 140)
    flat(p, shade(chest, wood.darker(118), wood.darker(150)))
    p.drawRect(chest)
    for i in range(3):
        drawer = QRectF(chest.x() + 7, chest.y() + 8 + i * 43, chest.width() - 14, 36)
        flat(p, wood.darker(108))
        p.drawRoundedRect(drawer, 4, 4)
        flat(p, QColor(255, 235, 200, 150))
        p.drawRoundedRect(QRectF(drawer.center().x() - 15, drawer.center().y() - 2, 30, 5), 2.5, 2.5)
    flat(p, shade(top, wood.lighter(135), wood))
    p.drawRoundedRect(top, 5, 5)
    # monitor stand, keyboard, mug
    dark = QColor("#20242e")
    flat(p, dark)
    p.drawRect(QRectF(600, SCREEN.bottom(), 36, DESK - SCREEN.bottom() - 6))
    p.drawRoundedRect(QRectF(556, DESK - 8, 124, 8), 4, 4)
    p.drawRoundedRect(QRectF(SCREEN.x() - 11, SCREEN.y() - 11, SCREEN.width() + 22, SCREEN.height() + 30), 13, 13)
    flat(p, QColor(255, 255, 255, 60))
    p.drawEllipse(QPointF(SCREEN.center().x(), SCREEN.bottom() + 9), 3, 3)
    mug = QRectF(836, DESK - 33, 28, 33)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(look.accent.darker(115), 5))
    p.drawEllipse(QRectF(mug.right() - 7, mug.y() + 7, 17, 17))
    flat(p, shade(mug, look.accent.lighter(112), look.accent.darker(125)))
    p.drawRoundedRect(mug, 5, 5)
    # plant
    leaf = QColor("#4f9a5b")
    for i, a in enumerate((-62, -38, -14, 12, 36, 60)):
        p.save()
        p.translate(1108, 470)
        p.rotate(a)
        path = QPainterPath(QPointF(0, 0))
        long = 120 - abs(a) * .5
        path.quadTo(-24, -long * .6, 0, -long)
        path.quadTo(24, -long * .6, 0, 0)
        flat(p, leaf.darker(100 + i % 3 * 16))
        p.drawPath(path)
        p.restore()
    pot = QPolygonF([QPointF(1074, 464), QPointF(1142, 464), QPointF(1132, 530), QPointF(1084, 530)])
    flat(p, QColor("#c9704c"))
    p.drawPolygon(pot)
    p.drawRoundedRect(QRectF(1070, 456, 76, 16), 4, 4)
    # window frame and curtains; the view is painted every time
    frame = QColor("#f4efe6") if not look.dark else QColor("#cfd3dc")
    flat(p, frame)
    p.drawRoundedRect(GLASS.adjusted(-13, -13, 13, 10), 5, 5)
    p.drawRoundedRect(QRectF(GLASS.x() - 30, SILL, GLASS.width() + 60, 13), 4, 4)


def lights(p: QPainter, look: Look) -> None:
    """The glow of the coloured lamps: behind the monitor, below the shelves, out of the computer."""
    for x, y, r, color, a in ((SCREEN.center().x(), 250, 420, look.glow[0], .55), (1015, UPPER + 8, 230, look.glow[1 % len(look.glow)], .5),
                              (1015, LOWER + 8, 230, look.glow[-1], .5)):
        g = QRadialGradient(x, y, r)
        g.setColorAt(0, alpha(color, a))
        g.setColorAt(1, alpha(color, 0))
        p.fillRect(QRectF(x - r, y - r, 2 * r, 2 * r), g)


# -- window -------------------------------------------------------------------------------------
SKIES = (("#7fbdf0", "#ffe9c2"), ("#4b4a8f", "#ff9364"), ("#070b1c", "#232c55"))
HOUSES = ((0, 38, 118), (34, 52, 168), (82, 40, 96), (118, 56, 142), (170, 36, 190), (202, 64, 124))


def view(p: QPainter, night: float, t: float) -> None:
    a, k = (0, night * 2) if night < .5 else (1, night * 2 - 1)
    p.save()
    p.setClipRect(GLASS, Qt.ClipOperation.IntersectClip)
    p.fillRect(GLASS, shade(GLASS, mix(SKIES[a][0], SKIES[a + 1][0], k), mix(SKIES[a][1], SKIES[a + 1][1], k)))
    sun = QPointF(GLASS.x() + 196, GLASS.y() + 66 + night * 330)
    if night < .7:
        g = QRadialGradient(sun, 95)
        g.setColorAt(0, QColor(255, 236, 170, 235))
        g.setColorAt(.26, QColor(255, 222, 140, 235))
        g.setColorAt(.3, QColor(255, 214, 130, 90))
        g.setColorAt(1, QColor(255, 200, 120, 0))
        p.fillRect(GLASS, g)
    for i in range(26):
        shine = clamp01(night * 2 - 1) * (.45 + .4 * math.sin(t * (1 + i % 3 * .6) + i))
        flat(p, alpha(QColor("white"), shine))
        p.drawEllipse(QPointF(GLASS.x() + i * 97 % 262, GLASS.y() + 8 + i * 53 % 130), 1.1 + i % 2 * .5, 1.1 + i % 2 * .5)
    for i in range(3):                                      # clouds
        x = GLASS.x() - 90 + (i * 150 + t * (5 + i)) % 440
        flat(p, QColor(255, 255, 255, round(150 * (1 - night) + 14)))
        for dx, r in ((0, 13), (18, 18), (39, 12)):
            p.drawEllipse(QPointF(x + dx, GLASS.y() + 36 + i * 31), r * 1.5, r * .62)
    stone = mix(mix("#7f93b5", "#4c3f68", k if a == 0 else 1), "#10152b", 0 if a == 0 else k)
    for n, (x, w, h) in enumerate(HOUSES):
        house = QRectF(GLASS.x() + x, GLASS.bottom() - h, w, h)
        p.fillRect(house, stone.lighter(100 + n % 3 * 9))
        for r in range(int(h // 16)):
            for c in range(int(w // 13)):
                own = (n * 7 + r * 5 + c * 11) % 17 / 17
                if own < .62:
                    lit = clamp01((night - .28 - own * .7) / .1) * (own < .5)
                    p.fillRect(QRectF(house.x() + 5 + c * 13, house.y() + 7 + r * 16, 6, 8),
                               mix(stone.darker(118), "#ffd98a", lit))
    p.restore()
    bar = mix("#e9e6df", "#5a6079", night)
    p.fillRect(QRectF(GLASS.center().x() - 4, GLASS.y(), 8, GLASS.height()), bar)
    p.fillRect(QRectF(GLASS.x(), GLASS.y() + 84, GLASS.width() / 2, 7), bar)


FURS = {"ginger": ("#f0a04b", "#c46f28"), "grey": ("#a9b0bd", "#6f7787"), "black": ("#4a4654", "#2b2833")}


def cat(p: QPainter, t: float, night: float, awake: float = 0.0, kind: str = "ginger") -> None:
    """Asleep on the sill, above the radiator. ``awake`` opens one eye."""
    fur, dark = (mix(c, "#2c2a44", night * .3) for c in FURS[kind])
    breath = 1 + .035 * math.sin(t * 1.9)
    p.save()
    p.translate(158, SILL)
    flat(p, QColor(0, 0, 0, 50))
    p.drawEllipse(QPointF(4, 0), 68, 5)
    body = QPainterPath()
    body.addEllipse(QRectF(-48, -50 * breath, 108, 51 * breath))
    flat(p, fur)
    p.drawPath(body)
    p.save()
    p.setClipPath(body, Qt.ClipOperation.IntersectClip)
    p.setPen(QPen(dark, 6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    for x in (0, 17, 34):
        p.drawLine(QPointF(x, -54), QPointF(x + 5, -36))
    p.restore()
    # tail around the front, its tip moves now and then
    flick = 5 * max(0.0, math.sin(t * 1.1)) ** 6
    tail = QPainterPath(QPointF(56, -16))
    tail.cubicTo(66, 2, 20, -1, -6, -5 - flick)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(dark, 11, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawPath(tail)
    # head on the paws
    p.translate(-42, -21)
    twitch = 7 * max(0.0, math.sin(t * .9 + 2)) ** 14
    for side in (-1, 1):
        p.save()
        p.rotate(side * 4 + (twitch if side > 0 else 0))
        flat(p, fur)
        p.drawPolygon(QPolygonF([QPointF(side * 19, -8), QPointF(side * 15, -31), QPointF(side * 3, -17)]))
        flat(p, mix("#ffc9b0", dark, .35))
        p.drawPolygon(QPolygonF([QPointF(side * 16, -13), QPointF(side * 14, -25), QPointF(side * 7, -17)]))
        p.restore()
    flat(p, fur)
    p.drawEllipse(QPointF(0, 0), 22, 18.5)
    flat(p, mix("#fff1df", fur, .25))
    p.drawEllipse(QPointF(0, 7), 11, 7.5)
    pen = QPen(QColor("#40251c"), 2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(pen)
    p.drawArc(QRectF(-14, -5, 9, 7), 200 * 16, 140 * 16)
    if awake > .1:
        flat(p, QColor("#d8f06a"))
        p.drawEllipse(QPointF(9.5, -2), 5, 5 * awake)
        flat(p, QColor("#20160f"))
        p.drawEllipse(QPointF(10.2, -2), 1.6, 4 * awake)
    else:
        p.drawArc(QRectF(5, -5, 9, 7), 200 * 16, 140 * 16)
    flat(p, QColor("#d9667a"))
    p.drawEllipse(QPointF(0, 4), 2.6, 1.9)
    p.restore()


def snore(p: QPainter, look: Look, t: float) -> None:
    for i in range(3):
        s = (t * .28 + i / 3) % 1 if t < STILL else (i + 1) / 4
        line(p, look, QRectF(118 + s * 34 + 6 * math.sin(s * 7), 262 - s * 72, 30, 30), "z", 14 + 13 * s,
             alpha(QColor("white"), math.sin(math.pi * s)), QFont.Weight.Black)


# -- shelf, clock, desk -----------------------------------------------------------------------------
def slot(i: int) -> QRectF:
    step = (SHELF.width() - 14 - CASE.width()) / (SLOTS - 1)
    return QRectF(QPointF(SHELF.x() + 7 + i * step, UPPER - CASE.height()), CASE)


def case(p: QPainter, look: Look, i: int, box: QRectF) -> None:
    """A game box: the user's own cover behind a coloured edge."""
    flat(p, QColor(0, 0, 0, 60))
    p.drawRoundedRect(box.translated(3, 1), 3, 3)
    flat(p, QColor("#20262f"))
    p.drawRoundedRect(box, 3, 3)
    p.fillRect(QRectF(box.x(), box.y() + 2, 4, box.height() - 4), look.glow[i % len(look.glow)])
    cover(p, look, i, box.adjusted(5, 2, -2, -2), 2)


def games(p: QPainter, look: Look, there: int) -> None:
    for i in range(min(SLOTS, there)):
        case(p, look, i, slot(i))


def web(p: QPainter) -> None:
    """Nobody has won anything yet."""
    c = QPointF(SHELF.right() - 2, UPPER + 11)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(QColor(255, 255, 255, 95), 1))
    for a in (92, 112, 134, 156, 178):
        p.drawLine(c, QPointF(c.x() + 52 * math.cos(math.radians(a)), c.y() + 52 * math.sin(math.radians(a))))
    for r in (16, 29, 42):
        p.drawArc(QRectF(c.x() - r, c.y() - r, 2 * r, 2 * r), -178 * 16, 86 * 16)


def cups_there(t: float) -> int:
    return max(0, min(SLOTS, int((t - FIRST_CUP) / CUP) + 1)) if t >= FIRST_CUP else 0


def cups(p: QPainter, look: Look, t: float) -> None:
    for i in range(SLOTS):
        own = t - FIRST_CUP - i * CUP
        if own <= 0:
            continue
        x = slot(i).center().x()
        k = pop(own / .4)
        p.save()
        p.translate(x, LOWER - (1 - ease(own / .3)) * 26)
        p.scale(max(.01, k), max(.01, k))
        body = QLinearGradient(-16, 0, 16, 0)
        for at, color in ((0, "#c9801a"), (.35, "#ffe28a"), (1, "#c07412")):
            body.setColorAt(at, QColor(color))
        flat(p, QColor("#3a2a22"))
        p.drawRoundedRect(QRectF(-13, -10, 26, 10), 2, 2)
        flat(p, body)
        p.drawRect(QRectF(-3, -24, 6, 15))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor("#e0a030"), 3.4))
        p.drawEllipse(QRectF(-22, -52, 16, 16))
        p.drawEllipse(QRectF(6, -52, 16, 16))
        bowl = QPainterPath(QPointF(-16, -57))
        bowl.lineTo(16, -57)
        bowl.cubicTo(15, -34, 9, -24, 0, -23)
        bowl.cubicTo(-9, -24, -15, -34, -16, -57)
        flat(p, body)
        p.drawPath(bowl)
        flat(p, QColor(255, 255, 255, 225))
        p.drawPolygon(star(QPointF(0, -43), 7))
        p.restore()
        s = own / .8
        if s < 1:
            for j in range(9):
                a = j * math.tau / 9
                far = 14 + 34 * ease(s)
                flat(p, alpha(GOLD, 1 - s))
                p.drawPolygon(star(QPointF(x + far * math.cos(a), LOWER - 38 + far * math.sin(a)), 5 * (1 - s * .5), 4, inner=.35))


def clock(p: QPainter, look: Look, hours: float) -> None:
    flat(p, QColor(0, 0, 0, 55))
    p.drawEllipse(CLOCK + QPointF(3, 4), 40, 40)
    flat(p, QColor("#fbf8f1"), QPen(look.accent.darker(110), 6))
    p.drawEllipse(CLOCK, 38, 38)
    p.setPen(QPen(QColor("#2a2f3a"), 2))
    for i in range(12):
        a = i * math.pi / 6
        p.drawLine(CLOCK + QPointF(math.sin(a), -math.cos(a)) * 29, CLOCK + QPointF(math.sin(a), -math.cos(a)) * 33)
    for turn, long, thick in ((hours / 12, 17, 4.5), (hours, 27, 3)):
        a = turn * math.tau
        p.setPen(QPen(QColor("#2a2f3a"), thick, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(CLOCK, CLOCK + QPointF(math.sin(a), -math.cos(a)) * long)


def computer(p: QPainter, look: Look, t: float) -> None:
    box = QRectF(896, 306, 84, DESK - 306)
    flat(p, shade(box, QColor("#2b303c"), QColor("#181b23")), QPen(QColor(255, 255, 255, 34), 1))
    p.drawRoundedRect(box, 7, 7)
    for i in range(2):
        c = QPointF(box.center().x(), box.y() + 33 + i * 53)
        color = look.glow[i % len(look.glow)]
        g = QRadialGradient(c, 27)
        g.setColorAt(.2, alpha(color, .1))
        g.setColorAt(.85, alpha(color, .75))
        g.setColorAt(1, alpha(color, .1))
        flat(p, g, QPen(color, 2.4))
        p.drawEllipse(c, 23, 23)
        p.save()
        p.translate(c)
        p.rotate(t * 240 % 360)
        flat(p, QColor(255, 255, 255, 80))
        for a in range(0, 360, 60):
            p.save()
            p.rotate(a)
            p.drawEllipse(QRectF(-3.4, -20, 7.5, 16))
            p.restore()
        flat(p, QColor("#12151c"))
        p.drawEllipse(QPointF(0, 0), 5, 5)
        p.restore()


def steam(p: QPainter, t: float) -> None:
    """The one steam in this program that has nothing to do with games."""
    for i in range(4):
        s = (t * .25 + i / 4) % 1
        c, r = QPointF(850 + 6 * math.sin(s * 6 + i), DESK - 38 - s * 58), 7 + 11 * s
        g = QRadialGradient(c, r)
        g.setColorAt(0, QColor(255, 255, 255, round(85 * math.sin(math.pi * s))))
        g.setColorAt(1, QColor(255, 255, 255, 0))
        flat(p, g)
        p.drawEllipse(c, r, r)


def lamp(p: QPainter, on: float) -> None:
    pen = QPen(QColor("#d9a13f"), 6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    if on > 0:
        g = QRadialGradient(QPointF(404, 322), 200)
        g.setColorAt(0, QColor(255, 214, 140, round(165 * on)))
        g.setColorAt(1, QColor(255, 190, 100, 0))
        p.fillRect(QRectF(204, 122, 400, 306), g)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(pen)
    p.drawPolyline([QPointF(388, DESK - 4), QPointF(372, 356), QPointF(396, 306)])
    flat(p, QColor("#d9a13f"))
    p.drawRoundedRect(QRectF(368, DESK - 7, 42, 7), 3, 3)
    p.drawPolygon(QPolygonF([QPointF(388, 292), QPointF(404, 292), QPointF(424, 322), QPointF(376, 322)]))
    flat(p, mix("#8c7a58", "#fff3c9", on))
    p.drawEllipse(QRectF(386, 317, 28, 10))


def phone(p: QPainter, look: Look, on: float) -> None:
    box = QRectF(1006, DESK - 58, 32, 56)
    if on > 0:
        g = QRadialGradient(box.center(), 80)
        g.setColorAt(0, alpha(look.accent, .5 * on))
        g.setColorAt(1, alpha(look.accent, 0))
        p.fillRect(QRectF(box.center().x() - 80, box.center().y() - 80, 160, 80 + DESK - box.center().y()), g)
    flat(p, QColor("#15181f"), QPen(QColor(255, 255, 255, 60), 1))
    p.drawRoundedRect(box, 6, 6)
    flat(p, mix("#2a303c", look.accent, on))
    p.drawRoundedRect(box.adjusted(3, 5, -3, -5), 3, 3)
    if on > .5:
        tick(p, box.center(), 11, on, QColor("#0c1018"))


# -- the post ---------------------------------------------------------------------------------------
def delivered(t: float) -> int:
    return max(0, min(SLOTS - OWNED, int((t - FIRST_FLIGHT - 1.5) / FLIGHT) + 1)) if t >= FIRST_FLIGHT + 1.5 else 0


def drone(p: QPainter, look: Look, t: float) -> None:
    """Comes in by the window, leaves a free game on the shelf and is off again."""
    for i in range(SLOTS - OWNED):
        own = t - FIRST_FLIGHT - i * FLIGHT
        if not 0 <= own < 2.25:
            continue
        aim = slot(OWNED + i)
        start, goal = QPointF(250, 150), QPointF(aim.center().x(), aim.y() - 34)
        k = clamp01(own / 1.5)
        k = k * k * (3 - 2 * k)
        away = clamp01((own - 1.5) / .75) ** 2
        at = QPointF(start.x() + (goal.x() - start.x()) * k + away * 330,
                     start.y() + (goal.y() - start.y()) * k + 34 * math.sin(math.pi * k) - away * 150)
        size = .3 + .7 * clamp01(k * 3)
        p.save()
        p.translate(at)
        p.scale(size, size)
        p.rotate(9 * math.sin(math.pi * k) + 12 * away)
        if own < 1.5:
            p.setPen(QPen(QColor(230, 235, 245, 170), 1.4))
            p.drawLine(QPointF(-10, 0), QPointF(-14, 26))
            p.drawLine(QPointF(10, 0), QPointF(14, 26))
            gift(p, QRectF(-20, 24, 40, 34), look.glow[i % len(look.glow)])
        p.setPen(QPen(QColor("#8b94a6"), 4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(-32, -8), QPointF(32, -8))
        for x in (-32, 32):
            flat(p, QColor(255, 255, 255, 70 + round(50 * math.sin(t * 70 + x))))
            p.drawEllipse(QPointF(x, -14), 20, 3.4)
        flat(p, QColor("#eef1f6"))
        p.drawRoundedRect(QRectF(-17, -14, 34, 17), 8, 8)
        flat(p, look.accent if math.sin(t * 9) > 0 else QColor("#ff5a52"))
        p.drawEllipse(QPointF(0, -5), 3.4, 3.4)
        p.restore()
        up = own - 1.5
        if up > 0:
            line(p, look, QRectF(aim.x() - 20, aim.y() - 30 - up * 26, aim.width() + 40, 24), "+1", 19,
                 alpha(QColor("#8be36a"), 1 - up / .75), QFont.Weight.Black)


def gift(p: QPainter, box: QRectF, color: QColor) -> None:
    flat(p, shade(box, color.lighter(118), color.darker(140)))
    p.drawRoundedRect(box, 5, 5)
    ribbon = QColor(255, 255, 255, 225)
    p.fillRect(QRectF(box.center().x() - 3, box.y(), 6, box.height()), ribbon)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(ribbon, 3))
    p.drawEllipse(QRectF(box.center().x() - 13, box.y() - 9, 13, 9))
    p.drawEllipse(QRectF(box.center().x(), box.y() - 9, 13, 9))


# -- what the monitor shows ----------------------------------------------------------------------------
def paper(p: QPainter, look: Look) -> None:
    g = QLinearGradient(SCREEN.topLeft(), SCREEN.bottomRight())
    g.setColorAt(0, QColor(look.screen[0]))
    g.setColorAt(1, QColor(look.screen[1]))
    p.fillRect(SCREEN, g)


def ink(look: Look, a: float = 1.0) -> QColor:
    return alpha(QColor("#f3f6fa" if look.dark else "#1a212c"), a)


def boot(p: QPainter, look: Look, t: float) -> None:
    """The first seconds: the monitor wakes up."""
    p.fillRect(SCREEN, QColor("#05070b"))
    c = SCREEN.center()
    glow = QRadialGradient(c, 190)
    glow.setColorAt(0, alpha(look.accent, .34 * clamp01(t)))
    glow.setColorAt(1, alpha(look.accent, 0))
    p.fillRect(SCREEN, glow)
    size = 58 * pop((t - .15) / .5)
    if size > 1 and not look.icon.isNull():
        p.drawPixmap(QRectF(c.x() - size / 2, c.y() - 34 - size / 2, size, size), look.icon, QRectF(look.icon.rect()))
    typed = NAME[:max(0, int((t - .5) / .032))]
    cursor = "" if t > 1.9 or int(t * 5) % 2 else "▏"
    f = font(look, 21, QFont.Weight.Black)
    x = c.x() - QFontMetricsF(f).horizontalAdvance(NAME) / 2
    p.setFont(f)
    p.setPen(QColor("white"))
    p.drawText(QPointF(x, c.y() + 32), typed + cursor)
    line(p, look, QRectF(SCREEN.x() + 16, c.y() + 42, SCREEN.width() - 32, 24), look.text("wel_subtitle"), 12.5,
         alpha(look.accent.lighter(125), clamp01((t - 1.2) / .4)), QFont.Weight.Medium)


def program(p: QPainter, look: Look, _t: float) -> None:
    """The window that was chosen, in the design that was chosen."""
    paper(p, look)
    s, soft = SCREEN, ink(look, .16)
    if look.classic:
        p.fillRect(QRectF(s.x(), s.y(), s.width(), 26), ink(look, .08))
        for i in range(5):
            p.fillRect(QRectF(s.x() + 10 + i * 62, s.y() + 32, 56, 15), look.accent if i == 0 else soft)
        left, top, r = s.x() + 10, s.y() + 56, 0.0
    else:
        plate(p, QRectF(s.x() + 8, s.y() + 32, 66, s.height() - 40), 9, ink(look, .08))
        for i in range(6):
            plate(p, QRectF(s.x() + 15, s.y() + 42 + i * 25, 52, 13), 6, look.accent if i == 0 else soft)
        left, top, r = s.x() + 84, s.y() + 34, 7.0
    if not look.icon.isNull():
        p.drawPixmap(QRectF(s.x() + 9, s.y() + 5, 17, 17), look.icon, QRectF(look.icon.rect()))
    line(p, look, QRectF(s.x() + 32, s.y() + 4, 200, 19), NAME, 11.5, ink(look), QFont.Weight.Bold,
         Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
    rows = int((s.bottom() - 6 - top) // 31)
    for i in range(rows):
        row = QRectF(left, top + i * 31, s.right() - 10 - left, 27)
        plate(p, row, r, ink(look, .07))
        cover(p, look, i, QRectF(row.x() + 3, row.y() + 2, 40, 23), 3)
        plate(p, QRectF(row.x() + 52, row.y() + 7, 70 + i * 37 % 60, 5), 2.5, ink(look, .55))
        bar = QRectF(row.x() + 52, row.y() + 17, row.width() - 66, 4)
        plate(p, bar, 2, soft)
        plate(p, QRectF(bar.x(), bar.y(), bar.width() * (.3 + i * 29 % 60 / 100), 4), 2, look.glow[i % len(look.glow)])


def running(p: QPainter, look: Look, t: float) -> None:
    paper(p, look)
    s, n, w = SCREEN, 5, 62.0
    gap = (s.width() - n * w) / (n + 1)
    total = 0.0
    for i in range(n):
        gone = max(0.0, t - .3 - i * .12)
        hours = (3.2, 11.6, 7.4, 1.8, 5.5)[i] * ease(gone / 1.6) + min(gone, 60) * (.31 + .07 * i)
        total += hours
        k = pop((t - .1 - i * .1) / .45)
        if k <= 0:
            continue
        box = QRectF(s.x() + gap + i * (w + gap), s.y() + 62 + (1 - k) * 40, w, 93)
        cover(p, look, i + int(max(0, t) / 4 if t < STILL else 0) * n, box, 6)
        line(p, look, QRectF(box.x() - 3, box.bottom() + 6, w + 6, 20), number(look, min(hours, 99.9)) + " h", 13.5, ink(look), QFont.Weight.Bold)
        bar = QRectF(box.x(), box.bottom() + 31, w, 5)
        plate(p, bar, 2.5, ink(look, .16))
        plate(p, QRectF(bar.x(), bar.y(), max(5.0, w * clamp01(.12 + hours / 26)), 5), 2.5, look.accent)
    flat(p, alpha(QColor("#7ddc5a"), .6 + .4 * math.sin(t * 4)))
    p.drawEllipse(QPointF(s.x() + 24, s.y() + 32), 5, 5)
    line(p, look, QRectF(s.x() + 38, s.y() + 14, 300, 36), "+ " + number(look, total) + " h", 25, ink(look),
         QFont.Weight.Black, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)


def unlocked(p: QPainter, look: Look, t: float) -> None:
    paper(p, look)
    s, done = SCREEN, cups_there(t)
    since = (t - FIRST_CUP) % CUP if 0 < done and t < FIRST_CUP + SLOTS * CUP else 1.0
    c = QPointF(s.center().x(), s.y() + 76)
    r = 34 * (1 + .22 * (1 - clamp01(since / .35)))
    g = QRadialGradient(c, 100)
    g.setColorAt(0, alpha(GOLD, .45 if done else .1))
    g.setColorAt(1, alpha(GOLD, 0))
    p.fillRect(QRectF(c.x() - 100, s.y(), 200, 176), g)
    flat(p, GOLD if done else ink(look, .2))
    p.drawPolygon(star(c, r, turn=.1 * math.sin(t * 2) * (t < STILL)))
    line(p, look, QRectF(s.x() + 16, s.y() + 126, s.width() - 32, 26), look.text("wel_unlocked"), 17, ink(look))
    bar = QRectF(s.x() + 60, s.y() + 164, s.width() - 120, 9)
    plate(p, bar, 4.5, ink(look, .16))
    if done:
        plate(p, QRectF(bar.x(), bar.y(), bar.width() * done / SLOTS, 9), 4.5, GOLD)
    line(p, look, QRectF(s.x(), s.y() + 180, s.width(), 24), f"{done} / {SLOTS}", 14, ink(look, .75), QFont.Weight.Bold)


def post(p: QPainter, look: Look, t: float) -> None:
    paper(p, look)
    s, got = SCREEN, delivered(t)
    gift(p, QRectF(s.center().x() - 34, s.y() + 48, 68, 56), look.accent)
    line(p, look, QRectF(s.x() + 16, s.y() + 118, s.width() - 32, 34), f"{got} × {look.text('wel_free')}", 24, ink(look), QFont.Weight.Black)
    line(p, look, QRectF(s.x() + 16, s.y() + 156, s.width() - 32, 30), number(look, 0, 2) + " €", 19, QColor("#58b84a"), QFont.Weight.Bold)


CHECKS = ("wel_check_start", "wel_check_play", "wel_check_update", "wel_check_phone")


def evening(p: QPainter, look: Look, t: float) -> None:
    paper(p, look)
    s, high = SCREEN, 46.0
    for i, key in enumerate(CHECKS):
        own = t - .5 - i * .5
        row = QRectF(s.x() + 14, s.y() + 21 + i * high, s.width() - 28, high - 8)
        plate(p, row, 8, ink(look, .07))
        part = clamp01(own / .35)
        dot = QPointF(row.x() + 21, row.center().y())
        flat(p, mix(mix(look.screen[0], ink(look), .25), look.accent, part))
        p.drawEllipse(dot, 11, 11)
        if part > 0:
            tick(p, dot, 11, part, QColor("#0c1018"))
        line(p, look, QRectF(row.x() + 42, row.y(), row.width() - 50, row.height()), look.text(key), 14.5, ink(look, .5 + .5 * part),
             flags=Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)


def opening(p: QPainter, look: Look, t: float) -> None:
    """The chosen program is on its way: the camera has gone into the monitor."""
    program(p, look, t)
    box = QRectF(SCREEN.center().x() - 118, SCREEN.center().y() - 25, 236, 50)
    plate(p, box, 14, QColor(10, 13, 19, 225), alpha(look.accent, .7))
    ring = QRectF(box.x() + 15, box.y() + 15, 20, 20)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(look.accent, 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawArc(ring, round(-t * 330 % 360 * 16), 250 * 16)
    line(p, look, QRectF(box.x() + 44, box.y(), box.width() - 54, 50), look.text("wel_opening"), 13.5, QColor("white"))


SCREENS: tuple[Callable[[QPainter, Look, float], None], ...] = (running, unlocked, post, evening)
TITLES = ("wel_room_run", "wel_room_unlock", "wel_room_grab", "wel_room_relax")
