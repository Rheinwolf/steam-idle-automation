"""Steam's downloads (v3.4.6): the window with what loads, what waits and what was loaded, and the lines in the settings.

The rules are in :mod:`steam_idle.downloads`, the work is done by :mod:`steam_idle.downloads_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any

from PySide6.QtWidgets import QFileDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, StrongBodyLabel

from .. import downloads as dl, hidden_games, inventory as inv
from ..downloads_desk import done_text, status_text, sum_text
from ..eta import format_eta_duration
from .common import ask, in_background, mnemonic_safe, plain, show_path, tell
from .extras_view import DayChart
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show


def state_text(t: Any, x: dl.Item) -> str:
    if x.planned:
        return t("dl_planned", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(x.planned)))
    return t("dl_state_" + x.state)


class DownloadsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "dl_title", "dl_hint", 1120, 820)
        t, self.desk = self.t, win.live.engine.downloads
        self.sums, self.state = StrongBodyLabel("", self), CaptionLabel("", self)
        for label in (self.sums, self.state):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.now = ListTable((
            Column(t("col_name"), lambda x: x.name),
            Column(t("pile_col_state"), lambda x: state_text(t, x), 280, key=lambda x: dl.STATES.index(x.state)),
            Column(t("dl_col_kind"), lambda x: t("dl_install" if x.install else "dl_update"), 130),
            Column(t("dl_col_have"), lambda x: dl.size_text(x.have) if x.need else "", 110, key=lambda x: x.have, right=True),
            Column(t("dl_col_need"), lambda x: dl.size_text(x.need) if x.need else "?", 110, key=lambda x: x.need, right=True),
            Column("%", lambda x: f"{x.share} %" if x.share >= 0 else "", 80, key=lambda x: x.share, right=True)), lambda x: x.appid, t, self, search=False)
        self.done_line = BodyLabel("", self)
        self.done_line.setWordWrap(True)
        self.chart = DayChart(t.language, self)
        self.chart.text = self.chart.tip = lambda n: dl.size_text(n * dl.MEGA)
        self.chart.LEFT = 70
        self.chart.setMinimumHeight(120)
        self.chart.setMaximumHeight(140)
        self.done_table = ListTable((
            Column(t("col_name"), lambda d: d.name),
            Column(t("dl_col_at"), lambda d: time.strftime("%Y-%m-%d %H:%M", time.localtime(d.at)), 170, key=lambda d: d.at),
            Column(t("dl_col_kind"), lambda d: t("dl_install" if d.install else "dl_update"), 130),
            Column(t("dl_col_size"), lambda d: dl.size_text(d.size), 110, key=lambda d: d.size, right=True),
            Column(t("dl_col_time"), lambda d: format_eta_duration(t, d.secs) if d.secs else "", 120, key=lambda d: d.secs, right=True),
            Column(t("dl_col_speed"), lambda d: dl.speed_text(d.speed, self.desk.options["dl_unit"]), 120, key=lambda d: d.speed, right=True)), lambda d: (d.appid, d.at), t, self)
        for table in (self.now, self.done_table):
            table.apply_look(self.s)
            table.show_pictures(win.pictures, 0, lambda x: x.appid)
        self.viewLayout.addWidget(self.now, 2)
        self.viewLayout.addWidget(self.done_line)
        self.viewLayout.addWidget(self.chart)
        self.viewLayout.addWidget(self.done_table, 3)
        self.way_btn = self.button("dl_way_now", self.make_way, primary=True)
        self.button("dl_steam", self.desk.open_steam)
        self.button("ss_export", self.export)
        self.button("dl_forget", self.forget)
        self.button("tab_settings", self.open_options)
        win.live.downloads.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.downloads.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    def fill(self) -> None:
        t, desk = self.t, self.desk
        items, done, view = desk.items(hidden_games.TOOLS), desk.done(hidden_games.TOOLS), desk.view
        self.sums.setText(plain(sum_text(t, desk, items)))
        self.state.setText(plain(status_text(t, desk, items)))
        self.now.set_rows(items)
        self.now.setVisible(bool(items))
        self.done_line.setText(plain(done_text(t, done) or t("dl_done_none")))
        bars = desk.bars(hidden_games.TOOLS)
        self.chart.set_bars(bars, "day", False)
        self.chart.setVisible(bool(bars))
        self.done_table.set_rows(done)
        self.way_btn.setText(mnemonic_safe(plain(t("dl_way_stop" if view.way else "dl_way_now"))))
        self.way_btn.setEnabled(view.way or desk.options["dl_on"] and any(x.state in (dl.HELD, dl.WAITING) for x in items))

    def make_way(self) -> None:
        on = not self.desk.view.way
        self.win.live.post(lambda: self.desk.make_way(on))

    def export(self) -> None:
        """The finished downloads as a table for any spreadsheet."""
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), "downloads.csv", "CSV (*.csv)")
        if target:
            columns = self.done_table.model.columns
            rows = [tuple(c.text(r) for c in columns) for r in self.done_table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def forget(self) -> None:
        if ask(self.win, self.t("dl_forget_ask"), self.t("dl_title")):
            self.win.live.post(self.desk.forget)

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("downloads")


def open_downloads(win) -> DownloadsDialog:
    dialog = DownloadsDialog(win)
    show(dialog)
    return dialog


class Downloads(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.downloads
        self.row(self.button("dl_show", lambda: open_downloads(self.win), FIF.DOWNLOAD, primary=True),
                 self.button("dl_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE), self.button("dl_steam", self.desk.open_steam, FIF.GLOBE))
        self.state = self.note()
        self.win.live.downloads.connect(lambda _none: self.sync())

    def sync(self) -> None:
        desk, items = self.desk, self.desk.items(hidden_games.TOOLS)
        self.say(self.state, "\n".join(filter(None, (sum_text(self.t, desk, items), status_text(self.t, desk, items)))))
