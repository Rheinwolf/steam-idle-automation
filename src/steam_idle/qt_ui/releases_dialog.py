"""The release calendar of the wishlist (v5.1.9): a month at a glance, and the same games as a list."""
from __future__ import annotations

import contextlib
import datetime as dt
import io
import time
import webbrowser
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QLocale, QPoint, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QFileDialog, QStackedWidget, QToolTip, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, FluentIcon as FIF, PushButton, RoundMenu, SegmentedWidget,
                                StrongBodyLabel, ToolButton, getFont, isDarkTheme, themeColor)

from .. import release_calendar as rc
from .common import add_tabs, mnemonic_safe, plain, tell
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show

FIRST_YEAR, LAST_YEAR = 2003, 2200


def month_of(day: dt.date, step: int = 0) -> dt.date:
    """The first of the month ``step`` months away."""
    count = max(FIRST_YEAR * 12, min(LAST_YEAR * 12 + 11, day.year * 12 + day.month - 1 + step))
    return dt.date(count // 12, count % 12 + 1, 1)


class Words:
    """Dates as people write them in the language of the program."""

    def __init__(self, t) -> None:
        self.t, self.language = t, t.language
        self.locale = QLocale(t.language.replace("-", "_"))

    def month(self, day: dt.date) -> str:
        """``January 2027``"""
        if self.language in ("ja", "zh-CN", "zh-TW"):
            return f"{day.year}年{day.month}月"
        if self.language == "ko":
            return f"{day.year}년 {day.month}월"
        name = self.locale.standaloneMonthName(day.month)
        return f"{name[:1].upper()}{name[1:]} {day.year}"

    def date(self, e: rc.Entry) -> str:
        day = e.day
        if day is None:
            return self.t("cal_open")
        if e.precision == rc.DAY:
            return self.locale.toString(day, QLocale.FormatType.ShortFormat) if e.stamp else ""
        return self.month(day) if e.precision == rc.MONTH else rc.date_text(e)

    def countdown(self, r: rc.Row) -> str:
        if r.out:
            return self.t("cal_out")
        if r.days is None:
            return ""
        if r.days < 0:
            return self.t("cal_late")
        return {0: self.t("cal_today").lower(), 1: self.t("cal_tomorrow")}.get(r.days) or self.t("cal_in_days", n=r.days)

    def state(self, r: rc.Row) -> str:
        return " · ".join(self.t(key) for key, on in (("cal_state_early", r.entry.early), ("cal_muted", r.muted)) if on)

    def about(self, r: rc.Row) -> str:
        """Everything about one game in one line."""
        return " · ".join(x for x in (r.entry.name, self.date(r.entry), self.countdown(r), self.state(r)) if x)


def colour(r: rc.Row) -> str:
    if r.muted:
        return GREY
    if r.out:
        return GREEN
    return AMBER if r.days is not None and r.days <= 1 else ""


def week_start(choice: str) -> int:
    """0 = Monday … 6 = Sunday."""
    if choice == "auto":
        return QLocale.system().firstDayOfWeek().value - 1
    return 6 if choice == "sunday" else 0


def status_text(t, desk) -> str:
    view = desk.view
    if view.running:
        return t("cal_looking")
    lines = [t("cal_sum", n=view.coming, dated=view.dated) + " · "
             + t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(view.good)))] if view.good else []
    if view.error:
        lines.append(t(rc.ERRORS[view.error]))
    return "\n".join(lines) or t("cal_never")


class MonthGrid(QWidget):
    """The weeks of one month. A plain painter, because 42 cells full of labels would be slow."""
    picked = Signal(list, QPoint)       # rows under the mouse, where on the screen
    turned = Signal(int)                # months forward or back
    HEAD, TOP, LINE = 24, 22, 28

    def __init__(self, words: Words, pictures: Any, parent=None) -> None:
        super().__init__(parent)
        self.words, self.pictures = words, pictures
        self.month, self.start = month_of(dt.date.today()), 0
        self.weeks = len(self.dates()) // 7
        self.days: dict[dt.date, list[rc.Row]] = {}
        self._spots: list[tuple[QRectF, list[rc.Row]]] = []
        self._turn = 0
        self.setMinimumHeight(300)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

    def show_month(self, month: dt.date, rows: Iterable[rc.Row], start: int) -> None:
        self.month, self.start, self.days = month, start, {}
        self.weeks = len(self.dates()) // 7
        for r in rows:
            if r.entry.precision == rc.DAY and r.entry.day is not None:
                self.days.setdefault(r.entry.day, []).append(r)
        shown = [r for day in self.dates() for r in self.days.get(day, ())]
        self.setAccessibleName(self.words.month(month) + ". " + ". ".join(map(self.words.about, shown)))
        self.pictures.want([r.entry.appid for r in shown])
        self.update()

    def dates(self) -> list[dt.date]:
        first = self.month - dt.timedelta(days=(self.month.weekday() - self.start) % 7)
        shown = (month_of(self.month, 1) - first).days
        return [first + dt.timedelta(days=i) for i in range(-(-shown // 7) * 7)]

    def cell(self, i: int) -> QRectF:
        w, h = self.width() / 7, (self.height() - self.HEAD) / max(1, self.weeks)
        column = 6 - i % 7 if self.layoutDirection() == Qt.LayoutDirection.RightToLeft else i % 7
        return QRectF(column * w, self.HEAD + i // 7 * h, w, h).adjusted(1.5, 1.5, -1.5, -1.5)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        dark, today = isDarkTheme(), dt.date.today()
        ink = QColor(255, 255, 255) if dark else QColor(20, 20, 20)
        faint = QColor(ink)
        faint.setAlpha(120)
        self._spots = []
        p.setFont(getFont(12))
        p.setPen(faint)
        dates = self.dates()
        for i in range(7):
            cell = self.cell(i)
            name = self.words.locale.standaloneDayName(dates[i].isoweekday(), QLocale.FormatType.ShortFormat)
            p.drawText(QRectF(cell.x(), 0, cell.width(), self.HEAD), Qt.AlignmentFlag.AlignCenter, name)
        for i, day in enumerate(dates):
            self._paint_day(p, self.cell(i), day, today, ink, faint)
        p.end()

    def _paint_day(self, p: QPainter, cell: QRectF, day: dt.date, today: dt.date, ink: QColor, faint: QColor) -> None:
        inside, found = day.month == self.month.month, self.days.get(day, [])
        back = QColor(ink)
        back.setAlpha((26 if found else 12) if inside else 5)
        p.setBrush(back)
        p.setPen(QPen(themeColor(), 2) if day == today else Qt.PenStyle.NoPen)
        p.drawRoundedRect(cell, 6, 6)
        p.setFont(getFont(12))
        p.setPen(themeColor() if day == today else ink if inside else faint)
        p.drawText(cell.adjusted(8, 2, -8, 0), Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeading, str(day.day))
        if not found:
            return
        self._spots.append((cell, found))               # the free part of the cell stands for all of its games
        room = max(1, int((cell.height() - self.TOP) // self.LINE))
        few = found if len(found) <= room else found[:room - 1]
        for n, r in enumerate(few):
            line = QRectF(cell.x() + 5, cell.y() + self.TOP + n * self.LINE, cell.width() - 10, self.LINE - 3)
            self._paint_game(p, line, r, ink)
            self._spots.append((line, [r]))
        if len(few) < len(found):
            p.setPen(ink)
            p.drawText(QRectF(cell.x() + 8, cell.y() + self.TOP + len(few) * self.LINE, cell.width() - 16, self.LINE - 3),
                       Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeading, f"+{len(found) - len(few)}")

    def _paint_game(self, p: QPainter, line: QRectF, r: rc.Row, ink: QColor) -> None:
        tint = QColor(colour(r) or themeColor())
        fill = QColor(tint)
        fill.setAlpha(50)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(fill)
        p.drawRoundedRect(line, 4, 4)
        right = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        text, pix = line.adjusted(6, 0, -4, 0), self.pictures.get(r.entry.appid)
        if pix is not None and line.width() > 110:
            high = line.height() - 4
            wide = high * pix.width() / max(1, pix.height())
            left = line.right() - wide - 2 if right else line.x() + 2
            p.drawPixmap(QRectF(left, line.y() + 2, wide, high), pix, QRectF(pix.rect()))
            text = text.adjusted(0, 0, -wide, 0) if right else text.adjusted(wide, 0, 0, 0)
        else:
            p.setBrush(tint)
            p.drawRect(QRectF(line.right() - 3 if right else line.x(), line.y() + 3, 3, line.height() - 6))
        p.setFont(getFont(12))
        p.setPen(ink)
        p.drawText(text, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeading,
                   p.fontMetrics().elidedText(r.entry.name, Qt.TextElideMode.ElideRight, int(text.width())))

    def rows_at(self, pos) -> list[rc.Row]:
        return next((rows for spot, rows in reversed(self._spots) if spot.contains(pos)), [])

    def mouseMoveEvent(self, e) -> None:  # noqa: N802
        found = self.rows_at(e.position())
        self.setCursor(Qt.CursorShape.PointingHandCursor if found else Qt.CursorShape.ArrowCursor)
        if found:
            QToolTip.showText(e.globalPosition().toPoint(), "\n".join(map(self.words.about, found)), self)
        else:
            QToolTip.hideText()

    def mouseReleaseEvent(self, e) -> None:  # noqa: N802
        found = self.rows_at(e.position())
        if found and self.rect().contains(e.position().toPoint()):
            self.picked.emit(found, e.globalPosition().toPoint())

    def wheelEvent(self, e) -> None:  # noqa: N802
        self._turn += e.angleDelta().y()        # a touchpad sends many small steps
        notches = int(self._turn / 120)
        if notches:
            self._turn -= notches * 120
            self.turned.emit(-notches)
        e.accept()

    def keyPressEvent(self, e) -> None:  # noqa: N802
        step = {Qt.Key.Key_PageUp: -1, Qt.Key.Key_Left: -1, Qt.Key.Key_PageDown: 1, Qt.Key.Key_Right: 1}.get(e.key())
        if step is None:
            super().keyPressEvent(e)
        else:
            self.turned.emit(step)


def save_dates(win) -> None:
    """The exact days as a file for Google Calendar, Outlook or the phone."""
    t, rows = win.t, [r for r in win.live.engine.releases.view.rows if r.days is not None and not r.out]
    if not rows:
        tell(win, t("cal_nothing"), error=True)
        return
    name, _f = QFileDialog.getSaveFileName(win, plain(t("cal_export")), "steam-releases.ics", "iCalendar (*.ics)")
    if not name:
        return
    try:
        with open(name, "w", encoding="utf-8", newline="") as file:
            file.write(rc.to_ics(rows, t("cal_title"), time.time()))
    except OSError as exc:
        tell(win, str(exc), error=True)
        return
    tell(win, t("cal_saved", n=len(rows)))


class ReleasesDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "cal_title", "", 1120, 780)
        t, self.desk = self.t, win.live.engine.releases
        self.words = Words(t)
        self.month = month_of(dt.date.today())
        self.name = StrongBodyLabel("", self)
        self.name.setMinimumWidth(150)
        self.name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.today_btn = PushButton(mnemonic_safe(t("cal_today")), self)
        self.today_btn.clicked.connect(lambda _c=False: self.go(None))
        self.arrows = [self._arrow(FIF.LEFT_ARROW, -1), self._arrow(FIF.RIGHT_ARROW, 1)]
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, [(v, t("cal_view_" + v)) for v in rc.VIEWS], self.set_view)
        self.row(self.tabs, self.arrows[0], self.name, self.arrows[1], self.today_btn)

        self.stack = QStackedWidget(self)
        page = QWidget(self.stack)
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.grid = MonthGrid(self.words, win.pictures, page)
        self.grid.picked.connect(self._picked)
        self.grid.turned.connect(self.go)
        self.rough = CaptionLabel("", page)
        self.rough.setWordWrap(True)
        lay.addWidget(self.grid, 1)
        lay.addWidget(self.rough)
        self.stack.addWidget(page)
        self.table = self.list((
            Column(t("dlcs_col_game"), lambda r: r.entry.name, color=colour),
            Column(t("cal_col_when"), lambda r: self.words.date(r.entry), 150, key=self._when),
            Column(t("cal_col_days"), self.words.countdown, 150, key=self._when, color=colour),
            Column(t("gw_col_state"), self.words.state, 190)), lambda r: r.entry.appid, multi=True)
        self.table.show_pictures(win.pictures, 0, lambda r: r.entry.appid)
        self.table.activated.connect(lambda r: webbrowser.open(r.entry.url))
        self.table.menu.connect(lambda r, pos: self.game_menu(r).exec(pos))
        self.viewLayout.removeWidget(self.table)
        self.stack.addWidget(self.table)
        self.viewLayout.insertWidget(self.viewLayout.indexOf(self.status), self.stack, 1)

        self.look_btn = self.button("cal_look", lambda: win.live.post(self.desk.start), primary=True)
        self.button("cal_export", lambda: save_dates(win))
        self.button("tab_settings", self.open_options)
        win.live.releases.connect(self._news)
        win.pictures.changed.connect(self.grid.update)
        self.set_view(self.s.cal_view if self.s.cal_view in rc.VIEWS else "month")
        self.fill()

    def on_close(self) -> None:
        self.win.live.releases.disconnect(self._news)
        self.win.pictures.changed.disconnect(self.grid.update)

    def _arrow(self, icon, step: int) -> ToolButton:
        btn = ToolButton(icon, self)
        btn.clicked.connect(lambda _c=False: self.go(step))
        return btn

    @staticmethod
    def _when(r: rc.Row) -> tuple:
        return (r.entry.day or dt.date.max).toordinal(), rc.PRECISIONS.index(r.entry.precision)

    def _news(self, _none) -> None:
        self.fill()

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("releases")

    # -- what is shown -------------------------------------------------------------------------------
    def set_view(self, view: str) -> None:
        self.tabs.setCurrentItem(view)
        self.stack.setCurrentIndex(rc.VIEWS.index(view))
        for part in (*self.arrows, self.name, self.today_btn):
            part.setVisible(view == "month")

    def go(self, step: Optional[int]) -> None:
        """Turn the pages; ``None`` = back to today."""
        self.month = month_of(self.month, step) if step else month_of(dt.date.today())
        self.fill_month()

    def fill_month(self) -> None:
        rows = self.desk.view.rows
        self.name.setText(self.words.month(self.month))
        self.grid.show_month(self.month, rows, week_start(self.s.cal_week))
        self.rough.setText(self.rough_text(rows))
        self.rough.setVisible(bool(self.rough.text()))

    def rough_text(self, rows: Iterable[rc.Row], most: int = 12) -> str:
        """Games that may come out in this month, but Steam names no day."""
        last = month_of(self.month, 1) - dt.timedelta(days=1)
        groups: dict[tuple, list[str]] = {}
        for r in rows:
            e = r.entry
            if not r.out and e.precision in (rc.MONTH, rc.QUARTER, rc.YEAR) and e.first <= last and self.month <= e.day:
                groups.setdefault((rc.PRECISIONS.index(e.precision), self.words.date(e)), []).append(e.name)
        lines = []
        for (_n, when), names in sorted(groups.items()):
            text = ", ".join(names[:most])
            lines.append(self.t("cal_sometime", when=when, names=text) + (f" +{len(names) - most}" if len(names) > most else ""))
        return "\n".join(lines)

    def fill(self) -> None:
        view = self.desk.view
        self.table.set_rows(view.rows)
        self.fill_month()
        self.status.setText(status_text(self.t, self.desk))
        self.look_btn.setEnabled(not view.running)

    # -- one game --------------------------------------------------------------------------------------
    def _action(self, menu: RoundMenu, icon, text: str, fn: Callable[[], Any]) -> None:
        action = Action(icon, mnemonic_safe(text), menu)
        action.triggered.connect(lambda *_a: fn())
        menu.addAction(action)

    def _fill_menu(self, menu: RoundMenu, r: rc.Row) -> None:
        self._action(menu, FIF.GLOBE, plain(self.t("free_ctx_open_steam")), lambda: webbrowser.open(r.entry.url))
        self._action(menu, FIF.RINGER, self.t("cal_unmute" if r.muted else "cal_mute"),
                     lambda: self.win.live.post(lambda: self.desk.mute([r.entry.appid], not r.muted)))

    def game_menu(self, r: rc.Row) -> RoundMenu:
        menu = RoundMenu(parent=self)
        self._fill_menu(menu, r)
        return menu

    def day_menu(self, rows: list[rc.Row]) -> RoundMenu:
        """All games of one day, each with its own choices."""
        menu = RoundMenu(parent=self)
        for r in rows:
            one = RoundMenu(mnemonic_safe(r.entry.name), menu)
            self._fill_menu(one, r)
            menu.addMenu(one)
        return menu

    def _picked(self, rows: list[rc.Row], pos: QPoint) -> None:
        (self.game_menu(rows[0]) if len(rows) == 1 else self.day_menu(rows)).exec(pos)


def open_releases(win) -> ReleasesDialog:
    dialog = ReleasesDialog(win)
    show(dialog)
    return dialog
