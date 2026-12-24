"""Among the cache settings (v4.8.1): what stands on this long page, and the buttons of the inventory's history."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from . import settings_fields as sf
from .common import flow_row, plain
from .part_base import Part


class CacheIndex(Part):
    """One button for each heading of the page."""

    def build(self) -> None:
        row = flow_row(6)
        self.buttons = {}
        for title in dict.fromkeys(s.title for s in sf.group("cache").sections if s.title != "cache_index"):
            button = self.button(title, lambda key=title: self.page.open("cache", key))
            button.setText(sf.short_title(button.text()))
            button.setToolTip(plain(self.t(title)))
            self.buttons[title] = button
            row.addWidget(button)
        self.lay.addLayout(row)


class InventoryLogPart(Part):
    """The history itself is shown on the Inventory page; these buttons go there."""

    def build(self) -> None:
        row = flow_row()  # three texts side by side are too wide for a narrow window
        for button in (self.button("il_open", lambda: self._go("log"), FIF.HISTORY, primary=True),
                       self.button("il_read_now", self._read, FIF.SYNC),
                       self.button("il_load_prices", self._prices, FIF.MARKET)):
            row.addWidget(button)
        self.lay.addLayout(row)
        self.state = self.note()
        self.sync()

    def sync(self) -> None:
        self.say(self.state, "" if sf._logging(self.s) else self.t("il_off"))

    def _go(self, view: str):
        page = self.win.inventory
        self.win.switchTo(page)
        page.set_view(view)
        return page

    def _read(self) -> None:
        self._go("log").load()

    def _prices(self) -> None:
        self._go("items").load_history()
