"""Games from other shops (v3.5.6): the window with the list, and the lines in the settings.

The rules are in :mod:`steam_idle.other_shops`, the files of the launchers are read by :mod:`steam_idle.shops_desk`.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from pathlib import Path
from typing import Any

from PySide6.QtWidgets import QFileDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, ComboBox, FluentIcon as FIF, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import hidden_games, inventory as inv, other_shops as osh
from ..shops_desk import match_text, shop_text, status_text, sum_text
from ..trophies_desk import count
from .common import in_background, mnemonic_safe, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show


class ShopsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "shops_title", "shops_hint", 1000, 720)
        t, self.desk = self.t, win.live.engine.shops
        self.state, self.sums = BodyLabel("", self), StrongBodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.shop, self.search = ComboBox(self), ComboBox(self), SearchLineEdit(self)
        for key in osh.SHOWN:
            self.shown.addItem(t("gone_show_all" if key == osh.ALL else "shops_show_" + key))
        self.shown.setMinimumWidth(260)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self._shops: list[str] = []
        self.shop.setMinimumWidth(190)
        self.shop.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("ss_search"))
        self.search.setFixedWidth(240)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.shop, self.search)
        self.table = ListTable((
            Column(t("col_name"), lambda r: r.name),
            Column(t("shops_col_shops"), lambda r: shop_text(r.shops), 200),
            Column("Steam", lambda r: match_text(t, r), 230),
            Column(t("shops_col_here"), lambda r: "✓" if r.here else "", 110),
            Column(t("room_col_hours"), lambda r: count(t, r.minutes // 60) + " h" if r.minutes else "", 145, key=lambda r: r.minutes, right=True)),
            lambda r: r.key, t, self, search=False, multi=True)
        self.table.apply_look(self.s)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid or r.wish)
        self.table.menu.connect(lambda row, at: self.menu(row).exec(at))
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("shops_look", self.look)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.export_btn = self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.shops.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.shops.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return osh.SHOWN[max(0, self.shown.currentIndex())]

    @property
    def shop_key(self) -> str:
        """"" = every shop."""
        at = self.shop.currentIndex()
        return self._shops[at - 1] if 0 < at <= len(self._shops) else ""

    def _fill_shops(self, rows: Any) -> None:
        """Only shops that have a game stand in the box."""
        have = {s for r in rows for s in r.shops}
        there = [s for s in osh.SHOPS if s in have]
        if there == self._shops and self.shop.count():
            return
        old = self.shop_key
        self._shops = there
        self.shop.blockSignals(True)
        self.shop.clear()
        self.shop.addItem(self.t("shops_every"))
        for s in there:
            self.shop.addItem(osh.SHOPS[s])
        self.shop.setCurrentIndex(there.index(old) + 1 if old in there else 0)
        self.shop.blockSignals(False)

    def fill(self) -> None:
        t, desk, words, key = self.t, self.desk, self.search.text().casefold().split(), self.show_key
        rows = desk.rows(hidden_games.TOOLS)
        self._fill_shops(rows)
        for i, name in enumerate(osh.SHOWN):
            self.shown.setItemText(i, f"{t('gone_show_all' if name == osh.ALL else 'shops_show_' + name)} ({sum(osh.fits(r, name) for r in rows)})")
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, rows)))
        shop = self.shop_key
        found = [r for r in rows if osh.fits(r, key) and (not shop or shop in r.shops) and (not words or all(w in r.name.casefold() for w in words))]
        self.table.set_rows(found)
        self.status.setText("" if found else plain(t("trophy_empty")))
        self.look_btn.setVisible(not desk.running)
        self.stop_btn.setVisible(desk.running)

    def menu(self, row: osh.Row) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)

        appid = row.appid or row.wish
        if appid:
            item(FIF.GLOBE, t("free_ctx_open_steam"), lambda: webbrowser.open(f"https://store.steampowered.com/app/{appid}/"))
            item(FIF.REMOVE_FROM, t("shops_wrong"), lambda: self.part(row, True))
        elif row.key in {osh.norm_title(n) for n in self.desk.options["shops_apart"]}:
            item(FIF.ADD, t("shops_right"), lambda: self.part(row, False))
        return menu

    # -- buttons -------------------------------------------------------------------------------------
    def part(self, row: osh.Row, apart: bool) -> None:
        """The two only share their name: never compare this one again, or do so after all."""
        names = [n for n in self.desk.options["shops_apart"] if osh.norm_title(n) != row.key]
        self.win.set_option("shops_apart", osh.parse_names([*names, row.name] if apart else names))
        self.fill()

    def look(self) -> None:
        def go() -> None:
            if not self.desk.start() and not self.desk.running:
                tell(self.win, self.t("acc_busy"), error=True)
        self.win.live.post(go)

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"other-shops-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            columns = self.table.model.columns
            rows = [tuple(c.text(r) for c in columns) for r in self.table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("shops")


def open_shops(win) -> ShopsDialog:
    dialog = ShopsDialog(win)
    show(dialog)
    return dialog


class Shops(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.shops
        self.look = self.button("shops_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE)
        self.row(self.button("gone_show", lambda: open_shops(self.win), FIF.LIBRARY, primary=True), self.look)
        self.state = self.note()
        self.win.live.shops.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.rows(hidden_games.TOOLS))))))
        self.look.setEnabled(not self.desk.running)
