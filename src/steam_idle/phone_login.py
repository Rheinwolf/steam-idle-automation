"""The Steam sign-in handed to the phone (v2.0.3): what the phone remote may ask for and what it is told.

The PC starts Steam's own QR sign-in (:mod:`qr_login`). The phone app fetches the address of the code over the
encrypted pairing; the PC receives the login directly from Steam. The address goes nowhere else: not into the log,
not into an event, not to ntfy.

v3.7.3: the Steam app no longer takes an address another app opens ("please scan the QR code again"), it wants a code
in front of its camera. So the PC shows the code on its own screen and the phone app sends its user there.
"""
from __future__ import annotations

import threading
import time
import urllib.parse
from pathlib import Path
from typing import Any, Callable, NamedTuple, Optional

from . import community_login, login_pause, qr_login, steam_login
from .debug_log import dlog_warn

START, CANCEL = "steam_login_start", "steam_login_cancel"
SWITCHES = {"phone_login": True, "phone_login_keep": True, "phone_login_notify": True, "phone_login_screen": True,
            "phone_login_warn": True}
MINUTES = (qr_login.TIMEOUT_MINUTES_DEFAULT, qr_login.TIMEOUT_MINUTES_MIN, qr_login.TIMEOUT_MINUTES_MAX)

IDLE, STARTING, DONE, FAILED = "idle", "starting", "done", "failed"
# What the overview of the phone shows: may it sign in, and must it?
OFF, OK, NONE, NEEDED, RUNNING = "off", "ok", "none", "needed", "running"

_REASONS = {qr_login.ERR_NETWORK: "network", qr_login.ERR_DENIED: "denied", qr_login.ERR_EXPIRED: "timeout",
            qr_login.ERR_TIMEOUT: "timeout", qr_login.ERR_RATE_LIMITED: "rate_limited",
            qr_login.ERR_VERIFY: "verify", qr_login.ERR_ACCOUNT: "account"}


def clean_name(value: Any) -> str:
    """The name from the settings; "" stands for the automatic one."""
    text = str(value or "").strip()
    return qr_login.device_name(text) if text else ""


def cookie_alive(secure: str, now: float) -> bool:
    """False once the date inside a login cookie has passed; a cookie without one counts as good."""
    ends = qr_login.token_expires(urllib.parse.unquote(secure or "").rpartition("||")[2])
    return bool(secure) and (not ends or ends > now)


class View(NamedTuple):
    """For the window with the code on this PC."""
    phase: str
    url: str
    device: str
    left: int       # seconds


class PhoneLogin:
    """``take(sessionid, secure, account name)`` puts a new login into the settings and ``post`` runs it where that is allowed;
    ``waiting()`` = Free Packages stands still for want of a login; ``blocked()`` = nothing may start now;
    ``tell(title, text)`` = a short message to the phone, ``warn(title, text)`` = one on this PC;
    ``show(True/False)`` opens or closes the window with the code, ``None`` = there is no screen."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]],
                 take: Callable[[str, str, str], None], *, folder: Callable[[], Path],
                 log: Callable[[str], None] = lambda _text: None,
                 post: Callable[[Callable[[], None]], None] = lambda fn: fn(),
                 tell: Callable[[str, str], None] = lambda _title, _text: None,
                 waiting: Callable[[], bool] = lambda: False, blocked: Callable[[], bool] = lambda: False,
                 warn: Callable[[str, str], None] = lambda _title, _text: None,
                 show: Optional[Callable[[bool], None]] = None,
                 login: Callable[..., qr_login.QrLoginResult] = qr_login.run_qr_login,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._take, self._folder = settings, tr, take, folder
        self._log, self._post, self._tell, self._warn, self._show = log, post, tell, warn, show
        self._waiting, self._blocked, self._login, self._clock = waiting, blocked, login, clock
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._run = 0               # counts the sign-ins, so a late answer of an old one changes nothing
        self._phase, self._url, self._text, self._name, self._until = IDLE, "", "", "", 0.0
        self.thread: Optional[threading.Thread] = None

    # -- questions of the phone ------------------------------------------------------------------
    @property
    def busy(self) -> bool:
        return self._phase not in (IDLE, DONE, FAILED)

    def state(self) -> str:
        """For ``status.free.login``."""
        s = self._settings()
        if not s.phone_login:
            return OFF
        if self.busy:
            return RUNNING
        if self._waiting():
            return NEEDED
        return OK if s.free_sessionid and cookie_alive(s.free_steam_login_secure, self._clock()) else NONE

    @property
    def screen(self) -> bool:
        """Does this PC show the code?"""
        return self._show is not None and bool(self._settings().phone_login_screen)

    def view(self) -> Optional[View]:
        """What the window shows; ``None`` = nothing to show (any more)."""
        with self._lock:
            if not self.busy or not self.screen:
                return None
            return View(self._phase, self._url, self._name, max(0, int(self._until - self._clock())))

    def ends(self) -> int:
        """For ``status.free.login_ends``: the login works and ends at this time without a new one; 0 = all is well."""
        s = self._settings()
        return login_pause.ends_for_good(s.free_steam_login_secure, steam_login.renewable, self._clock()) if s.free_sessionid else 0

    def answer(self, encrypted: bool) -> dict:
        """``GET /api/v1/steam_login``. The address of the code only ever travels over the encrypted line."""
        s, t = self._settings(), self._tr()
        with self._lock:
            busy = self.busy
            return {"enabled": bool(s.phone_login), "encrypted": bool(encrypted), "login": self.state(),
                    "state": self._phase, "url": self._url if encrypted and busy else "",
                    "device": self._name if busy else qr_login.device_name(s.phone_login_name),
                    "seconds_left": max(0, int(self._until - self._clock())) if busy else 0,
                    "screen": self.screen, "text": self._text if encrypted else t("pl_plain")}

    def action(self, name: str, encrypted: bool) -> Optional[dict]:
        """``None`` = not an action of this module."""
        t = self._tr()
        if name == CANCEL:
            self.stop()
            return {"ok": True, "message": t("pl_cancelled")}
        if name != START:
            return None
        if not self._settings().phone_login:
            return {"ok": False, "error": t("pl_off")}
        if not encrypted:
            return {"ok": False, "error": t("pl_plain")}
        if self._blocked():
            return {"ok": False, "error": t("acc_busy")}
        if not self.busy:
            self._start()
        return {"ok": True}

    # -- one sign-in -------------------------------------------------------------------------------
    def _start(self) -> None:
        s = self._settings()
        with self._lock:
            self._run += 1
            run, stop = self._run, threading.Event()
            self._stop = stop
            minutes = qr_login.clamp_timeout(s.phone_login_minutes)
            self._phase, self._url, self._text = STARTING, "", ""
            self._name, self._until = qr_login.device_name(s.phone_login_name), self._clock() + minutes * 60
        self._log(self._tr()("pln_started"))
        self.thread = threading.Thread(target=self._work, args=(run, stop, self._name, minutes), name="phone-login",
                                       daemon=True)
        self.thread.start()
        self._window()

    def _window(self) -> None:
        if self._show is not None:
            self._show(self.view() is not None)

    def _event(self, run: int, event: qr_login.QrEvent) -> None:
        with self._lock:
            if run == self._run and self.busy:
                self._phase = event.phase
                self._url = event.url or (self._url if event.phase != qr_login.PHASE_FINISHING else "")

    def _work(self, run: int, stop: threading.Event, name: str, minutes: int) -> None:
        try:
            res = self._login(name, timeout_minutes=minutes, stop_event=stop, on_event=lambda e: self._event(run, e),
                              steam_id=lambda: self._settings().steam_id)
        except Exception as exc:  # noqa: BLE001 - the phone must never wait for a thread that is gone
            dlog_warn("login", f"phone login ended unexpectedly: {exc.__class__.__name__}")
            res = qr_login.QrLoginResult(ok=False, reason=qr_login.ERR_PROTOCOL)
        self._post(lambda: self._finish(run, stop, res))

    def _finish(self, run: int, stop: threading.Event, res: qr_login.QrLoginResult) -> None:
        t = self._tr()
        if run != self._run or stop.is_set() or self._blocked():
            res = qr_login.QrLoginResult(ok=False, reason=qr_login.ERR_CANCELLED, cancelled=True)
        if run != self._run:
            return
        if res.ok:
            if self._settings().phone_login_keep:
                steam_login.set_renewable(qr_login.save_token(self._folder(), res.refresh_token) or None)
            else:
                qr_login.drop_token(self._folder())
                steam_login.set_renewable(None)
            if res.community_secure:
                community_login.remember(res.community_secure)
            self._take(res.sessionid, res.steam_login_secure, res.account_name)
            text = t("pl_ok", user=res.account_name)
        else:
            text = t("pl_cancelled") if res.cancelled else t("pl_err_" + _REASONS.get(res.reason, "protocol"))
        with self._lock:
            self._phase = DONE if res.ok else IDLE if res.cancelled else FAILED
            self._url, self._text = "", "" if res.cancelled else text
        self._window()
        if not res.cancelled:
            self._log(text)

    def stop(self) -> None:
        """Cancel: from the phone, before an account switch and when the program ends."""
        with self._lock:
            if not self.busy:
                return
            self._stop.set()
            self._run += 1
            self._phase, self._url, self._text = IDLE, "", ""
        self._window()
        self._log(self._tr()("pl_cancelled"))

    # -- news from the program -----------------------------------------------------------------------
    def needed(self) -> None:
        """Free Packages has just stopped for want of a login."""
        s, t = self._settings(), self._tr()
        if s.phone_login and s.phone_login_notify:
            self._tell(t("pl_need_title"), t("pl_need_text"))

    def ends_soon(self, hours: int) -> None:
        """The login cannot renew itself any more but still works: time to say so."""
        s, t = self._settings(), self._tr()
        if not s.phone_login_warn:
            return
        title, text = t("pl_end_title"), t("pl_end_text", hours=hours)
        self._log(f"{title}: {text}")
        self._warn(title, text)
        if s.phone_login and s.phone_login_notify:
            self._tell(title, text)

    def options_changed(self) -> None:
        s = self._settings()
        self._window()
        if not s.phone_login:
            self.stop()
        if not (s.phone_login and s.phone_login_keep):
            qr_login.drop_token(self._folder())
