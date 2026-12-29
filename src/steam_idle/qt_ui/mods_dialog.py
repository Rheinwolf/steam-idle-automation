"""Mods from the Steam Workshop (v3.5.9): the window with the list, and the lines in the settings.

The rules are in :mod:`steam_idle.mod_watch`, Steam is asked by :mod:`steam_idle.mod_desk`. A double click opens the page of a mod; Steam's own
folders are never changed from here.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Optional

from PySide6.QtWidgets import QFileDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, ComboBox, FluentIcon as FIF, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import hidden_games, inventory as inv, mod_watch as mw
from ..mod_desk import state_text, status_text, sum_text
from ..remote_mods import OPEN, SHOWN, fits
from ..storage import human_size
from .common import in_background, mnemonic_safe, open_path, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

GREEN, AMBER, RED = "#3fa45b", "#c98a1b", "#d05050"
COLOURS = {mw.GONE: RED, mw.WAITS: AMBER, mw.FRESH: GREEN}
STEAM_PAGE = "steam://url/CommunityFilePage/{}"


def stamp(at: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(at)) if at else ""


def copy_text(t: Any, r: mw.Row) -> str:
    """Whether there is a copy, and whether it is the version Steam has on this PC."""
    return t("cl_state_none") if r.copy == mw.NO_COPY else stamp(r.copied) if r.copy == mw.GOOD_COPY else t("cl_state_new", time=stamp(r.copied))


class ModsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "mods_title", "mods_hint", 1180, 760)
        t, self.desk = self.t, win.live.engine.mods
        self.sums, self.state = StrongBodyLabel("", self), BodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for _key in SHOWN:
            self.shown.addItem("")
        self.shown.setMinimumWidth(320)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(280)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)
        self.table = ListTable((
            Column(t("mods_col_mod"), lambda r: r.name),
            Column(t("col_name"), lambda r: r.game, 200),
            Column(t("mods_col_state"), lambda r: state_text(t, r), 220, key=lambda r: mw.STATES.index(r.state), color=lambda r: COLOURS.get(r.state, "")),
            Column(t("mods_col_changed"), lambda r: stamp(r.gone_at or r.changed), 170, key=lambda r: r.gone_at or r.changed),
            Column(t("cl_col_size"), lambda r: human_size(r.size), 90, key=lambda r: r.size, right=True),
            Column(t("cl_col_copy"), lambda r: copy_text(t, r), 200, key=lambda r: (r.copied, r.copy), color=lambda r: GREEN if r.copy == mw.GOOD_COPY else AMBER if r.copied else "")),
            lambda r: r.item, t, self, search=False, multi=True)
        self.table.apply_look(self.s)
        self.table.activated.connect(lambda r: webbrowser.open(r.url))
        self.table.menu.connect(lambda row, at: self.menu(row).exec(at))
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.copy_btn = self.button("mods_now", self.copy, primary=True)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.folder_btn = self.button("ssg_open", lambda: self._open(mw.target(self.desk.options), make=True))
        self.export_btn = self.button("ss_export", self.export)
        self.options_btn = self.button("tab_settings", self.open_options)
        win.live.mods.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.mods.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    def fill(self) -> None:
        t, desk, words = self.t, self.desk, self.search.text().casefold().split()
        every = desk.rows(hidden_games.TOOLS)
        for i, name in enumerate(SHOWN):
            self.shown.setItemText(i, f"{t('cl_show_open' if name == OPEN else 'mods_show_' + name)} ({sum(fits(r, name) for r in every)})")
        busy = bool(desk.view.running)
        self.state.setText(plain(status_text(t, desk)))
        self.sums.setText(plain(sum_text(t, every)))
        rows = [r for r in every if fits(r, self.show_key) and all(w in f"{r.name} {r.game}".casefold() or w in (r.item, str(r.appid)) for w in words)]
        self.table.set_rows(rows)
        self.status.setText("" if rows or busy else plain(t("trophy_empty" if every or not desk.view.at else "mods_empty")))
        self.look_btn.setVisible(not busy)
        self.copy_btn.setVisible(not busy)
        self.stop_btn.setVisible(busy)

    def menu(self, row: mw.Row) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)
        chosen = self.table.selected()
        if row not in chosen:
            chosen = [row]

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        there = [r.item for r in chosen if r.files]
        if there:
            item(FIF.DOWNLOAD, t("mods_this") if len(there) == 1 else f"{t('cl_col_copy')}: {len(there)}", lambda: self._go(lambda: self.desk.copy(there)))
        item(FIF.GLOBE, t("med_web"), lambda: webbrowser.open(row.url))
        if row.state != mw.GONE:
            item(FIF.HISTORY, t("mods_changelog"), lambda: webbrowser.open(mw.CHANGELOG.format(row.item)))
            item(FIF.GAME, t("med_in_steam"), lambda: webbrowser.open(STEAM_PAGE.format(row.item)))
        if self.desk.folder(row.item) is not None:
            item(FIF.FOLDER, t("mods_open"), lambda: self._open(self.desk.folder(row.item)))
        if self.desk.copy_folder(row.item) is not None:
            item(FIF.FOLDER, t("ssg_open"), lambda: self._open(self.desk.copy_folder(row.item)))
        return menu

    # -- buttons -------------------------------------------------------------------------------------
    def _go(self, fn: Any) -> None:
        """On the thread of the program, and a word if it cannot be done now."""
        def go() -> None:
            if not fn() and not self.desk.running:
                tell(self.win, self.t("trophy_err_limit" if self.desk.resting else "acc_busy"), error=True)
        self.win.live.post(go)

    def look(self) -> None:
        self._go(self.desk.start)

    def copy(self) -> None:
        self._go(self.desk.copy)

    def _open(self, folder: Optional[Path], make: bool = False) -> None:
        if folder is None:
            return
        try:
            if make:
                folder.mkdir(parents=True, exist_ok=True)
            open_path(folder)
        except OSError as exc:              # e.g. on a drive that is not plugged in
            tell(self.win, str(exc), error=True)

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        model = self.table.model
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"steam-workshop-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [(*(c.text(r) for c in model.columns), r.url) for r in model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [*(c.title for c in model.columns), "URL"]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("mods")


def open_mods(win) -> ModsDialog:
    dialog = ModsDialog(win)
    show(dialog)
    return dialog


class Mods(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.mods
        post = self.win.live.post
        self.look = self.button("trophy_look", lambda: post(self.desk.start), FIF.UPDATE)
        self.now = self.button("mods_now", lambda: post(self.desk.copy), FIF.DOWNLOAD)
        self.row(self.button("gone_show", lambda: open_mods(self.win), FIF.DEVELOPER_TOOLS, primary=True), self.look, self.now)
        self.row(self.button("ssg_open", self.open, FIF.FOLDER), self.button("ssg_pick", self.pick, FIF.FOLDER_ADD))
        self.state = self.note()
        self.win.live.mods.connect(lambda _none: self.sync())

    def target(self) -> Path:
        return mw.target(self.desk.options)

    def open(self) -> None:
        try:
            self.target().mkdir(parents=True, exist_ok=True)
            open_path(self.target())
        except OSError as exc:              # e.g. on a drive that is not plugged in
            self.done(str(exc), error=True)

    def pick(self) -> None:
        folder = self.pick_folder("ssg_dir", str(self.target()))
        if folder:
            self.win.set_option("mods_dir", str(Path(folder)))
            self.sync()

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.rows(hidden_games.TOOLS)), self.t("ssg_goes", folder=str(self.target()))))))
        for button in (self.look, self.now):
            button.setEnabled(not self.desk.running)
