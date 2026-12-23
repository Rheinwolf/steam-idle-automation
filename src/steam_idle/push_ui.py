"""Settings group "Push to the phone" of the classic window (v4.3.1) – the Tk side of :mod:`phone_push`."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from . import config as cfg, phone_push as pp

_TEXTS = ("push_topic", "push_server", "push_token")


class PushMixin:
    """Expects the attributes of :class:`app.App`."""

    phone_push = None

    def _push_init(self) -> None:
        self.phone_push = pp.PhonePush(lambda: self.settings, lambda: self.t, lambda: self.remote_status(),
                                       self._push_store, self._append, lambda: cfg.DATA_DIR)

    def _push_store(self, **values) -> None:
        """Settings changed by the program itself or by the phone app."""
        for key, value in values.items():
            setattr(self.settings, key, value)
            if key in self.vars:
                self.vars[key].set(value)
        self._sync_log_secrets()
        self._save_settings(self.settings)

    def remote_push(self, encrypted: bool) -> dict:
        return self.phone_push.answer(encrypted)

    def _build_push_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("pp_title"), padding=(10, 6))
        self._settings_groups["push_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._push_save

        def check(parent, key: str, text: str, value: bool) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=value)
            return ttk.Checkbutton(parent, text=text, variable=self.vars[key], command=save)

        def note(parent, text: str, style: str = "Muted.TLabel") -> ttk.Label:
            return ttk.Label(parent, text=text, style=style, wraplength=780, justify="left")

        note(grp, t("pp_hint")).grid(row=0, column=0, sticky="w", pady=(0, 4))
        check(grp, "push_enabled", t("pp_enable"), s.push_enabled).grid(row=1, column=0, sticky="w")
        note(grp, t("pp_steps"), "TLabel").grid(row=2, column=0, sticky="w", pady=(4, 4))
        ttk.Label(grp, text=t("pp_topic")).grid(row=3, column=0, sticky="w")
        row = ttk.Frame(grp)
        row.grid(row=4, column=0, sticky="w", pady=(2, 0))
        self.vars["push_topic"] = tk.StringVar(value=s.push_topic)
        self._push_entry(row, "push_topic", 30).pack(side="left", padx=(0, 6))
        for key, command in (("pp_copy", self._push_copy), ("pp_new", self._push_new)):
            ttk.Button(row, text=t(key), style="Compact.TButton", command=command).pack(side="left", padx=(0, 6))
        row = ttk.Frame(grp)
        row.grid(row=5, column=0, sticky="w", pady=(6, 0))
        ttk.Button(row, text=t("pp_test"), style="Accent.TButton", command=self._push_test).pack(side="left", padx=(0, 6))
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left")
        self._push_state = tk.StringVar(value=self.phone_push.line())
        ttk.Label(grp, textvariable=self._push_state, wraplength=780, justify="left"
                  ).grid(row=6, column=0, sticky="w", pady=(6, 0))
        ttk.Label(grp, text=t("pp_tell")).grid(row=7, column=0, sticky="w", pady=(6, 0))
        for i, kind in enumerate(pp.TELL):
            check(grp, "push_tell_" + kind, t("pp_tell_" + kind), kind in s.push_tell
                  ).grid(row=8 + i, column=0, sticky="w", padx=(12, 0))

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        line = 0

        def number(key: str) -> None:
            nonlocal line
            _default, low, high = pp.LIMITS[key]
            ttk.Label(adv, text=t(key.replace("push_collect_minutes", "push_collect").replace("push_", "pp_")),
                      wraplength=420, justify="left").grid(row=line, column=0, sticky="w", pady=2)
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            box = ttk.Spinbox(adv, from_=low, to=high, increment=1, width=8, command=save, textvariable=self.vars[key])
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
            line += 1

        def switch(key: str) -> None:
            nonlocal line
            check(adv, key, t(key.replace("push_", "pp_")), getattr(s, key)
                  ).grid(row=line, column=0, columnspan=2, sticky="w")
            line += 1

        number("push_offline_minutes")
        switch("push_offline_running")
        number("push_collect_minutes")
        number("push_priority")
        switch("push_quiet")
        number("push_quiet_from")
        number("push_quiet_to")
        for key in ("push_alarm_loud", "push_names", "push_pc_name", "push_click"):
            switch(key)
        number("push_day_max")
        for key in ("push_server", "push_token"):
            ttk.Label(adv, text=t(key.replace("push_", "pp_"))).grid(row=line, column=0, sticky="w", pady=2)
            self.vars[key] = tk.StringVar(value=getattr(s, key))
            self._push_entry(adv, key, 34, show="•" if key == "push_token" else "").grid(
                row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            line += 1
        note(adv, t("pp_token_hint")).grid(row=line, column=0, columnspan=2, sticky="w")

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=8 + len(pp.TELL), column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)

    def _push_entry(self, parent, key: str, width: int, show: str = "") -> ttk.Entry:
        entry = ttk.Entry(parent, textvariable=self.vars[key], width=width, show=show)
        entry.bind("<FocusOut>", lambda _e: self._push_save())
        entry.bind("<Return>", lambda _e: self._push_save())
        return entry

    def _push_copy(self) -> None:
        if self.settings.push_topic:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.settings.push_topic)
            self.status.set(self.t("ai_copied"))

    def _push_new(self) -> None:
        if messagebox.askyesno(self.t("pp_title"), self.t("pp_new_ask")):
            self._push_store(push_topic=pp.new_topic())
            self.phone_push.options_changed()

    def _push_test(self) -> None:
        self._push_save()
        self.phone_push.test()
        self._push_show()

    def _push_apply(self) -> None:
        """What stands in the fields goes into the settings, checked."""
        s, v = self.settings, self.vars
        if "push_enabled" not in v:
            return
        old_topic, old_server = s.push_topic, s.push_server
        for key in (*pp.SWITCHES, *pp.LIMITS, *_TEXTS):
            setattr(s, key, v[key].get())
        s.push_tell = [k for k in pp.TELL if v["push_tell_" + k].get()]
        if s.push_topic.strip() and not pp.valid_topic(s.push_topic):
            s.push_topic = old_topic
        if not pp.clean_server(s.push_server):
            s.push_server = old_server
        for key, value in pp.options_from(s).items():
            setattr(s, key, value)
        for key in (*pp.LIMITS, *_TEXTS):
            v[key].set(str(getattr(s, key)))

    def _push_save(self) -> None:
        self._push_apply()
        self._sync_log_secrets()
        self._save_settings(self.settings)
        self.phone_push.options_changed()
        self._push_show()

    def _push_show(self) -> None:
        state = getattr(self, "_push_state", None)
        if state is not None:
            text = self.phone_push.line()
            if state.get() != text:
                state.set(text)

    def _push_tick(self, now: float) -> None:
        self.phone_push.tick(now)
        self._push_show()
