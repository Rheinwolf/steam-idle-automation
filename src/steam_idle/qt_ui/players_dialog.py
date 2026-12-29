"""How many people are playing the games of the library (v3.5.2): the window with the list and what was noticed lately, and the lines in the settings.

The rules are in :mod:`steam_idle.players_now`, Steam is asked by :mod:`steam_idle.players_desk`.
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

from .. import hidden_games, inventory as inv, players_now as pn
from ..players_desk import change_text, status_text, sum_text
from ..remote_players import ALL, NEWS, SHOWN
from ..trophies_desk import count
from .common import in_background, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show


class PlayersDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "players_title", "players_hint", 1060, 740)
        t, self.desk = self.t, win.live.engine.players
        self.names: dict[int, str] = {}         # of the games in the news
        self.state, self.sums = BodyLabel("", self), StrongBodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for key in SHOWN:
            self.shown.addItem(t(("gone_show_" if key in (ALL, NEWS) else "players_state_") + key))
        self.shown.setMinimumWidth(240)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)

        game = t("col_name")
        self.pages = QStackedWidget(self)
        self.table = self._table((
            Column(game, lambda r: r.name),
            Column(t("players_col_state"), lambda r: t("players_state_" + r.state) + (f" · {t('players_state_' + r.mood)}" if r.mood else ""), 195),
            Column(t("players_col_now"), lambda r: "–" if r.n < 0 else count(t, r.n), 130, key=lambda r: r.n, right=True),
            Column(t("players_col_usual"), lambda r: "" if r.usual is None else count(t, r.usual), 100, key=lambda r: -1 if r.usual is None else r.usual, right=True),
            Column(t("players_col_change"), change_text, 110, key=lambda r: -101 if r.change is None else r.change, right=True),
            Column(t("players_col_peak"), lambda r: count(t, r.peak) if r.peak_at else "", 110, key=lambda r: r.peak, right=True),
            Column(t("room_col_hours"), lambda r: count(t, r.minutes // 60) + " h", 145, key=lambda r: r.minutes, right=True)), lambda r: r.appid)
        self.changes = self._table((
            Column(game, lambda n: self.names[n.appid]),
            Column(t("players_col_state"), lambda n: t("players_state_" + n.kind), 210),
            Column(t("players_col_now"), lambda n: count(t, n.n), 130, key=lambda n: n.n, right=True),
            Column(t("players_col_usual"), lambda n: count(t, n.usual), 120, key=lambda n: n.usual, right=True),
            Column(t("trophy_col_at"), lambda n: time.strftime("%Y-%m-%d %H:%M", time.localtime(n.at)), 190, key=lambda n: n.at)), lambda n: (n.at, n.appid, n.kind))
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.players.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def _table(self, columns: tuple[Column, ...], key: Any) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        table.show_pictures(self.win.pictures, 0, lambda r: r.appid)
        self.pages.addWidget(table)
        return table

    def on_close(self) -> None:
        self.win.live.players.disconnect(self._news)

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
        rows: list[Any] = list(c.news) if key == NEWS else [r for r in c.rows if key == ALL or key in (r.state, r.mood)]
        self.names = names = desk.names(n.appid for n in c.news)
        if words:
            names = names if key == NEWS else {r.appid: r.name for r in rows}
            rows = [r for r in rows if all(w in names[r.appid].casefold() for w in words)]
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
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"player-numbers-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in table.model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("players")


def open_players(win) -> PlayersDialog:
    dialog = PlayersDialog(win)
    show(dialog)
    return dialog


class Players(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.players
        self.look = self.button("trophy_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("gone_show", lambda: open_players(self.win), FIF.PEOPLE, primary=True), self.look)
        self.state = self.note()
        self.win.live.players.connect(lambda _none: self.sync())
        self.sync()

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.shelf(hidden_games.TOOLS))))))
        self.look.setEnabled(not self.desk.running)
