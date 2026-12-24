"""Going back to an older version in the classic window (v4.6.3); the rules are in :mod:`version_back`."""
from __future__ import annotations

import threading
import tkinter as tk
import webbrowser
from tkinter import messagebox, ttk
from typing import Any, Callable

from . import __version__, self_update, update_tools, updater, version_back as back
from .debug_log import dlog_error, dlog_info

SECOND_MS = 1000


class Warning10(tk.Toplevel):
    """"Continue" can only be pressed after :data:`version_back.WAIT_SECONDS` seconds. ``agreed`` is the answer."""

    def __init__(self, parent: tk.Misc, t: Callable[..., str], version: str, lines: list[str], bg: str) -> None:
        super().__init__(parent)
        self.t, self.agreed, self.left = t, False, back.WAIT_SECONDS
        self.title(t("vb_title"))
        self.configure(bg=bg)
        self.transient(parent)      # type: ignore[arg-type]
        self.resizable(False, False)
        ttk.Label(self, text=t("vb_head", version=version, current=__version__), font=("Segoe UI", 13, "bold"),
                  padding=(18, 16, 18, 6), wraplength=560, justify="left").pack(anchor="w")
        for line in lines:
            ttk.Label(self, text=line, padding=(18, 4), wraplength=560, justify="left").pack(anchor="w")
        bar = ttk.Frame(self, padding=(18, 14, 18, 16))
        bar.pack(fill="x")
        cancel = ttk.Button(bar, text=t("close_ask_cancel"), command=self.destroy)
        cancel.pack(side="right")
        self.go = ttk.Button(bar, style="Accent.TButton", command=self._agree)
        self.go.pack(side="right", padx=(0, 8))
        self.bind("<Escape>", lambda _e: self.destroy())
        cancel.focus_set()
        self._tick()

    def _tick(self) -> None:
        ready = self.left <= 0
        self.go.configure(text=self.t("vb_next") + ("" if ready else f" ({self.left})"))
        self.go.state(["!disabled"] if ready else ["disabled"])
        if not ready:
            self.left -= 1
            self.after(SECOND_MS, self._tick)

    def _agree(self) -> None:
        self.agreed = True
        self.destroy()


def ask(parent: tk.Misc, t: Callable[..., str], version: str, lines: list[str], bg: str) -> bool:
    win = Warning10(parent, t, version, lines, bg)
    try:
        win.grab_set()
    except tk.TclError:             # not on the screen yet on some window managers
        win.after(50, win.grab_set)
    parent.wait_window(win)
    return win.agreed


class VersionBackMixin:
    """The part of the classic window that carries it out."""

    def _go_back(self, version: str, say: Callable[[str], None]) -> None:
        """The button under an older version. ``say`` shows one line there; ``""`` = finished, press again."""
        t = self.t
        if self._update_applying or self._update_downloading:
            say("")
            return
        say(t("vb_looking", version=version))

        def work() -> None:
            try:
                info: Any = back.find(version)
            except Exception as exc:  # noqa: BLE001
                info = exc
            self.events.put(("call", lambda: self._go_back_found(version, info, say)))

        threading.Thread(target=work, name="version-back", daemon=True).start()

    def _go_back_found(self, version: str, info: Any, say: Callable[[str], None]) -> None:
        t = self.t
        win = getattr(self, "_update_win", None)
        if win is None or not win.winfo_exists():
            return                                      # the change log was closed meanwhile
        say("")
        if isinstance(info, Exception):
            dlog_info("update", f"v{version} not found: {info}")
            text = t("vb_missing", version=version) if isinstance(info, back.VersionMissing) \
                else t("update_failed", error=str(info))
            messagebox.showwarning(t("vb_title"), text, parent=win)
            return
        file = self._self_update_asset(info)
        if not ask(win, t, version, back.told(self.settings, version, file is not None, t), str(win.cget("bg"))):
            return
        if self._update_applying or self._update_downloading:
            return                                      # an automatic update was faster
        self._save_settings(self.settings)
        self._update_applying, self._update_quiet = True, False
        self._show_count(None)
        say(t("update_downloading_zip" if file else "update_downloading"))

        def progress(done: int, total: int) -> None:
            if total:
                self.events.put(("call", lambda: say(f"{t('update_downloading_zip')} {done * 100 // total} %")))

        def work() -> None:
            try:
                exe = back.carry_out(self.settings, info, file, progress) if file else back.save_first(self.settings)
            except Exception as exc:  # noqa: BLE001
                err = exc                               # "exc" is gone once the except block ends
                self.events.put(("call", lambda: self._go_back_failed(err, say)))
                return
            self.events.put(("call", lambda: self._go_back_ready(info, exe, say)))

        threading.Thread(target=work, name="version-back", daemon=True).start()

    def _go_back_failed(self, exc: Exception, say: Callable[[str], None]) -> None:
        t = self.t
        self._update_applying = False
        say("")
        if isinstance(exc, self_update.ElevationDeclined):
            messagebox.showinfo(t("vb_title"), t("update_admin_declined"))
            return
        dlog_error("update", f"going back did not work: {exc}")
        key = "vb_backup_failed" if isinstance(exc, back.BackupFailed) else "update_apply_failed"
        messagebox.showerror(t("vb_title"), t(key, error=str(exc)))

    def _go_back_ready(self, info: updater.ReleaseInfo, exe: Any, say: Callable[[str], None]) -> None:
        if exe is None:                                 # by hand: only the copy was made
            self._update_applying = False
            say("")
            webbrowser.open(info.page_url)
            return
        try:
            back.hold(self.settings, info.version, updater.options_from(self.settings)["update_back_updates"],
                      self._save_settings)
        except Exception as exc:  # noqa: BLE001 - the files are the old ones already: go on
            dlog_error("update", f"automatic updates not switched off: {exc}")
        # closing reads the settings page once more
        self.vars["check_updates"].set(self.settings.check_updates)
        self.vars["update_mode"].set(self._update_choices["update_mode"][self.settings.update_mode])
        dlog_info("update", f"v{info.version} is in place, handing over and restarting")
        self._restart_with(update_tools.restart_command(exe))
