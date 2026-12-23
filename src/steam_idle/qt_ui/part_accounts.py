"""Steam accounts in the settings: the table, the switch and its progress."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Optional

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, FluentIcon as FIF, IndeterminateProgressBar, MessageBoxBase, SubtitleLabel,
                                TableWidget)

from .. import account_switch as acc, config as cfg
from .click_away import ClickAway
from .common import ask, open_path, plain, tell
from .part_base import Part

LOGIN = 1       # column that is hidden by default


class SwitchDialog(MessageBoxBase):
    """Covers the window while the account changes, so nothing can be started or changed meanwhile."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.line = BodyLabel(win.t("acc_busy"), self)
        self.line.setWordWrap(True)
        self.line.setMinimumWidth(420)
        self.bar = IndeterminateProgressBar(self)
        for w in (SubtitleLabel(plain(win.t("acc_title")), self), self.line, self.bar):
            self.viewLayout.addWidget(w)
        self.yesButton.setText("OK")
        self.yesButton.setEnabled(False)
        self.cancelButton.hide()
        self.over = False
        win.account_dialog = self

    def show_news(self, news) -> None:
        self.line.setText(news.text)
        if not news.done:
            return
        self.over = True
        self.bar.hide()
        self.bar.stop()
        self.yesButton.setEnabled(True)
        if news.good:           # a problem stays on the screen until it was read
            self.accept()
            tell(self.win, news.text, title=self.win.t("acc_title"))

    def reject(self) -> None:   # Esc must not uncover the window too early
        if self.over:
            super().reject()

    def done(self, code: int) -> None:
        if self.over:
            self.win.account_dialog = None
            super().done(code)


class Accounts(Part):
    COLUMNS = ("acc_col_name", "acc_col_login", "steam_id", "acc_col_last", "acc_col_state")

    def build(self) -> None:
        t = self.t
        self.accounts: list[acc.Account] = []
        self.owner = ""
        self._shown: Optional[list] = None
        self.table = TableWidget(self)
        ClickAway(self.table)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([plain(t(c)) for c in self.COLUMNS])
        self.table.verticalHeader().hide()
        self.table.setWordWrap(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        head = self.table.horizontalHeader()
        for col, width in enumerate((130, 110, 175, 160)):
            head.resizeSection(col, width)
        head.setSectionResizeMode(len(self.COLUMNS) - 1, QHeaderView.ResizeMode.Stretch)
        self.table.setMinimumHeight(170)
        self.table.setAccessibleName(plain(t("acc_title")))
        self.table.itemSelectionChanged.connect(self._buttons)
        self.table.cellDoubleClicked.connect(lambda *_a: self.switch())
        self.lay.addWidget(self.table)
        self.switch_btn = self.button("acc_switch", self.switch, FIF.SYNC, primary=True)
        self.lists_btn = self.button("acc_lists_only", lambda: self.switch(lists_only=True))
        self.row(self.switch_btn, self.lists_btn, self.button("acc_refresh", self.sync, FIF.UPDATE))
        self.state = self.note()
        self.note(t("acc_add_hint"))

    # -- the table -------------------------------------------------------------------------
    def sync(self) -> None:
        t = self.t
        self.accounts, self.owner = self.win.live.engine.account_list()
        rows = []
        for a in self.accounts:
            state = [t(key) for key, on in (("acc_state_steam", a.most_recent), ("acc_state_lists", a.steam_id == self.owner),
                                            ("acc_state_unsaved", not a.saved)) if on]
            last = time.strftime("%Y-%m-%d %H:%M", time.localtime(a.timestamp)) if a.timestamp else "–"
            rows.append((a.name, a.login, a.steam_id, last, " · ".join(state)))
        self.table.setColumnHidden(LOGIN, not self.s.account_show_login)
        if rows != self._shown:
            chosen = self.selected()
            self._shown = rows
            self.table.setRowCount(len(rows))
            for i, row in enumerate(rows):
                for col, text in enumerate(row):
                    item = QTableWidgetItem(text)
                    item.setToolTip(text)
                    self.table.setItem(i, col, item)
            self.table.clearSelection()
            for i, a in enumerate(self.accounts):
                if chosen is not None and a.steam_id == chosen.steam_id:
                    self.table.selectRow(i)
        recent = next((a for a in self.accounts if a.most_recent), None)
        text = "" if self.accounts else t("acc_none")
        if recent is not None and self.owner and recent.steam_id != self.owner:
            text = t("acc_mismatch", steam=recent.name, lists=self._name(self.owner))
        self.say(self.state, text)
        self._buttons()

    def _name(self, steam_id: str) -> str:
        return next((a.name for a in self.accounts if a.steam_id == steam_id), steam_id)

    def selected(self) -> Optional[acc.Account]:
        rows = self.table.selectionModel().selectedRows()
        shown = self._shown or []
        if not rows or rows[0].row() >= len(shown):
            return None
        steam_id = shown[rows[0].row()][2]
        return next((a for a in self.accounts if a.steam_id == steam_id), None)

    def _buttons(self) -> None:
        a = self.selected()
        self.switch_btn.setEnabled(a is not None and (a.saved or self.s.account_allow_unsaved))
        self.lists_btn.setEnabled(a is not None and a.steam_id != self.owner)

    # -- switching -------------------------------------------------------------------------
    def switch(self, lists_only: bool = False) -> None:
        a, t, win = self.selected(), self.t, self.win
        if a is None or win.live.engine.account_busy:
            return
        if not lists_only and not (a.saved or self.s.account_allow_unsaved):
            tell(win, t("acc_res_no_saved_login", name=a.name), error=True)
            return
        if self.s.account_confirm and not ask(win, t("acc_confirm_lists" if lists_only else "acc_confirm", name=a.name),
                                              plain(t("acc_title"))):
            return
        win.flush()             # what was just typed belongs to the present account
        win.steam_login.stop()
        SwitchDialog(win).open()
        engine = win.live.engine
        QTimer.singleShot(0, lambda: win.live.post(
            lambda: engine.switch_account(a.steam_id, lists_only, lambda: win.steam_login.busy)))


class AccountBackups(Part):
    def build(self) -> None:
        self.row(self.button("acc_open_backups", self.open, FIF.FOLDER))

    def open(self) -> None:
        try:
            folder = acc.inside(acc.ProfileStore(cfg.DATA_DIR).root, acc.BACKUP_DIR)
            folder.mkdir(parents=True, exist_ok=True)
            open_path(folder)
        except OSError as exc:
            tell(self.win, str(exc), error=True)
