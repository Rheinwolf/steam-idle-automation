"""The pile of shame (v3.4.4): the window with what to finish next and every game by its state, and the lines in the settings.

The rules are in :mod:`steam_idle.shame_pile`, the work is done by :mod:`steam_idle.pile_desk`.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from pathlib import Path
from typing import Any

from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QFileDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import hidden_games, inventory as inv, shame_pile as sp
from ..diary_desk import hours
from ..pile_desk import count_text, last_text, left_text, state_text, status_text, sum_text
from ..remote_pile import ALL, NEXT, SHOWN
from .common import in_background, mnemonic_safe, plain, show_path, tell
from .extras_view import DayChart
from .jotter_dialog import open_note
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

ICONS = {sp.AUTO: FIF.SYNC, sp.DONE: FIF.ACCEPT, sp.FULL: FIF.CERTIFICATE, sp.DROPPED: FIF.CLOSE, sp.ENDLESS: FIF.HISTORY, sp.STALLED: FIF.PAUSE, sp.NEW: FIF.TAG}
ORDER = {state: i for i, state in enumerate(sp.STATES)}


class PileDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "pile_title", "pile_hint", 1180, 820)
        t, self.desk = self.t, win.live.engine.pile
        self.sums, self.counts, self.state = StrongBodyLabel("", self), BodyLabel("", self), CaptionLabel("", self)
        for label in (self.sums, self.counts, self.state):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.chart = DayChart(t.language, self)
        self.chart.setMinimumHeight(130)
        self.chart.setMaximumHeight(150)
        self.viewLayout.addWidget(self.chart)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for _key in SHOWN:
            self.shown.addItem("")
        self.shown.setMinimumWidth(320)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)
        self.table = ListTable((
            Column(t("col_name"), lambda r: r.name),
            Column(t("pile_col_state"), lambda r: state_text(t, r), 170, key=lambda r: ORDER[r.state]),
            Column(t("room_col_hours"), lambda r: hours(t, r.fact.minutes), 140, key=lambda r: r.fact.minutes, right=True),
            Column(t("pile_col_need"), lambda r: ("~" if r.guess else "") + hours(t, r.need) if r.need else "", 140, key=lambda r: r.need, right=True),
            Column(t("pile_col_left"), lambda r: left_text(t, r) if r.state in sp.OPEN else "", 130, key=lambda r: r.left, right=True),
            Column(t("pile_col_share"), lambda r: f"{r.percent} %" if r.state in sp.OPEN and r.share >= 0 else "", 100, key=lambda r: r.share, right=True),
            Column(t("room_col_played"), lambda r: last_text(t, r), 190, key=lambda r: r.fact.last)), lambda r: r.appid, t, self, search=False, multi=True)
        self.table.apply_look(self.s)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid)
        self.table.menu.connect(lambda row, at: self.menu(self.marked(row)).exec(at))
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(self.status)
        self.mark_btn = self.button("pile_mark", self.open_menu)
        self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.pile.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.pile.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    def fill(self) -> None:
        t, desk, key, words = self.t, self.desk, self.show_key, self.search.text().casefold().split()
        rows, o = desk.rows(hidden_games.TOOLS), desk.options
        line, counts = desk.queue(rows), sp.sums(rows, o).states
        for i, name in enumerate(SHOWN):
            n = len(line) if name == NEXT else len(rows) if name == ALL else counts[name]
            self.shown.setItemText(i, f"{t('pile_show_' + name if name in (NEXT, ALL) else 'pile_state_' + name)} ({n})")
        self.sums.setText(plain(sum_text(t, desk, rows)) if desk.view.loaded else "")
        self.counts.setText(plain(count_text(t, rows, o)))
        text = status_text(t, desk)
        self.state.setText(plain(text))
        self.state.setVisible(bool(text))
        days, group = sp.bars(desk.view.days, o, sp.today(desk._clock()))
        self.chart.set_bars(days, group, False)
        self.chart.setVisible(bool(days))
        found = line if key == NEXT else rows if key == ALL else [r for r in rows if r.state == key]
        found = [r for r in found if not words or all(w in r.name.casefold() for w in words)]
        self.table.set_rows(found)
        self.status.setText(plain(t("pile_order_line", order=t("pile_order_" + o["pile_order"]))) if key == NEXT else "")

    # -- the marks -----------------------------------------------------------------------------------
    def marked(self, row: Any) -> list[sp.Row]:
        """The selected rows if the one that was clicked is among them, otherwise only that one."""
        chosen = self.table.selected()
        return chosen if any(r.appid == row.appid for r in chosen) else [row]

    def menu(self, rows: list[sp.Row]) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        for state in (*sp.MARKS, sp.AUTO):
            if state == sp.AUTO and not any(r.by_hand for r in rows):
                continue
            item(ICONS[state], t("pile_state_" + (state or "auto")), lambda state=state: self.mark(rows, state))
        if len(rows) == 1:
            menu.addSeparator()
            item(FIF.EDIT, t("beat_ctx_own"), lambda: self.own_time(rows[0]))
            item(FIF.PENCIL_INK, t("jot_open"), lambda: open_note(self.win, rows[0].appid, rows[0].name))
            item(FIF.GLOBE, t("free_ctx_open_steam"), lambda: webbrowser.open(f"https://store.steampowered.com/app/{rows[0].appid}/"))
        return menu

    def open_menu(self) -> None:
        rows = self.table.selected()
        if not rows:
            tell(self.win, self.t("pile_first"), error=True)
            return
        self.menu(rows).exec(self.mark_btn.mapToGlobal(QPoint(0, 0)))

    def mark(self, rows: list[sp.Row], state: str) -> None:
        ids = [r.appid for r in rows]
        self.win.live.post(lambda: self.desk.mark(ids, state))

    def own_time(self, row: sp.Row) -> None:
        self.win.overview.ask_own_time(row)
        self.win.live.post(lambda: self.desk.start(True))

    # -- the other buttons ---------------------------------------------------------------------------
    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"pile-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            columns = self.table.model.columns
            rows = [tuple(c.text(r) for c in columns) for r in self.table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("pile")


def open_pile(win) -> PileDialog:
    dialog = PileDialog(win)
    show(dialog)
    return dialog


class Pile(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.pile
        self.look = self.button("pile_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("pile_show", lambda: open_pile(self.win), FIF.LIBRARY, primary=True), self.look)
        self.state = self.note()
        self.win.live.pile.connect(lambda _none: self.sync())

    def sync(self) -> None:
        desk, rows = self.desk, self.desk.rows(hidden_games.TOOLS)
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, desk), sum_text(self.t, desk, rows) if desk.view.loaded else "", count_text(self.t, rows, desk.options)))))
        self.look.setEnabled(not desk.view.running)
