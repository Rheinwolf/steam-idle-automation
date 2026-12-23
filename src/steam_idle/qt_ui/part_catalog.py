"""The whole-Steam catalog in the settings: updating it, the Steam-profile check, its statistics."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Iterable

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, FluentIcon as FIF, TableWidget

from .. import config as cfg
from ..engine_catalog import num
from .click_away import ClickAway
from .common import ask, plain, tell
from .part_base import Part
from .tool_dialogs import ToolDialog, show


class PairTable(TableWidget):
    """Two columns: what, and how many."""

    def __init__(self, what: str, count: str, parent=None) -> None:
        super().__init__(parent)
        ClickAway(self)
        self.setColumnCount(2)
        self.setHorizontalHeaderLabels([what, count])
        self.verticalHeader().hide()
        self.setWordWrap(False)
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        head = self.horizontalHeader()
        head.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        head.resizeSection(1, 190)

    def fill(self, rows: Iterable[tuple[str, str]]) -> None:
        found = list(rows)
        self.setRowCount(len(found))
        for i, pair in enumerate(found):
            for col, text in enumerate(pair):
                item = QTableWidgetItem(text)
                if col:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.setItem(i, col, item)


class _Status(Part):
    """Shows the engine's :class:`CatalogStatus`, whenever it changes."""

    def _listen(self) -> None:
        self.win.live.catalog.connect(self._show)

    def sync(self) -> None:
        engine = self.win.live.engine
        self.win.live.call(engine.catalog_status, self, self._show)

    def _show(self, status: Any) -> None:
        raise NotImplementedError


class CatalogPart(_Status):
    def build(self) -> None:
        self.update_btn = self.button("catalog_update_btn", lambda: self._update(False), FIF.SYNC)
        self.rebuild_btn = self.button("catalog_rebuild_btn", self._rebuild, FIF.DELETE)
        self.row(self.update_btn, self.rebuild_btn)
        self.line = self.note()
        self.note(self.t("catalog_hint", folder=str(cfg.CACHE_DIR)))
        self._listen()

    def _show(self, status: Any) -> None:
        if not isinstance(status, Exception):
            self.say(self.line, status.line)
            self.update_btn.setEnabled(not status.running and not status.loading)

    def _rebuild(self) -> None:
        if ask(self.win, self.t("catalog_rebuild_confirm"), plain(self.t("catalog_rebuild_title"))):
            self._update(True)

    def _update(self, rebuild: bool) -> None:
        engine = self.win.live.engine

        def done(why: Any) -> None:
            if why:
                tell(self.win, str(why), error=True, title=plain(self.t("catalog_title")))
            self.page.sync()     # this also switches the catalog on

        self.win.live.call(lambda: engine.update_catalog(rebuild), self, done)


class ProfileCheck(_Status):
    def build(self) -> None:
        self.own, self.rest = self.note(), self.note()
        self.row(self.button("ach_scan_restart_btn", self._restart, FIF.SYNC))
        self.note(self.t("profile_scan_explain"))
        self.note(self.t("ach_scan_hint"))
        self._listen()

    def _show(self, status: Any) -> None:
        if not isinstance(status, Exception):
            self.say(self.own, status.library_line)
            self.say(self.rest, status.rest_line)

    def _restart(self) -> None:
        if ask(self.win, self.t("ach_scan_restart_confirm"), plain(self.t("ach_scan_restart_title"))):
            self.win.live.post(self.win.live.engine.restart_profile_scan)


class CatalogStatistics(Part):
    def build(self) -> None:
        t = self.t
        self.table = PairTable(t("catalog_stats_col_what"), t("catalog_stats_col_count"), self)
        self.table.setMinimumHeight(420)
        self.table.setAccessibleName(plain(t("cache_sec_stats")))
        self.lay.addWidget(self.table)
        self.row(self.button("catalog_stats_refresh", self.fill, FIF.SYNC),
                 self.button("ach_pot_btn", lambda: show(PotentialDialog(self.win)), FIF.CERTIFICATE))
        self.note(t("catalog_stats_hint"))
        self._asked = False

    def tick(self) -> None:
        if not self._asked and self.isVisible():     # count only when somebody looks
            self.fill()

    def fill(self) -> None:
        self._asked = True
        engine = self.win.live.engine
        if not self.s.catalog_cache:
            self.table.fill([(self.t("catalog_status_off"), "")])
            return

        def done(rows: Any) -> None:
            if isinstance(rows, Exception):
                tell(self.win, str(rows), error=True)
            else:
                self.table.fill(rows or [(self.t("catalog_status_empty"), "")])

        self.win.live.study(engine.catalog_stats, self, done)


class PotentialDialog(ToolDialog):
    """How many achievements are possible with every free package redeemed."""

    def __init__(self, win) -> None:
        t = win.t
        super().__init__(win, "ach_pot_title", "ach_pot_hint", 760, 680)
        self.table = PairTable(t("catalog_stats_col_what"), t("catalog_stats_col_count"), self)
        self.top = PairTable(t("ach_pot_col_game"), t("ach_pot_col_ach"), self)
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(CaptionLabel(t("ach_pot_top"), self))
        self.viewLayout.addWidget(self.top, 1)
        self.button("catalog_stats_refresh", self.fill)
        self.fill()

    def fill(self) -> None:
        engine = self.win.live.engine

        def work():
            pot = engine.achievement_potential(engine.achievement_rows())
            return pot, engine.potential_rows(pot)

        def done(found: Any) -> None:
            if isinstance(found, Exception):
                tell(self.win, str(found), error=True)
                return
            pot, rows = found
            self.table.fill(rows)
            self.top.fill((name, num(self.win.t, ach)) for ach, _appid, name in pot.top)

        self.win.live.study(work, self, done)
