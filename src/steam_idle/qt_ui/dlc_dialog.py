"""The missing DLCs: which one holds the rest of the achievements, and what it costs (v2.4.5).

Only a signpost. The buttons open Steam or the store page; nothing in here buys or adds anything by itself.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Optional

from PySide6.QtCore import QTimer, QUrl, Signal
from PySide6.QtGui import QDesktopServices

from .. import dlc_sets, hidden_games
from .common import mnemonic_safe, tell
from .tables import Column
from .tool_dialogs import GREEN, GREY, ToolDialog, show

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CheckBox


class DlcDialog(ToolDialog):
    answered = Signal(int)              # from the engine's thread: so many prices came
    REFRESH_MS = 2000

    def __init__(self, win, only: Optional[int] = None) -> None:
        super().__init__(win, "dlcs_title", "dlcs_hint", 980, 620)
        t, self.only = self.t, only
        self.all: list[dlc_sets.Missing] = []
        self.free_only = CheckBox(mnemonic_safe(t("dlcs_only_free")), self)
        self.free_only.toggled.connect(lambda _on: self.fill())
        self.row(self.free_only)
        self.table = self.list((
            Column(t("dlcs_col_game"), lambda m: m.game, 270),
            Column(t("dlcs_col_dlc"), lambda m: m.name),
            Column(t("dlcs_col_count"), lambda m: f"{m.count:,}", 130, key=lambda m: m.count, right=True),
            Column(t("dlcs_col_price"), lambda m: dlc_sets.price_text(t, m.offer), 150,
                   key=lambda m: (m.offer is None, not m.free, m.offer.cents if m.offer else 0),
                   color=lambda m: GREEN if m.free else GREY if m.offer is None or not m.offer.price else "")),
            lambda m: (m.appid, m.dlc), multi=True)
        self.table.activated.connect(lambda m: self.store(m))
        self.add_btn = self.button("dlcs_add", self.add, primary=True)
        self.store_btn = self.button("dlcs_open_store", self.store)
        self.again_btn = self.button("dlcs_again", self.again)
        self.price_btn = self.button("dlcs_prices_btn", self.prices)
        self.answered.connect(self._priced)
        self._clock = QTimer(self, interval=self.REFRESH_MS)    # the run goes on behind this page
        self._clock.timeout.connect(self.fill)
        self._clock.start()
        self.fill()

    def fill(self) -> None:
        games = {g.appid: g.name for g in hidden_games.shown(self.win.live.engine.games or (), self.s, hidden_games.TOOLS)}
        self.all = dlc_sets.rows(games, self.only)
        shown = [m for m in self.all if m.free or not self.free_only.isChecked()]
        self.table.set_rows(shown)
        self.status.setText(self.t(
            "dlcs_sum", games=f"{len({m.appid for m in shown}):,}", dlcs=f"{len({m.dlc for m in shown}):,}",
            free=f"{len({m.dlc for m in shown if m.free}):,}", count=f"{sum(m.count for m in shown):,}"))

    def picked(self) -> list[dlc_sets.Missing]:
        """The chosen lines; a list with a single one needs no click."""
        found = self.table.selected() or (self.all if len(self.all) == 1 else [])
        if not found:
            tell(self.win, self.t("dlcs_pick"), error=True)
        return found

    def store(self, line: Any = None) -> None:
        for m in [line] if isinstance(line, dlc_sets.Missing) else self.picked()[:5]:
            webbrowser.open(dlc_sets.STORE_PAGE.format(m.dlc))

    def add(self) -> None:
        """What the button on the store page of a free DLC does. Steam asks the person, not this program."""
        found = self.picked()
        if not found:
            return
        line = next((m for m in found if m.free), None)
        if line is None:
            tell(self.win, self.t("dlcs_not_free"), error=True)
            return
        QDesktopServices.openUrl(QUrl(dlc_sets.RUN_LINK.format(line.dlc)))
        dlc_sets.opened(line.dlc)
        tell(self.win, self.t("dlcs_opened", name=line.name, minutes=self.s.dlc_click_minutes))

    def again(self) -> None:
        found = self.picked()
        if found:
            names = sorted({m.game for m in found}, key=str.lower)
            self.win.live.requeue(sorted({m.appid for m in found}), ", ".join(names[:3]) + (" …" if len(names) > 3 else ""))

    def prices(self) -> None:
        self.price_btn.setEnabled(False)

        def then(n: int) -> None:
            with contextlib.suppress(RuntimeError):      # the dialog is gone
                self.answered.emit(n)

        self.win.live.refresh_dlc_offers(then)

    def _priced(self, _n: int) -> None:
        self.price_btn.setEnabled(True)
        self.fill()


def open_missing(win, only: Optional[int] = None) -> DlcDialog:
    dialog = DlcDialog(win, only)
    show(dialog)
    return dialog
