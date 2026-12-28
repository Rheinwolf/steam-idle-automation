"""Screenshots that are copied by themselves (v3.3.8): the lines in the settings."""
from __future__ import annotations

import contextlib
import dataclasses
import io
from pathlib import Path

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .. import hidden_games, shot_guard
from ..shot_guard_desk import status_text
from .common import open_path
from .part_base import Part


class ShotGuard(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.shot_guard
        self.now = self.button("ssg_now", lambda: self.win.live.post(self.desk.start), FIF.PHOTO, primary=True)
        self.again = self.button("ssg_again", lambda: self.win.live.post(lambda: self.desk.start(True)), FIF.SYNC)
        self.row(self.now, self.again)
        self.row(self.button("ssg_open", self.open, FIF.FOLDER), self.button("ssg_pick", self.pick, FIF.FOLDER_ADD))
        self.state = self.note()
        self.win.live.shot_guard.connect(lambda _none: self.sync())

    def target(self) -> Path:
        return shot_guard.target(self.desk.options)

    def open(self) -> None:
        try:
            self.target().mkdir(parents=True, exist_ok=True)
            open_path(self.target())
        except OSError as exc:              # e.g. on a drive that is not plugged in
            self.done(str(exc), error=True)

    def pick(self) -> None:
        folder = self.pick_folder("ssg_dir", str(self.target()))
        if folder:
            self.win.set_option("ssg_dir", str(Path(folder)))
            self.sync()

    def sync(self) -> None:
        view = dataclasses.replace(self.desk.view, rows=tuple(self.desk.rows(hidden_games.TOOLS)))
        self.say(self.state, status_text(self.t, view, self.desk.options))
        for button in (self.now, self.again):
            button.setEnabled(not view.running)
