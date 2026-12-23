"""Tripwire in the settings: what the last check said, and the button to check now."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from .part_base import Part


class Tripwire(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.tripwire
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.check = self.button("tw_check", lambda: self.win.live.post(self.desk.check), FIF.UPDATE, primary=True)
        self.row(self.check)
        self.win.live.tripwire.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, "\n".join(self.desk.lines()))
        self.check.setEnabled(not self.desk.busy)
