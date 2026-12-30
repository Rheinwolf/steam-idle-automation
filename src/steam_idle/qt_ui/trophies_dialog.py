"""The trophy cabinet (v3.4.3): the window with the rarest achievements, the games and what came lately, and the lines in the settings.

The rules are in :mod:`steam_idle.trophies`, Steam is asked by :mod:`steam_idle.trophies_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any

from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CheckBox, ComboBox, FluentIcon as FIF, SearchLineEdit, StrongBodyLabel

from .. import hidden_games, inventory as inv
from ..trophies_desk import count, percent_text, status_text, step_names, sum_text
from .common import in_background, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

SHOWN = ("rarest", "games", "news")


class TrophyDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "trophy_title", "trophy_hint", 1120, 760)
        t, self.desk = self.t, win.live.engine.trophies
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.viewLayout.addWidget(self.state)
        self.sums, self.steps = StrongBodyLabel("", self), BodyLabel("", self)
        for label in (self.sums, self.steps):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search, self.own = ComboBox(self), SearchLineEdit(self), CheckBox(plain(t("trophy_own")), self)
        for key in SHOWN:
            self.shown.addItem(t("trophy_show_" + key))
        self.shown.setMinimumWidth(240)
        self.shown.currentIndexChanged.connect(lambda _i: self.open_list())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.own.setToolTip(t("trophy_own_hint"))
        self.own.setChecked(self.desk.options["trophy_own"])
        self.own.toggled.connect(self._own)
        self.row(self.shown, self.search, self.own)

        game, name, text = t("col_name"), self.desk.name, self.desk.text
        what = (Column(t("trophy_col_name"), lambda x: x.name, 260),
                Column(t("trophy_col_percent"), lambda x: percent_text(t, x.percent), 170, key=lambda x: x.percent, right=True),
                Column(game, lambda x: name(x.appid), 260), Column(t("trophy_col_text"), text))
        self.pages = QStackedWidget(self)
        self.tables = {
            "rarest": self.table(what, lambda x: x.id),
            "games": self.table((
                Column(game, lambda g: name(g.appid)),
                Column(t("trophy_col_points"), lambda g: count(t, g.points), 130, key=lambda g: g.points, right=True),
                Column(t("trophy_col_count"), lambda g: f"{g.unlocked}/{g.total}", 150, key=lambda g: g.unlocked, right=True),
                Column(t("trophy_col_rare"), lambda g: str(g.rare), 170, key=lambda g: g.rare, right=True),
                Column(t("trophy_col_rarest"), lambda g: percent_text(t, g.rarest) if g.rarest >= 0 else "", 150,
                       key=lambda g: g.rarest if g.rarest >= 0 else 101.0, right=True)), lambda g: g.appid),
            "news": self.table((
                *(Column(c.title, lambda n, c=c: c.text(n.trophy), c.width, key=(lambda n: n.trophy.percent) if c.right else None, right=c.right) for c in what[:3]),
                Column(t("trophy_col_at"), lambda n: time.strftime("%Y-%m-%d %H:%M", time.localtime(n.at)), key=lambda n: n.at)), lambda n: (n.at, n.trophy.id))}
        for key, column, of in (("rarest", 2, lambda x: x.appid), ("games", 0, lambda g: g.appid), ("news", 2, lambda n: n.trophy.appid)):
            self.tables[key].show_pictures(win.pictures, column, of)
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.trophies.connect(self._news)
        self.open_list()
        win.live.post(lambda: self.desk.wake(True))

    def table(self, columns: tuple[Column, ...], key: Any) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        self.pages.addWidget(table)
        return table

    def on_close(self) -> None:
        self.win.live.trophies.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    def _own(self, on: bool) -> None:
        self.win.set_option("trophy_own", bool(on))
        self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    def open_list(self) -> None:
        self.pages.setCurrentIndex(SHOWN.index(self.show_key))
        self.fill()

    def fill(self) -> None:
        t, desk, words = self.t, self.desk, self.search.text().casefold().split()
        c, key = desk.cabinet(hidden_games.TOOLS), self.show_key
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, c)))
        self.steps.setText(plain(steps_text(t, c)))
        rows: list[Any]
        rows, about = {"rarest": (c.trophies, lambda x: f"{x.name} {desk.name(x.appid)} {desk.text(x)}"), "games": (c.games, lambda g: desk.name(g.appid)),
                       "news": (c.news, lambda n: f"{n.trophy.name} {desk.name(n.trophy.appid)}")}[key]
        rows = [r for r in rows if not words or all(w in about(r).casefold() for w in words)]
        self.tables[key].set_rows(rows)
        self.status.setText(plain(t("trophy_left_out", n=c.left_out) if c.left_out else "" if rows else t("trophy_empty")))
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
        table = self.tables[self.show_key]
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"trophies-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in table.model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("trophies")


def steps_text(t: Any, c: Any) -> str:
    """How many there are of each rarity."""
    return " · ".join(f"{name}: {count(t, n)}" for name, n in zip(step_names(t), c.steps)) if c.unlocked else ""


def open_trophies(win) -> TrophyDialog:
    dialog = TrophyDialog(win)
    show(dialog)
    return dialog


class Trophies(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.trophies
        self.look = self.button("trophy_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("trophy_show", lambda: open_trophies(self.win), FIF.CERTIFICATE, primary=True), self.look)
        self.state = self.note()
        self.win.live.trophies.connect(lambda _none: self.sync())
        self.win.live.post(self.desk.wake)

    def sync(self) -> None:
        c = self.desk.cabinet(hidden_games.TOOLS)
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, c), steps_text(self.t, c)))))
        self.look.setEnabled(not self.desk.running)
