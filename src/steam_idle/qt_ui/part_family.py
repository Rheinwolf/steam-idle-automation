"""The Steam family in the settings: its members, their numbers and what is not shared (read only)."""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, TableWidget

from .. import family
from .common import plain
from .part_base import Part
from .tables import WideColumn


class SteamFamily(Part):
    def build(self) -> None:
        t = self.t
        self._shown = None
        self.state = self.note()
        self.table = TableWidget(self)
        self.table.setColumnCount(len(family.TABLE_COLUMNS))
        self.table.setHorizontalHeaderLabels([plain(t(c)) for c in family.TABLE_COLUMNS])
        self.table.verticalHeader().hide()
        self.table.setWordWrap(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        head = self.table.horizontalHeader()
        head.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        WideColumn(self.table, 0, 150)
        self.table.setMinimumHeight(170)
        self.table.setAccessibleName(plain(t("fam_title")))
        self.lay.addWidget(self.table)
        self.refresh = self.button("fam_refresh", self._refresh, FIF.SYNC)
        self.row(self.refresh)
        self.unshared = self.note()
        self.note(t("fam_limits"))

    def _refresh(self) -> None:
        engine = self.win.live.engine
        self.win.live.post(engine.reload_family)

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        t, on = self.t, self.s.family_enabled
        news = (family.about(t, self.win.live.engine.games or []), family.table(t), family.not_shared_text(t), on)
        if news == self._shown:
            return
        self._shown = news
        text, rows, unshared, _on = news
        self.say(self.state, text)
        self.say(self.unshared, unshared)
        self.refresh.setEnabled(on)
        self.table.setVisible(bool(rows))
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for col, cell in enumerate(row):
                item = QTableWidgetItem(cell)
                if col > 1:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(i, col, item)
