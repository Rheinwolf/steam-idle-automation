"""Runs the event helper behind a window (v4.0.5) – no window in here.

Both Python windows own one :class:`EventDesk`: it knows when it is time, works on a thread of its
own and hands the news back to the window's thread, the log, the PC message and the phone.
"""

from __future__ import annotations

import threading
import time
from typing import Any, Callable, Optional

from . import config as cfg, event_helper as eh
from .card_farming import CommunitySession, steamid_from_login_secure
from .debug_log import dlog_warn
from .i18n import steam_language
from .wishlist import default_country

LOOK_SECONDS = 60.0         # how often to ask whether it is time
FIRST_SECONDS = 30.0        # the start of the program has more important things to do


class EventDesk:
    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str], None] = lambda _t, _x: None,
                 blocked: Callable[[], bool] = lambda: False, helper: Optional[eh.Helper] = None) -> None:
        self._settings, self._tr, self.log, self.post, self.changed = settings, tr, log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self.helper = helper or eh.Helper(
            lambda: cfg.DATA_DIR, community=lambda sid, secure: CommunitySession(sid, secure).open)
        self.live: Optional[eh.Report] = None       # while the queue is running
        self.problem = ""                           # last error written into the log
        self._thread: Optional[threading.Thread] = None
        self._next: Optional[float] = None

    # -- questions ---------------------------------------------------------------------------
    @property
    def running(self) -> bool:
        return self._thread is not None

    @property
    def signed_in(self) -> bool:
        return bool(self._settings().free_steam_login_secure.strip())

    def account(self) -> str:
        s = self._settings()
        return str(steamid_from_login_secure(s.free_steam_login_secure) or s.steam_id.strip())

    def view(self) -> eh.Overview:
        return self.helper.view(self.account())

    def lines(self) -> list[str]:
        t = self._tr()
        if self.running:
            rep = self.live
            return [t("ev_running", apps=rep.apps, queues=rep.queues) if rep is not None else t("ev_checking")]
        return eh.overview_lines(t, self.view(), self.helper.clock(), signed_in=self.signed_in)

    def dates(self) -> list[str]:
        return eh.event_lines(self._tr(), self.view(), self.helper.clock())

    def status(self) -> dict[str, Any]:
        """For the phone and the AI interface."""
        view, now = self.view(), self.helper.clock()
        r = view.reward
        return {"mode": self._settings().event_mode, "running": self.running,
                "items_total": r.total if r is not None else 0, "items_earned": view.earned,
                "ends": r.end if r is not None else 0, "checked": int(view.checked), "error": view.error,
                "events": [{"kind": e.kind, "name": e.name, "start": e.start, "end": e.end, "now": e.running(now)}
                           for e in view.events if not e.cancelled][:8]}

    # -- jobs, on the window's thread ------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next:
            return
        self._next = now + LOOK_SECONDS
        if not self.running and not self.blocked() and self.helper.due(eh.options_from(self._settings()), self.account()):
            self.start()

    def options_changed(self) -> None:
        self._next = 0.0
        if self.running and self._settings().event_mode == "off":
            self.stop()

    def start(self, run: Optional[bool] = None) -> bool:
        """``run``: True = go through the queue now, False = only look, None = as the options say."""
        if self.running or self.blocked():
            return False
        s, t = self._settings(), self._tr()
        opts, account, manual = eh.options_from(s), self.account(), run is not None
        login = {"sessionid": s.free_sessionid, "login_secure": s.free_steam_login_secure}
        language, country = steam_language(t.language), s.wishlist_country or default_country()
        self.helper.stop.clear()
        self.live = eh.Report() if run else None

        def progress(rep: eh.Report) -> None:
            def show() -> None:
                if self.running:
                    self.live = rep
                    self.changed()
            self.post(show)

        def work() -> None:
            try:
                out = self.helper.round(opts, account=account, language=language, country=country, run=run,
                                        progress=progress, **login)
            except Exception as exc:  # noqa: BLE001 - tried again next time
                dlog_warn("events", f"{exc.__class__.__name__}")
                out = eh.Outcome(eh.Overview(error=eh.CHANGED), (), eh.Report(error=eh.CHANGED) if run else None)
            self.post(lambda: self._done(out, opts, manual))

        self._thread = threading.Thread(target=work, name="events", daemon=True)
        self._thread.start()
        self.changed()
        return True

    def stop(self, wait: float = 0.0) -> None:
        self.helper.stop.set()
        thread = self._thread
        if wait and thread is not None:
            thread.join(wait)

    def _done(self, out: eh.Outcome, opts: dict[str, Any], manual: bool) -> None:
        t = self._tr()
        self._thread, self.live = None, None
        texts = []
        if out.report is not None:
            text = eh.report_text(t, out.report, out.overview)
            did = out.report.apps or out.report.sticker
            if text and (did or manual or out.report.error and out.report.error != self.problem):
                self.log(text)
                if did or out.report.error:
                    texts.append(text)
        if out.overview.error and not (out.report is not None and out.report.error):
            if out.overview.error != self.problem:  # the look failed, there was nothing to run
                self.log(t("ev_err_" + out.overview.error))
                if out.report is not None:
                    texts.append(t("ev_err_" + out.overview.error))
        elif manual and out.report is None:
            self.log(eh.overview_lines(t, out.overview, time.time(), signed_in=self.signed_in)[0])
        self.problem = out.overview.error or (out.report.error if out.report is not None else "")
        for n in out.notices:
            text = eh.notice_text(t, n)
            self.log(text)
            texts.append(text)
        if texts:
            title, text = t("ev_title"), "\n".join(texts)
            if opts["event_desktop"]:
                self.desktop(title, text)
            if opts["event_phone"]:
                self.phone(title, text)
            self.out(title, text)
        self.changed()
