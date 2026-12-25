"""Settings block of the card swaps (v5.0.3): the way to the list, and the people who are never asked."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .part_base import Part


class CardSwapPart(Part):
    def build(self) -> None:
        self.show_btn = self.button("sw_unhide", self.show_all, FIF.VIEW)
        self.row(self.button("sw_open", self.open_list, FIF.SYNC, primary=True), self.show_btn)
        self.state = self.note()
        self.sync()

    def sync(self) -> None:
        hidden = len(self.s.swap_hidden)
        self.show_btn.setVisible(bool(hidden))
        self.say(self.state, self.t("sw_hidden", n=hidden) if hidden else "")

    def show_all(self) -> None:
        self.win.set_option("swap_hidden", [])
        self.sync()

    def open_list(self) -> None:
        self.win.switchTo(self.win.inventory)
        self.win.inventory.set_view("swap")
