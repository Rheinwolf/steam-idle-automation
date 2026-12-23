"""Good-morning report in the settings: when the next one comes, the last one and a preview."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from .part_base import Part


class MorningReport(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.morning
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.row(self.button("mr_preview", self._preview, FIF.VIEW, primary=True))
        self.sample = self.note()
        self.win.live.morning.connect(self._news)

    def sync(self) -> None:
        self.say(self.state, "\n".join(self.desk.overview()))

    def _preview(self) -> None:
        engine = self.win.live.engine
        self.win.live.post(lambda: engine._emit("morning", self.desk.preview()))

    def _news(self, preview) -> None:
        if preview:
            self.say(self.sample, preview)
        else:
            self.sync()
