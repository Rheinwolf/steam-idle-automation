"""Push messages in the settings: the three steps, the secret channel, a test and what came of it."""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import Qt

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, StrongBodyLabel

from .. import phone_push
from .common import ask, plain
from .part_base import Part


class OwnPushPart(Part):
    """v4.7.5: the phone app shows the news itself, there is nothing to set up here; only a test."""

    def build(self) -> None:
        self.test_button = self.button("pp_test", self._test, FIF.SEND, primary=True)
        self.row(self.test_button)
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)

    def sync(self) -> None:
        self.test_button.setEnabled(self.s.remote_enabled)      # without the remote no phone app hears anything

    def tick(self) -> None:
        self.sync()

    def _test(self) -> None:
        self.say(self.state, str(self.win.live.engine.remote_action("notify_test", {}).get("message") or ""))


class PhonePushPart(Part):
    def build(self) -> None:
        self.push = self.win.live.engine.phone_push
        steps = BodyLabel(self.t("pp_steps"), self)
        steps.setWordWrap(True)
        self.lay.addWidget(steps)
        self.note(plain(self.t("pp_topic")))
        self.topic = StrongBodyLabel("", self)
        self.topic.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.lay.addWidget(self.topic)
        self.copy_button = self.button("pp_copy", lambda: self.copy(self.s.push_topic), FIF.COPY)
        self.new_button = self.button("pp_new", self._new, FIF.SYNC)
        self.test_button = self.button("pp_test", lambda: self.win.live.post(self.push.test), FIF.SEND, primary=True)
        self.row(self.test_button, self.copy_button, self.new_button)
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self._seen: tuple = ()

    def _new(self) -> None:
        if ask(self.win, self.t("pp_new_ask")):
            self.win.set_option("push_topic", phone_push.new_topic())
            self.sync()

    def sync(self) -> None:
        self._seen = (self.s.push_enabled, self.s.push_topic)
        self.topic.setText(self.s.push_topic or "–")
        self.copy_button.setEnabled(bool(self.s.push_topic))
        self.say(self.state, self.push.line())

    def tick(self) -> None:
        if self._seen != (self.s.push_enabled, self.s.push_topic):
            self.page.sync()        # the phone app or the engine has changed it
        else:
            self.say(self.state, self.push.line())
