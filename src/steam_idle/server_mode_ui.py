"""Settings group "Command line & server mode" (v3.9.8) and the window's end of the command line.

A mixin like :mod:`unlock_pacing_ui`: ``app.py`` only calls :meth:`_build_cli_group`,
:meth:`_cli_apply`, :meth:`_control_begin` and :meth:`_control_stop`.
"""

from __future__ import annotations

import threading
import time
import tkinter as tk
from tkinter import messagebox, ttk

from . import cli, control, remote_server
from . import config as cfg
from .debug_log import LVL_WARN

_CHECKS_ADVANCED = (("cli_achievements", "cli_achievements"), ("server_exit_when_done", "cli_exit"),
                    ("server_remote", "cli_remote"), ("server_ai", "cli_ai"))
_NUMBERS = {  # setting -> (text, to, step)
    "server_wait_minutes": ("cli_wait", 1440, 5),
    "server_check_seconds": ("cli_check", 3600, 10),
    "server_status_minutes": ("cli_status", 1440, 10),
}


class ServerModeMixin:
    def _build_cli_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text="⌨ " + t("cli_group"), padding=(10, 6))
        self._settings_groups["cli_group"] = grp
        ttk.Label(grp, text=t("cli_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        names = {"playtime": t("schedule_mode_playtime"), "achievements": t("schedule_mode_achievements"),
                 "both": t("cli_start_both"), "resume": t("cli_start_resume"), "none": t("cli_start_none")}
        self._cli_start_labels = {key: names[key] for key in cfg.SERVER_STARTS}

        def check(parent, key: str, text: str) -> None:
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            ttk.Checkbutton(parent, text=t(text), variable=self.vars[key]).pack(anchor="w", pady=1)

        def command(text: str, *args: str) -> None:
            line = cli.command_text(*args)
            row = ttk.Frame(grp)
            row.pack(anchor="w", fill="x", pady=1)
            ttk.Label(row, text=t(text)).pack(side="left")
            ttk.Button(row, text=t("ai_copy"), style="Compact.TButton",
                       command=lambda: self._ai_copy(line)).pack(side="right", padx=(6, 0))
            shown = ttk.Entry(row, width=30)
            shown.insert(0, line)
            shown.configure(state="readonly")
            shown.pack(side="left", padx=(6, 0), fill="x", expand=True)

        check(grp, "cli_enabled", "cli_enable")
        command("cli_try", "status")
        command("cli_serve", "serve")
        row = ttk.Frame(grp)
        row.pack(anchor="w", pady=1)
        ttk.Label(row, text=t("cli_start")).pack(side="left")
        self.vars["server_start"] = tk.StringVar(value=self._cli_start_labels[s.server_start])
        ttk.Combobox(row, values=list(self._cli_start_labels.values()), width=34, state="readonly",
                     textvariable=self.vars["server_start"]).pack(side="left", padx=(6, 0))

        adv_btn = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(anchor="w", pady=(2, 0))
        adv = ttk.Frame(grp)
        for key, (text, top, step) in _NUMBERS.items():
            row = ttk.Frame(adv)
            row.pack(anchor="w", pady=1)
            self.vars[key] = tk.StringVar(value=f"{getattr(s, key):g}")
            ttk.Spinbox(row, from_=0, to=top, increment=step, width=6, textvariable=self.vars[key]).pack(side="left")
            ttk.Label(row, text=t("pace_rec", label=t(text), value=f"{getattr(cfg.Settings(), key):g}"),
                      wraplength=720, justify="left").pack(side="left", padx=(6, 0))
        for key, text in _CHECKS_ADVANCED:
            check(adv, key, text)

        def toggle() -> None:
            opened = bool(adv.winfo_manager())
            adv.pack_forget() if opened else adv.pack(anchor="w", pady=(2, 0))
            adv_btn.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        adv_btn.configure(command=toggle)

    def _cli_apply(self) -> None:
        """Form -> settings; unreadable numbers keep the saved value."""
        s = self.settings
        if "cli_enabled" not in self.vars:
            return
        for key in ("cli_enabled", *(k for k, _ in _CHECKS_ADVANCED)):
            setattr(s, key, bool(self.vars[key].get()))
        chosen = self.vars["server_start"].get()
        s.server_start = next((k for k, label in self._cli_start_labels.items() if label == chosen), s.server_start)
        for key, (_text, top, _step) in _NUMBERS.items():
            try:
                setattr(s, key, max(0.0, min(float(str(self.vars[key].get()).strip().replace(",", ".")), float(top))))
            except ValueError:
                pass
        if getattr(self, "_control_ready", False) and not self._closing:
            self._control_sync()

    # -- the window answers "steam-idle status / start / stop" ---------------------------------
    def _control_begin(self) -> None:
        """Look for a running server mode first: two programs must not idle the same games."""
        def look() -> None:
            client = control.find_running()
            self.events.put(("call", lambda: self._control_found(client)))

        threading.Thread(target=look, name="control-look", daemon=True).start()

    def _control_found(self, client) -> None:
        if getattr(self, "_closing", False):
            return
        if client is None or client.kind != control.KIND_SERVER:
            self._control_ready = True
            self._control_sync()
            return
        if self.root.state() != "normal" and self.root.state() != "zoomed" \
                or not messagebox.askyesno(self.t("title"), self.t("cli_server_ask"), parent=self.root):
            # its control file stays: the command line keeps talking to the server
            self._append(self.t("cli_server_runs"), level=LVL_WARN)
            return

        def end() -> None:
            try:
                client.call("quit")
                until = time.monotonic() + 45
                while control.find_running() is not None and time.monotonic() < until:
                    time.sleep(0.5)
            except control.NotRunning:
                pass
            self.events.put(("call", ended))

        def ended() -> None:
            self._append(self.t("cli_server_ended"))
            self._control_ready = True
            self._control_sync()

        threading.Thread(target=end, name="control-quit", daemon=True).start()

    def _control_sync(self) -> None:
        """Open or close the window's control line so it matches the setting."""
        server = getattr(self, "_control_server", None)
        if not self.settings.cli_enabled:
            self._control_stop()
        elif server is None:
            bridge = remote_server.UiThreadBridge(self, lambda fn: self.events.put(("call", fn)))
            server = control.ControlServer(bridge, kind=control.KIND_WINDOW,
                                           allow_achievements=lambda: self.settings.cli_achievements)
            try:
                server.start()
                self._control_server = server
            except OSError as exc:
                self._append(f"{self.t('cli_group')}: {exc}", level=LVL_WARN)

    def _control_stop(self) -> None:
        server, self._control_server = getattr(self, "_control_server", None), None
        if server is not None:
            server.stop()
