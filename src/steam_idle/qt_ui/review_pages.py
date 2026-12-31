"""Draws the personnel file of the computer: an open folder on a desk at night (v1.9.8).

Everything is painted with a plain ``QPainter`` on a sheet of 1200 × 760 units, so the window, the
saved picture and the tests show the same thing. No pictures from outside, no graphics card.
"""
from __future__ import annotations

import calendar
import datetime as _dt
import math
from typing import Callable, Mapping, Optional

from PySide6.QtCore import QLocale, QPointF, QRectF, Qt
from PySide6.QtGui import (QBrush, QColor, QFont, QFontMetricsF, QLinearGradient, QPainter, QPainterPath, QPen,
                           QRadialGradient)

from .. import steam_replay
from ..idle_review import Review
from .common import locale_of

W, H = 1200.0, 760.0
PAGES = ("card", "shift", "duty", "medal", "letter", "replay")
LEFT = QRectF(58, 62, 400, 640)         # the cover sheet
SHEET = QRectF(500, 62, 560, 640)       # the page that changes
INK, FADED, LINE = QColor("#1f2a44"), QColor("#66708a"), QColor("#c9ccd2")
PAPER, CARD = QColor("#f3f2ec"), QColor("#dfe7e1")
FOLDER, FOLDER_DARK = QColor("#3f7277"), QColor("#2c5358")
RED, MARKER = QColor("#c23a2e"), QColor("#f3d64a")
TABS = tuple(QColor(c) for c in ("#dfe7e1", "#b9d2e6", "#f0c98f", "#e7b3a8", "#d6cdea", "#bfe0d0"))
TYPED = ["Courier New", "Liberation Mono", "Courier", "monospace"]
PLAIN = ["Segoe UI", "Noto Sans", "SF Pro Text", "Helvetica Neue", "Arial"]
Tr = Callable[..., str]
_MID = int(Qt.AlignmentFlag.AlignVCenter)
_LEFT, _RIGHT, _CENTER = (int(getattr(Qt.AlignmentFlag, "Align" + n)) for n in ("Left", "Right", "HCenter"))
_WRAP = int(Qt.TextFlag.TextWordWrap)
_TOP = int(Qt.AlignmentFlag.AlignTop)


def tab_rect(i: int) -> QRectF:
    return QRectF(1066, 86 + i * 104, 92, 94)


def pages(opts: Mapping) -> tuple[str, ...]:
    """The pages of the file: Steam's own numbers only when they are wanted."""
    return PAGES if opts["review_steam"] else tuple(key for key in PAGES if key != "replay")


class Artist:
    def __init__(self, p: QPainter, t: Tr, review: Review, opts: Mapping) -> None:
        self.p, self.t, self.r, self.opts = p, t, review, opts
        self.loc = locale_of(t.language)

    # -- small tools
    def num(self, value: float, digits: int = 0) -> str:
        return self.loc.toString(float(value), "f", digits)

    def hours(self, seconds: float) -> str:
        h = seconds / 3600
        return self.num(h, 0 if h >= 100 else 1)

    def day(self, value) -> str:
        d = value if isinstance(value, _dt.date) else _dt.date.fromtimestamp(value)
        return self.loc.toString(d, QLocale.FormatType.ShortFormat)

    def text(self, box: QRectF, text: str, size: float, color: QColor = INK, flags: int = _LEFT | _MID,
             bold: bool = False, typed: bool = False, least: float = 9.0) -> float:
        """Write ``text`` as large as asked, or as small as it takes to stay inside ``box``. Returns the height."""
        wrap = bool(flags & _WRAP)
        while True:
            font = QFont()
            font.setFamilies(TYPED if typed else PLAIN)
            font.setPixelSize(max(1, round(size)))
            font.setBold(bold)
            used = QFontMetricsF(font).boundingRect(box if wrap else QRectF(0, 0, 9999, box.height()), flags, text)
            if size <= least or (used.width() <= box.width() + 1 and used.height() <= box.height() + 1):
                break
            size -= 1
        if not wrap and used.width() > box.width() + 1:
            text = QFontMetricsF(font).elidedText(text, Qt.TextElideMode.ElideRight, box.width())
        self.p.setFont(font)
        self.p.setPen(color)
        self.p.drawText(box, flags, text)
        return used.height()

    def fill(self, shape, color, pen=Qt.PenStyle.NoPen, radius: float = 0) -> None:
        self.p.setPen(pen)
        self.p.setBrush(color)
        if isinstance(shape, QPainterPath):
            self.p.drawPath(shape)
        else:
            self.p.drawRoundedRect(shape, radius, radius)

    def paper(self, box: QRectF, color: QColor = PAPER, radius: float = 3) -> None:
        for i in range(6):
            self.fill(box.adjusted(-i, -i + 3, i, i + 3), QColor(0, 0, 0, 12), radius=radius + i)
        self.fill(box, color, radius=radius)

    def fact(self, box: QRectF, label: str, value: str) -> None:
        self.text(QRectF(box.x(), box.y(), box.width(), 18), label, 13, FADED)
        self.text(QRectF(box.x(), box.y() + 19, box.width(), 28), value, 21, bold=True)

    # -- the desk and the folder
    def desk(self) -> None:
        self.p.fillRect(QRectF(0, 0, W, H), QColor("#141a2b"))
        lamp = QRadialGradient(QPointF(620, 120), 900)
        lamp.setColorAt(0, QColor(255, 226, 160, 95))
        lamp.setColorAt(1, QColor(255, 226, 160, 0))
        self.p.fillRect(QRectF(0, 0, W, H), QBrush(lamp))
        for i in range(8):
            self.fill(QRectF(28 - i, 34 - i + 6, 1052 + 2 * i, 696 + 2 * i), QColor(0, 0, 0, 16), radius=14 + i)
        self.fill(QRectF(28, 34, 1052, 696), FOLDER, radius=12)
        fold = QLinearGradient(QPointF(462, 0), QPointF(496, 0))
        for at, color in ((0, FOLDER), (0.45, FOLDER_DARK), (0.55, FOLDER_DARK), (1, FOLDER)):
            fold.setColorAt(at, color)
        self.p.fillRect(QRectF(462, 34, 34, 696), QBrush(fold))

    def tabs(self, active: int) -> None:
        for i, key in enumerate(pages(self.opts)):
            box = tab_rect(i)
            box = box.adjusted(-18, 0, 0 if i == active else -12, 0)
            self.fill(box, TABS[i] if i == active else TABS[i].darker(118), radius=9)
            self.text(QRectF(box.x() + 22, box.y() + 4, box.width() - 28, box.height() - 8),
                      self.t("rv_tab_" + key), 15, INK, _CENTER | _MID | _WRAP, bold=i == active, least=8)

    # -- the cover sheet
    def cover(self) -> None:
        r, t = self.r, self.t
        self.paper(LEFT)
        x, w = LEFT.x() + 28, LEFT.width() - 56
        self.text(QRectF(x, 84, 196, 26), t("rv_file"), 20, bold=True, typed=True)
        self.text(QRectF(x, 112, 200, 60), str(r.year), 52, RED, typed=True, bold=True)
        self.portrait(QRectF(LEFT.right() - 158, 92, 128, 156))
        y = 192.0
        since = self.day(r.since) if r.since is not None else "–"
        for label, value in (("rv_name", t("rv_name_value")), ("rv_dept", t("rv_dept_value")), ("rv_since", since)):
            width = 180 if y < 250 else w
            self.text(QRectF(x, y, width, 16), t(label), 12, FADED)
            self.text(QRectF(x, y + 16, width, 24), value, 18, typed=True, bold=True)
            self.p.setPen(QPen(LINE, 1))
            self.p.drawLine(QPointF(x, y + 43), QPointF(x + width, y + 43))
            y += 54
        self.text(QRectF(x, 372, w, 62), t("rv_hours_big", n=self.hours(r.machine)), 48, bold=True)
        self.text(QRectF(x, 436, w, 22), t("rv_hours_sub"), 15, FADED)
        if r.clock:
            self.text(QRectF(x, 460, w, 22), t("rv_clock_sub", n=self.hours(r.clock)), 15, FADED)
        self.p.setPen(QPen(LINE, 1, Qt.PenStyle.DashLine))
        self.p.drawLine(QPointF(x, 578), QPointF(x + w, 578))
        note = t("rv_note_none") if not r.machine else t("rv_note_since", day=since)
        if r.machine and r.from_log:
            note += " " + t("rv_note_log")
        self.text(QRectF(x, 588, w, 98), note, 14, FADED, _LEFT | _TOP | _WRAP)
        self.coffee(QPointF(LEFT.x() + 318, 532), 38)

    def portrait(self, box: QRectF) -> None:
        """The employee: a screen with tired eyes, moon behind it, held by a paper clip."""
        p = self.p
        p.save()
        p.translate(box.center())
        p.rotate(3)
        p.translate(-box.center())
        self.paper(box, QColor("#ffffff"))
        photo = box.adjusted(8, 8, -8, -26)
        self.fill(photo, QColor("#26365e"))
        self.fill(QRectF(photo.right() - 36, photo.y() + 9, 22, 22), QColor("#f6e7b0"), radius=11)
        self.fill(QRectF(photo.right() - 42, photo.y() + 6, 20, 20), QColor("#26365e"), radius=10)
        c = photo.center()
        self.fill(QRectF(c.x() - 7, c.y() + 26, 14, 14), QColor("#8a93a6"))
        self.fill(QRectF(c.x() - 25, c.y() + 38, 50, 6), QColor("#aab2c2"), radius=3)
        self.fill(QRectF(c.x() - 40, c.y() - 26, 80, 54), QColor("#cfd5df"), radius=6)
        self.fill(QRectF(c.x() - 35, c.y() - 21, 70, 44), QColor("#16324a"), radius=3)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor("#8fe3d0"), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        for side in (-1, 1):            # half closed eyes
            p.drawLine(QPointF(c.x() + side * 17 - 7, c.y() - 4), QPointF(c.x() + side * 17 + 7, c.y() - 4))
            p.drawArc(QRectF(c.x() + side * 17 - 6, c.y() - 9, 12, 12), 200 * 16, 140 * 16)
        p.drawArc(QRectF(c.x() - 7, c.y() + 5, 14, 8), 200 * 16, 140 * 16)
        p.setPen(QPen(QColor("#9aa3b2"), 3))
        clip = QRectF(box.x() + 20, box.y() - 14, 13, 40)
        p.drawRoundedRect(clip, 6, 6)
        p.drawRoundedRect(clip.adjusted(3, 7, -3, -4), 4, 4)
        p.restore()

    def coffee(self, at: QPointF, size: float) -> None:
        self.p.setBrush(Qt.BrushStyle.NoBrush)
        for grow, alpha, start, span in ((0, 60, 20, 310), (2.5, 36, 80, 250), (-3, 24, 200, 200)):
            self.p.setPen(QPen(QColor(122, 78, 38, alpha), 3.2))
            s = size + grow
            self.p.drawArc(QRectF(at.x() - s, at.y() - s, 2 * s, 2 * s), start * 16, span * 16)

    # -- the pages
    def page(self, key: str) -> None:
        self.paper(SHEET, CARD if key == "card" else PAPER)
        self.text(QRectF(SHEET.x() + 32, SHEET.y() + 22, SHEET.width() - 64, 34),
                  self.t("rv_letter_title" if key == "letter" else "rv_tab_" + key), 27, bold=True, typed=True)
        getattr(self, "page_" + key)()

    def page_card(self) -> None:
        """A row per month, a hole per day; the more hours, the bigger the hole."""
        r, t, x0, y0 = self.r, self.t, SHEET.x() + 78, SHEET.y() + 98
        step, row = 14.6, 33.0
        peak = max(r.days.values(), default=0) or 1
        first = _dt.date.fromtimestamp(r.since) if r.since is not None else None
        last = _dt.date.fromtimestamp(max(r.until - 1, 0))
        for d in (1, 5, 10, 15, 20, 25, 31):
            self.text(QRectF(x0 + (d - 1) * step - 12, y0 - 26, 24 + step, 14), str(d), 11, FADED, _CENTER | _MID)
        for month in range(1, 13):
            y = y0 + (month - 1) * row
            self.text(QRectF(SHEET.x() + 32, y - 11, 42, 22), self.loc.standaloneMonthName(
                month, QLocale.FormatType.ShortFormat), 13, INK, typed=True)
            for d in range(1, calendar.monthrange(r.year, month)[1] + 1):
                day, c = _dt.date(r.year, month, d), QPointF(x0 + (d - 0.5) * step, y)
                if first is None or day < first:
                    self.p.setPen(QPen(QColor(31, 42, 68, 60), 1.3))
                    self.p.drawLine(QPointF(c.x() - 2.5, y + 2.5), QPointF(c.x() + 2.5, y - 2.5))
                elif day <= last:
                    share = r.days.get(day, 0) / peak
                    self.p.setPen(QPen(QColor(31, 42, 68, 70), 1))
                    self.p.setBrush(Qt.BrushStyle.NoBrush)
                    self.p.drawEllipse(c, 5.6, 5.6)
                    if share > 0:
                        size = 2.2 + 3.8 * math.sqrt(share)
                        self.p.setPen(Qt.PenStyle.NoPen)
                        self.p.setBrush(FOLDER_DARK)
                        self.p.drawEllipse(c, size, size)
        y = y0 + 12 * row - 6
        self.p.setPen(QPen(QColor(31, 42, 68, 60), 1.3))
        self.p.drawLine(QPointF(x0 + 2, y + 2.5), QPointF(x0 + 7, y - 2.5))
        self.text(QRectF(x0 + 14, y - 9, 170, 18), t("rv_card_none"), 12, FADED)
        x = x0 + 270
        self.text(QRectF(x - 88, y - 9, 80, 18), t("rv_card_less"), 12, FADED, _RIGHT | _MID)
        for i, share in enumerate((0.03, 0.25, 0.6, 1.0)):
            self.p.setPen(Qt.PenStyle.NoPen)
            self.p.setBrush(FOLDER_DARK)
            size = 2.2 + 3.8 * math.sqrt(share)
            self.p.drawEllipse(QPointF(x + 6 + i * 15, y), size, size)
        self.text(QRectF(x + 64, y - 9, 100, 18), t("rv_card_more"), 12, FADED)
        y = SHEET.bottom() - 74
        best = t("rv_day_hours", n=self.hours(r.best_day[1]), day=self.day(r.best_day[0])) if r.best_day else "–"
        self.fact(QRectF(SHEET.x() + 32, y, 330, 50), t("rv_best_day"), best)
        self.fact(QRectF(SHEET.x() + 382, y, 150, 50), t("rv_days_worked"), self.num(len(r.days)))

    def page_shift(self) -> None:
        r, t, p = self.r, self.t, self.p
        c, inner, outer = QPointF(SHEET.center().x(), SHEET.y() + 262), 62.0, 158.0
        self.text(QRectF(SHEET.x() + 32, SHEET.y() + 56, SHEET.width() - 64, 20), t("rv_shift_hint"), 14, FADED)
        peak = max(r.hours) or 1
        for hour in range(24):
            a = math.radians(hour * 15 - 90)
            night = hour < 6 or hour >= 22
            reach = inner + (outer - inner) * r.hours[hour] / peak
            for radius, color in ((outer, QColor(31, 42, 68, 16)), (reach, QColor("#2f4a86") if night else MARKER.darker(112))):
                if radius <= inner:
                    continue
                path, gap = QPainterPath(), math.radians(1.1)
                b = a + math.radians(15)
                path.moveTo(c.x() + inner * math.cos(a + gap), c.y() + inner * math.sin(a + gap))
                path.arcTo(QRectF(c.x() - radius, c.y() - radius, 2 * radius, 2 * radius),
                           -math.degrees(a) - 1.1, -(15 - 2.2))
                path.lineTo(c.x() + inner * math.cos(b - gap), c.y() + inner * math.sin(b - gap))
                path.closeSubpath()
                self.fill(path, color)
            if hour % 3 == 0:
                at = QPointF(c.x() + (outer + 18) * math.cos(a), c.y() + (outer + 18) * math.sin(a))
                self.text(QRectF(at.x() - 20, at.y() - 10, 40, 20), str(hour), 14, INK, _CENTER | _MID, bold=True)
        self.fill(QRectF(c.x() - 24, c.y() - 24, 48, 48), QColor("#2f4a86"), radius=24)
        self.fill(QRectF(c.x() - 10, c.y() - 29, 42, 42), PAPER, radius=21)
        y, w = SHEET.y() + 462, 236.0
        factor = "× " + self.num(r.factor, 1) if r.clock else "–"
        longest = "–"
        if r.longest:
            longest = f"{self.hours(r.longest[1])} h"
        for i, (label, value) in enumerate((("rv_most", self.num(r.most) if r.most else "–"), ("rv_factor", factor),
                                            ("rv_longest", longest), ("rv_games", self.num(r.games)))):
            self.fact(QRectF(SHEET.x() + 32 + (i % 2) * 260, y + (i // 2) * 76, w, 50), t(label), value)
        p.setBrush(Qt.BrushStyle.NoBrush)

    def page_duty(self) -> None:
        r, x, w = self.r, SHEET.x() + 32, SHEET.width() - 64
        if not r.top:
            self.text(QRectF(x, SHEET.y() + 90, w, 60), self.t("rv_note_none"), 17, FADED, _LEFT | _TOP | _WRAP)
            return
        row = min(62.0, 540 / len(r.top))
        for i, (_appid, name, seconds) in enumerate(r.top):
            y = SHEET.y() + 78 + i * row
            size = min(20.0, row * 0.42)
            bar = QRectF(x + 34, y + row * 0.62, (w - 34) * seconds / r.top[0][2], max(4.0, row * 0.16))
            self.fill(bar, MARKER, radius=2)
            self.text(QRectF(x, y, 30, row * 0.6), f"{i + 1}.", size, FADED, typed=True)
            self.text(QRectF(x + 34, y, w - 154, row * 0.6),
                      name if self.opts["review_names"] else self.t("rv_game_n", n=i + 1), size, bold=True, least=15)
            self.text(QRectF(x + w - 112, y, 112, row * 0.6), f"{self.hours(seconds)} h", size, INK, _RIGHT | _MID)

    def page_medal(self) -> None:
        r, t, x, w = self.r, self.t, SHEET.x() + 32, SHEET.width() - 64
        c = QPointF(SHEET.x() + 122, SHEET.y() + 168)
        for side in (-1, 1):
            band = QPainterPath(QPointF(c.x(), c.y() + 20))
            for dx, dy in ((side * 52, 92), (side * 28, 88), (side * 12, 104)):
                band.lineTo(c.x() + dx, c.y() + dy)
            self.fill(band, RED.darker(115))
        rosette = QPainterPath()
        for i in range(48):
            a, radius = math.tau * i / 48, 74 if i % 2 else 66
            at = QPointF(c.x() + radius * math.cos(a), c.y() + radius * math.sin(a))
            rosette.moveTo(at) if i == 0 else rosette.lineTo(at)
        rosette.closeSubpath()
        self.fill(rosette, RED)
        self.fill(QRectF(c.x() - 54, c.y() - 54, 108, 108), PAPER, radius=54)
        self.text(QRectF(c.x() - 48, c.y() - 24, 96, 48), self.num(r.unlocked), 34, INK, _CENTER | _MID, bold=True)
        self.text(QRectF(x + 200, SHEET.y() + 84, w - 200, 46), t("rv_unlocked"), 19, INK, _LEFT | _MID | _WRAP, bold=True)
        best = t("rv_unlock_value", n=self.num(r.unlock_day[1]), day=self.day(r.unlock_day[0])) if r.unlock_day else "–"
        self.fact(QRectF(x + 200, SHEET.y() + 142, w - 200, 50), t("rv_unlock_day"), best)
        self.fact(QRectF(x + 200, SHEET.y() + 204, w - 200, 50), t("rv_unlock_games"), self.num(r.unlocked_games))
        base, high, slot = SHEET.y() + 470, 130.0, w / 12
        peak = max(r.unlock_months) or 1
        for i, n in enumerate(r.unlock_months):
            bar = QRectF(x + i * slot + 6, base - high * n / peak, slot - 12, high * n / peak)
            if n:
                self.fill(bar, QColor("#d98a7f") if n < peak else RED, radius=2)
                self.text(QRectF(bar.x() - 8, bar.y() - 18, bar.width() + 16, 16), self.num(n), 12, INK, _CENTER | _MID, least=7)
            self.text(QRectF(x + i * slot, base + 5, slot, 18), self.loc.standaloneMonthName(
                i + 1, QLocale.FormatType.ShortFormat), 12, FADED, _CENTER | _MID, least=7)
        self.p.setPen(QPen(LINE, 1))
        self.p.drawLine(QPointF(x, base), QPointF(x + w, base))
        self.text(QRectF(x, base + 28, w, 34), t("rv_unlock_read", n=self.num(r.unlock_read), all=self.num(r.unlock_total)),
                  13, FADED, _LEFT | _TOP | _WRAP)
        self.fact(QRectF(x, SHEET.bottom() - 70, w, 50), t("rv_free"), self.num(r.free))

    def letter(self) -> list[str]:
        """Only sentences whose numbers exist."""
        r, t = self.r, self.t
        lines = []
        if r.machine and r.since is not None:
            lines += [t("rv_l_start", since=self.day(r.since), until=self.day(max(r.until - 1, 0))),
                      t("rv_l_hours", hours=self.hours(r.machine), clock=self.hours(r.clock))]
            if r.most > 1:
                lines.append(t("rv_l_most", n=self.num(r.most)))
            if r.longest and r.longest[1] >= 3600:
                lines.append(t("rv_l_long", hours=self.hours(r.longest[1])))
        else:
            lines.append(t("rv_note_none"))
        if r.unlocked:
            lines.append(t("rv_l_unlocked", n=self.num(r.unlocked)))
        if r.free:
            lines.append(t("rv_l_free", n=self.num(r.free)))
        if r.machine:
            lines.append(t("rv_l_end"))
        return lines

    def page_letter(self) -> None:
        r, t, x, w = self.r, self.t, SHEET.x() + 32, SHEET.width() - 64
        if not self.opts["review_humor"]:
            facts = [("rv_hours_sub", self.hours(r.machine)), ("rv_most", self.num(r.most)),
                     ("rv_games", self.num(r.games)), ("rv_unlocked", self.num(r.unlocked)), ("rv_free", self.num(r.free))]
            for i, (label, value) in enumerate(facts):
                self.fact(QRectF(x, SHEET.y() + 96 + i * 74, w, 50), t(label), value)
            return
        self.text(QRectF(x, SHEET.y() + 84, w, 400), "\n\n".join(self.letter()), 18, INK, _LEFT | _TOP | _WRAP, least=10)
        y = SHEET.bottom() - 62
        pen = QPainterPath(QPointF(x + 6, y - 14))      # a signature nobody can read, as it should be
        pen.cubicTo(x + 30, y - 72, x + 44, y + 12, x + 62, y - 24)
        pen.cubicTo(x + 76, y - 50, x + 78, y + 6, x + 98, y - 20)
        pen.cubicTo(x + 112, y - 36, x + 118, y - 2, x + 176, y - 26)
        self.p.setBrush(Qt.BrushStyle.NoBrush)
        self.p.setPen(QPen(QColor("#2b4fa8"), 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        self.p.drawPath(pen)
        self.p.setPen(QPen(LINE, 1))
        self.p.drawLine(QPointF(x, y + 2), QPointF(x + 270, y + 2))
        self.text(QRectF(x, y + 6, 290, 36), t("rv_sign"), 13, FADED, _LEFT | _TOP | _WRAP)

    def replay_state(self) -> str:
        return self.r.replay.state if self.r.replay is not None else steam_replay.LOADING

    def page_replay(self) -> None:
        """Steam's own look at the year, next to what the app recorded."""
        r, t, x, w, top = self.r, self.t, SHEET.x() + 32, SHEET.width() - 64, SHEET.y()
        s = r.replay
        if s is None or s.state != steam_replay.READY:
            self.text(QRectF(x, top + 90, w, 240), t("rv_rp_" + self.replay_state()), 17, FADED, _LEFT | _TOP | _WRAP)
            return
        both, y = bool(self.opts["review_steam_compare"]), top + 66
        here, steam = QRectF(x + w - 260, 0, 124, 22), QRectF(x + w - 124, 0, 124, 22)
        since = self.day(r.since) if r.since is not None else "–"
        rows = [("", t("rv_rp_app"), "Steam"),
                (t("rv_rp_from"), since, self.day(_dt.date(s.year, 1, 1))),
                (t("rv_rp_hours"), self.hours(r.machine), self.hours(s.seconds)),
                (t("rv_rp_games"), self.num(r.games), self.num(s.games)),
                # unlock times come from Steam and count from 1 January, so they are no number of the app
                (t("rv_rp_ach"), "–", "–" if s.achievements is None else self.num(s.achievements))]
        for i, (label, ours, theirs) in enumerate(rows):
            line, size = y + i * 27, 14 if i < 2 else 17
            self.text(QRectF(x, line, w - (270 if both else 134), 22), label, 14, FADED)
            for box, value, wanted in ((here, ours, both), (steam, theirs, True)):
                if wanted:
                    self.text(box.translated(0, line), value, size, INK, _RIGHT | _MID, bold=i != 1)
            self.p.setPen(QPen(LINE, 1))
            self.p.drawLine(QPointF(x, line + 24), QPointF(x + w, line + 24))
        y += len(rows) * 27 + 8
        for i, (label, value) in enumerate((("rv_rp_streak", self.num(s.streak)), ("rv_rp_sessions", self.num(s.sessions)),
                                            ("rv_rp_new", self.num(s.new_games)))):
            self.fact(QRectF(x + i * w / 3, y, w / 3 - 12, 50), t(label), value)
        y += 58
        listed = [x for x in s.top if x[0] not in r.skip][:int(self.opts["review_steam_top"])]
        note = SHEET.bottom() - 62
        if self.opts["review_steam_months"]:
            high, slot = 74.0, w / 12
            self.text(QRectF(x, y, w, 18), t("rv_rp_months"), 13, FADED)
            base, peak = y + 38 + high, max(s.months) or 1
            for i, seconds in enumerate(s.months):
                size = high * seconds / peak
                bar = QRectF(x + i * slot + 5, base - size, slot - 10, size)
                if seconds:
                    self.fill(bar, FOLDER if seconds < peak else FOLDER_DARK, radius=2)
                    self.text(QRectF(bar.x() - 5, bar.y() - 16, bar.width() + 10, 15), self.num(seconds / 3600), 12, INK,
                              _CENTER | _MID, least=7)
                self.text(QRectF(x + i * slot, base + 3, slot, 16), self.loc.standaloneMonthName(
                    i + 1, QLocale.FormatType.ShortFormat), 12, FADED, _CENTER | _MID, least=7)
            self.p.setPen(QPen(LINE, 1))
            self.p.drawLine(QPointF(x, base), QPointF(x + w, base))
            y = base + 26
        if listed:
            self.text(QRectF(x, y, w, 18), t("rv_rp_top"), 13, FADED)
            y += 20
            row = min(30.0, (note - 4 - y) / len(listed))
            for i, (appid, seconds) in enumerate(listed):
                line, size = y + i * row, min(16.0, row * 0.62)
                self.fill(QRectF(x + 26, line + row * 0.74, (w - 26) * seconds / listed[0][1], max(2.0, row * 0.13)), MARKER,
                          radius=1)
                self.text(QRectF(x, line, 24, row * 0.74), f"{i + 1}.", size, FADED, typed=True)
                name = r.names.get(appid, f"App {appid}") if self.opts["review_names"] else t("rv_game_n", n=i + 1)
                self.text(QRectF(x + 26, line, w - 130, row * 0.74), name, size, bold=True)
                self.text(QRectF(x + w - 100, line, 100, row * 0.74), f"{self.hours(seconds)} h", size, INK, _RIGHT | _MID)
        self.text(QRectF(x, note, w, 56), t("rv_rp_note"), 12, FADED, _LEFT | _TOP | _WRAP, least=8)

    def replay_line(self) -> str:
        """The page as one sentence, for screen readers."""
        s = self.r.replay
        if s is None or s.state != steam_replay.READY:
            return self.t("rv_rp_" + self.replay_state())
        return self.t("rv_rp_spoken", hours=self.hours(s.seconds), games=self.num(s.games))

    def stamp(self, scale: float = 1.0, strength: float = 1.0) -> None:
        p, c = self.p, QPointF(SHEET.right() - 122, SHEET.bottom() - 84)
        p.save()
        p.setOpacity(p.opacity() * 0.86 * strength)
        p.translate(c)
        p.rotate(-9)
        p.scale(scale, scale)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(RED, 4))
        p.drawRoundedRect(QRectF(-98, -36, 196, 72), 8, 8)
        p.setPen(QPen(RED, 1.4))
        p.drawRoundedRect(QRectF(-91, -29, 182, 58), 5, 5)
        self.text(QRectF(-84, -25, 168, 32), self.t("rv_stamp"), 24, RED, _CENTER | _MID, bold=True, typed=True)
        self.text(QRectF(-84, 6, 168, 20), str(self.r.year + 1), 16, RED, _CENTER | _MID, bold=True, typed=True)
        p.restore()

    def has_stamp(self, key: str) -> bool:
        return key == "letter" and bool(self.opts["review_humor"]) and not self.r.empty


def draw(p: QPainter, t: Tr, review: Review, opts: Mapping, key: str, stamp: bool = True) -> None:
    """The whole picture for one page, in units of 1200 × 760."""
    p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing)
    a = Artist(p, t, review, opts)
    a.desk()
    a.tabs(pages(opts).index(key))
    a.cover()
    a.page(key)
    if stamp and a.has_stamp(key):
        a.stamp()


def spoken(t: Tr, review: Review, opts: Mapping, painter: Optional[QPainter] = None) -> str:
    """The same as text, for screen readers."""
    a = Artist(painter, t, review, opts)  # type: ignore[arg-type]
    return " ".join([*a.letter(), *([a.replay_line()] if opts["review_steam"] else [])])
