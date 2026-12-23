"""Automatic updates in the classic window (v4.2.0): when to look, a good moment, the notice before it.

The rules live in :mod:`update_auto` and :mod:`update_watch`; here is only what a Tk window adds.
"""
from __future__ import annotations

import sys
import threading
import time
import tkinter as tk
from tkinter import ttk
from typing import Callable, Optional

from . import __version__, config as cfg, handoff, self_update, update_auto, update_permission, update_tools, update_watch
from .debug_log import dlog_warn

TICK_MS = 1000
FIRST_TICK_MS = 4000


class AutoUpdateMixin:
    """Needs the update methods of ``App`` (``_update_ready``, ``_apply_self_update`` …)."""

    # -- start and heartbeat -------------------------------------------------------------------
    def _auto_update_init(self) -> None:
        self._watch = update_watch.Watch(cfg.DATA_DIR)
        self._auto = update_auto.Auto(cfg.DATA_DIR)
        self._auto_alone: Optional[bool] = None     # can this copy install by itself? None = not asked yet
        self._update_quiet = False                  # the change that is running was started by nobody
        self._notice: Optional[ttk.Frame] = None
        self._notice_text = tk.StringVar(self.root)
        self.root.after(FIRST_TICK_MS, self._auto_tick)

    def _auto_tick(self) -> None:
        if getattr(self, "_closing", False) or getattr(self, "_closing_for_update", False):
            return
        try:
            self._auto_step()
        except tk.TclError:
            pass
        self.root.after(TICK_MS, self._auto_tick)

    def _auto_step(self) -> None:
        s, front = self.settings, self._window_in_front()
        self._auto.see(front)
        idle = not (self._update_applying or self._update_downloading or getattr(self, "_update_checking", False))
        opts = update_tools.options(s)
        looking = update_auto.looks(s)
        self._watch.listen(opts, looking)
        if idle and looking and self._watch.due(opts):
            self.on_check_updates(manual=False)
            return
        ready = self._update_ready
        if s.update_mode != update_auto.AUTO or ready is None or self._update_applying:
            self._show_count(None)
            return
        if self._auto_alone is None:
            self._auto_alone = False        # asked once; the answer comes in a moment
            self._ask_alone()
        if not self._auto_alone:
            self._show_count(None)
            return
        info = ready[0]
        facts = self._auto.facts(info.version, info.published, front=front, away_minutes=update_auto.away_minutes(),
                                 games=self._running_game_count(), dialog=self._question_open(), work=self._tied_up())
        step = self._auto.tick(opts, facts)
        self._show_count(info.version if step == "count" else None)
        if step == update_auto.GO:
            self._install_quietly()

    # -- how things stand ------------------------------------------------------------------------
    def _window_in_front(self) -> bool:
        try:
            return self.root.focus_displayof() is not None
        except (KeyError, tk.TclError):     # an open list of a combobox has no Python widget
            return True

    def _question_open(self) -> bool:
        """A window of ours on top of the main window, or a message box of Windows (it locks the main window)."""
        for w in self.root.winfo_children():
            if isinstance(w, tk.Toplevel) and w.winfo_viewable() and not w.wm_overrideredirect():
                return True
        if self.root.grab_current() is not None:
            return True
        if sys.platform == "win32":
            import ctypes
            user32 = ctypes.windll.user32
            return not user32.IsWindowEnabled(user32.GetParent(self.root.winfo_id()))
        return False

    def _tied_up(self) -> bool:
        """Something runs that a new version could not carry on with, or that needs a moment to come to a break."""
        free = "" if not self.pipeline_active else update_auto.FREE_REST if self._free_rest else update_auto.FREE_BUSY
        return bool(self._stop_quitting or self._auto.free_blocks(free) or self._account_busy or self.card_farmer is not None or self._login_active
                    or self._free_scan_active
                    or any(s is not None and s.fixed_seconds is not None
                           for s in (self.playtime_scheduler, self.ach_scheduler)))

    def _window_stands(self) -> str:
        if self._in_tray:
            return "tray"
        if self.root.state() == "iconic":
            return "minimized"
        return "front" if self._window_in_front() else "behind"

    def _restart_extra(self) -> dict:
        free = self._free_note()
        rest = self._stop_hold.note(time.monotonic()) if self._stop_hold is not None else None
        extra = {"stop_hold": rest} if rest else {}     # v4.4.0: what was stopped stays stopped
        try:
            return {**update_tools.window_extra(self._window_stands(), f"tab{self.tabs.index('current')}",
                                                self._update_quiet, free), **extra}
        except (AttributeError, tk.TclError):
            return {**({"free": free} if free else {}), **extra}

    def _free_note(self) -> Optional[dict]:
        """Free Packages is running: what the next version needs to carry on there (v4.2.3)."""
        if not self.pipeline_active or self.pipeline_stop.is_set():
            return None
        return handoff.free_note(self._free_rest, self._free_session_claimed, self._free_imported_subids)

    def _come_back(self, extra: dict, old: str) -> None:
        """Stand where the window of the old version stood, and never jump into the picture."""
        if self._stop_hold is not None:
            self._stop_hold.restore(extra.get("stop_hold"), time.monotonic())
        page, state = str(extra.get("page") or ""), str(extra.get("window") or "front")
        if page.startswith("tab") and page[3:].isdecimal() and int(page[3:]) < self.tabs.index("end"):
            self.tabs.select(int(page[3:]))
        if state != "front":
            see_through = self._alpha(0.0)

            def place() -> None:            # after the remembered size and monitor were restored
                if state == "tray" and self._hide_to_tray():
                    pass
                elif state == "behind":
                    self.root.lower()
                else:
                    self.root.iconify()
                if see_through:
                    self._alpha(1.0)

            self.root.after(500, place)
        if extra.get("auto") and self.settings.update_tell_after and old != __version__:
            text = self.t("upd_auto_done", version=__version__, old=old)
            self.root.after(2500, lambda: self._show_notice(
                text, ((self.t("upd_log_btn"), lambda: (self._show_notice(None), self._show_changelog())),
                       (self.t("free_skipped_close"), lambda: self._show_notice(None))), tell=True))

    def _alpha(self, value: float) -> bool:
        try:
            self.root.attributes("-alpha", value)
            return True
        except tk.TclError:
            return False

    # -- install by itself -------------------------------------------------------------------------
    def _ask_alone(self, then: Optional[Callable[[], None]] = None) -> None:
        """Would Windows ask before a change? Also called after the permission was given or taken back."""
        def work() -> None:
            try:
                alone = update_tools.installs_alone()
            except Exception as exc:  # noqa: BLE001
                dlog_warn("update", f"cannot tell whether this copy may update by itself: {exc}")
                alone = False

            def answer() -> None:
                self._auto_alone = alone
                if then is not None:
                    then()

            self.events.put(("call", answer))

        threading.Thread(target=work, name="update-may", daemon=True).start()

    def _tell_ready(self, version: str) -> None:
        """A version is loaded and nobody asked for it: tell, or wait for a good moment."""
        if self.settings.update_mode != update_auto.AUTO:
            self._append(self.t("update_ready_log", version=version))
            self._tray_tell(self.t("update_ready_log", version=version))
            return

        def answer() -> None:
            text = self.t("upd_auto_wait" if self._auto_alone else "upd_auto_locked", version=version)
            self._append(text)
            if not self._auto_alone:
                self._tray_tell(text)

        self._ask_alone(answer)

    def _install_quietly(self) -> None:
        ready = self._update_ready
        self._show_notice(None)
        if ready is None:
            return
        info, path = ready
        if not path.is_file():              # somebody tidied the temp folder up
            self._update_ready = None
            self._start_update_download(info)
            return
        self._auto.remember(info.version)
        self._append(self.t("update_applying", version=info.version))
        self._apply_self_update(quietly=True)

    def _show_count(self, version: Optional[str]) -> None:
        """The notice before it starts, with a way out."""
        if version is None:
            if self._notice is not None and self._notice.count:     # type: ignore[attr-defined]
                self._show_notice(None)
            return
        text = self.t("upd_auto_count", version=version, seconds=self._auto.left)
        if self._notice is not None and self._notice.count:         # type: ignore[attr-defined]
            self._notice_text.set(text)
            return
        self._show_notice(text, ((self.t("upd_auto_now"), self._install_quietly),
                                 (self.t("upd_auto_later"), self._update_later)), tell=True, count=True)

    def _update_later(self) -> None:
        self._auto.later(update_tools.options(self.settings))
        self._show_notice(None)

    def _show_notice(self, text: Optional[str], buttons: tuple = (), tell: bool = False, count: bool = False) -> None:
        """A line above the tabs that stays until something is pressed."""
        if self._notice is not None:
            self._notice.destroy()
            self._notice = None
        if text is None:
            return
        bar = self._notice = ttk.Frame(self.root, padding=(16, 6, 16, 6))
        bar.count = count                                           # type: ignore[attr-defined]
        for label, command in reversed(buttons):
            ttk.Button(bar, text=label, command=command).pack(side="right", padx=(8, 0))
        self._notice_text.set(text)
        ttk.Label(bar, textvariable=self._notice_text, wraplength=760, justify="left").pack(side="left", fill="x", expand=True)
        bar.pack(fill="x", before=self.tabs)
        if tell:
            self._tray_tell(text)

    def _tray_tell(self, text: str) -> None:
        if self._in_tray:
            try:
                self._tray_icon.notify(self.t("update_title"), text)  # type: ignore[union-attr]
            except Exception:  # noqa: BLE001
                pass

    # -- settings: one question of Windows for good --------------------------------------------------
    def _build_update_permission(self, parent: ttk.Frame) -> None:
        copy = self_update.detect_copy()
        if not (update_permission.protected(copy) and self_update.needs_elevation(copy)):
            return
        t = self.t
        box = ttk.Frame(parent)
        box.pack(anchor="w", pady=(6, 4))
        state = tk.StringVar(box)
        ttk.Label(box, text=t("upd_perm_title")).pack(anchor="w")
        ttk.Label(box, textvariable=state, wraplength=780, justify="left").pack(anchor="w")
        row = ttk.Frame(box)
        row.pack(anchor="w", pady=(2, 2))
        ttk.Label(box, text=t("upd_perm_hint"), style="Muted.TLabel", wraplength=780, justify="left").pack(anchor="w")

        def background(job: Callable[[], object], then: Callable[[object], None]) -> None:
            def work() -> None:
                try:
                    res: object = job()
                except Exception as exc:  # noqa: BLE001
                    res = exc
                self.events.put(("call", lambda: then(res)))
            threading.Thread(target=work, name="update-permission", daemon=True).start()

        def look() -> None:
            background(lambda: update_permission.granted(copy), show)

        def show(given: object) -> None:
            if not box.winfo_exists():
                return
            state.set(t("upd_perm_on" if given is True else "upd_perm_off"))
            for btn, mine in ((allow, given is not True), (revoke, given is True)):
                btn.state(["!disabled"])
                btn.pack(side="left") if mine else btn.pack_forget()

        def change(on: bool) -> None:
            for btn in (allow, revoke):
                btn.state(["disabled"])

            def done(res: object) -> None:
                if isinstance(res, Exception):
                    self._append(t("upd_perm_failed", error=str(res)))
                    self.status.set(t("upd_perm_failed", error=str(res)))
                look()
                self._ask_alone()

            background(lambda: update_permission.ask(on, copy), done)

        allow = ttk.Button(row, text=t("upd_perm_allow_btn"), command=lambda: change(True))
        revoke = ttk.Button(row, text=t("upd_perm_revoke_btn"), command=lambda: change(False))
        look()
