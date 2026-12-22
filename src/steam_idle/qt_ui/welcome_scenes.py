"""The four small animated scenes of the introduction, painted by hand (v4.2.7).

Each scene is a function of its own time ``t`` in seconds, so it can be drawn at any moment, also
as a still picture (``STILL``) when animations are switched off. Painting only: no timers in here.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QFontMetricsF, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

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


def cover(p: QPainter, look: Look, i: int, box: QRectF) -> None:
    """Picture ``i`` of the library, cut to the box; without pictures a coloured card."""
    path = QPainterPath()
    path.addRoundedRect(box, 12, 12)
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


# -- 1: games run, hours grow -------------------------------------------------------------
def run(p: QPainter, box: QRectF, t: float, look: Look) -> None:
    n, gap = 4, 16.0
    tall = not look.covers or look.covers[0].height() > look.covers[0].width()
    w = min(136.0, (box.width() - gap * (n - 1)) / n)
    h = min(w * 1.42 if tall else w * .56, box.height() - 74)
    x0, y0 = box.center().x() - (n * w + (n - 1) * gap) / 2, box.center().y() - (h + 62) / 2
    for i in range(n):
        k = pop((t - .1 - i * .13) / .55)
        if k <= 0:
            continue
        p.save()
        p.setOpacity(p.opacity() * clamp01((t - .1 - i * .13) / .3))
        card = QRectF(x0 + i * (w + gap), y0 + (1 - k) * 70 + math.sin(t * 1.3 + i * 1.1) * 4 * (t < STILL), w, h)
        cover(p, look, i, card)
        # the hours: a quick start, then a calm climb
        gone = max(0.0, t - .7 - i * .13)
        hours = (3.2, 11.6, 7.4, 1.8)[i] * ease(gone / 1.6) + gone * (.31 + .07 * i)
        low = QRectF(card.x(), card.bottom() + 12, w, 50)
        plate(p, low, 11, QColor(12, 16, 24, 205), QColor(255, 255, 255, 26))
        beat = .55 + .45 * math.sin(t * 4 + i)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(alpha(QColor("#7ddc5a"), .35 + .65 * beat))
        p.drawEllipse(QPointF(low.x() + 14, low.y() + 16), 4, 4)
        line(p, look, QRectF(low.x() + 24, low.y() + 5, w - 32, 22), number(look, min(hours, 99.9)) + " h", 16,
             QColor("white"), QFont.Weight.Bold, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
        bar = QRectF(low.x() + 11, low.y() + 34, w - 22, 5)
        plate(p, bar, 2.5, QColor(255, 255, 255, 40))
        plate(p, QRectF(bar.x(), bar.y(), max(5.0, bar.width() * clamp01(.12 + hours / 26)), 5), 2.5, look.accent)
        p.restore()


# -- 2: achievements light up one after the other -------------------------------------------
def unlock(p: QPainter, box: QRectF, t: float, look: Look) -> None:
    cols, rows, first, every = 5, 2, .9, .42
    size = min(84.0, (box.width() - 60) / cols - 16, (box.height() - 90) / rows - 14)
    gap = 18.0
    w, h = cols * size + (cols - 1) * gap, rows * size + gap
    x0, y0 = box.center().x() - w / 2, box.center().y() - (h + 74) / 2
    order = (2, 7, 0, 5, 9, 3, 6, 1, 8, 4)
    done = 0
    for i in range(cols * rows):
        on = t - first - order.index(i) * every
        k = pop((t - .04 * i) / .45)
        c = QPointF(x0 + size / 2 + (i % cols) * (size + gap), y0 + size / 2 + (i // cols) * (size + gap))
        if k <= 0:
            continue
        done += on >= .12
        flip = abs(math.cos(math.pi * clamp01(on / .34))) if 0 < on < .34 else 1.0     # turns like a coin
        gold = on >= .17
        p.save()
        p.translate(c)
        p.scale(k * max(.04, flip), k)
        half = size / 2
        face = QLinearGradient(-half, -half, half, half)
        face.setColorAt(0, QColor("#ffe48a") if gold else QColor(74, 84, 100))
        face.setColorAt(1, QColor("#e08a1e") if gold else QColor(38, 45, 57))
        p.setPen(QPen(QColor(255, 255, 255, 150 if gold else 36), 1.5))
        p.setBrush(face)
        p.drawRoundedRect(QRectF(-half, -half, size, size), size * .26, size * .26)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(255, 255, 255, 240 if gold else 50))
        p.drawPolygon(star(QPointF(0, 1), size * .3))
        p.restore()
        if 0 < on - .15 < .7:        # sparks fly off
            s = (on - .15) / .7
            p.setPen(Qt.PenStyle.NoPen)
            for j in range(8):
                a = j * math.pi / 4 + i
                spot = QPointF(c.x() + math.cos(a) * size * (.5 + .55 * ease(s)),
                               c.y() + math.sin(a) * size * (.5 + .55 * ease(s)))
                p.setBrush(alpha(GOLD, 1 - s))
                p.drawPolygon(star(spot, 5.5 * (1 - s * .6), 4, inner=.35))
    show = clamp01((t - first) / .4)
    if show > 0:
        p.save()
        p.setOpacity(p.opacity() * show)
        note = QRectF(box.center().x() - 175, y0 + h + 22 + (1 - ease(show)) * 24, 350, 52)
        plate(p, note, 14, QColor(12, 16, 24, 215), alpha(GOLD, .5))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(GOLD)
        p.drawPolygon(star(QPointF(note.x() + 28, note.center().y()), 12, turn=math.sin(t * 2) * .18 * (t < STILL)))
        line(p, look, QRectF(note.x() + 50, note.y(), 230, 52), look.text("wel_unlocked"), 15, QColor("white"),
             flags=Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
        line(p, look, QRectF(note.right() - 68, note.y(), 56, 52), f"{done}/{cols * rows}", 17, GOLD,
             QFont.Weight.Bold, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
        p.restore()


# -- 3: free games drop into the library --------------------------------------------------------
def _fall(t: float) -> float:
    """0 = at the top, 1 = on the shelf, with two small jumps."""
    if t <= 0:
        return 0.0
    t /= .62
    if t < 1:
        return t * t
    if t < 1.5:
        return 1 - .13 * (1 - ((t - 1.25) / .25) ** 2)
    if t < 1.8:
        return 1 - .04 * (1 - ((t - 1.65) / .15) ** 2)
    return 1.0


def grab(p: QPainter, box: QRectF, t: float, look: Look) -> None:
    n, size, gap = 5, min(92.0, box.width() / 6.4), 20.0
    floor = box.center().y() + 70
    x0 = box.center().x() - (n * size + (n - 1) * gap) / 2
    grow = ease(t / .6)
    shelf = QRectF(box.center().x() - (n * size + 110) / 2 * grow, floor, (n * size + 110) * grow, 9)
    plate(p, shelf, 4.5, QColor(255, 255, 255, 60))
    landed = 0
    for i, order in enumerate((1, 3, 0, 4, 2)):
        own = t - .5 - order * .5
        if own <= 0:
            continue
        landed += own >= .62
        y = box.y() - size + (floor - box.y()) * _fall(own)
        gift = QRectF(x0 + i * (size + gap), y, size, size)
        opened = ease((own - 1.35) / .45)
        if opened > 0:                    # out comes a game
            rise = QRectF(gift.x() + 8, gift.y() - opened * size * .62, size - 16, size * 1.02)
            cover(p, look, i + 4, rise)
        color = look.glow[i % len(look.glow)]
        g = QLinearGradient(gift.topLeft(), gift.bottomRight())
        g.setColorAt(0, color.lighter(118))
        g.setColorAt(1, color.darker(165))
        front = gift.adjusted(0, size * .26, 0, 0)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(g)
        p.drawRoundedRect(front, 9, 9)
        ribbon = QColor(255, 255, 255, 215)
        p.fillRect(QRectF(front.center().x() - 6, front.y(), 12, front.height()), ribbon)
        p.save()                          # the lid tips over
        p.translate(gift.x() - 4, gift.y() + size * .26)
        p.rotate(-38 * opened)
        p.translate(0, -opened * 12)
        p.setBrush(color.lighter(128))
        p.setOpacity(p.opacity() * (1 - opened * .85))
        p.drawRoundedRect(QRectF(0, -size * .22, size + 8, size * .24), 6, 6)
        p.fillRect(QRectF(size / 2 - 2, -size * .22, 12, size * .24), ribbon)
        p.setPen(QPen(ribbon, 5))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(QPointF(size / 2 - 8, -size * .3), 11, 8)
        p.drawEllipse(QPointF(size / 2 + 16, -size * .3), 11, 8)
        p.restore()
        up = own - .62
        if 0 < up < 1.1:
            line(p, look, QRectF(gift.x(), gift.y() - 34 - up * 26, size, 26), "+1", 22,
                 alpha(QColor("#8be36a"), 1 - up / 1.1), QFont.Weight.Black)
    show = clamp01((t - .8) / .4)
    if show > 0:
        p.save()
        p.setOpacity(p.opacity() * show)
        note = QRectF(box.center().x() - 160, floor + 28, 320, 46)
        plate(p, note, 23, QColor(12, 16, 24, 215), QColor(139, 227, 106, 130))
        price = number(look, 0, 2) + " €"
        line(p, look, QRectF(note.x() + 20, note.y(), 280, 46), f"{landed} × {look.text('wel_free')}  ·  {price}", 16,
             QColor("white"))
        p.restore()


# -- 4: night, moon, everything done ----------------------------------------------------------------
CHECKS = ("wel_check_start", "wel_check_play", "wel_check_update", "wel_check_phone")


def relax(p: QPainter, box: QRectF, t: float, look: Look) -> None:
    move = 0 if t >= STILL else t
    for i in range(34):
        x, y = (i * 97 % 101) / 101, (i * 57 % 89) / 89
        glow = .25 + .55 * (.5 + .5 * math.sin(move * (1 + i % 4 * .5) + i))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(alpha(QColor("white"), glow * clamp01(t / .6)))
        p.drawEllipse(QPointF(box.x() + x * box.width(), box.y() + y * box.height()), 1 + i % 3 * .5, 1 + i % 3 * .5)
    # a clock around the moon: the hand runs, nobody hurries
    r = min(84.0, box.height() * .3)
    way = ease(t / 1.1)
    c = QPointF(box.x() + box.width() * .2, box.center().y() + (1 - way) * 120)
    ring = QRectF(c.x() - r - 17, c.y() - r - 17, 2 * r + 34, 2 * r + 34)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(QPen(QColor(255, 255, 255, 45), 4))
    p.drawEllipse(ring)
    turn = 1.0 if t >= STILL else (t * .22) % 1
    p.setPen(QPen(look.accent, 5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawArc(ring, 90 * 16, round(-360 * 16 * turn))
    full, bite = QPainterPath(), QPainterPath()
    full.addEllipse(c, r, r)
    bite.addEllipse(QPointF(c.x() + r * .46, c.y() - r * .26), r * .86, r * .86)
    g = QLinearGradient(c.x() - r, c.y() - r, c.x() + r, c.y() + r)
    g.setColorAt(0, QColor("#fff6d8"))
    g.setColorAt(1, QColor("#e2c98b"))
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(g)
    p.drawPath(full.subtracted(bite))
    for i in range(3):                    # Z z z
        s = 1.0 if t >= STILL else (t * .38 + i / 3) % 1
        size = 14 + 16 * s if move else 16 + 6 * i
        at = QPointF(c.x() + r * .3 + (s if move else i / 3) * 44, c.y() - r * .15 - (s if move else i / 3) * 74)
        line(p, look, QRectF(at.x(), at.y(), 40, 40), "Z", size, alpha(QColor("white"), 1 - s if move else .7),
             QFont.Weight.Black)
    # the list that ticks itself off
    x, w, high = box.x() + box.width() * .42, box.width() * .57, 54.0
    y0 = box.center().y() - len(CHECKS) * high / 2
    for i, key in enumerate(CHECKS):
        own = t - .5 - i * .38
        k = ease(own / .5)
        if own <= 0:
            continue
        p.save()
        p.setOpacity(p.opacity() * clamp01(own / .35))
        row = QRectF(x + (1 - k) * 60, y0 + i * high, w, high - 9)
        plate(p, row, 12, QColor(12, 16, 24, 190), QColor(255, 255, 255, 24))
        dot = QPointF(row.x() + 24, row.center().y())
        part = clamp01((own - .45) / .35)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(alpha(look.accent, .25 + .75 * part))
        p.drawEllipse(dot, 12, 12)
        if part > 0:
            tick(p, dot, 12, part, QColor("#0c1018"))
        line(p, look, QRectF(row.x() + 48, row.y(), w - 60, row.height()), look.text(key), 15, QColor("white"),
             flags=Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
        p.restore()


SCENES: tuple[Callable[[QPainter, QRectF, float, Look], None], ...] = (run, unlock, grab, relax)
WORDS = ("wel_word_run", "wel_word_unlock", "wel_word_grab", "wel_word_relax")
