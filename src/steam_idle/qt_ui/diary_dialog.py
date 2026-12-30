"""The play diary (v3.4.1): the window with the sums, the days, the sessions and the real hours of the library, and the lines in the settings.

The rules are in :mod:`steam_idle.play_diary`, the notes come from :mod:`steam_idle.diary_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, ComboBox, FluentIcon as FIF, SearchLineEdit, SegmentedWidget, StrongBodyLabel

from .. import hidden_games, inventory as inv, play_diary as pd
from ..diary_desk import hours, library_text, status_text, sum_text
from ..eta import format_eta_duration
from .common import add_tabs, ask, in_background, plain, show_path, tell
from .extras_view import DayChart
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

SHOWN = ("games", "days", "sessions", "library")


def moment(stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp)) if stamp else ""


class DiaryDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "diary_title", "diary_hint", 1120, 800)
        t, self.desk = self.t, win.live.engine.diary
        self.period, self.own = "week", {}
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.viewLayout.addWidget(self.state)
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, ((key, plain(t("diary_period_" + key))) for key in pd.PERIODS), self.open_period)
        self.viewLayout.addWidget(self.tabs, 0, Qt.AlignmentFlag.AlignLeading)
        self.sums = StrongBodyLabel("", self)
        self.sums.setWordWrap(True)
        self.viewLayout.addWidget(self.sums)
        self.chart = DayChart(t.language, self)
        self.chart.setMinimumHeight(150)
        self.chart.setMaximumHeight(170)
        self.chart.text = lambda n: hours(t, n)
        self.chart.tip = lambda n: format_eta_duration(t, n * 60) if n else "0"
        self.viewLayout.addWidget(self.chart)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for key in SHOWN:
            self.shown.addItem(t("diary_show_" + key))
        self.shown.setMinimumWidth(260)
        self.shown.currentIndexChanged.connect(lambda _i: self.open_list())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)

        def span(seconds: float) -> str:
            return format_eta_duration(t, seconds)

        name, played = t("col_name"), t("diary_col_time")
        self.pages = QStackedWidget(self)
        self.tables = {
            "games": self.table((
                Column(name, lambda g: self.desk.name(g.appid)),
                Column(played, lambda g: span(g.seconds), 140, key=lambda g: g.seconds, right=True),
                Column(t("diary_col_sessions"), lambda g: str(g.sessions), 110, key=lambda g: g.sessions, right=True),
                Column(t("diary_col_longest"), lambda g: span(g.longest), 160, key=lambda g: g.longest, right=True),
                Column(t("diary_col_last"), lambda g: moment(g.last), 160, key=lambda g: g.last),
                Column(t("diary_col_own"), lambda g: hours(t, self.own[g.appid]) if g.appid in self.own else "", 210, key=lambda g: self.own.get(g.appid, -1), right=True)), lambda g: g.appid),
            "days": self.table((
                Column(t("diary_col_day"), lambda d: d.day.isoformat(), 130, key=lambda d: d.day),
                Column(played, lambda d: span(d.seconds), 140, key=lambda d: d.seconds, right=True),
                Column(t("diary_col_games"), self.day_names)), lambda d: d.day),
            "sessions": self.table((
                Column(name, lambda s: self.desk.name(s.appid)),
                Column(t("diary_col_start"), lambda s: moment(s.start), 170, key=lambda s: s.start),
                Column(t("diary_col_end"), lambda s: moment(s.end), 170, key=lambda s: s.end),
                Column(played, lambda s: span(s.seconds), 140, key=lambda s: s.seconds, right=True)), lambda s: s.keys),
            "library": self.table((
                Column(name, lambda g: g.name),
                Column(t("diary_col_own"), lambda g: hours(t, g.own), 210, key=lambda g: g.own, right=True),
                Column(t("diary_col_idled"), lambda g: hours(t, g.idled), 170, key=lambda g: g.idled, right=True),
                Column(t("diary_col_steam"), lambda g: hours(t, g.total), 170, key=lambda g: g.total, right=True)), lambda g: g.appid)}
        for key, of in (("games", lambda g: g.appid), ("sessions", lambda s: s.appid), ("library", lambda g: g.appid)):
            self.tables[key].show_pictures(win.pictures, 0, of)
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.forget_btn = self.button("diary_delete", self.forget)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.diary.connect(self._news)
        self.tabs.setCurrentItem(self.period)
        self.open_list()
        win.live.post(self.desk.wake)

    def table(self, columns: tuple[Column, ...], key: Any) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        self.pages.addWidget(table)
        return table

    def on_close(self) -> None:
        self.win.live.diary.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    def open_period(self, key: str) -> None:
        self.period = key
        self.fill()

    def open_list(self) -> None:
        self.pages.setCurrentIndex(SHOWN.index(self.show_key))
        self.forget_btn.setVisible(self.show_key == "sessions")
        self.fill()

    def day_names(self, d: pd.DaySum) -> str:
        return ", ".join(map(self.desk.name, d.games))

    def fill(self) -> None:
        t, desk, place, words = self.t, self.desk, hidden_games.TOOLS, self.search.text().casefold().split()
        s, library, key = desk.summary(self.period, place), desk.library(place), self.show_key
        self.own = {g.appid: g.own for g in library}
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, s, self.period)))
        whole = key == "library"                    # these hours belong to no period
        self.tabs.setVisible(not whole)
        self.sums.setVisible(not whole)
        days, group = pd.bars(s, self.period, desk.options, desk._clock())
        self.chart.set_bars(days, group, False)
        self.chart.setVisible(not whole and self.period != "today" and bool(s.seconds))
        rows, name = {"games": (s.games, lambda g: desk.name(g.appid)), "days": (s.days, self.day_names),
                      "sessions": (s.listed, lambda x: desk.name(x.appid)), "library": (library, lambda g: g.name)}[key]
        self.tables[key].set_rows([r for r in rows if not words or all(w in name(r).casefold() for w in words)])
        self.status.setText(plain(library_text(t, library, desk.view.idle_since) or (t("diary_reading") if desk.view.running else t("diary_failed") if desk.view.failed else "")))

    # -- buttons -------------------------------------------------------------------------------------
    def forget(self) -> None:
        marked = self.tables["sessions"].selected()
        if not marked:
            tell(self.win, self.t("diary_first"), error=True)
        elif ask(self.win, self.t("diary_ask", n=len(marked)), self.t("diary_title")):
            keys = [k for s in marked for k in s.keys]
            self.win.live.post(lambda: self.desk.forget(keys))

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        table = self.tables[self.show_key]
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"play-diary-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in table.model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("diary")


def open_diary(win) -> DiaryDialog:
    dialog = DiaryDialog(win)
    show(dialog)
    return dialog


class Diary(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.diary
        self.look = self.button("diary_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("diary_show", lambda: open_diary(self.win), FIF.HISTORY, primary=True), self.look)
        self.state = self.note()
        self.win.live.diary.connect(lambda _none: self.sync())

    def sync(self) -> None:
        desk, place = self.desk, hidden_games.TOOLS
        lines = [status_text(self.t, desk)]
        if desk.view.runs:
            lines += [f"{plain(self.t('diary_period_' + p))}: {sum_text(self.t, desk.summary(p, place), p)}" for p in ("today", "week")]
        lines.append(library_text(self.t, desk.library(place), desk.view.idle_since))
        self.say(self.state, "\n".join(filter(None, lines)))
        self.look.setEnabled(not desk.view.running)
