"""The release calendar in the settings: what is known and the buttons."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .part_base import Part
from .releases_dialog import open_releases, save_dates, status_text


class Releases(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.releases
        self.look = self.button("cal_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("cal_show", lambda: open_releases(self.win), FIF.CALENDAR))
        self.row(self.button("cal_export", lambda: save_dates(self.win), FIF.SAVE))
        self.state = self.note()
        self.win.live.releases.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, status_text(self.t, self.desk))
        self.look.setEnabled(not self.desk.running)
