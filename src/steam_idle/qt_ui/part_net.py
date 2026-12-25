"""Internet outage in the settings: is the line there, and what the last comparison with Steam found."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from .part_base import Part


class Net(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.net
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.check = self.button("net_check", lambda: self.win.live.post(self.desk.check), FIF.WIFI, primary=True)
        self.row(self.check)
        self.win.live.net.connect(lambda _offline: self.sync())

    def sync(self) -> None:
        self.say(self.state, "\n".join(self.desk.lines()))
        self.check.setEnabled(not self.desk.busy)
