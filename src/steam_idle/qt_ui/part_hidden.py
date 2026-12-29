"""Settings block of the hidden games (v3.2.2): the way to the page with all of them."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .hidden_dialog import open_hidden, set_hidden
from .part_base import Part


class HiddenGames(Part):
    def build(self) -> None:
        self.show_btn = self.button("hide_back_all", self.show_all, FIF.VIEW)
        self.row(self.button("hide_title", self.open, FIF.HIDE, primary=True), self.show_btn)
        self.state = self.note()
        self.sync()

    def sync(self) -> None:
        hidden = len(self.s.hidden_games)
        self.show_btn.setVisible(bool(hidden))
        self.say(self.state, self.t("hide_count_line", n=hidden) if hidden else self.t("hide_none"))

    def open(self) -> None:
        open_hidden(self.win)
        self.sync()

    def show_all(self) -> None:
        set_hidden(self.win, self.s.hidden_games, False)
        self.sync()
