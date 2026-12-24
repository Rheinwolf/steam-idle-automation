"""The road part of the settings group "Phone remote" of the classic window (v4.5.9) – the Tk side of :mod:`remote_relay`."""

from __future__ import annotations

import tkinter as tk
import webbrowser
from tkinter import messagebox, ttk

from . import relay_setup, remote_relay as rr


class RelayMixin:
    """Expects the attributes of :class:`app.App`."""

    phone_relay = None

    def _relay_init(self) -> None:
        self.phone_relay = rr.Relay(lambda: self.settings, lambda: self.t, lambda: self._remote_server, self._append)
        self._relay_setup = relay_setup.Setup(
            lambda: self.t, lambda got: self.events.put(("call", lambda: self._relay_store(remote_relay=True, **got))))
        self._relay_ts = relay_setup.TailscaleCheck(lambda: self.t, lambda: self._remote_server)

    def remote_relay(self, encrypted: bool) -> dict:
        return self.phone_relay.answer(encrypted)

    def _relay_store(self, **values) -> None:
        for key, value in values.items():
            setattr(self.settings, key, value)
            if key in self.vars:
                self.vars[key].set(value)
        self._sync_log_secrets()
        self._save_settings(self.settings)
        self._relay_show()

    def _build_relay_group(self, inner: ttk.Labelframe) -> ttk.Frame:
        t, s = self.t, self.settings
        outer = ttk.Frame(inner)
        outer.columnconfigure(0, weight=1)
        ttk.Separator(outer).grid(row=0, column=0, sticky="we", pady=(0, 8))
        ttk.Label(outer, text=t("rl_part_road"), font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w")
        grp = ttk.Frame(outer)
        grp.grid(row=2, column=0, sticky="we", pady=(6, 0))
        grp.columnconfigure(0, weight=1)
        wide = {"wraplength": 780, "justify": "left"}

        def check(parent, key: str, text: str) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            return ttk.Checkbutton(parent, text=t(text), variable=self.vars[key], command=self._relay_save)

        def buttons(parent, line: int, *specs) -> list[ttk.Button]:
            row = ttk.Frame(parent)
            row.grid(row=line, column=0, columnspan=2, sticky="w", pady=(6, 0))
            made = []
            for key, command, style in specs:
                made.append(ttk.Button(row, text=t(key), style=style, command=command))
                made[-1].pack(side="left", padx=(0, 6))
            return made

        small = "Compact.TButton"
        ttk.Label(grp, text=t("rl_hint"), style="Muted.TLabel", **wide).grid(row=0, column=0, sticky="w", pady=(0, 4))
        check(grp, "remote_relay", "rl_enable").grid(row=1, column=0, sticky="w")
        self._relay_state = tk.StringVar(value=self.phone_relay.line())
        ttk.Label(grp, textvariable=self._relay_state, **wide).grid(row=2, column=0, sticky="w", pady=(4, 0))
        steps = self._relay_steps = ttk.Frame(grp)      # out of the way once it is set up
        steps.grid(row=3, column=0, sticky="w")
        ttk.Label(steps, text=t("rl_steps"), **wide).grid(row=0, column=0, sticky="w", pady=(8, 0))
        buttons(steps, 1, ("rl_signup", lambda: webbrowser.open(relay_setup.SIGN_UP), small),
                ("rl_token_page", lambda: webbrowser.open(relay_setup.token_url()), small))
        row = ttk.Frame(steps)
        row.grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Label(row, text=t("rl_token")).pack(side="left", padx=(0, 6))
        self._relay_token = tk.StringVar()          # not in ``vars``: it is never stored
        entry = ttk.Entry(row, textvariable=self._relay_token, width=34, show="•")
        entry.pack(side="left", padx=(0, 6))
        entry.bind("<Return>", lambda _e: self._relay_set_up())
        self._relay_go = ttk.Button(row, text=t("rl_set_up"), style="Accent.TButton", command=self._relay_set_up)
        self._relay_go.pack(side="left")
        self._relay_test, self._relay_forget, adv_btn = buttons(
            grp, 6, ("rl_test", self._relay_check, small), ("rl_remove", self._relay_remove, small),
            ("schedule_advanced", lambda: None, small))
        self._relay_said = tk.StringVar()
        ttk.Label(grp, textvariable=self._relay_said, **wide).grid(row=7, column=0, sticky="w", pady=(4, 0))

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        for i, (key, text) in enumerate((("remote_relay_actions", "rl_actions"), ("remote_relay_login", "rl_login"),
                                         ("remote_relay_log", "rl_log"))):
            check(adv, key, text).grid(row=i, column=0, columnspan=2, sticky="w")
        ttk.Label(adv, text=t("rl_url")).grid(row=3, column=0, sticky="w", pady=2)
        self.vars["remote_relay_url"] = tk.StringVar(value=s.remote_relay_url)
        entry = ttk.Entry(adv, textvariable=self.vars["remote_relay_url"], width=48)
        entry.grid(row=3, column=1, sticky="w", padx=(8, 0), pady=2)
        for event in ("<FocusOut>", "<Return>"):
            entry.bind(event, lambda _e: self._relay_save())
        ttk.Label(adv, text=t("rl_ts_title")).grid(row=4, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Label(adv, text=t("rl_ts_hint"), style="Muted.TLabel", **wide).grid(row=5, column=0, columnspan=2, sticky="w")
        self._relay_ts_button, = buttons(adv, 6, ("rl_ts_test", self._relay_ts_check, small))
        self._relay_ts_said = tk.StringVar()
        ttk.Label(adv, textvariable=self._relay_ts_said, **wide).grid(row=7, column=0, columnspan=2, sticky="w", pady=(4, 0))

        def toggle_adv(show=None) -> None:
            show = not adv.winfo_manager() if show is None else show
            adv.grid(row=8, column=0, sticky="we", pady=(6, 0)) if show else adv.grid_remove()
            adv_btn.configure(text=t("schedule_advanced") + (" ▾" if show else " ▸"))
        adv_btn.configure(command=toggle_adv)
        toggle_adv(False)
        self._relay_show()
        return outer

    def _relay_apply(self) -> None:
        """What stands in the fields goes into the settings, checked."""
        s, v = self.settings, self.vars
        if "remote_relay" not in v:
            return
        for key in rr.SWITCHES:
            setattr(s, key, v[key].get())
        typed = v["remote_relay_url"].get().strip()
        s.remote_relay_url = rr.clean_url(typed) if typed and s.remote_relay_key and rr.clean_url(typed) else s.remote_relay_url
        v["remote_relay_url"].set(s.remote_relay_url)

    def _relay_save(self) -> None:
        self._relay_apply()
        self._save_settings(self.settings)
        self._relay_show()

    def _relay_set_up(self) -> None:
        token = self._relay_token.get()
        self._relay_token.set("")
        self._relay_setup.start(token, self.settings.remote_relay_url)
        self._relay_show()

    def _relay_check(self) -> None:
        self._relay_save()
        self._relay_setup.text = ""
        self.phone_relay.test()
        self._relay_show()

    def _relay_ts_check(self) -> None:
        self._relay_ts.start()
        self._relay_show()

    def _relay_remove(self) -> None:
        if messagebox.askyesno(self.t("rl_title"), self.t("rl_remove_ask")):
            self._relay_setup.text = ""
            self._relay_store(**relay_setup.FORGET)

    def _relay_show(self) -> None:
        if getattr(self, "_relay_ts_said", None) is None:
            return
        relay = self.phone_relay.state()
        ready, busy = relay["state"] != "setup", self._relay_setup.running
        if self.phone_relay.needs_setup() or busy:
            self._relay_steps.grid()
        else:
            self._relay_steps.grid_remove()
        said = relay_setup.said(self.t, relay, self._relay_setup)
        for var, text in ((self._relay_state, self.phone_relay.line()), (self._relay_said, said),
                          (self._relay_ts_said, self._relay_ts.text), (self._remote_now, self.phone_relay.way_line())):
            if var.get() != text:
                var.set(text)
        for button, on in ((self._relay_go, not busy), (self._relay_test, ready and not relay["testing"] and not busy),
                           (self._relay_forget, ready and not busy), (self._relay_ts_button, not self._relay_ts.running)):
            button.state(["!disabled" if on else "disabled"])

    def _relay_tick(self, now: float) -> None:
        self.phone_relay.tick(now)
        self._relay_show()
