"""The Steam Cloud (v3.5.3): the window with the games and their files, and the lines in the settings.

The rules are in :mod:`steam_idle.cloud_saves`, Steam is asked by :mod:`steam_idle.cloud_desk`. A double click shows the files of a game;
nothing in the cloud is ever changed from here.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Optional

from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, ComboBox, FluentIcon as FIF, PushButton, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import cloud_saves as cs, hidden_games, inventory as inv
from ..cloud_desk import status_text, sum_text
from ..remote_cloud import SHOWN, fits
from ..storage import human_size
from .common import in_background, mnemonic_safe, open_path, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

GREEN, AMBER = "#3fa45b", "#c98a1b"


def stamp(at: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(at)) if at else ""


def copy_text(t: Any, r: cs.Row) -> str:
    """Whether there is a copy, and whether it is still what is in the cloud."""
    return t("cl_state_none") if not r.copied else stamp(r.copied) if r.fresh else t("cl_state_new", time=stamp(r.copied))


class CloudDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "cl_title", "cl_hint", 1100, 760)
        t, self.desk = self.t, win.live.engine.cloud
        self.game = 0               # the files of this one are shown, 0 = the games
        self.asked: Any = None      # for which game and which list Steam was asked for the files
        self.sums, self.state = StrongBodyLabel("", self), BodyLabel("", self)
        for label in (self.state, self.sums):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for _key in SHOWN:
            self.shown.addItem("")
        self.shown.setMinimumWidth(260)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(280)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.back_btn = PushButton(FIF.LEFT_ARROW, mnemonic_safe(plain(t("cl_back"))), self)
        self.back_btn.clicked.connect(lambda: self.open_game(None))
        self.row(self.back_btn, self.shown, self.search)
        self.pages = QStackedWidget(self)
        self.table = ListTable((
            Column(t("col_name"), lambda r: r.name),
            Column(t("cl_col_files"), lambda r: str(r.count), 110, key=lambda r: r.count, right=True),
            Column(t("cl_col_size"), lambda r: human_size(r.size), 130, key=lambda r: r.size, right=True),
            Column(t("cl_col_copy"), lambda r: copy_text(t, r), 340, key=lambda r: (r.copied, r.fresh), color=lambda r: GREEN if r.fresh else AMBER if r.copied else "")),
            lambda r: r.appid, t, self, search=False, multi=True)
        self.files = ListTable((
            Column(t("cl_col_files"), lambda x: x[0].name),
            Column(t("cl_col_place"), lambda x: x[0].root, 220),
            Column(t("cl_col_size"), lambda x: human_size(x[0].size), 110, key=lambda x: x[0].size, right=True),
            Column(t("cl_col_written"), lambda x: stamp(x[0].at), 170, key=lambda x: x[0].at),
            Column(t("cl_col_copy"), lambda x: t("cl_yes") if x[1] else "", 90, key=lambda x: x[1])), lambda x: x[0].key, t, self, search=False, multi=True)
        for table in (self.table, self.files):
            table.apply_look(self.s)
            self.pages.addWidget(table)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid)
        self.table.activated.connect(lambda r: self.open_game(r))
        self.table.menu.connect(lambda row, at: self.menu(row).exec(at))
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("trophy_look", self.look)
        self.copy_btn = self.button("cl_now", self.copy, primary=True)
        self.stop_btn = self.button("trophy_stop", self.desk.stop)
        self.folder_btn = self.button("ssg_open", self.open_folder)
        self.export_btn = self.button("ss_export", self.export)
        self.options_btn = self.button("tab_settings", self.open_options)
        win.live.cloud.connect(self._news)
        self.fill()
        win.live.post(lambda: self.desk.wake(True))

    def on_close(self) -> None:
        self.win.live.cloud.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()
            self._ask()

    @property
    def show_key(self) -> str:
        return SHOWN[max(0, self.shown.currentIndex())]

    @property
    def current(self) -> ListTable:
        return self.files if self.game else self.table

    def fill(self) -> None:
        t, desk, words = self.t, self.desk, self.search.text().casefold().split()
        every = desk.rows(hidden_games.TOOLS)
        for i, name in enumerate(SHOWN):
            self.shown.setItemText(i, f"{t('cl_show_' + name)} ({sum(fits(r, name) for r in every)})")
        self.state.setText(plain(status_text(t, desk)))
        busy = bool(desk.view.running)
        game = next((r for r in every if r.appid == self.game), None)
        if game is None:
            self.game = 0
            self.sums.setText(plain(sum_text(t, every)))
            rows: list[Any] = [r for r in every if fits(r, self.show_key) and all(w in r.name.casefold() or w == str(r.appid) for w in words)]
        else:
            self.sums.setText(plain(f"{game.name}: {copy_text(t, game)}"))
            rows = [x for x in desk.files(game.appid) or () if all(w in x[0].key.casefold() for w in words)]
        self.pages.setCurrentWidget(self.current)
        self.current.set_rows(rows)
        self.shown.setVisible(not self.game)
        self.back_btn.setVisible(bool(self.game))
        self.options_btn.setVisible(not self.game)      # the longer names of the other buttons need its room
        self.status.setText("" if rows or busy else plain(t("trophy_empty")))
        self.look_btn.setVisible(not busy)
        self.copy_btn.setVisible(not busy)
        self.copy_btn.setText(mnemonic_safe(plain(t("cl_these" if self.game else "cl_now"))))
        self.stop_btn.setVisible(busy)
        self.folder_btn.setEnabled(self._folder() is not None)

    # -- one game ------------------------------------------------------------------------------------
    def open_game(self, row: Optional[cs.Row]) -> None:
        self.game = row.appid if row is not None else 0
        self.asked = None
        self.search.clear()
        self.fill()
        self._ask()

    def _ask(self) -> None:
        """The files of the open game, as soon as Steam is free: right after opening the window it is still being asked for the games."""
        game, want = self.game, (self.game, self.desk.view.at)
        if not game or self.asked == want or self.desk.view.running or self.desk.files(game) is not None or game not in {r.appid for r in self.desk.rows(hidden_games.TOOLS) if not r.gone}:
            return
        self.asked = want

        def show_it() -> bool:
            done = self.desk.show(game)
            if not done and self.desk.running:
                self.asked = None           # something else was faster
            return done
        self._go(show_it)

    def menu(self, row: cs.Row) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)
        chosen = self.table.selected()
        if row not in chosen:
            chosen = [row]

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        there = [r.appid for r in chosen if not r.gone]
        if there:
            item(FIF.DOWNLOAD, t("cl_these") if len(there) == 1 else f"{t('cl_col_copy')}: {t('lo_for_many', n=len(there))}", lambda: self._go(lambda: self.desk.copy(there)))
        if not row.gone:
            item(FIF.DOCUMENT, t("cl_show_files"), lambda: self.open_game(row))
            item(FIF.GLOBE, t("cl_at_steam"), lambda: webbrowser.open(cs.SHOW_URL.format(row.appid)))
        if self.desk.folder(row.appid) is not None:
            item(FIF.FOLDER, t("ssg_open"), lambda: self._open(self.desk.folder(row.appid)))
        return menu

    # -- buttons -------------------------------------------------------------------------------------
    def _go(self, fn: Any) -> None:
        """On the thread of the program, and a word if it cannot be done now."""
        def go() -> None:
            if not fn() and not self.desk.running:
                tell(self.win, self.t("trophy_err_limit" if self.desk.resting else "acc_busy"), error=True)
        self.win.live.post(go)

    def look(self) -> None:
        game = self.game
        self._go(lambda: self.desk.show(game) if game else self.desk.start())

    def copy(self) -> None:
        games = [self.game] if self.game else []
        self._go(lambda: self.desk.copy(games))

    def _folder(self) -> Optional[Path]:
        return self.desk.folder(self.game) if self.game else cs.target(self.desk.options)

    def _open(self, folder: Optional[Path]) -> None:
        if folder is None:
            return
        try:
            folder.mkdir(parents=True, exist_ok=True)
            open_path(folder)
        except OSError as exc:              # e.g. on a drive that is not plugged in
            tell(self.win, str(exc), error=True)

    def open_folder(self) -> None:
        self._open(self._folder())

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        model = self.current.model
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"steam-cloud-{self.game or self.show_key}.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in model.columns) for r in model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("cloud")


def open_cloud(win) -> CloudDialog:
    dialog = CloudDialog(win)
    show(dialog)
    return dialog


class Cloud(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.cloud
        post = self.win.live.post
        self.look = self.button("trophy_look", lambda: post(self.desk.start), FIF.UPDATE)
        self.now = self.button("cl_now", lambda: post(self.desk.copy), FIF.DOWNLOAD)
        self.row(self.button("gone_show", lambda: open_cloud(self.win), FIF.CLOUD, primary=True), self.look, self.now)
        self.row(self.button("ssg_open", self.open, FIF.FOLDER), self.button("ssg_pick", self.pick, FIF.FOLDER_ADD))
        self.state = self.note()
        self.win.live.cloud.connect(lambda _none: self.sync())
        post(self.desk.wake)

    def target(self) -> Path:
        return cs.target(self.desk.options)

    def open(self) -> None:
        try:
            self.target().mkdir(parents=True, exist_ok=True)
            open_path(self.target())
        except OSError as exc:              # e.g. on a drive that is not plugged in
            self.done(str(exc), error=True)

    def pick(self) -> None:
        folder = self.pick_folder("ssg_dir", str(self.target()))
        if folder:
            self.win.set_option("cl_dir", str(Path(folder)))
            self.sync()

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.rows(hidden_games.TOOLS)), self.t("ssg_goes", folder=str(self.target()))))))
        for button in (self.look, self.now):
            button.setEnabled(not self.desk.running)
