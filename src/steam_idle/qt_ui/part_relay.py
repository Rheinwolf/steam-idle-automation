"""The phone remote on the road in the settings: setting up the letter box, a test and the Tailscale check."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, PasswordLineEdit

from .. import qr, relay_setup
from ..remote_relay import RelayError
from .common import ask, qr_pixmap, tell
from .part_base import Part


class RelayPart(Part):
    SIZE = 196

    def build(self) -> None:
        engine = self.win.live.engine
        self.relay, self.setup, self.phones = engine.phone_relay, engine.relay_setup, engine.phones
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
        self.pair_button = self.button("rl_pair", self._pair, FIF.ADD, primary=True)
        self.row(self.pair_button, self.test_button, self.forget_button)
        self._build_pairing()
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

    # -- pairing on the road (v5.1.0)
    def _build_pairing(self) -> None:
        self.pairing = QWidget(self)
        lay = QHBoxLayout(self.pairing)
        lay.setContentsMargins(0, 4, 0, 4)
        lay.setSpacing(18)
        self.qr = QLabel(self.pairing)
        self.qr.setFixedSize(QSize(self.SIZE, self.SIZE))
        self.qr.setAccessibleName("QR")
        self.qr.setWordWrap(True)
        lay.addWidget(self.qr, 0, Qt.AlignmentFlag.AlignTop)
        side = QVBoxLayout()
        side.setSpacing(8)
        lay.addLayout(side, 1)
        self.pair_hint, self.pair_left = BodyLabel(self.t("rl_pair_hint"), self.pairing), BodyLabel("", self.pairing)
        for label in (self.pair_hint, self.pair_left):
            label.setWordWrap(True)
            side.addWidget(label)
        self.copy_button = self.button("rl_pair_copy", lambda: self.copy(self.relay.invite_link()), FIF.COPY)
        self.end_button = self.button("rl_pair_end", self._end_pairing, FIF.CANCEL)
        buttons = QHBoxLayout()
        for b in (self.copy_button, self.end_button):
            buttons.addWidget(b)
        buttons.addStretch(1)
        side.addLayout(buttons)
        side.addStretch(1)
        self.lay.addWidget(self.pairing)
        self.pair_over = self.note()
        self._link = ""

    def _pair(self) -> None:
        try:
            self.relay.invite()
        except RelayError as exc:
            tell(self.win, exc.detail, error=True)
        self._show()

    def _end_pairing(self) -> None:
        self.phones.end_invite()
        self._link = ""
        self._show()

    def _show_pairing(self) -> None:
        found, link = self.phones.invited(), self.relay.invite_link()
        if link:
            self.say(self.pair_over, "")
        elif self._link:
            self.say(self.pair_over, self.t("ph_err_invite"))       # its time is over
        self.pairing.setVisible(bool(link))
        if link and link != self._link:
            pix = qr_pixmap(link, self.SIZE, self.devicePixelRatioF())
            if pix is None:
                self.qr.setText(self.t("qr_missing", package=qr.PACKAGE))
            else:
                self.qr.setPixmap(pix)
        self._link = link
        if link and found is not None:
            for w in (self.qr, self.pair_hint, self.copy_button):
                w.setVisible(bool(found.left))
            self.say(self.pair_left, self.t("rl_pair_left", time=time.strftime("%H:%M", time.localtime(found.until)), n=found.left)
                     if found.left else self.t("rl_pair_used"))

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
        self.pair_button.setEnabled(ready and not busy)
        self._show_pairing()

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
