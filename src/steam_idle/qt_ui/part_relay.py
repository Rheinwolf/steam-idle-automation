"""The phone remote on the road in the settings: setting up the letter box, a test and the Tailscale check."""
from __future__ import annotations

import contextlib
import io
import webbrowser

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, PasswordLineEdit

from .. import relay_setup
from .common import ask
from .part_base import Part


class RelayPart(Part):
    def build(self) -> None:
        engine = self.win.live.engine
        self.relay, self.setup = engine.phone_relay, engine.relay_setup
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        steps = BodyLabel(self.t("rl_steps"), self)
        steps.setWordWrap(True)
        self.lay.addWidget(steps)
        links = [self.button("rl_signup", lambda: webbrowser.open(relay_setup.SIGN_UP), FIF.PEOPLE),
                 self.button("rl_token_page", lambda: webbrowser.open(relay_setup.token_url()), FIF.GLOBE)]
        self.row(*links)
        self.token = PasswordLineEdit(self)             # never stored
        self.token.setPlaceholderText(self.t("rl_token"))
        self.token.setMinimumWidth(260)
        self.token.returnPressed.connect(self._set_up)
        self.go = self.button("rl_set_up", self._set_up, FIF.CLOUD, primary=True)
        self.row(self.token, self.go)
        self.steps = [steps, *links, self.token, self.go]       # out of the way once it is set up
        self.test_button = self.button("rl_test", self._test, FIF.SEND)
        self.forget_button = self.button("rl_remove", self._forget, FIF.DELETE)
        self.row(self.test_button, self.forget_button)
        self.said = BodyLabel("", self)
        self.said.setWordWrap(True)
        self.lay.addWidget(self.said)
        self._seen: tuple = ()

    def _set_up(self) -> None:
        token = self.token.text()
        self.token.clear()
        self.setup.start(token, self.s.remote_relay_url, self.relay.keys_to_keep())
        self._show()

    def _test(self) -> None:
        self.setup.text = ""
        self.relay.test()
        self._show()

    def _forget(self) -> None:
        if ask(self.win, self.t("rl_remove_ask")):
            self.setup.text = ""
            for key, value in relay_setup.FORGET.items():
                self.win.set_option(key, value)
            self.page.sync()

    def _now(self) -> tuple:
        return self.s.remote_relay, self.s.remote_relay_url

    def _show(self) -> None:
        relay = self.relay.state()
        ready, busy = relay["state"] != "setup", self.setup.running
        self.say(self.state, self.relay.line())
        self.say(self.said, relay_setup.said(self.t, relay, self.setup))
        for w in self.steps:
            w.setVisible(busy or self.relay.needs_setup())
        self.go.setEnabled(not busy)
        self.test_button.setEnabled(ready and not busy and not relay["testing"])
        self.forget_button.setEnabled(ready and not busy)

    def sync(self) -> None:
        self._seen = self._now()
        self._show()

    def tick(self) -> None:
        if self._seen != self._now():
            self.page.sync()        # the setup has stored the new box
        else:
            self._show()


class TailscalePart(Part):
    def build(self) -> None:
        self.check = self.win.live.engine.tailscale_check
        self.lay.addWidget(BodyLabel(self.t("rl_ts_title"), self))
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
