"""Free games at other stores in the settings: what is known and the two buttons."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .giveaways_dialog import open_giveaways, status_text
from .part_base import Part


class Giveaways(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.giveaways
        self.look = self.button("gw_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("gw_show", lambda: open_giveaways(self.win), FIF.MENU))
        self.state = self.note()
        self.win.live.giveaways.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, status_text(self.t, self.desk))
        self.look.setEnabled(not self.desk.running)
