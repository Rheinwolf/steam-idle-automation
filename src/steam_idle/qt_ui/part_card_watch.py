"""The card watch in the settings: what it has seen, what it waits for, and a look right now."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .cards_dialog import open_cards
from .part_base import Part


class CardWatch(Part):
    def build(self) -> None:
        engine = self.win.live.engine
        self.look = self.button("gw_look", lambda: self.win.live.post(engine.load_cards), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("cards_open", lambda: open_cards(self.win), FIF.TILES))
        self.state = self.note()
        self.win.live.cards.connect(lambda _status: self.sync())

    def sync(self) -> None:
        engine = self.win.live.engine
        self.say(self.state, engine.card_watch_text())
        self.look.setEnabled(not engine.card_status().loading)
