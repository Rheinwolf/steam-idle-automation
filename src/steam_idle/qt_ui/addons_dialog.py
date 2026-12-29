"""The DLCs of the own games (v3.4.9): the window with what is missing and how complete every game is, and the lines in the settings.

The rules are in :mod:`steam_idle.addons`, Steam is asked by :mod:`steam_idle.addon_desk`. A double click opens the store page; nothing is bought.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any

from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, CheckBox, ComboBox, FluentIcon as FIF, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import addons as ad, hidden_games, inventory as inv
from ..addon_desk import day, price_text, status_text, sum_text
from ..remote_addons import ALL, FREE, GAMES, NEWS, SALE, SHOWN
from ..trophies_desk import count
from ..wish_desk import cash
from .common import in_background, mnemonic_safe, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

STORE = "https://store.steampowered.com/app/{}/"


class AddonsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "addon_title", "addon_hint", 1080, 740)
        t, self.desk = self.t, win.live.engine.addons
        self.currency = ""
        self.game = 0               # only the DLCs of this game, 0 = of all
        self.state, self.sums = BodyLabel("", self), StrongBodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search, self.only = ComboBox(self), SearchLineEdit(self), CheckBox("", self)
        for key in SHOWN:
            self.shown.addItem(t("addon_show_" + key))
        self.shown.setMinimumWidth(220)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.only.setVisible(False)
        self.only.toggled.connect(lambda on: None if on else self.pick(0))
        self.row(self.shown, self.search, self.only)

        def money(cents: int) -> str:
            return cash(t, cents, self.currency) if cents else ""

        dlc = (Column("DLC", lambda r: r.name + (" ♫" if r.music else "")),
               Column(t("col_name"), lambda r: r.game, 210))
        price = (Column(t("ss_col_price"), lambda r: price_text(t, r, self.currency).split(" (")[0], 130, key=lambda r: (r.state in (ad.SOON, ad.OFF), r.price), right=True),
                 Column(t("ss_col_discount"), lambda r: f"−{r.cut} %" if r.cut else "", 90, key=lambda r: r.cut, right=True))
        self.pages = QStackedWidget(self)
        self.table = self._table((
            *dlc, *price,
            Column(t("addon_col_full"), lambda r: money(r.full) if r.cut else "", 130, key=lambda r: r.full, right=True),
            Column(t("bd_col_ends"), lambda r: day(r.ends), 120, key=lambda r: r.ends or float("inf")),
            Column(t("ss_col_released"), lambda r: day(r.released), 120, key=lambda r: r.released)), lambda r: (r.appid, r.base))
        self.news = self._table((
            Column("DLC", lambda x: x[1].name), Column(t("col_name"), lambda x: x[1].game, 260),
            Column(t("ss_col_price"), lambda x: price_text(t, x[1], self.currency), 170, key=lambda x: x[1].price, right=True),
            Column(t("trophy_col_at"), lambda x: time.strftime("%Y-%m-%d %H:%M", time.localtime(x[0].at)), 180, key=lambda x: x[0].at)), lambda x: (x[0].appid, x[0].base))
        self.games = self._table((
            Column(t("col_name"), lambda g: g.name),
            Column(t("addon_col_have"), lambda g: t("addon_have", have=g.have if self.known else "?", all=g.all), 130, key=lambda g: g.percent, right=True),
            Column("%", lambda g: f"{g.percent} %" if self.known else "?", 80, key=lambda g: g.percent, right=True),
            Column(t("addon_col_left"), lambda g: str(g.left) if g.left else "", 100, key=lambda g: g.left, right=True),
            Column(t("addon_col_cost"), lambda g: money(g.cost), 170, key=lambda g: g.cost, right=True),
            Column(t("addon_col_full"), lambda g: money(g.full) if g.full > g.cost else "", 150, key=lambda g: g.full, right=True),
            Column(t("room_col_hours"), lambda g: count(t, g.minutes // 60) + " h", 130, key=lambda g: g.minutes, right=True)), lambda g: g.appid)
        self.known = True
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.addons.connect(self._news)
        self.fill()
        win.live.post(lambda: self.desk.wake(True))

    def _table(self, columns: tuple[Column, ...], key: Any) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        # the picture of the game: hardly any DLC has one of its own in the library
        table.show_pictures(self.win.pictures, 0, lambda r: r.appid if isinstance(r, ad.GameRow) else self._dlc(r).base)
        table.activated.connect(self.open_row)
        table.menu.connect(lambda row, at: self.menu(row).exec(at))
        self.pages.addWidget(table)
        return table

    def on_close(self) -> None:
        self.win.live.addons.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    @property
    def current(self) -> ListTable:
        return {NEWS: self.news, GAMES: self.games}.get(self.show_key, self.table)

    def fill(self) -> None:
        t, desk, words, key = self.t, self.desk, self.search.text().casefold().split(), self.show_key
        c = desk.shelf(hidden_games.TOOLS)
        self.currency, self.known = c.currency, c.known
        lists: dict[str, tuple[Any, ...]] = {ALL: c.rows, SALE: c.sale, FREE: c.free, NEWS: c.news, GAMES: c.games}
        for i, name in enumerate(SHOWN):
            self.shown.setItemText(i, f"{t('addon_show_' + name)} ({len(lists[name])})")
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, c)))
        name = next((g.name for g in c.games if g.appid == self.game), "")
        self.only.blockSignals(True)
        self.only.setText(plain(name))
        self.only.setToolTip(t("addon_only"))
        self.only.setChecked(bool(name))
        self.only.setVisible(bool(name) and key != GAMES)
        self.only.blockSignals(False)
        rows = []
        for r in lists[key]:
            row = r[1] if key == NEWS else r
            text = row.name if key == GAMES else f"{row.game} {row.name}"
            if (key == GAMES or not name or row.base == self.game) and all(w in text.casefold() or w == str(row.appid) for w in words):
                rows.append(r)
        table = self.current
        self.pages.setCurrentWidget(table)
        table.set_rows(rows)
        self.status.setText("" if rows else plain(t("trophy_empty")))
        self.look_btn.setVisible(not desk.running)
        self.stop_btn.setVisible(desk.running)

    # -- one line ------------------------------------------------------------------------------------
    def pick(self, game: int) -> None:
        """Only the DLCs of one game, or those of all again."""
        self.game = game
        if game and self.show_key == GAMES:
            self.search.clear()
            self.shown.setCurrentIndex(SHOWN.index(ALL))
        self.fill()

    def open_row(self, row: Any) -> None:
        if isinstance(row, ad.GameRow):
            self.pick(row.appid)
        else:
            webbrowser.open(STORE.format(self._dlc(row).appid))

    @staticmethod
    def _dlc(row: Any) -> ad.Row:
        return row[1] if isinstance(row, tuple) else row

    def menu(self, row: Any) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)
        game = isinstance(row, ad.GameRow)
        chosen = [r if game else self._dlc(r) for r in self.current.selected()]
        one = row if game else self._dlc(row)
        if all(r.appid != one.appid for r in chosen):
            chosen = [one]

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        item(FIF.GLOBE, t("free_ctx_open_steam"), lambda: webbrowser.open(STORE.format(one.appid)))
        item(FIF.FILTER, t("addon_only"), lambda: self.pick(one.appid if game else one.base))
        menu.addSeparator()
        item(FIF.REMOVE, t("pl_group_skip"), lambda: self.leave_out([r.appid for r in chosen]))
        return menu

    def leave_out(self, appids: list[int]) -> None:
        """These DLCs, or whole games, count no longer. The settings bring them back."""
        self.win.set_option("addon_skip", sorted({*self.s.addon_skip, *appids}))
        self.fill()

    # -- buttons -------------------------------------------------------------------------------------
    def look(self) -> None:
        def go() -> None:
            if not self.desk.start() and not self.desk.running:
                tell(self.win, self.t("trophy_err_limit" if self.desk.resting else "acc_busy"), error=True)
        self.win.live.post(go)

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        model = self.current.model
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"dlcs-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in model.columns) for r in model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("addons")


def open_addons(win) -> AddonsDialog:
    dialog = AddonsDialog(win)
    show(dialog)
    return dialog


class Addons(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.addons
        self.look = self.button("trophy_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("gone_show", lambda: open_addons(self.win), FIF.GAME, primary=True), self.look)
        self.state = self.note()
        self.win.live.addons.connect(lambda _none: self.sync())
        self.win.live.post(self.desk.wake)

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.shelf(hidden_games.TOOLS))))))
        self.look.setEnabled(not self.desk.running)
