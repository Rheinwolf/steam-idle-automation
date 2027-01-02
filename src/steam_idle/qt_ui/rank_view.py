"""The rank hunter on the statistics page: countdown, places, goals. Rules: :mod:`steam_idle.rank_hunter`."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import time
from typing import Any, Callable, Optional

from PySide6.QtCore import QDate, QEvent, QLocale, QRectF, Qt, QTimer, QUrl
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath
from PySide6.QtWidgets import QBoxLayout, QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, FluentIcon as FIF, HyperlinkLabel, PushButton, SegmentedWidget, SimpleCardWidget,
                                StrongBodyLabel, SubtitleLabel, TitleLabel, ToolButton, getFont, isDarkTheme, themeColor)

from .. import rank_hunter as rh
from ..rank_engine import Views, asking as rank_asking
from ..rank_words import Board, CLOCK_PARTS, REFRESH_SECONDS, Words, live_total
from . import font_use
from .ach_table import AchTable
from .chase_dialog import open_chase
from .ladder_dialog import open_ladder
from .common import add_tabs, in_background, locale_of, mnemonic_safe, plain

GREY = ("#606060", "#a5a5a5")


class Countdown(QWidget):
    """A small heading and the time that is left, written like the total."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        self.head, self.time = CaptionLabel("", self), TitleLabel("", self)
        self.head.setTextColor(*GREY)
        for label in (self.head, self.time):
            label.setMinimumWidth(1)        # the card decides whether both fit next to each other
            lay.addWidget(label, 0, Qt.AlignmentFlag.AlignRight)
        lay.addStretch(1)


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


class RankBoard(QWidget):
    """Places and goals in one list. Every other line is shaded, the one under the mouse a little more."""

    LINE = 28

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.grid = QGridLayout(self)
        self.grid.setContentsMargins(12, 0, 12, 0)
        self.grid.setHorizontalSpacing(24)
        self.grid.setVerticalSpacing(0)
        self.lines: list[list[Any]] = []    # the labels, the heading first; column 0 is the warning sign
        self.shown, self.stripes, self.hover = Board(), "rows", -1
        self.hide()

    def show_board(self, board: Board, stripes: str, warning: str = "") -> None:
        texts = [("", *board.head), *(("\u26a0\ufe0e" if i in board.beyond else "", *line) for i, line in enumerate(board.lines))] if board.lines else []
        if texts and (not self.lines or len(self.lines[0]) != len(texts[0])):
            self._clear(len(texts[0]))
        while len(self.lines) < len(texts):
            self._add(len(texts[0]))
        for i, line in enumerate(self.lines):
            used = i < len(texts)
            self.grid.setRowMinimumHeight(i, self.LINE if used else 0)
            for col, label in enumerate(line):
                label.setVisible(used)
                if used and label.text() != texts[i][col]:
                    label.setText(texts[i][col])
            if used and i:
                line[0].setToolTip(warning if i - 1 in board.beyond else "")
                line[1 + board.hours].setFont(getFont(13, QFont.Weight.DemiBold if i - 1 in board.goals else QFont.Weight.Normal))
        self.grid.setColumnMinimumWidth(0, 14 if board.beyond else 0)
        self.shown, self.stripes = board, stripes
        self.setVisible(bool(texts))
        self.update()

    def _clear(self, columns: int) -> None:
        for label in (label for line in self.lines for label in line):
            self.grid.removeWidget(label)
            label.hide()
            label.deleteLater()
        self.lines = []
        for col in range(max(columns, self.grid.columnCount())):
            self.grid.setColumnStretch(col, 1 if 0 < col < columns else 0)

    def _add(self, columns: int) -> None:
        row, line = len(self.lines), []
        for col in range(columns):
            label = CaptionLabel("", self) if not row else BodyLabel("", self)
            if not row:
                label.setTextColor(*GREY)
            else:
                label.setFont(getFont(13))
                if not col:
                    label.setTextColor("#9a6200", "#ffb84d")
            self.grid.addWidget(label, row, col, (Qt.AlignmentFlag.AlignLeft if col < 2 and columns > 5 or not col else Qt.AlignmentFlag.AlignRight)
                                | Qt.AlignmentFlag.AlignVCenter)
            line.append(label)
        self.lines.append(line)

    def event(self, e) -> bool:
        if e.type() in (QEvent.Type.HoverMove, QEvent.Type.HoverEnter, QEvent.Type.HoverLeave):
            y = e.position().y()
            at = -1 if e.type() == QEvent.Type.HoverLeave else next(
                (i for i in range(1, len(self.shown.lines) + 1) if self.grid.cellRect(i, 0).top() <= y <= self.grid.cellRect(i, 0).bottom()), -1)
            if at != self.hover:
                self.hover = at
                self.update()
        return super().event(e)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)

        def shade(rect: QRectF, alpha: int) -> None:
            ink = QColor("#ffffff" if isDarkTheme() else "#000000")
            ink.setAlpha(alpha)
            p.setBrush(ink)
            p.drawRoundedRect(rect, 5, 5)

        def line(i: int) -> QRectF:
            cell = self.grid.cellRect(i, 0)
            return QRectF(0, cell.top(), self.width(), cell.height())

        count = len(self.shown.lines)
        if self.stripes in ("columns", "both") and count:
            top, bottom, gap = line(0).top(), line(count).bottom(), self.grid.horizontalSpacing() / 2
            for col in range(1, len(self.shown.head) + 1, 2):
                cell = self.grid.cellRect(0, col)
                shade(QRectF(cell.left() - gap, top, cell.width() + 2 * gap, bottom - top), 10)
        for i in range(1, count + 1):
            if i == self.hover:
                shade(line(i), 34)
            elif i % 2 and self.stripes in ("rows", "both"):
                shade(line(i), 15)


class RankCard(SimpleCardWidget):
    """The headline of the statistics page. Reads once a minute, counts every second."""

    def __init__(self, win, parent=None, on_total: Callable[[float], None] = lambda _total: None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        t = self.t
        self.words, self.on_total = Words(t), on_total
        self.hours = self.words.hours
        self.locale_ = locale_of(t.language)
        self.views: Optional[Views] = None
        self.report: Optional[rh.Report] = None     # of the chosen view
        self._read_at = 0.0
        self._running = 0
        self._loading = self._stale = False
        self._asking = False
        self._requests = 0          # sent to it in the last hour
        self._fresh_at = 0.0        # when Steam Ladder reads the profile again
        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 14, 20, 16)
        lay.setSpacing(10)

        top = QHBoxLayout()
        top.addWidget(StrongBodyLabel(t("rk_title"), self))
        top.addSpacing(12)
        self.pick = SegmentedWidget(self)
        add_tabs(self.pick, ((name, plain(t("rank_view_" + name))) for name in rh.VIEWS), self.choose)
        self.pick.setCurrentItem(win.settings.rank_view)
        top.addWidget(self.pick)
        top.addStretch(1)
        self.gear = ToolButton(FIF.SETTING, self)
        self.gear.setToolTip(plain(t("tab_settings")))
        self.gear.clicked.connect(lambda _c=False: win.open_settings("rank"))
        top.addWidget(self.gear)
        lay.addLayout(top)

        middle = QHBoxLayout()
        middle.setSpacing(24)
        numbers = QVBoxLayout()
        numbers.setSpacing(0)
        self.head = CaptionLabel(t("rk_total"), self)
        self.head.setTextColor(*GREY)
        self.total = TitleLabel("–", self)
        numbers.addWidget(self.head)
        self.fine = StrongBodyLabel("", self)       # everything below a second, from the fourth decimal on
        font_use.digits(self.fine)
        self.fine.setTextColor("#0b7a3b", "#3ddc84")
        self.fine.hide()
        numbers.addWidget(self.total)
        self.days = CaptionLabel("", self)          # the same total in days
        self.days.setTextColor(*GREY)
        small = QHBoxLayout()
        small.setSpacing(14)
        small.addWidget(self.fine)
        small.addWidget(self.days)
        small.addStretch(1)
        numbers.addLayout(small)
        numbers.addStretch(1)
        middle.addLayout(numbers, 0)
        self.near, self.far = Countdown(self), Countdown(self)
        self.until, self.clock = self.near.head, self.near.time
        self.downs = QBoxLayout(QBoxLayout.Direction.LeftToRight)
        self.downs.setSpacing(0)
        self.downs.addWidget(self.near, 1)
        self.downs.addWidget(self.far, 1)
        middle.addLayout(self.downs, 1)
        lay.addLayout(middle)
        self.way = Way(self)
        lay.addWidget(self.way)

        self.table = AchTable(self)
        lay.addWidget(self.table)
        self.no_prices = self._note(lay)
        self.pace = self._note(lay)
        self.limit = self._note(lay)
        tiles = QHBoxLayout()
        tiles.setSpacing(10)
        self.tiles = {key: Tile(t("rk_" + key), self) for key in ("rank", "country", "region", "world")}
        for tile in self.tiles.values():
            tiles.addWidget(tile, 1)
        lay.addLayout(tiles)
        self.ladder = self._note(lay)
        self.link = HyperlinkLabel(QUrl(rh.LADDER_SITE), "steamladder.com", self)    # a condition of their API
        again = QHBoxLayout()
        again.setSpacing(12)
        self.ask_btn = PushButton(FIF.SYNC, mnemonic_safe(plain(t("rk_ladder_btn"))), self)     # right where its numbers are (v3.0.0)
        self.ask_btn.clicked.connect(lambda _c=False: self.ask())
        self.load_btn = PushButton(FIF.DOWNLOAD, mnemonic_safe(plain(t("rk_ladder_load"))), self)   # the numbers as they are there (v4.0.7)
        self.load_btn.clicked.connect(lambda _c=False: self.ask(only_load=True))
        self.all_btn = PushButton(FIF.PEOPLE, mnemonic_safe(plain(t("rk_all_title"))), self)
        self.all_btn.clicked.connect(lambda _c=False: open_ladder(win))
        self.again = CaptionLabel("", self)
        self.again.setTextColor(*GREY)
        self.again.setWordWrap(True)
        again.addWidget(self.load_btn)
        again.addWidget(self.ask_btn)
        again.addWidget(self.all_btn)
        again.addWidget(self.link)
        again.addWidget(self.again, 1)
        lay.addLayout(again)

        self.area_pick = SegmentedWidget(self)      # country, region or world; all three are there already (v3.0.0)
        add_tabs(self.area_pick, ((name, plain(t("rk_" + name))) for name in rh.AREAS), self.choose_area)
        around = QHBoxLayout()
        around.addWidget(self.area_pick)
        around.addStretch(1)
        lay.addLayout(around)
        self.board = RankBoard(self)
        lay.addWidget(self.board)
        self.places_note = self._note(lay)
        self.chase_btn = PushButton(FIF.SPEED_HIGH, mnemonic_safe(plain(t("chase_title"))), self)     # the ranking of one game (v3.0.8)
        self.chase_btn.clicked.connect(lambda _c=False: open_chase(win))
        lay.addWidget(self.chase_btn, 0, Qt.AlignmentFlag.AlignLeading)

        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.tick)
        self.fast = QTimer(self)                    # only for the split total, only while something runs
        self.fast.timeout.connect(self._count_total)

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

    # -- reading ---------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.timer.start()
        self.refresh()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.timer.stop()
        self.fast.stop()

    def refresh(self) -> None:
        if self._loading:
            return
        self._loading = True
        engine = self.win.live.engine
        in_background(self, lambda: (time.monotonic(), engine.rank_views(), rank_asking(engine.rank, engine.settings)), self._read)

    def _read(self, res) -> None:
        self._loading = False
        if isinstance(res, Exception):
            self.win.log.logger.warn("rank", f"rank hunter: {res.__class__.__name__}: {res}")
            return
        self._read_at, views, now = res
        self._fresh_at, self._requests = (now.fresh_at, now.requests) if now else (0.0, 0)
        if views is not None:
            self.show_views(views)
        if self._stale:
            self._stale = False
            self.refresh()

    def choose(self, name: str) -> None:
        """Headline, countdown and goals of the whole library or of a part of it."""
        if name != self.win.settings.rank_view:
            self.win.set_option("rank_view", name)
        if self.views is not None:
            self.show_views(self.views)

    def choose_area(self, name: str) -> None:
        """The next places and the named players of another area, without a new question to Steam Ladder."""
        if name != self.win.settings.rank_ladder_area:
            self.win.set_option("rank_ladder_area", name)
            self._stale = self._loading     # what is being read right now is still about the old one
            self.refresh()

    def ask(self, only_load: bool = False) -> None:
        """``only_load``: take the numbers as they are, without having the profile read again."""
        s = self.win.settings
        if not s.rank_ladder or not s.ladder_key.strip():
            self.win.open_settings("rank")
            return
        if self.win.live.engine.ask_ladder(only_load):
            self._asking = True
            self._show_asking()

    def _show_asking(self) -> None:
        """The button and what stands next to it."""
        keeper = self.win.live.engine.rank
        for button in (self.load_btn, self.ask_btn):
            button.setEnabled(keeper.can_ask())
        text = self.t("rk_ladder_asking") if keeper.busy else self.words.ladder_again(keeper.wait(), self._fresh_at, time.time(), self._clock_time)
        limit = self.words.ladder_limit(self._requests)
        self.again.setText(f"{text}\n{limit}".strip() if self.load_btn.isVisibleTo(self) else "")

    def _clock_time(self, at: float) -> str:
        return self.locale_.toString(_dt.datetime.fromtimestamp(at).time(), QLocale.FormatType.ShortFormat)

    # -- showing ---------------------------------------------------------------------------
    def tick(self) -> None:
        asking = self.win.live.engine.rank.busy
        if self._asking and not asking or time.monotonic() - self._read_at >= REFRESH_SECONDS:
            self.refresh()
        self._asking = asking
        self._show_asking()
        self.recount()

    def recount(self) -> None:
        if self.report is not None:
            self._count(time.monotonic() - self._read_at)

    def _count(self, seconds: float) -> None:
        r, total = self.report, live_total(self.report, self._running, seconds)
        opts = rh.options_from(self.win.settings)
        self.words.decimals, self.words.split = opts["rank_decimals"], opts["rank_split"]
        self._count_total(seconds)
        if self.fine.text() and self._running and self.isVisible():
            self.fast.start(1000 // opts["rank_live_rate"])
        else:
            self.fast.stop()
        if self.views is not None:
            self.on_total(live_total(self.views.all.report, self.views.all.running, seconds))
            if self.win.settings.rank_table:
                self.table.show_table(self.words.table(self.views, seconds))
        step, shown = r.next, CLOCK_PARTS[self.win.settings.rank_clock]
        far = self.words.far(r, total, opts["rank_far_goal"])
        self.far.setVisible(far is not None)
        if far:
            self.far.head.setText(far[0])
            self._left(self.far, r.seconds_to(far[1], total), shown)
        self._arrange()
        if step is None:
            return
        self._left(self.near, r.seconds_to(step.goal, total), shown)
        self._arrange()
        self.way.set(*self.words.way(r, total))
        if total >= step.goal.hours:
            self.refresh()

    def _left(self, down: Countdown, seconds: Optional[float], shown: int) -> None:
        down.time.setText("–" if seconds is None else self.words.clock(seconds, shown))

    def _arrange(self) -> None:
        """Both countdowns next to each other, or below each other where the window is too narrow."""
        numbers = max(self.total.sizeHint().width(), self.fine.sizeHint().width() * bool(self.fine.text()) + self.days.sizeHint().width() + 14)
        wide = max(max(d.head.sizeHint().width(), d.time.sizeHint().width()) for d in (self.near, self.far))
        way = QBoxLayout.Direction.LeftToRight if self.width() - 40 >= numbers + 24 + 2 * (wide + 28) else QBoxLayout.Direction.TopToBottom
        if self.downs.direction() != way:
            self.downs.setDirection(way)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._arrange()

    def _count_total(self, seconds: Optional[float] = None) -> None:
        seconds = time.monotonic() - self._read_at if seconds is None else seconds
        big, small = self.words.total(self.report, self._running, seconds)
        self.total.setText(big)
        self._say(self.days, self.words.days(self.report, self._running, seconds, self.win.settings.rank_days))
        self._say(self.fine, small)

    def show_views(self, views: Views) -> None:
        name = self.win.settings.rank_view
        self.views, shown = views, views.pick(name)
        self._running = shown.running
        if self.pick.currentRouteKey() != name:
            self.pick.setCurrentItem(name)
        self.table.setVisible(self.win.settings.rank_table)
        missing = name != "all" and getattr(views, name) is None
        noted = missing and name == "known" and self.win.settings.rank_table     # the table says it already
        self._say(self.no_prices, self.t({"paid": "rk_no_prices", "known": "rk_not_checked"}[name]) if missing and not noted else "")
        self.head.setText(self.t("rk_total" if missing or name == "all" else "rank_view_" + name))
        self.show_report(shown.report)

    def _when(self, at: float) -> str:
        return self.locale_.toString(_dt.datetime.fromtimestamp(at), QLocale.FormatType.ShortFormat)

    def show_report(self, r: rh.Report) -> None:
        self.report = r
        self.until.setText(self.words.until(r))
        self.clock.setVisible(r.next is not None)
        self.way.setVisible(r.next is not None)
        self._count(time.monotonic() - self._read_at)
        self._say(self.pace, self.words.pace(r, self._running))
        self.limit.setTextColor("#9a6200", "#ffb84d")
        self._say(self.limit, self.words.limit(r))
        self._show_places(r, self.win.settings)
        self.board.show_board(self.words.list(r, self._date), self.win.settings.rank_stripes, self.words.limit(r))

    def _show_places(self, r: rh.Report, s) -> None:
        t = self.t
        self.tiles["rank"].setVisible(s.rank_titles)
        self.tiles["rank"].set(*self.words.rank(r.total))
        ladder = r.ladder
        for key in ("country", "region", "world"):
            place = getattr(ladder, key) if ladder else 0
            self.tiles[key].setVisible(place > 0)
            self.tiles[key].set("#" + self.locale_.toString(place), self.words.gain(r.places.gains.get(key) if r.places else None, self._day))
        if ladder and ladder.code:
            self.tiles["country"].heading.setText(f"{t('rk_country')} ({ladder.code})")
        self.link.setVisible(s.rank_ladder or ladder is not None)
        ready = s.rank_ladder and bool(s.ladder_key.strip())
        self.load_btn.setVisible(ready)
        self.ask_btn.setVisible(ready and rh.may_refresh(rh.options_from(s)))      # not for patrons: Steam Ladder does it by itself
        self.all_btn.setVisible(ladder is not None and any(ladder.of(area).players for area in rh.AREAS))
        self._show_asking()
        self._say(self.ladder, self.words.ladder(s, self.win.live.engine.rank.error, ladder, self._when))
        self.area_pick.setVisible(bool(r.places and r.places.spots) and len(r.areas) > 1)
        if r.places:
            for name in rh.AREAS:
                self.area_pick.widget(name).setVisible(name in r.areas)
            self.area_pick.setCurrentItem(r.places.area)
        self._say(self.places_note, self.words.places_note(r.places, ladder, self._day))

    def _day(self, at: float) -> str:
        day = _dt.datetime.fromtimestamp(at)
        return self.locale_.toString(QDate(day.year, day.month, day.day), QLocale.FormatType.ShortFormat)

    def _date(self, days: int) -> str:
        return self.locale_.toString(QDate.currentDate().addDays(days), QLocale.FormatType.ShortFormat)
