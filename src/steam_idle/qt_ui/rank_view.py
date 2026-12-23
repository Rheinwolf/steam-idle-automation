"""The rank hunter on the statistics page: countdown, places, goals. Rules: :mod:`steam_idle.rank_hunter`."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import time
from typing import Any, Optional

from PySide6.QtCore import QDate, QLocale, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QPainterPath
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (CaptionLabel, FluentIcon as FIF, PushButton, SimpleCardWidget, StrongBodyLabel,
                                SubtitleLabel, TitleLabel, ToolButton, getFont, isDarkTheme, themeColor)

from .. import rank_hunter as rh, stats_dashboard
from ..eta import format_eta_duration
from ..i18n import decimal_comma
from .common import in_background, mnemonic_safe, plain

REFRESH_SECONDS = 60.0
CLOCK_KEYS = ("rk_days", "rk_hours", "rk_minutes", "rk_seconds")
CLOCK_PARTS = {"seconds": 4, "minutes": 3, "days": 1}
FAR_DAYS = 365 * 500        # no calendar date beyond this, it would only be a joke
GREY = ("#606060", "#a5a5a5")


def live_total(report: rh.Report, running: int, seconds: float) -> float:
    return report.total + running * max(0.0, seconds) / 3600


class Clock(QWidget):
    """Days, hours, minutes and seconds on tiles. Plain painter, nothing that wakes the GPU."""

    def __init__(self, tr, parent=None) -> None:
        super().__init__(parent)
        self.t = tr
        self.parts: tuple[int, ...] = ()
        self.shown = 4
        self.setFixedHeight(92)

    def set_seconds(self, seconds: Optional[float], shown: int) -> None:
        parts = () if seconds is None else rh.clock_parts(seconds)
        if (parts[:shown], shown) == (self.parts[:self.shown], self.shown):
            return
        self.parts, self.shown = parts, shown
        self.setAccessibleName(self.text())
        self.update()

    def text(self) -> str:
        if not self.parts:
            return "–"
        return " ".join(f"{n} {self.t(key)}" for n, key in zip(self.parts[:self.shown], CLOCK_KEYS))

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        gap, count = 10, self.shown
        width = min(150.0, (self.width() - gap * (count - 1)) / count)
        left = (self.width() - width * count - gap * (count - 1)) / 2
        if self.layoutDirection() == Qt.LayoutDirection.RightToLeft:
            left = max(0.0, left)
        accent, ink = QColor(themeColor()), QColor("#ffffff" if isDarkTheme() else "#1b1b1b")
        fill = QColor(accent)
        fill.setAlpha(46 if isDarkTheme() else 30)
        muted = QColor(ink)
        muted.setAlpha(170)
        for i in range(count):
            box = QRectF(left + i * (width + gap), 0, width, self.height())
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(fill)
            p.drawRoundedRect(box, 10, 10)
            value = "–" if not self.parts else str(self.parts[i]) if i == 0 else f"{self.parts[i]:02d}"
            size = 38 if len(value) < 5 else 26
            p.setFont(getFont(size))
            p.setPen(ink)
            p.drawText(QRectF(box.x(), 4, width, 58), int(Qt.AlignmentFlag.AlignCenter), value)
            p.setFont(getFont(12))
            p.setPen(muted)
            p.drawText(QRectF(box.x(), 62, width, 22), int(Qt.AlignmentFlag.AlignCenter), self.t(CLOCK_KEYS[i]))


class Way(QWidget):
    """How much of the way from the last goal to the next one is done."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.share, self.left, self.middle, self.right = 0.0, "", "", ""
        self.setFixedHeight(40)

    def set(self, share: float, left: str, middle: str, right: str) -> None:
        share = max(0.0, min(1.0, share))
        if (round(share, 5), left, right) != (round(self.share, 5), self.left, self.right):
            self.share, self.left, self.middle, self.right = share, left, middle, right
            self.update()

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        ink = QColor("#ffffff" if isDarkTheme() else "#1b1b1b")
        track = QColor(ink)
        track.setAlpha(36)
        bar = QRectF(0, 0, self.width(), 14)
        path = QPainterPath()
        path.addRoundedRect(bar, 7, 7)
        p.fillPath(path, track)
        accent = QColor(themeColor())
        grad = QLinearGradient(0, 0, self.width(), 0)
        grad.setColorAt(0, accent.darker(125))
        grad.setColorAt(1, accent.lighter(125))
        p.setClipPath(path)
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        done = self.width() * self.share
        p.fillRect(QRectF(self.width() - done if rtl else 0, 0, done, 14), grad)
        p.setClipping(False)
        ink.setAlpha(190)
        p.setPen(ink)
        p.setFont(getFont(12))
        row = QRectF(0, 18, self.width(), 20)
        ends = (Qt.AlignmentFlag.AlignRight, Qt.AlignmentFlag.AlignLeft) if rtl else (
            Qt.AlignmentFlag.AlignLeft, Qt.AlignmentFlag.AlignRight)
        middle = Qt.AlignmentFlag.AlignVCenter
        p.drawText(row, int(ends[0] | middle), self.left)
        p.drawText(row, int(Qt.AlignmentFlag.AlignCenter), self.middle)
        p.drawText(row, int(ends[1] | middle), self.right)


class Tile(QWidget):
    """One place or the title: a small heading, a big value, small print."""

    def __init__(self, heading: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 8, 14, 8)
        lay.setSpacing(1)
        self.heading, self.value = CaptionLabel(heading, self), SubtitleLabel("–", self)
        self.sub = CaptionLabel("", self)
        for label in (self.heading, self.sub):
            label.setTextColor(*GREY)
        for label in (self.value, self.sub):
            label.setWordWrap(True)
        for label in (self.heading, self.value, self.sub):
            lay.addWidget(label)
        lay.addStretch(1)

    def set(self, value: str, sub: str = "") -> None:
        self.value.setText(value)
        self.sub.setText(sub)
        self.sub.setVisible(bool(sub))

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        fill = QColor("#ffffff" if isDarkTheme() else "#000000")
        fill.setAlpha(13)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(fill)
        p.drawRoundedRect(QRectF(self.rect()), 8, 8)
        p.setBrush(QColor(themeColor()))
        x = self.width() - 4 if self.layoutDirection() == Qt.LayoutDirection.RightToLeft else 0
        p.drawRoundedRect(QRectF(x, 8, 4, self.height() - 16), 2, 2)


class RankCard(SimpleCardWidget):
    """The headline of the statistics page. Reads once a minute, counts every second."""

    def __init__(self, win, parent=None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        t = self.t
        self.german = decimal_comma(t.language)
        self.locale_ = QLocale(t.language.replace("-", "_"))
        self.report: Optional[rh.Report] = None
        self._read_at = 0.0
        self._running = 0
        self._loading = False
        self._asking = False
        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 14, 20, 16)
        lay.setSpacing(10)

        top = QHBoxLayout()
        top.addWidget(StrongBodyLabel(t("rk_title"), self))
        top.addStretch(1)
        self.ask_btn = PushButton(FIF.SYNC, mnemonic_safe(plain(t("rk_ladder_btn"))), self)
        self.ask_btn.clicked.connect(lambda _c=False: self.ask())
        self.gear = ToolButton(FIF.SETTING, self)
        self.gear.setToolTip(plain(t("tab_settings")))
        self.gear.clicked.connect(lambda _c=False: win.open_settings("rank"))
        top.addWidget(self.ask_btn)
        top.addWidget(self.gear)
        lay.addLayout(top)

        middle = QHBoxLayout()
        middle.setSpacing(24)
        numbers = QVBoxLayout()
        numbers.setSpacing(0)
        total_head = CaptionLabel(t("rk_total"), self)
        total_head.setTextColor(*GREY)
        self.total = TitleLabel("–", self)
        numbers.addWidget(total_head)
        numbers.addWidget(self.total)
        numbers.addStretch(1)
        middle.addLayout(numbers, 0)
        right = QVBoxLayout()
        right.setSpacing(4)
        self.until = StrongBodyLabel("", self)
        self.until.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.clock = Clock(t, self)
        right.addWidget(self.until)
        right.addWidget(self.clock)
        middle.addLayout(right, 1)
        lay.addLayout(middle)
        self.way = Way(self)
        lay.addWidget(self.way)

        self.pace = self._note(lay)
        self.limit = self._note(lay)
        tiles = QHBoxLayout()
        tiles.setSpacing(10)
        self.tiles = {key: Tile(t("rk_" + key), self) for key in ("rank", "country", "region", "world")}
        for tile in self.tiles.values():
            tiles.addWidget(tile, 1)
        lay.addLayout(tiles)
        self.ladder = self._note(lay)

        self.goals = QGridLayout()
        self.goals.setHorizontalSpacing(18)
        self.goals.setVerticalSpacing(5)
        self.goals.setColumnStretch(0, 1)
        lay.addLayout(self.goals)
        self._rows: list[list[Any]] = []

        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.tick)

    def _note(self, lay) -> CaptionLabel:
        label = CaptionLabel("", self)
        label.setWordWrap(True)
        label.hide()
        lay.addWidget(label)
        return label

    @staticmethod
    def _say(label, text: str) -> None:
        if label.text() != text:
            label.setText(text)
        label.setVisible(bool(text))

    def hours(self, value: float, digits: Optional[int] = None) -> str:
        if digits is None:
            return stats_dashboard.hours_text(value, self.german)
        text = f"{value:,.{digits}f}"
        return (text.translate(str.maketrans(",.", ".,")) if self.german else text) + " h"

    def goal_name(self, goal: rh.Goal) -> str:
        name = f"#{goal.place} {goal.name}" if goal.place else goal.name
        return f"{name} ({self.hours(goal.hours)})" if name else self.hours(goal.hours)

    # -- reading ---------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.timer.start()
        self.refresh()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.timer.stop()

    def refresh(self) -> None:
        if self._loading:
            return
        self._loading = True
        engine = self.win.live.engine
        in_background(self, lambda: (time.monotonic(), engine.rank_running(), engine.rank_report()), self._read)

    def _read(self, res) -> None:
        self._loading = False
        if isinstance(res, Exception):
            self.win.log.logger.warn("rank", f"rank hunter: {res.__class__.__name__}: {res}")
            return
        self._read_at, self._running, report = res
        if report is not None:
            self.show_report(report)

    def ask(self) -> None:
        s = self.win.settings
        if not s.rank_ladder or not s.ladder_key.strip():
            self.win.open_settings("rank")
            return
        if self.win.live.engine.ask_ladder():
            self._asking = True
            self.ask_btn.setEnabled(False)

    # -- showing ---------------------------------------------------------------------------
    def tick(self) -> None:
        asking = self.win.live.engine.rank.busy
        if self._asking and not asking or time.monotonic() - self._read_at >= REFRESH_SECONDS:
            self.refresh()
        self._asking = asking
        if self.report is not None:
            self._count(time.monotonic() - self._read_at)

    def _count(self, seconds: float) -> None:
        r, total = self.report, live_total(self.report, self._running, seconds)
        self.total.setText(self.hours(total, 2 if self._running else 0))
        step, shown = r.next, CLOCK_PARTS[self.win.settings.rank_clock]
        if step is None:
            return
        self.clock.set_seconds(r.seconds_to(step.goal, total), shown)
        span = step.goal.hours - r.reached
        share = max(0.0, min(1.0, (total - r.reached) / span)) if span > 0 else 1.0
        percent = f"{int(share * 1000) / 10:.1f} %"
        self.way.set(share, self.hours(r.reached), percent.replace(".", ",") if self.german else percent,
                     self.hours(step.goal.hours))
        if total >= step.goal.hours:
            self.refresh()

    def show_report(self, r: rh.Report) -> None:
        self.report = r
        t, s = self.t, self.win.settings
        step = r.next
        self.until.setText(t("rk_until", goal=self.goal_name(step.goal)) if step else t("rk_all_reached"))
        self.clock.setVisible(step is not None)
        self.way.setVisible(step is not None)
        self._count(time.monotonic() - self._read_at)

        source = t("rk_src_" + r.pace.source, span=format_eta_duration(t, r.pace.span_hours * 3600),
                   n=round(r.pace.per_day / 24))
        self._say(self.pace, " ".join((t("rk_now", n=self._running) if self._running else t("rk_still"),
                                       t("rk_pace", hours=self.hours(r.pace.per_day), source=source))))
        first = next((x for x in r.steps if x.beyond), None)
        text = ""
        if first is not None and r.limit is not None:
            text = t("rk_limit", hours=self.hours(r.limit))
            if r.target > 0:
                text += " " + t("rk_limit_target", goal=self.goal_name(first.goal), target=self.hours(r.target))
        self.limit.setTextColor("#9a6200", "#ffb84d")
        self._say(self.limit, text)
        self._show_places(r, s)
        self._show_goals(r)

    def _show_places(self, r: rh.Report, s) -> None:
        t = self.t
        n = rh.title_of(r.total)
        self.tiles["rank"].setVisible(s.rank_titles)
        self.tiles["rank"].set(t(f"rk_title_{n}"), t("rk_next_rank", hours=self.hours(rh.TITLES[n + 1]))
                               if n + 1 < len(rh.TITLES) else t("rk_top_rank"))
        ladder = r.ladder
        for key in ("country", "region", "world"):
            place = getattr(ladder, key) if ladder else 0
            self.tiles[key].setVisible(place > 0)
            self.tiles[key].set("#" + self.locale_.toString(place))
        if ladder and ladder.code:
            self.tiles["country"].heading.setText(f"{t('rk_country')} ({ladder.code})")
        keeper = self.win.live.engine.rank
        self.ask_btn.setEnabled(not keeper.busy)
        self.ask_btn.setVisible(s.rank_ladder and bool(s.ladder_key.strip()))
        if not s.rank_ladder:
            text = t("rk_ladder_off") if rh.LADDER_READY else ""
        elif not s.ladder_key.strip():
            text = t("rk_ladder_no_key")
        elif keeper.error:
            text = t("rk_err_" + keeper.error)
        elif ladder:
            when = self.locale_.toString(_dt.datetime.fromtimestamp(ladder.at), QLocale.FormatType.ShortFormat)
            text = t("rk_ladder_state", when=when, hours=self.hours(ladder.hours))
        else:
            text = ""
        self._say(self.ladder, text)

    def _date(self, days: float) -> str:
        if days > FAR_DAYS:
            return "–"
        return self.locale_.toString(QDate.currentDate().addDays(round(days)), QLocale.FormatType.ShortFormat)

    def _show_goals(self, r: rh.Report) -> None:
        t = self.t
        rows = [tuple(t("rk_col_" + key) for key in ("goal", "missing", "time", "date"))] if r.steps else []
        for step in r.steps:
            never = step.days is None
            rows.append((("⚠ " if step.beyond else "") + self.goal_name(step.goal), self.hours(step.missing),
                         t("rk_never") if never else format_eta_duration(t, step.days * 86400),
                         "–" if never else self._date(step.days)))
        while len(self._rows) < len(rows):
            line = [CaptionLabel("", self) for _ in range(4)]
            for col, label in enumerate(line):
                if not self._rows:
                    label.setTextColor(*GREY)
                self.goals.addWidget(label, len(self._rows), col, Qt.AlignmentFlag.AlignRight if col
                                     else Qt.AlignmentFlag.AlignLeft)
            self._rows.append(line)
        for i, line in enumerate(self._rows):
            for col, label in enumerate(line):
                label.setVisible(i < len(rows))
                if i < len(rows):
                    label.setText(rows[i][col])
