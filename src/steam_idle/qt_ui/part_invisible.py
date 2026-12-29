"""Invisible to the friends, in the settings: what they see right now, and one button to change it."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from ..friend_status import BACK, HIDDEN
from .part_base import Part


class InvisibleState(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.invisible
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.show_btn = self.button("inv_show", lambda: self.win.live.post(self.desk.skip), FIF.VIEW)
        self.hide_btn = self.button("inv_hide", lambda: self.win.live.post(lambda: self.desk.skip(False)), FIF.HIDE)
        self.row(self.show_btn, self.hide_btn)
        self.win.live.invisible.connect(lambda _view: self.sync())

    def sync(self) -> None:
        view = self.desk.view
        self.say(self.state, self.desk.state_text())
        self.show_btn.setVisible(self.s.inv_on and view.phase in (HIDDEN, BACK) and not view.skip)
        self.hide_btn.setVisible(self.s.inv_on and view.skip)

    def tick(self) -> None:
        if self.desk.view.phase == BACK:
            self.sync()
