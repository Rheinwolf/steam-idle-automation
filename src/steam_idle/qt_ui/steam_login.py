"""The Steam web login of the window: Mini-Browser, check, renewal from its profile."""
from __future__ import annotations

import threading

from PySide6.QtCore import QObject, Signal

from .. import config as cfg
from ..debug_log import get_logger
from ..freepackages import SteamWebSession, verify_session
from ..steam_login import capture_steam_login, clear_login_profile, refresh_steam_cookies_headless
from .common import ask, in_background, plain


class SteamLogin(QObject):
    status = Signal(str)       # line for the page
    changed = Signal()         # busy or signed in changed

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.busy = False
        self.text = ""
        self._stop = threading.Event()

    @property
    def configured(self) -> bool:
        s = self.win.settings
        return bool(s.free_sessionid and s.free_steam_login_secure)

    def _say(self, text: str, log: bool = True) -> None:
        self.text = text
        self.status.emit(text)
        if log:
            self.win.live.engine.log(text)

    def _set_busy(self, busy: bool) -> None:
        self.busy = self.win.live.engine.login_busy = busy
        self.changed.emit()

    def _take(self, sessionid: str, secure: str) -> None:
        """Into the settings; saving leaves both out of config.json unless "remember" is on."""
        self.win.set_option("free_sessionid", sessionid)
        self.win.set_option("free_steam_login_secure", secure)

    def sign_in(self) -> None:
        """Open the Mini-Browser; a second click cancels it."""
        if self.busy:
            self._stop.set()
            return
        t, old = self.win.t, self.win.settings.free_steam_login_secure
        self._stop.clear()
        self._set_busy(True)
        self._say(t("free_mini_login_opening"))

        def on_status(phase: str) -> None:   # worker thread; a signal is safe from there
            if phase == "waiting_login":
                self.text = t("free_mini_login_waiting")
                self.status.emit(self.text)

        def done(res) -> None:
            if isinstance(res, Exception):
                self._say(t("free_mini_login_fail", reason=res.__class__.__name__))
            elif res.ok:
                self._take(res.sessionid, res.steam_login_secure)
                self._say(t("free_mini_login_ok", user=res.account_name))
                if not res.remembered:
                    self.win.live.engine.log(t("free_login_not_kept"))
            else:
                self._say(t("free_mini_login_cancelled") if res.cancelled
                          else t("free_mini_login_fail", reason=res.reason))
            self._set_busy(False)

        in_background(self, lambda: capture_steam_login(
            cfg.LOGIN_PROFILE_DIR, headless=False, timeout_seconds=300.0, ignore_expired_token=old,
            stop_event=self._stop, on_status=on_status), done)

    def restore(self) -> None:
        """No cookies after a start or an update: read them quietly from the Mini-Browser's own login."""
        engine = self.win.live.engine
        if self.busy or self.configured or not engine.free.saved_login() or engine.account_busy:
            return
        if engine.free.claiming:
            return      # Free Packages went on after an update and gets the login itself (v1.8.1)
        self._stop.clear()
        self._set_busy(True)

        def done(res) -> None:
            if isinstance(res, Exception) or not res.ok:
                get_logger().info("login", "restore from profile: not signed in there")
            elif not self.configured:
                self._take(res.sessionid, res.steam_login_secure)
                self._say(self.win.t("free_login_restored", user=res.account_name))
            self._set_busy(False)

        in_background(self, lambda: refresh_steam_cookies_headless(
            cfg.LOGIN_PROFILE_DIR, stop_event=self._stop, timeout_seconds=20.0), done)

    def verify(self) -> bool:
        """Ask Steam whether the login still works. False = there is none."""
        s, t = self.win.settings, self.win.t
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        if self.busy or not session.is_configured:
            return self.busy
        self._set_busy(True)
        self._say(t("free_verify_checking"), log=False)

        def done(res) -> None:
            ok, info = (False, res.__class__.__name__) if isinstance(res, Exception) else res
            if ok and session.sessionid and session.sessionid != s.free_sessionid:
                self.win.set_option("free_sessionid", session.sessionid)
            self._say(t("free_verify_ok", user=info) if ok else t("free_verify_fail", reason=info))
            self._set_busy(False)

        in_background(self, lambda: verify_session(session), done)
        return True

    def forget_profile(self) -> None:
        """Asks first (v3.8.5): without the profile the login cannot renew itself any more."""
        t = self.win.t
        if not cfg.LOGIN_PROFILE_DIR.is_dir():
            self._say(t("free_clear_profile_none"), log=False)
            return
        if not ask(self.win, t("free_clear_profile_confirm"), plain(t("free_clear_profile_btn"))):
            return
        clear_login_profile(cfg.LOGIN_PROFILE_DIR)
        self._say(self.win.t("free_clear_profile_done"))

    def stop(self) -> None:
        self._stop.set()
