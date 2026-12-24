"""What the monitor in the welcome room shows (v4.7.7): the start, the window in the chosen design, four small scenes.

Everything is painted in a box called ``SCREEN``; :mod:`welcome_film` turns it into the room. Each picture is
a function of its own time ``t`` in seconds, so it can be drawn at any moment, also as a still picture
(``STILL``) when animations are switched off. Painting only: no timers in here.
"""
import math
from dataclasses import dataclass, field
from typing import Callable

from PySide6.QtCore import QPointF, QRectF, Qt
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
    screen: tuple[str, str] = ("#1b2838", "#0e141b")
    dark: bool = True
    icon: QPixmap = field(default_factory=QPixmap)
    right_to_left: bool = False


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


# -- the monitor --------------------------------------------------------------------------------------
SCREEN = QRectF(0, 0, 372, 219.5)       # the same shape as the monitor in the 3D room
SLOTS, FIRST_CUP, CUP = 5, .7, .75      # so many achievements, the first after .7 s, then one every .75 s
GIFTS, FIRST_GIFT, GIFT = 3, 1.0, 1.3
NAME = "Steam Idle Automation"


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


def cups_there(t: float) -> int:
    return max(0, min(SLOTS, int((t - FIRST_CUP) / CUP) + 1)) if t >= FIRST_CUP else 0


def delivered(t: float) -> int:
    return max(0, min(GIFTS, int((t - FIRST_GIFT) / GIFT) + 1)) if t >= FIRST_GIFT else 0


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
    """The main window in the design that was chosen."""
    paper(p, look)
    s, soft = SCREEN, ink(look, .16)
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


def backdrop(p: QPainter, look: Look, box: QRectF) -> None:
    """Instead of the room when its pictures are missing."""
    g = QLinearGradient(box.topLeft(), box.bottomRight())
    g.setColorAt(0, QColor(look.accent).darker(420))
    g.setColorAt(1, QColor("#070a16"))
    p.fillRect(box, g)
