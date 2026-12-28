"""Savegames that are backed up by themselves (v3.3.4): the lines in the settings."""
from __future__ import annotations

import contextlib
import dataclasses
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .. import hidden_games
from ..save_guard_desk import status_text
from .part_base import Part


class SaveGuard(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.save_guard
        self.now = self.button("asv_now", lambda: self.win.live.post(self.desk.start), FIF.SAVE_COPY, primary=True)
        self.row(self.now, self.button("asv_open", lambda: self.win.open_page("saves"), FIF.SAVE))
        self.state = self.note()
        self.win.live.save_guard.connect(lambda _none: self.sync())

    def sync(self) -> None:
        view, gone = self.desk.view, hidden_games.gone(self.s, hidden_games.TOOLS)
        shown = dataclasses.replace(view, playing=tuple(a for a in view.playing if a not in gone))
        self.say(self.state, status_text(self.t, shown, self.s.asv_on, self.desk.tools.namer()))
        self.now.setEnabled(not view.running)
