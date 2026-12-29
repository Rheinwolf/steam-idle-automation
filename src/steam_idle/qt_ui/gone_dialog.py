"""Games that can no longer be bought (v3.4.7): the window with the list and what was noticed lately, and the lines in the settings.

The rules are in :mod:`steam_idle.gone_games`, Steam is asked by :mod:`steam_idle.gone_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any

from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, ComboBox, FluentIcon as FIF, SearchLineEdit, StrongBodyLabel

from .. import gone_games as gg, hidden_games, inventory as inv
from ..gone_desk import since_text, status_text, sum_text
from ..remote_gone import ALL, NEWS, SHOWN
from ..trophies_desk import count
from .common import in_background, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show


class GoneDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "gone_title", "gone_hint", 1000, 720)
        t, self.desk = self.t, win.live.engine.gone
        self.state, self.sums = BodyLabel("", self), StrongBodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for key in SHOWN:
            self.shown.addItem(t(("gone_show_" if key in (ALL, NEWS) else "gone_state_") + key))
        self.shown.setMinimumWidth(240)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)

        game = t("col_name")
        self.pages = QStackedWidget(self)
        self.table = self._table((
            Column(game, lambda r: r.name + (f" ♥ {t('gone_wish')}" if r.wish else "")),
            Column(t("gone_col_state"), lambda r: t("gone_state_" + r.state), 210),
            # what was gone before the first look sorts below everything with a day of its own
            Column(t("gone_col_since"), lambda r: since_text(t, r), 190, key=lambda r: (r.since > 0, r.since or r.seen)),
            Column(t("room_col_hours"), lambda r: "" if r.wish else count(t, r.minutes // 60) + " h", 130, key=lambda r: r.minutes, right=True)), lambda r: r.appid)
        self.changes = self._table((
            Column(game, lambda n: self.desk.name(n.appid)),
            Column(t("gone_col_state"), lambda n: t("gone_state_" + (n.state if n.kind == gg.GONE else gg.BACK)), 210),
            Column(t("trophy_col_at"), lambda n: time.strftime("%Y-%m-%d %H:%M", time.localtime(n.at)), 190, key=lambda n: n.at)), lambda n: (n.at, n.appid, n.kind))
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.gone.connect(self._news)
        self.fill()
        win.live.post(lambda: self.desk.wake(True))

    def _table(self, columns: tuple[Column, ...], key: Any) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        table.show_pictures(self.win.pictures, 0, lambda r: r.appid)
        self.pages.addWidget(table)
        return table

    def on_close(self) -> None:
        self.win.live.gone.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    def fill(self) -> None:
        t, desk, words, key = self.t, self.desk, self.search.text().casefold().split(), self.show_key
        c = desk.shelf(hidden_games.TOOLS)
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, c)))
        table = self.changes if key == NEWS else self.table
        self.pages.setCurrentWidget(table)
        rows: list[Any] = [r for r in (c.news if key == NEWS else c.rows) if key in (ALL, NEWS) or r.state == key]
        rows = [r for r in rows if not words or all(w in desk.name(r.appid).casefold() for w in words)]
        table.set_rows(rows)
        self.status.setText("" if rows else plain(t("trophy_empty")))
        self.look_btn.setVisible(not desk.running)
        self.stop_btn.setVisible(desk.running)

    # -- buttons -------------------------------------------------------------------------------------
    def look(self) -> None:
        def go() -> None:
            if not self.desk.start() and not self.desk.running:
                tell(self.win, self.t("trophy_err_limit" if self.desk.resting else "acc_busy"), error=True)
        self.win.live.post(go)

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        table = self.changes if self.show_key == NEWS else self.table
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"no-longer-for-sale-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in table.model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("gone")


def open_gone(win) -> GoneDialog:
    dialog = GoneDialog(win)
    show(dialog)
    return dialog


class Gone(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.gone
        self.look = self.button("trophy_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("gone_show", lambda: open_gone(self.win), FIF.SHOPPING_CART, primary=True), self.look)
        self.state = self.note()
        self.win.live.gone.connect(lambda _none: self.sync())
        self.win.live.post(self.desk.wake)

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.shelf(hidden_games.TOOLS))))))
        self.look.setEnabled(not self.desk.running)
