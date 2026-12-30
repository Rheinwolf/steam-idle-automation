"""Quickest 100 % and the chart of unlocks over time. The rules are in :mod:`steam_idle.ach_extras`."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import time
import webbrowser
from typing import Any, Optional

from PySide6.QtCore import QLocale, QPoint, QPointF, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import QHBoxLayout, QToolTip, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, PushButton,
                                RoundMenu, StrongBodyLabel, getFont, isDarkTheme, themeColor)

from .. import ach_extras as ax, hidden_games
from ..i18n import decimal_comma
from ..library import detect_local_steam_id, find_steam_folder
from .common import in_background, mnemonic_safe, plain
from .tables import Column
from .tool_dialogs import AMBER, GREEN, RED, ToolDialog, show

POLL_MS = 500
FRESH_SECONDS = 4.0         # how often the list is worked out again while Steam is being read
LEVEL_COLORS = dict(zip(ax.LEVELS, (GREEN, GREEN, AMBER, RED, RED)))


def account(settings) -> str:
    """Whose achievements: the Steam ID from the settings, else who is signed in to Steam here."""
    return settings.steam_id.strip() or detect_local_steam_id(find_steam_folder(settings.steam_path)) or ""


class ReadBar(QWidget):
    """"Read data from Steam", the way back, and how far it is. Dialog and page share the one scan."""
    changed = Signal()          # something new is in the cache

    def __init__(self, win, parent=None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        self._seen, self._was_running = 0.0, False
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        self.btn = PushButton(FIF.SYNC, "", self)
        self.btn.clicked.connect(self.toggle)
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        lay.addWidget(self.btn)
        lay.addWidget(self.note, 1)
        self.timer = QTimer(self, interval=POLL_MS)
        self.timer.timeout.connect(self.poll)
        self._label()
        if not win.settings.api_key.strip():
            self.note.setText(self.t("xt_no_key"))

    @property
    def runner(self) -> ax.Runner:
        return self.win.live.engine.extras

    def _label(self) -> None:
        self.btn.setText(mnemonic_safe(plain(self.t("xt_stop" if self.runner.running else "xt_read"))))

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.timer.start()
        self.poll()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.timer.stop()

    def toggle(self) -> None:
        if self.runner.running:
            self.runner.stop()
            return
        s = self.win.settings
        self.runner.start(self.win.games(), account(s), s.api_key.strip(), find_steam_folder(s.steam_path),
                          ax.options_from(s))
        self._seen, self._was_running = time.monotonic(), True
        self._label()
        self.poll()

    def poll(self) -> None:
        r = self.runner
        running, last = r.running, r.last
        if running:
            done, total = r.progress
            self.note.setText(self.t("xt_reading", done=done, total=total))
            if time.monotonic() - self._seen > FRESH_SECONDS:
                self._seen = time.monotonic()
                self.changed.emit()
        elif self._was_running:
            if last is not None:
                self.note.setText(result_text(self.t, last))
            self.changed.emit()
        if running != self._was_running:
            self._was_running = running
            self._label()


def result_text(t, result: ax.ScanResult) -> str:
    if result.error:
        return t({"private": "xt_err_private", "throttled": "xt_err_throttled"}.get(result.error, "xt_err_network"))
    if not result.asked and not result.failed:
        return t("xt_read_nothing")
    return t("xt_read_done", asked=result.asked, failed=result.failed)


def option_box(owner, win, key: str, choices, prefix: str, changed) -> ComboBox:
    """A choice that is saved at once."""
    box = ComboBox(owner)
    for value in choices:
        box.addItem(plain(win.t(f"{prefix}{value}")), userData=value)
    box.setCurrentIndex(list(choices).index(ax.options_from(win.settings)[key]))

    def picked(i: int) -> None:
        win.set_option(key, choices[i])
        changed()
    box.currentIndexChanged.connect(picked)
    return box


class QuickestDialog(ToolDialog):
    """The unfinished games of the library, the ones with the shortest way left first."""

    def __init__(self, win) -> None:
        super().__init__(win, "xt_fast_title", "xt_fast_hint", width=1100, height=720)
        t = self.t
        comma = decimal_comma(t.language)
        self._asked = 0

        def num(value: float, digits: int = 1) -> str:
            text = f"{value:.{digits}f}"
            return text.replace(".", ",") if comma else text

        self.sort_box = option_box(self, win, "ach_fast_sort", ax.SORTS, "xt_sort_", self.refresh)
        self.started = CheckBox(plain(t("xt_only_started")), self)
        self.started.setChecked(win.settings.ach_fast_only_started)
        self.started.toggled.connect(self._only_started)
        self.row(plain(t("xt_sort")), self.sort_box, self.started)
        self.reader = ReadBar(win, self)
        self.reader.changed.connect(self.refresh)
        self.viewLayout.addWidget(self.reader)
        self.table = self.list((
            Column("#", lambda _c: "", 52, number=True, right=True),
            Column(t("st_col_name"), lambda c: c.name),
            Column(t("xt_col_open"), lambda c: ("" if c.exact else "≈ ") + str(c.open), 80, key=lambda c: c.open,
                   right=True),
            Column(t("xt_col_progress"), lambda c: f"{c.unlocked}/{c.total} ({c.progress:.0f} %)", 150,
                   key=lambda c: c.progress, right=True),
            Column(t("xt_col_rarest"), lambda c: ("" if c.exact else "≈ ") + num(c.rarest) + " %", 140,
                   key=lambda c: c.rarest, right=True),
            Column(t("xt_col_effort"), lambda c: num(c.effort), 90, key=lambda c: c.effort, right=True),
            Column(t("xt_col_level"), lambda c: t("xt_level_" + c.level), 120, key=lambda c: ax.LEVELS.index(c.level),
                   color=lambda c: LEVEL_COLORS[c.level]),
            Column(t("xt_col_hours"), lambda c: "–" if c.hours is None else num(c.hours) + " h", 110,
                   key=lambda c: float("inf") if c.hours is None else c.hours, right=True)), lambda c: c.appid)
        self.table.activated.connect(self.open_game)
        self.table.menu.connect(self.row_menu)
        self.button("xt_open_ach", lambda: self.open_game(next(iter(self.table.selected()), None)), primary=True)
        self.button("tab_settings", self.open_options)
        self.refresh()

    def _only_started(self, on: bool) -> None:
        self.win.set_option("ach_fast_only_started", bool(on))
        self.refresh()

    def refresh(self) -> None:
        """Work the list out on a thread: a big library has tens of thousands of achievements."""
        s, engine = self.s, self.win.live.engine
        games = hidden_games.shown(self.win.games(), s, hidden_games.TOOLS)
        opts = ax.options_from(s)
        excluded = hidden_games.left_alone(s)
        limited = [a for a, status in dict(engine.profile_statuses).items() if status == "limited"]
        self._asked += 1
        turn = self._asked

        def work() -> tuple[list[ax.Candidate], int]:
            cache, hours = engine.extras.cache(), ax.known_hours()
            found = ax.quickest(games, cache, account(s), opts, excluded=excluded, limited=limited, hours=hours)
            missing = sum((g.achievements_total or 0) > g.achievements_unlocked and g.appid not in cache.rates
                          for g in games)
            return found, missing

        def done(answer: Any) -> None:
            if self.closed or turn != self._asked:
                return
            if isinstance(answer, Exception):
                self.status.setText(str(answer))
                return
            found, missing = answer
            self.table.show_columns(lambda i: i != 7 or any(c.hours is not None for c in found))
            self.table.set_rows(found)
            self.status.setText(self.t("xt_count", n=len(found), missing=missing))

        in_background(self.win, work, done)

    def open_game(self, c: Optional[ax.Candidate]) -> None:
        if c is not None:
            self.win.open_achievements(c.appid, c.name)

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("achievements")

    def row_menu(self, c: ax.Candidate, pos: QPoint) -> None:
        self.game_menu(c).exec(pos)

    def game_menu(self, c: ax.Candidate) -> RoundMenu:
        menu = RoundMenu(parent=self)
        for icon, key, fn in (
                (FIF.CERTIFICATE, "xt_open_ach", lambda: self.open_game(c)),
                (FIF.SEARCH, "xt_guide_btn",
                 lambda: webbrowser.open(ax.guide_url(c.appid, c.name, "", ax.options_from(self.s)))),
                (FIF.GLOBE, "free_ctx_open_steam",
                 lambda: webbrowser.open(f"https://store.steampowered.com/app/{c.appid}/"))):
            menu.addAction(Action(icon, mnemonic_safe(plain(self.t(key))), menu, triggered=lambda *_a, fn=fn: fn()))
        return menu


class DayChart(QWidget):
    """One bar per day, week, month or year. Plain painter, no chart library (those use the GPU)."""
    LEFT, TOP, BOTTOM = 44, 22, 24

    def __init__(self, language: str, parent=None) -> None:
        super().__init__(parent)
        self.locale_ = QLocale(language.replace("-", "_"))
        self.bars: list[tuple[_dt.date, int]] = []
        self.group, self.log = "day", False
        self.text = lambda n: str(n)            # what stands at the lines; v3.4.1 shows hours
        self.tip = lambda n: f"{n:n}"
        self.hover = -1
        self.setMinimumHeight(230)
        self.setMouseTracking(True)

    def set_bars(self, bars, group: str, log: bool) -> None:
        self.bars, self.group, self.log, self.hover = list(bars), group, log, -1
        self.update()

    def name(self, day: _dt.date) -> str:
        if self.group == "year":
            return str(day.year)
        if self.group == "month":
            return self.locale_.toString(day, "MMM yyyy")
        text = self.locale_.toString(day, QLocale.FormatType.ShortFormat)
        if self.group == "week":
            text += " – " + self.locale_.toString(day + _dt.timedelta(days=6), QLocale.FormatType.ShortFormat)
        return text

    def _slot(self) -> float:
        return max(1.0, self.width() - self.LEFT) / max(1, len(self.bars))

    def bar_at(self, x: float) -> int:
        i = int((x - self.LEFT) // self._slot())
        return i if x >= self.LEFT and i < len(self.bars) else -1

    def mouseMoveEvent(self, e) -> None:  # noqa: N802
        i = self.bar_at(e.position().x())
        if i != self.hover:
            self.hover = i
            self.update()
        if i >= 0:
            day, n = self.bars[i]
            QToolTip.showText(e.globalPosition().toPoint(), f"{self.name(day)}: {self.tip(n)}", self)
        else:
            QToolTip.hideText()

    def leaveEvent(self, _e) -> None:  # noqa: N802
        self.hover = -1
        self.update()

    def paintEvent(self, _e) -> None:  # noqa: N802
        if not self.bars:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setFont(getFont(12))
        ink = QColor("#ffffff" if isDarkTheme() else "#000000")
        muted, line = QColor(ink), QColor(ink)
        muted.setAlpha(150)
        line.setAlpha(40)
        peak = max(n for _d, n in self.bars)
        base, slot = self.height() - self.BOTTOM, self._slot()
        room = base - self.TOP
        for value in sorted({peak, peak // 2, 0} if peak > 1 else {peak, 0}):
            y = base - room * ax.bar_share(value, peak, self.log)
            p.setPen(line)
            p.drawLine(QPointF(self.LEFT, y), QPointF(self.width(), y))
            p.setPen(muted)
            p.drawText(QRectF(0, y - 9, self.LEFT - 6, 18),
                       int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter), self.text(value))
        width = max(1.0, min(24.0, slot - 2 if slot > 4 else slot * 0.8))
        accent = themeColor()
        p.setPen(Qt.PenStyle.NoPen)
        for i, (_day, n) in enumerate(self.bars):
            h = room * ax.bar_share(n, peak, self.log)
            if h <= 0:
                continue
            h = max(h, 2.0)
            r = min(4.0, width / 2, h)
            x = self.LEFT + i * slot + (slot - width) / 2
            bar = QPainterPath()            # round at the top only: the bar stands on its line
            bar.addRoundedRect(QRectF(x, base - h, width, h), r, r)
            bar.addRect(QRectF(x, base - h + r, width, h - r))
            bar.setFillRule(Qt.FillRule.WindingFill)
            p.fillPath(bar, accent.lighter(125) if i == self.hover else accent)
        p.setPen(muted)
        widest = p.fontMetrics().horizontalAdvance(self.name(self.bars[-1][0])) + 24
        step = max(1, int(-(-widest // slot)))
        for i in range(0, len(self.bars), step):
            x = self.LEFT + (i + 0.5) * slot
            left = max(0.0, x - widest / 2)
            if i and left + widest > self.width():
                break
            p.drawText(QRectF(left, base + 4, widest, self.BOTTOM - 4), int(Qt.AlignmentFlag.AlignCenter),
                       self.name(self.bars[i][0]))


class UnlockHistory(QWidget):
    """The section of the statistics page: choices, numbers and chart."""

    def __init__(self, win, parent=None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        self._asked = 0
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        top = QHBoxLayout()
        top.addWidget(StrongBodyLabel(self.t("xt_chart_title"), self))
        top.addStretch(1)
        self.span_box = option_box(self, win, "ach_chart_span", ax.SPANS, "xt_span_", self.refresh)
        self.group_box = option_box(self, win, "ach_chart_group", ax.GROUPS, "xt_group_", self.refresh)
        for key, box in (("xt_span", self.span_box), ("xt_group", self.group_box)):
            top.addWidget(BodyLabel(plain(self.t(key)), self))
            top.addWidget(box)
        lay.addLayout(top)
        self.reader = ReadBar(win, self)
        self.reader.changed.connect(self.refresh)
        lay.addWidget(self.reader)
        self.chart = DayChart(self.t.language, self)
        lay.addWidget(self.chart)
        self.numbers = CaptionLabel(self.t("xt_chart_empty"), self)
        self.numbers.setWordWrap(True)
        lay.addWidget(self.numbers)

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.sync()
        self.refresh()

    def sync(self) -> None:
        """The settings page changes the same options."""
        opts = ax.options_from(self.win.settings)
        for box, key, choices in ((self.span_box, "ach_chart_span", ax.SPANS),
                                  (self.group_box, "ach_chart_group", ax.GROUPS)):
            box.blockSignals(True)
            box.setCurrentIndex(choices.index(opts[key]))
            box.blockSignals(False)

    def refresh(self) -> None:
        s, runner = self.win.settings, self.win.live.engine.extras
        opts = ax.options_from(s)
        self._asked += 1
        turn = self._asked

        def work() -> ax.History:
            days, undated = ax.count_days(runner.cache().times_of(account(s)))
            return ax.history(days, undated, opts, _dt.date.today())

        def done(h: Any) -> None:
            if turn != self._asked:
                return
            if isinstance(h, Exception):
                self.numbers.setText(str(h))
                return
            self.show_history(h, opts)

        in_background(self.win, work, done)

    def show_history(self, h: ax.History, opts: dict) -> None:
        t = self.t
        self.chart.set_bars(h.bars, opts["ach_chart_group"], opts["ach_chart_log"])
        self.chart.setVisible(bool(h.bars))
        parts = []
        if h.everything:
            day = self.chart.locale_.toString(h.best[0], QLocale.FormatType.ShortFormat) if h.best else "–"
            parts.append(t("xt_chart_sum", n=h.total, day=day, best=h.best[1] if h.best else 0, streak=h.streak,
                           longest=h.longest))
        elif not h.undated:
            parts.append(t("xt_chart_empty"))
        if h.undated:
            parts.append(t("xt_chart_undated", n=h.undated))
        self.numbers.setText(" ".join(parts))


def open_quickest(win) -> None:
    show(QuickestDialog(win))
