"""Where the phone is to be used (v5.2.7): only at home or on the road as well, the letter box for it, and the Tailscale check."""
from __future__ import annotations

import contextlib
import io
import webbrowser

from PySide6.QtWidgets import QButtonGroup, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, PasswordLineEdit, RadioButton

from .. import relay_setup
from .common import ask
from .part_base import Part


class RelayPart(Part):
    """Where the phone is to be used. Home always works; the letter box for the road comes on top of it."""

    def build(self) -> None:
        engine = self.win.live.engine
        self.relay, self.setup = engine.phone_relay, engine.relay_setup
        self.group = QButtonGroup(self)
        self.home = self._choice("rl_reach_home", 0)
        self.road = self._choice("rl_reach_road", 1)
        self.group.idClicked.connect(self._choose)
        self.mailbox = QWidget(self)            # only for the road
        lay, outer = QVBoxLayout(self.mailbox), self.lay
        lay.setContentsMargins(28, 2, 0, 0)
        lay.setSpacing(8)
        outer.addWidget(self.mailbox)
        self.lay = lay                          # row() and note() put things here
        hint = self.note(self.t("rl_hint"))
        steps = BodyLabel(self.t("rl_steps"), self)
        steps.setWordWrap(True)
        lay.addWidget(steps)
        links = [self.button("rl_signup", lambda: webbrowser.open(relay_setup.SIGN_UP), FIF.PEOPLE),
                 self.button("rl_token_page", lambda: webbrowser.open(relay_setup.token_url()), FIF.GLOBE)]
        self.row(*links)
        self.token = PasswordLineEdit(self)             # never stored
        self.token.setPlaceholderText(self.t("rl_token"))
        self.token.setMinimumWidth(260)
        self.token.returnPressed.connect(self._set_up)
        self.go = self.button("rl_set_up", self._set_up, FIF.CLOUD, primary=True)
        self.row(self.token, self.go)
        self.steps = [hint, steps, *links, self.token, self.go]     # out of the way once it is set up
        self.state, self.said = BodyLabel("", self), BodyLabel("", self)
        for label in (self.state, self.said):
            label.setWordWrap(True)
            lay.addWidget(label)
        self.lay = outer
        self.way = self.note()
        self._seen: tuple = ()

    def _choice(self, key: str, i: int) -> RadioButton:
        button = RadioButton(self.t(key), self)
        self.group.addButton(button, i)
        self.lay.addWidget(button)
        hint = self.note(self.t(key + "_hint"))
        hint.setContentsMargins(28, 0, 0, 4)
        return button

    def _choose(self, i: int) -> None:
        road = i == 1
        if road != self.s.remote_relay and (road or not self.s.remote_relay_key or ask(self.win, self.t("rl_home_ask"))):
            self.setup.text = ""
            self.win.set_option("remote_relay", road)
        self.page.sync()

    def _set_up(self) -> None:
        token = self.token.text()
        self.token.clear()
        self.setup.start(token, self.s.remote_relay_url, self.relay.keys_to_keep())
        self._show()

    def _now(self) -> tuple:
        return self.s.remote_relay, self.s.remote_relay_url

    def _show(self) -> None:
        busy = self.setup.running
        (self.road if self.s.remote_relay else self.home).setChecked(True)
        self.mailbox.setVisible(self.s.remote_relay)
        self.say(self.state, self.relay.line())
        self.say(self.said, self.setup.text)
        for w in self.steps:
            w.setVisible(busy or self.relay.needs_setup())
        self.go.setEnabled(not busy)
        self.say(self.way, self.relay.way_line() if self.s.remote_enabled else "")

    def sync(self) -> None:
        self._seen = self._now()
        self._show()

    def tick(self) -> None:
        if self._seen != self._now():
            self.page.sync()        # the setup has stored the new box
        else:
            self._show()


class RelayTools(Part):
    """Testing the letter box and forgetting it."""

    def build(self) -> None:
        engine = self.win.live.engine
        self.relay, self.setup = engine.phone_relay, engine.relay_setup
        self.test_button = self.button("rl_test", self._test, FIF.SEND)
        self.forget_button = self.button("rl_remove", self._forget, FIF.DELETE)
        self.row(self.test_button, self.forget_button)
        self.said = BodyLabel("", self)
        self.said.setWordWrap(True)
        self.lay.addWidget(self.said)

    def _test(self) -> None:
        self.setup.text = ""
        self.relay.test()
        self.tick()

    def _forget(self) -> None:
        if ask(self.win, self.t("rl_remove_ask")):
            self.setup.text = ""
            for key, value in relay_setup.FORGET.items():
                self.win.set_option(key, value)
            self.page.sync()

    def tick(self) -> None:
        relay, busy = self.relay.state(), self.setup.running
        ready = bool(self.s.remote_relay_key) and not busy
        self.test_button.setEnabled(ready and self.s.remote_relay and not relay["testing"])
        self.forget_button.setEnabled(ready)
        self.say(self.said, self.t("rl_testing") if relay["testing"] else relay["tested"])

    sync = tick


class TailscalePart(Part):
    def build(self) -> None:
        self.check = self.win.live.engine.tailscale_check
        self.note(self.t("rl_ts_hint"))
        self.go = self.button("rl_ts_test", self._start, FIF.SEARCH)
        self.row(self.go)
        self.said = BodyLabel("", self)
        self.said.setWordWrap(True)
        self.lay.addWidget(self.said)

    def _start(self) -> None:
        self.check.start()
        self.tick()

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        self.say(self.said, self.check.text)
        self.go.setEnabled(not self.check.running)
