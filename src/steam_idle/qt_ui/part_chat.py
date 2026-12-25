"""Messenger in the settings: what is protected, and the button that destroys everything."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .chat_page import WHERE, SafeDialog
from .common import ask
from .part_base import Part


class ChatPart(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.chat
        self.state = self.note()
        self.wipe = self.button("ch_wipe", self._wipe, FIF.DELETE)
        self.row(self.button("ch_title", lambda: self.win.open_page("chat"), FIF.CHAT, primary=True),
                 self.button("ch_safe", lambda: SafeDialog(self.win).exec(), FIF.CERTIFICATE), self.wipe)

    def sync(self) -> None:
        problem = self.desk.problem()
        text = "" if problem == "off" else WHERE[problem][0] if problem else "" if self.s.remote_enabled else "ch_need_remote"
        self.say(self.state, self.t(text) if text else "")
        self.wipe.setEnabled(not problem)

    def _wipe(self) -> None:
        if ask(self.win, self.t("ch_wipe_ask"), self.t("ch_wipe")):
            self.desk.do(lambda c: c.wipe())
