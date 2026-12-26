"""Pairing a phone in the settings: one QR code that fits the chosen way, and what stands behind it (v5.2.7)."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Optional

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QButtonGroup, QHBoxLayout, QLabel, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, FluentIcon as FIF, MessageBoxBase, PasswordLineEdit, PushButton,
                                RadioButton, SubtitleLabel, TitleLabel)

from .. import qr, remote_server, remote_tls
from ..remote_relay import RelayError
from .common import ask, in_background, plain, qr_pixmap, tell
from .part_base import Part


class PairPart(Part):
    """Only one QR code at a time. At home it is the fixed address of this PC, "at home and on the road" an invitation
    through the letter box: the phone learns the way at home from it as well."""
    SIZE = 196

    def build(self) -> None:
        engine = self.win.live.engine
        self.relay, self.phones = engine.phone_relay, engine.phones
        self.why = BodyLabel("", self)
        self.why.setWordWrap(True)
        self.lay.addWidget(self.why)
        self.body = QWidget(self)
        lay = QHBoxLayout(self.body)
        lay.setContentsMargins(0, 4, 0, 4)
        lay.setSpacing(18)
        self.qr = QLabel(self.body)
        self.qr.setFixedSize(QSize(self.SIZE, self.SIZE))
        self.qr.setAccessibleName("QR")
        self.qr.setWordWrap(True)
        lay.addWidget(self.qr, 0, Qt.AlignmentFlag.AlignTop)
        side = QVBoxLayout()
        side.setSpacing(8)
        lay.addLayout(side, 1)
        self.steps, self.left, self.by = BodyLabel("", self.body), BodyLabel("", self.body), CaptionLabel("", self.body)
        self.hand = CaptionLabel("", self.body)
        self.hand.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        for label in (self.steps, self.left, self.by, self.hand):
            label.setWordWrap(True)
            side.addWidget(label)
        self.new_button = self.button("rl_pair_new", self._invite, FIF.SYNC, primary=True)
        self.copy_button = self.button("rl_pair_copy", lambda: self.copy(self.relay.invite_link()), FIF.COPY)
        self.end_button = self.button("rl_pair_end", self._end, FIF.CANCEL)
        buttons = QHBoxLayout()
        for b in (self.new_button, self.copy_button, self.end_button):
            buttons.addWidget(b)
        buttons.addStretch(1)
        side.addLayout(buttons)
        side.addStretch(1)
        self.lay.addWidget(self.body)
        self.addresses: list = []
        self._seen: tuple = ()
        self._drawn = self._link = ""       # the link in the picture; the invitation shown last
        self._over = False                  # its time ran out in front of the user
        self._made = False                  # one invitation comes by itself each time the page is opened

    # -- this PC in the home network
    @property
    def server(self):
        server = self.win.live.engine._remote
        return server if server is not None and server.running else None

    def tls(self):
        server = self.server
        return server.tls if server is not None and server.encrypted else None

    def used(self) -> int:
        return remote_server.used_address(self.addresses, self.s.remote_address)

    def address(self, i: int) -> str:
        return f"{'https' if self.tls() else 'http'}://{self.addresses[i][0]}:{self.s.remote_port}"

    def link(self) -> str:
        i, tls = self.used(), self.tls()
        return "" if i < 0 else remote_server.remote_url(self.addresses[i][0], self.s.remote_port, self.s.remote_token,
                                                         tls.fingerprint if tls else "", self.s.remote_pair_secret)

    def _look_up(self) -> None:
        s, server, tls = self.s, self.server, self.tls()
        now = (server, s.remote_port, tls.fingerprint if tls else "") if server else ()
        if now != self._seen:
            self._seen = now
            if server is not None:
                in_background(self, remote_server.local_addresses, self._found)

    def _found(self, addresses) -> None:
        self.addresses = [] if isinstance(addresses, Exception) else addresses
        self.tick()

    # -- invitations through the letter box
    def _invite(self) -> None:
        self._made, self._over = True, False
        try:
            self.relay.invite()
        except RelayError as exc:
            tell(self.win, exc.detail, error=True)
        self.tick()

    def _end(self) -> None:
        self.phones.end_invite()
        self._link, self._over = "", False
        self.tick()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self._made = self._over = False

    # -- what to show
    def tick(self) -> None:
        self._look_up()
        s, server = self.s, self.server
        if server is None:
            return self._only_text(self.t("remote_off" if s.remote_enabled else "rl_pair_first"))
        if not s.remote_relay:
            self._link = ""
            return self._show_home("")
        why = self.relay.can_invite()
        if not why and self.phones.invited() is None and not self._made and self.isVisible():
            self._made = True
            with contextlib.suppress(RelayError):       # gone in this very moment: the next look says why
                self.relay.invite()
        link = self.relay.invite_link()
        if link or not why:                             # a short break of the line does not take the QR code away
            return self._show_road(link)
        relay = self.relay.state()
        if relay["state"] == "setup":
            return self._only_text(self.t("rl_pair_setup"))
        # a box says its version just after the connection: until then it is not called an old one
        if relay["state"] == "connecting" or why == self.t("rl_box_old") and not relay["old_box"]:
            return self._only_text(self.t("rl_state_connecting"))
        self._show_home(why + "\n" + self.t("rl_pair_only_home"))

    sync = tick

    def _only_text(self, text: str) -> None:
        self.say(self.why, text)
        self.body.hide()

    def _show_home(self, why: str) -> None:
        link = self.link()
        self.say(self.why, why if link else self.t("remote_no_address"))
        self.body.setVisible(bool(link))
        self._draw(link)
        self.say(self.steps, self.t("rl_home_steps"))
        self.say(self.hand, self.t("rl_by_hand", address=self.address(self.used()),
                                   code=remote_server.pretty_token(self.s.remote_token)) if link else "")
        for w in (self.left, self.by, self.new_button, self.copy_button, self.end_button):
            w.hide()

    def _show_road(self, link: str) -> None:
        found = self.phones.invited() if link else None
        if link:
            self._over = False
        elif self._link:
            self._over = True
        self._link = link
        room = bool(found and found.left)
        self.say(self.why, self.t("ph_err_invite") if self._over else "")
        self.body.show()
        self._draw(link if room else "")
        self.say(self.steps, self.t("rl_pair_hint") if room else "")
        self.say(self.left, "" if found is None else self.t("rl_pair_used") if not room else
                 self.t("rl_pair_left", time=time.strftime("%H:%M", time.localtime(found.until)), n=found.left))
        # v5.2.6: an admin phone can invite as well, and there is only one invitation at a time
        self.say(self.by, self.t("rl_pair_by", role=self.t("ph_role_" + (getattr(found, "role", "") or self.s.remote_new_role)))
                 if room and getattr(found, "by", "") else "")
        self.hand.hide()
        self.new_button.setVisible(not room)
        self.copy_button.setVisible(room)
        self.end_button.setVisible(room)

    def _draw(self, link: str) -> None:
        self.qr.setVisible(bool(link))
        if link and link != self._drawn:
            pix = qr_pixmap(link, self.SIZE, self.devicePixelRatioF())
            if pix is None:
                self.qr.setText(self.t("qr_missing", package=qr.PACKAGE))
            else:
                self.qr.setPixmap(pix)
        self._drawn = link


class SecretDialog(MessageBoxBase):
    """The password the one-time codes are made from: generated (128 characters) or typed."""

    def __init__(self, win) -> None:
        super().__init__(win)
        t = self.t = win.t
        self.viewLayout.addWidget(SubtitleLabel(plain(t("remote_otp_password")), self))
        for text in (t("remote_otp_intro"), t("remote_otp_current", n=len(win.settings.remote_pair_secret))):
            label = CaptionLabel(text, self)
            label.setWordWrap(True)
            label.setMaximumWidth(560)
            self.viewLayout.addWidget(label)
        self.edit = PasswordLineEdit(self)   # its eye button shows the text
        self.edit.setMinimumWidth(560)
        self.edit.setMaxLength(remote_tls.SECRET_MAX + 20)
        self.viewLayout.addWidget(self.edit)
        self.info = CaptionLabel("", self)
        self.viewLayout.addWidget(self.info)
        make = PushButton(plain(t("remote_otp_generate")), self)
        make.clicked.connect(lambda _c=False: self.edit.setText(remote_tls.generate_password()))
        self.viewLayout.addWidget(make, 0, Qt.AlignmentFlag.AlignLeft)
        self.yesButton.setText(plain(t("remote_otp_use")))
        self.cancelButton.setText(plain(t("transfer_cancel")))
        self.edit.textChanged.connect(self._look)
        self._look("")

    def _look(self, text: str) -> None:
        problem = remote_tls.secret_problem(text) if text else "short"
        self.info.setText(self.t("remote_otp_length", n=len(text))
                          + (" · " + self.t("remote_otp_bad_" + problem) if problem else ""))
        self.yesButton.setEnabled(not problem)

class CodePart(Part):
    """What the QR code for home is made of. Nobody needs it to pair a phone."""

    def build(self) -> None:
        t = self.t
        self.code = TitleLabel("", self)
        self.code.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.row(BodyLabel(plain(t("remote_code")) + ":", self), self.code)
        self.row(self.button("remote_new_code", self._new_code, FIF.SYNC),
                 self.button("remote_otp_password", self._password, FIF.FINGERPRINT))
        self.head = BodyLabel(plain(t("rl_addr_title")), self)
        self.lay.addWidget(self.head)
        self.places = QVBoxLayout()
        self.lay.addLayout(self.places)
        self.hint = self.note(t("rl_pick_hint"))
        self.group = QButtonGroup(self)
        self.group.idClicked.connect(self._choose)
        self.finger = self.note()
        self._seen: tuple = ()

    @property
    def pair(self) -> Optional[PairPart]:
        """It knows the addresses. None while the page is still being made."""
        page = self.page.pages.get("remote")
        return page.made_parts().get("remote") if page is not None else None

    def tick(self) -> None:
        pair = self.pair
        self.code.setText(remote_server.pretty_token(self.s.remote_token))
        if pair is None:
            return
        places = [f"{pair.address(i)}   ({self.t('remote_kind_' + kind)})" for i, (_ip, kind) in enumerate(pair.addresses)] \
            if pair.server is not None else []
        if (places, pair.used()) != self._seen:
            self._seen = (places, pair.used())
            self._list(places, pair.used())
        self.head.setVisible(bool(places))
        self.hint.setVisible(bool(places))
        tls = pair.tls()
        self.say(self.finger, f"{self.t('remote_fp')}: {remote_tls.pretty_fingerprint(tls.fingerprint)}" if tls else "")

    sync = tick

    def _list(self, places: list[str], used: int) -> None:
        for b in self.group.buttons():
            self.group.removeButton(b)
            self.places.removeWidget(b)
            b.hide()
            b.deleteLater()
        for i, text in enumerate(places):
            b = RadioButton(text, self)
            self.group.addButton(b, i)
            self.places.addWidget(b)
            b.setChecked(i == used)

    def _choose(self, new: int) -> None:
        """The address in the QR code stays until another one is confirmed."""
        pair = self.pair
        used = pair.used() if pair is not None else new
        if pair is None or new == used or not 0 <= new < len(pair.addresses):
            return
        ip = pair.addresses[new][0]
        if ask(self.win, self.t("rl_addr_ask", old=pair.addresses[used][0], new=ip)):
            self.win.set_option("remote_address", ip)
        button = self.group.button(pair.used())
        if button is not None:
            button.setChecked(True)
        pair.tick()

    def _new_code(self) -> None:
        if ask(self.win, self.t("remote_new_code_confirm")):
            self.win.live.engine.new_code()

    def _password(self) -> None:
        dialog = SecretDialog(self.win)
        if dialog.exec() and not remote_tls.secret_problem(dialog.edit.text()) \
                and ask(self.win, self.t("remote_otp_confirm")):
            self.win.live.engine.new_code(dialog.edit.text())
