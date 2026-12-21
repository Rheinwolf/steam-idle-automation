"""The settings blocks that need their own code: login, phone, AI apps, encryption …

Schedules and caches are bigger and live in :mod:`part_schedule` and :mod:`part_cache`.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path

from PySide6.QtCore import QRect, QSize, Qt
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import QButtonGroup, QHBoxLayout, QLabel, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, MessageBoxBase,
                                PasswordLineEdit, PlainTextEdit, PushButton, RadioButton, SubtitleLabel, SwitchButton,
                                TitleLabel)

from .. import (ai_server, autostart, beat_times, cli, config as cfg, key_vault, mcp_setup, other_device, price_target, qrcodegen,
                remote_server, remote_tls, safe_store, secret_box, transfer_pack, unlock_pacing as up, __version__)
from ..cleanup import cleanup_steam_leftovers, restart_steam
from ..library import find_steam_folder
from . import settings_fields as sf
from .common import TextDialog, ask, in_background, mnemonic_safe, open_path, plain, tell
from .part_accounts import AccountBackups, Accounts
from .part_base import Part
from .part_cache import CachePlace, CacheTable
from .part_catalog import CatalogPart, CatalogStatistics, ProfileCheck
from .part_schedule import ScheduleRules


class HelpText(Part):
    """A button that opens a longer explanation."""
    KEYS = ("", "", "")   # button, title, text

    def build(self) -> None:
        button, title, text = self.KEYS
        self.row(self.button(button, lambda: TextDialog(plain(self.t(title)), self.t(text), self.win,
                                                        plain(self.t("coll_close"))).exec(), FIF.INFO))


class CompareModes(HelpText):
    KEYS = ("compare_modes_btn", "compare_modes_title", "compare_modes_body")


class CookieHelp(HelpText):
    KEYS = ("free_cookie_help_btn", "free_cookie_help_title", "free_cookie_help_body")


class AchievementCount(HelpText):
    KEYS = ("ach_count_explain_btn", "ach_count_explain_title", "ach_count_explain")


class Login(Part):
    def build(self) -> None:
        login = self.win.steam_login
        self.open = self.button("free_mini_login_long_btn", login.sign_in, FIF.GLOBE, primary=True)
        self.test = self.button("free_verify_btn", self._verify, FIF.ACCEPT)
        self.forget = self.button("free_clear_profile_btn", login.forget_profile, FIF.DELETE)
        self.row(self.open, self.test, self.forget)
        self.state = self.note()
        login.status.connect(lambda _text: self.sync())
        login.changed.connect(self.page.sync)

    def _verify(self) -> None:
        if not self.win.steam_login.verify():
            tell(self.win, self.t("free_need_cookies"), error=True)

    def sync(self) -> None:
        login = self.win.steam_login
        self.open.setText(mnemonic_safe(plain(self.t("free_mini_login_cancel_btn" if login.busy
                                                     else "free_mini_login_long_btn"))))
        self.test.setEnabled(not login.busy)
        self.forget.setEnabled(not login.busy)
        self.say(self.state, login.text or plain(self.t(
            "free_session_ready_badge" if login.configured else "free_session_missing_badge")))


class Prices(Part):
    def build(self) -> None:
        self.row(self.button("price_reload", self.win.live.reload_prices, FIF.SYNC),
                 self.button("price_import_csv", self._import, FIF.DOCUMENT))

    def shown(self) -> bool:
        return sf._prices(self.s)

    def _import(self) -> None:
        file = self.pick_file("price_import_csv", "CSV (*.csv *.txt);;* (*)")
        if file is not None:
            self.import_file(file)

    def import_file(self, file: Path) -> None:
        path = cfg.DATA_DIR / price_target.OWN_FILE_NAME
        try:
            text = file.read_text(encoding="utf-8-sig", errors="replace")
            found, bad = price_target.parse_csv(text, {g.name: g.appid for g in self.win.games()})
            price_target.save_own(path, {**price_target.load_own(path), **found})
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            return
        self.done(self.t("price_imported", count=len(found), bad=len(bad)))
        self.win.live.refresh_targets()


class BeatTimes(Part):
    def build(self) -> None:
        self.row(self.button("igdb_get_key", lambda: webbrowser.open(beat_times.KEY_PAGE), FIF.LINK),
                 self.button("beat_reload", self.win.live.reload_beat, FIF.SYNC),
                 self.button("beat_import_csv", self._import, FIF.DOCUMENT))

    def shown(self) -> bool:
        return sf._beat_used(self.s)

    def _import(self) -> None:
        file = self.pick_file("beat_import_csv", "CSV (*.csv *.txt);;* (*)")
        if file is not None:
            self.import_file(file)

    def import_file(self, file: Path) -> None:
        path = cfg.DATA_DIR / beat_times.OWN_FILE_NAME
        try:
            text = file.read_text(encoding="utf-8-sig", errors="replace")
            found, bad = beat_times.parse_csv(text, {g.name: g.appid for g in self.win.games()})
            beat_times.save_own(path, {**beat_times.load_own(path), **found})
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            return
        self.done(self.t("beat_imported", count=len(found), bad=len(bad)))
        self.win.live.refresh_targets()


class PaceFriend(Part):
    def build(self) -> None:
        self.check = self.button("pace_check", self._check, FIF.PEOPLE)
        self.row(self.check)
        self.state = self.note()

    def shown(self) -> bool:
        return sf._friend(self.s)

    def _check(self) -> None:
        text, key = self.s.ach_pace_friend, self.s.api_key
        self.check.setEnabled(False)
        self.say(self.state, self.t("pace_checking"))

        def done(res) -> None:
            self.check.setEnabled(True)
            if text != self.s.ach_pace_friend:   # edited meanwhile
                self.say(self.state, "")
            elif isinstance(res, up.FriendError):
                self.say(self.state, self.t("pace_err_" + ("private" if res.code == "no_data" else res.code)))
            elif isinstance(res, Exception):
                self.say(self.state, self.t("pace_err_network"))
            else:
                self.say(self.state, self.t("pace_ok", name=res[1], n=res[2]))

        in_background(self, lambda: up.check_friend(key, text), done)


class DataFolder(Part):
    def build(self) -> None:
        self.mode = ComboBox(self)
        self.mode.addItems([plain(self.t("storage_" + m)) for m in cfg.STORAGE_MODES])
        self.mode.currentIndexChanged.connect(self._chosen)
        self.row(self.mode, self.button("storage_open", self._open, FIF.FOLDER),
                 title=plain(self.t("storage_mode")).rstrip(":"))
        self.path = self.note()
        self.sync()

    def _open(self) -> None:
        cfg.DATA_DIR.mkdir(parents=True, exist_ok=True)
        open_path(cfg.DATA_DIR)

    def _chosen(self, i: int) -> None:
        if i >= 0:
            mode, custom = cfg.STORAGE_MODES[i], ""
            if mode == cfg.STORAGE_CUSTOM:
                custom = self.pick_folder("storage_mode", str(cfg.DATA_DIR))
            if mode != cfg.STORAGE_CUSTOM or custom:
                self.choose(mode, custom)
        self.sync()

    def choose(self, mode: str, custom: str) -> None:
        if (mode, custom) == cfg.load_storage_choice():
            return
        if self.win.live.busy():
            tell(self.win, self.t("busy"), error=True)
            return
        self.win.flush()   # a change that waits for its save belongs into the old folder's file
        self.win.live.call(lambda: self.win.live.engine.move_data(mode, custom), self, lambda _r: self.sync())

    def sync(self) -> None:
        mode = cfg.load_storage_choice()[0]
        self.mode.blockSignals(True)
        self.mode.setCurrentIndex(cfg.STORAGE_MODES.index(mode) if mode in cfg.STORAGE_MODES else 0)
        self.mode.blockSignals(False)
        self.say(self.path, str(cfg.DATA_DIR))


class DoneLists(Part):
    def build(self) -> None:
        self.row(self.button("reset", self._reset, FIF.DELETE))

    def _reset(self) -> None:
        if ask(self.win, self.t("confirm_reset")):
            self.win.live.post(self.win.live.engine.forget_done)


class UpdateCheck(Part):
    def build(self) -> None:
        self.row(self.button("check_updates_now_btn", lambda: self.win.updates.check(manual=True), FIF.SYNC))


class Autostart(Part):
    def build(self) -> None:
        self.box = SwitchButton(self)
        self.box.setOnText(self.t("qt_on"))
        self.box.setOffText(self.t("qt_off"))
        self.box.checkedChanged.connect(self.set)
        self.row(self.box, title=plain(self.t("autostart")))

    def set(self, on: bool) -> None:
        try:
            autostart.set_enabled(on)
        except OSError as exc:
            self.done(self.t("autostart_failed", error=str(exc)), error=True)
            self.sync()
            return
        self.win.set_option("autostart", bool(on))
        self.done(self.t("autostart_on" if on else "autostart_off"))

    def sync(self) -> None:
        self.box.blockSignals(True)
        self.box.setChecked(autostart.is_enabled())
        self.box.blockSignals(False)


class SteamTools(Part):
    ANSWERS = {"restarted": "restart_steam_ok", "shutdown_timeout": "restart_steam_timeout",
               "unsupported": "restart_steam_unsupported", "steam_not_found": "steam_not_found"}

    def build(self) -> None:
        self.buttons = [self.button("cleanup_now_btn", self._clean, FIF.BROOM),
                        self.button("restart_steam_btn", self._restart, FIF.SYNC)]
        self.row(*self.buttons)

    def _steam(self):
        """The Steam folder, or None after telling why it cannot be used now."""
        if self.win.live.busy():
            tell(self.win, self.t("busy"), error=True)
            return None
        folder = find_steam_folder(self.s.steam_path)
        if folder is None:
            tell(self.win, self.t("steam_not_found"), error=True)
        return folder

    def _run(self, work, text) -> None:
        for b in self.buttons:
            b.setEnabled(False)

        def done(res) -> None:
            for b in self.buttons:
                b.setEnabled(True)
            ok, message = (False, str(res)) if isinstance(res, Exception) else text(res)
            self.done(message, error=not ok)

        in_background(self, work, done)

    def _clean(self) -> None:
        folder = self._steam()
        if folder is not None:
            self._run(lambda: cleanup_steam_leftovers(folder), lambda r: (True, self.t(
                "cleanup_done", shader=r.shadercache_removed, reg=r.registry_removed) if r.total
                else self.t("cleanup_nothing")))

    def _restart(self) -> None:
        folder = self._steam()
        if folder is not None and ask(self.win, self.t("confirm_restart_steam")):
            self.log(self.t("restarting_steam"))
            self._run(lambda: restart_steam(folder),
                      lambda r: (r[0], self.t(self.ANSWERS.get(r[1], "restart_steam_error"))))


class OtherDevice(Part):
    def build(self) -> None:
        self.test = self.button("od_test", self._test, FIF.SEARCH)
        self.row(self.test)
        self.state = self.note()

    def _test(self) -> None:
        self.test.setEnabled(False)
        self.say(self.state, self.t("od_testing"))

        def done(res) -> None:
            self.test.setEnabled(True)
            self.say(self.state, f"{res.__class__.__name__}: {res}" if isinstance(res, Exception)
                     else self.describe(res))

        in_background(self, self.win.live.engine.probe_other, done)

    def _game(self, appid: int, name: str) -> str:
        known = next((g.name for g in self.win.games() if g.appid == appid), "")
        return name or known or (f"App {appid}" if appid else self.t("od_nonsteam_game"))

    def describe(self, res: other_device.Result) -> str:
        t = self.t
        hits = ", ".join(t("od_on", game=self._game(h.appid, h.name), device=h.device or t("od_elsewhere"))
                         for h in res.hits)
        lines = [t("od_found", games=hits) if hits else t("od_none") if res.answered else "",
                 " · ".join(f"{t('od_src_' + src)}: {t('od_state_' + res.states[src])}"
                            for src in other_device.SOURCES if src in res.states)]
        for dev in res.devices:
            games = ", ".join(self._game(a, n) for a, n in dev.games[:5])
            if len(dev.games) > 5:
                games += f" … +{len(dev.games) - 5}"
            lines.append(f"• {dev.name}{' (' + t('od_this_pc') + ')' if dev.here else ''}: "
                         + ((games or t("od_idle")) if dev.reachable else t("od_state_error")))
        return "\n".join(line for line in lines if line)


# -- phone remote ------------------------------------------------------------------------------
def qr_pixmap(text: str, size: int, ratio: float = 1.0) -> QPixmap:
    qr = qrcodegen.QrCode.encode_text(text, qrcodegen.QrCode.Ecc.MEDIUM)
    n = qr.get_size() + 4                                   # two white modules around it
    cell = max(1, int(size * ratio) // n)                   # whole pixels: sharp edges for the camera
    side = max(int(size * ratio), cell * n)
    pix = QPixmap(side, side)
    pix.fill(QColor("white"))
    p = QPainter(pix)
    start = (side - cell * qr.get_size()) // 2
    for y in range(qr.get_size()):
        for x in range(qr.get_size()):
            if qr.get_module(x, y):
                p.fillRect(QRect(start + x * cell, start + y * cell, cell, cell), QColor("black"))
    p.end()
    pix.setDevicePixelRatio(ratio)
    return pix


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


class Remote(Part):
    SIZE = 196

    def build(self) -> None:
        t = self.t
        self.state = self.note()
        self.body = QWidget(self)
        lay = QHBoxLayout(self.body)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(18)
        self.qr = QLabel(self.body)
        self.qr.setFixedSize(QSize(self.SIZE, self.SIZE))
        self.qr.setAccessibleName("QR")
        lay.addWidget(self.qr, 0, Qt.AlignmentFlag.AlignTop)
        side = QVBoxLayout()
        side.setSpacing(6)
        lay.addLayout(side, 1)
        for key in ("remote_step1", "remote_step2", "remote_step3"):
            label = CaptionLabel(t(key), self.body)
            label.setWordWrap(True)
            side.addWidget(label)
        code = QHBoxLayout()
        code.addWidget(BodyLabel(plain(t("remote_code")) + ":", self.body))
        self.code = TitleLabel("", self.body)
        self.code.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        code.addWidget(self.code)
        code.addStretch(1)
        side.addLayout(code)
        buttons = QHBoxLayout()
        buttons.addWidget(self.button("remote_new_code", self._new_code, FIF.SYNC))
        buttons.addWidget(self.button("remote_otp_password", self._password, FIF.FINGERPRINT))
        buttons.addStretch(1)
        side.addLayout(buttons)
        side.addWidget(CaptionLabel(plain(t("remote_addresses")), self.body))
        self.places = QVBoxLayout()
        side.addLayout(self.places)
        self.group = QButtonGroup(self)
        self.group.idToggled.connect(lambda _i, on: self._draw() if on else None)
        self.finger = CaptionLabel("", self.body)
        self.finger.setWordWrap(True)
        side.addWidget(self.finger)
        side.addStretch(1)
        self.lay.addWidget(self.body)
        self.addresses: list = []
        self._seen: tuple = ()

    @property
    def server(self):
        server = self.win.live.engine._remote
        return server if server is not None and server.running else None

    def tick(self) -> None:
        s, server = self.s, self.server
        self.body.setVisible(bool(s.remote_enabled and server is not None))
        self.say(self.state, "" if not s.remote_enabled else self.t("remote_active" if server else "remote_off"))
        now = (server, server.encrypted, s.remote_port, s.remote_token, s.remote_pair_secret,
               server.tls.fingerprint if server.encrypted and server.tls else "") if server else ()
        if now != self._seen:
            self._seen = now
            if server is not None:
                self.code.setText(remote_server.pretty_token(s.remote_token))
                in_background(self, remote_server.local_addresses, self._found)

    sync = tick

    def _found(self, addresses) -> None:
        self.addresses = [] if isinstance(addresses, Exception) else addresses
        while self.places.count():
            w = self.places.takeAt(0).widget()
            if w is not None:
                w.deleteLater()
        for b in self.group.buttons():
            self.group.removeButton(b)
        scheme = "https" if self._tls() else "http"
        for i, (ip, kind) in enumerate(self.addresses):
            b = RadioButton(f"{scheme}://{ip}:{self.s.remote_port}   ({self.t('remote_kind_' + kind)})", self.body)
            self.group.addButton(b, i)
            self.places.addWidget(b)
            b.setChecked(i == 0)
        if not self.addresses:
            self.places.addWidget(CaptionLabel(self.t("remote_no_address"), self.body))
        tls = self._tls()
        self.say(self.finger, f"{self.t('remote_fp')}: {remote_tls.pretty_fingerprint(tls.fingerprint)}" if tls else "")
        self._draw()

    def _tls(self):
        server = self.server
        return server.tls if server is not None and server.encrypted else None

    def link(self) -> str:
        i = self.group.checkedId()
        if not 0 <= i < len(self.addresses):
            return ""
        tls = self._tls()
        return remote_server.remote_url(self.addresses[i][0], self.s.remote_port, self.s.remote_token,
                                        tls.fingerprint if tls else "", self.s.remote_pair_secret)

    def _draw(self) -> None:
        link = self.link()
        self.qr.setVisible(bool(link))
        if link:
            self.qr.setPixmap(qr_pixmap(link, self.SIZE, self.devicePixelRatioF()))

    def _new_code(self) -> None:
        if ask(self.win, self.t("remote_new_code_confirm")):
            # a new secret too: phones paired before cannot take over later certificates any more
            self.win.set_option("remote_pair_secret", remote_tls.new_pair_secret())
            self.win.set_option("remote_token", remote_server.generate_token())

    def _password(self) -> None:
        dialog = SecretDialog(self.win)
        if dialog.exec() and not remote_tls.secret_problem(dialog.edit.text()) \
                and ask(self.win, self.t("remote_otp_confirm")):
            self.win.set_option("remote_pair_secret", dialog.edit.text())


# -- AI assistants -----------------------------------------------------------------------------
class AiAppsDialog(MessageBoxBase):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        t = win.t
        self.viewLayout.addWidget(SubtitleLabel(plain(t("ai_other_apps")), self))
        intro = CaptionLabel(t("ai_setup_intro"), self)
        intro.setWordWrap(True)
        self.viewLayout.addWidget(intro)
        self.app = ComboBox(self)
        self.app.addItems([mcp_setup.CLIENT_NAMES[c] for c in mcp_setup.CLIENTS])
        self.viewLayout.addWidget(self.app)
        self.place, self.hint = CaptionLabel("", self), CaptionLabel("", self)
        self.text = PlainTextEdit(self)
        self.text.setReadOnly(True)
        self.text.setLineWrapMode(PlainTextEdit.LineWrapMode.NoWrap)
        self.text.setStyleSheet(self.text.styleSheet() + "\nPlainTextEdit{font-family:Consolas,monospace}")
        self.text.setMinimumSize(620, 240)
        for w in (self.place, self.text, self.hint):
            self.viewLayout.addWidget(w)
        self.place.setWordWrap(True)
        self.hint.setWordWrap(True)
        self.yesButton.setText(plain(t("ai_copy")))
        self.cancelButton.setText(plain(t("coll_close")))
        self.app.currentIndexChanged.connect(self._show)
        self._show(0)

    def _show(self, i: int) -> None:
        client = mcp_setup.CLIENTS[max(0, i)]
        s = self.win.settings
        self.text.setPlainText(mcp_setup.snippet(client, *mcp_setup.stdio_command(),
                                                 ai_server.endpoint_url(s.ai_port), s.ai_key))
        self.place.setText(mcp_setup.CLIENT_PLACES[client])
        kind = {"http": "http", "claude_code": "cli"}.get(client, "file")
        self.hint.setText(self.t("ai_setup_hint_" + kind))


class Ai(Part):
    def build(self) -> None:
        t = self.t
        self.state = self.note()
        self.body = QWidget(self)
        outer, self.lay = self.lay, QVBoxLayout(self.body)   # row() and note() below fill the body
        self.lay.setContentsMargins(0, 0, 0, 0)
        self.lay.setSpacing(8)
        self.row(self.button("ai_connect_claude", self._connect, FIF.ROBOT, primary=True),
                 self.button("ai_other_apps", self._others, FIF.APPLICATION))
        self.note(t("ai_connect_hint"))
        self.address = BodyLabel("", self)
        self.address.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.row(self.address, self.button("ai_copy", lambda: self.copy(ai_server.endpoint_url(self.s.ai_port)),
                                           FIF.COPY), title=plain(t("ai_address")))
        self.key = BodyLabel("", self)
        self.eye = self.button("ai_show", self._eye, FIF.VIEW)
        self.row(self.key, self.eye, self.button("ai_copy", lambda: self.copy(self.s.ai_key), FIF.COPY),
                 self.button("ai_new_key", self._new_key, FIF.SYNC), title=plain(t("ai_key")))
        self.client = self.note()
        self.lay = outer
        self.lay.addWidget(self.body)
        self.visible_key = False

    def tick(self) -> None:
        s, t, server = self.s, self.t, self.win.live.engine._ai
        running = bool(server and server.running)
        self.body.setVisible(bool(s.ai_enabled and running))
        mode = t("ai_mode_control" if s.ai_control else "ai_mode_read")
        self.say(self.state, "" if not s.ai_enabled else f"{t('ai_active')} · {mode}" if running else t("remote_off"))
        self.address.setText(ai_server.endpoint_url(s.ai_port))
        self.key.setText(s.ai_key if self.visible_key else ai_server.mask_key(s.ai_key))
        self.eye.setText(plain(t("ai_hide" if self.visible_key else "ai_show")))
        if server is not None and server.last_client:
            when = time.strftime("%H:%M", time.localtime(server.last_seen)) if server.last_seen else "–"
            self.say(self.client, t("ai_last_client", client=server.last_client, time=when))
        else:
            self.say(self.client, t("ai_no_client"))

    sync = tick

    def _eye(self) -> None:
        self.visible_key = not self.visible_key
        self.tick()

    def _new_key(self) -> None:
        if ask(self.win, self.t("ai_new_key_confirm")):
            self.win.set_option("ai_key", ai_server.generate_key())

    def _connect(self) -> None:
        try:
            files = mcp_setup.install_claude_desktop(*mcp_setup.stdio_command())
        except (mcp_setup.SetupError, OSError) as exc:
            tell(self.win, self.t("ai_connect_failed", error=exc), error=True)
            return
        self.log(self.t("ai_log_connected", file=", ".join(map(str, files))))
        tell(self.win, self.t("ai_connect_done", file=str(files[0]) if files else "–"))

    def _others(self) -> None:
        dialog = AiAppsDialog(self.win)
        if dialog.exec():
            self.copy(dialog.text.toPlainText().strip())


class CommandLine(Part):
    def build(self) -> None:
        for key, word in (("cli_try", "status"), ("cli_serve", "serve")):
            line = LineEdit(self)
            line.setReadOnly(True)
            line.setText(cli.command_text(word))
            line.setCursorPosition(0)
            line.setMinimumWidth(320)
            self.row(line, self.button("ai_copy", lambda x=line: self.copy(x.text()), FIF.COPY),
                     title=plain(self.t(key)).rstrip(":："))


# -- encryption and moving to another computer -------------------------------------------------
class PasswordDialog(MessageBoxBase):
    def __init__(self, win, confirm: bool) -> None:
        super().__init__(win)
        t = self.t = win.t
        self.confirm = confirm
        self.viewLayout.addWidget(SubtitleLabel(t("transfer_password_title"), self))
        intro = CaptionLabel(t("transfer_password_export" if confirm else "transfer_password_import",
                               n=transfer_pack.MIN_PASSWORD), self)
        intro.setWordWrap(True)
        intro.setMinimumWidth(400)
        self.viewLayout.addWidget(intro)
        self.edits = []
        for key in ("transfer_password", "transfer_password_again")[:2 if confirm else 1]:
            edit = PasswordLineEdit(self)
            edit.setPlaceholderText(plain(t(key)).rstrip(":"))
            self.viewLayout.addWidget(edit)
            self.edits.append(edit)
        self.problem = CaptionLabel("", self)
        self.problem.setTextColor("#b3261e", "#ff9c94")
        self.viewLayout.addWidget(self.problem)
        self.cancelButton.setText(t("transfer_cancel"))
        self.yesButton.setText("OK")

    def validate(self) -> bool:   # called by the OK button
        pw = self.edits[0].text()
        if self.confirm and len(pw) < transfer_pack.MIN_PASSWORD:
            self.problem.setText(self.t("transfer_password_short", n=transfer_pack.MIN_PASSWORD))
            return False
        if self.confirm and pw != self.edits[1].text():
            self.problem.setText(self.t("transfer_password_mismatch"))
            return False
        return bool(pw)

    @classmethod
    def get(cls, win, confirm: bool) -> str:
        dialog = cls(win, confirm)
        return dialog.edits[0].text() if dialog.exec() else ""


class Security(Part):
    def build(self) -> None:
        self.state = self.note()
        self.buttons = [self.button("transfer_export", self._export, FIF.SHARE),
                        self.button("transfer_import", self._import, FIF.DOWNLOAD)]
        self.row(*self.buttons)
        self.note(self.t("transfer_hint"))
        self.pattern = f"{plain(self.t('transfer_filetype'))} (*{transfer_pack.SUFFIX})"
        # the key may come from the system's key ring, which can take a moment
        in_background(self, lambda: (key_vault.master_key(), key_vault.vault_name(), key_vault.last_error()),
                      self._show_state)

    def _show_state(self, res) -> None:
        if isinstance(res, Exception):
            self.say(self.state, str(res))
            return
        key, vault, error = res
        name = self.t("vault_" + (vault or "file").replace("-", "_"))
        text = (self.t("security_state_locked", vault=name, error=error or "?") if key is None
                else self.t("security_state_ok", vault=name))
        if key is not None and vault == "file":
            text += " " + self.t("vault_file_warning", path=str(key_vault.key_file()))
        self.say(self.state, text)

    def _busy(self, on: bool) -> None:
        for b in self.buttons:
            b.setEnabled(not on)

    def _export(self) -> None:
        t = self.t
        content = transfer_pack.build_content({k: str(getattr(self.s, k, "") or "") for k in secret_box.SECRET_KEYS},
                                              cfg.DATA_DIR, f"python {__version__}")
        if not content["secrets"]:
            tell(self.win, t("transfer_nothing"), error=True)
            return
        password = PasswordDialog.get(self.win, confirm=True)
        target = password and self.pick_target("transfer_export", transfer_pack.default_name(), self.pattern)
        if not target:
            return
        if not target.suffix:
            target = target.with_suffix(transfer_pack.SUFFIX)
        self._busy(True)

        def done(res) -> None:
            self._busy(False)
            if isinstance(res, Exception):
                tell(self.win, str(res), error=True)
            else:
                self.done(t("transfer_exported", file=target.name, n=len(content["secrets"])))

        in_background(self, lambda: transfer_pack.write_file(target, content, password), done)

    def _import(self) -> None:
        source = self.pick_file("transfer_import", self.pattern + ";;* (*)")
        password = PasswordDialog.get(self.win, confirm=False) if source else ""
        if source and password:
            self._busy(True)
            in_background(self, lambda: transfer_pack.read_file(source, password), self._imported)

    def _imported(self, content) -> None:
        self._busy(False)
        t = self.t
        if isinstance(content, Exception):
            wrong = isinstance(content, transfer_pack.TransferError) and content.code == "password"
            tell(self.win, t("transfer_wrong_password" if wrong else "transfer_bad_file"), error=True)
            return
        secrets = transfer_pack.secrets_of(content)
        try:
            files = transfer_pack.restore_files(content, cfg.DATA_DIR)
        except (OSError, safe_store.StoreError) as exc:
            tell(self.win, str(exc), error=True)
            return
        if secrets.get("free_sessionid") or secrets.get("free_steam_login_secure"):
            self.win.set_option("free_save_cookies", True)
        for key, value in secrets.items():
            self.win.set_option(key, value)
        text = t("transfer_imported", n=len(secrets))
        self.done(text + (" " + t("transfer_imported_remote") if files else ""))
        self.page.sync()


PARTS: dict[str, type[Part]] = {
    "compare_modes": CompareModes, "steam_login": Login, "cookie_help": CookieHelp, "prices": Prices,
    "beat_times": BeatTimes,
    "pace_friend": PaceFriend, "ach_count": AchievementCount, "storage": DataFolder, "done_lists": DoneLists,
    "autostart": Autostart, "update_check": UpdateCheck, "steam_tools": SteamTools, "schedule": ScheduleRules, "other_device": OtherDevice,
    "remote": Remote, "ai": Ai, "cli": CommandLine, "cache_place": CachePlace, "cache_table": CacheTable,
    "catalog": CatalogPart, "profile_check": ProfileCheck, "catalog_stats": CatalogStatistics, "security": Security,
    "accounts": Accounts, "account_backups": AccountBackups,
}
