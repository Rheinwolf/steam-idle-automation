"""Settings group "Steam sign-in with the phone" of the classic window (v4.4.6) – the Tk side of :mod:`phone_login`."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import config as cfg, phone_login as pl

_TEXTS = {"pl_enable": "phone_login", "pl_keep": "phone_login_keep", "pl_notify": "phone_login_notify"}


class PhoneLoginMixin:
    """Expects the attributes of :class:`app.App`."""

    phone_login = None

    def _phone_login_init(self) -> None:
        self.phone_login = pl.PhoneLogin(
            lambda: self.settings, lambda: self.t, self._phone_login_take, folder=lambda: cfg.LOGIN_PROFILE_DIR,
            log=self._append, post=lambda fn: self.events.put(("call", fn)), tell=self._events_phone,
            waiting=lambda: self._free_login_wait, blocked=lambda: self._account_busy or getattr(self, "_closing", False))

    def _phone_login_take(self, sessionid: str, secure: str, user: str) -> None:
        """The same steps as after the Mini-Browser; a waiting Free Packages run finds the login by itself."""
        self.settings.free_sessionid, self.settings.free_steam_login_secure = sessionid, secure
        self._sync_log_secrets()
        self.vars["free_sessionid"].set(sessionid)
        self.vars["free_steam_login_secure"].set(secure)
        self._save_settings(self.settings)
        badge = self.t("pl_ok", user=user)
        self.free_session_status.set(badge)
        self._refresh_free_session_badge(badge)

    def remote_steam_login(self, encrypted: bool) -> dict:
        return self.phone_login.answer(encrypted)

    def _build_phone_login_group(self, inner: ttk.Frame) -> None:
        t, s, save = self.t, self.settings, self._phone_login_save
        grp = ttk.Labelframe(inner, text=t("pl_title"), padding=(10, 6))
        self._settings_groups["phone_login_group"] = grp
        grp.columnconfigure(0, weight=1)
        ttk.Label(grp, text=t("pl_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        for i, (text, key) in enumerate(_TEXTS.items(), 1):
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            ttk.Checkbutton(grp, text=t(text), variable=self.vars[key], command=save).grid(row=i, column=0, sticky="w")
        adv_btn = ttk.Button(grp, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.grid(row=4, column=0, sticky="w", pady=(6, 0))
        adv = ttk.Frame(grp)
        self.vars["phone_login_minutes"] = tk.StringVar(value=str(s.phone_login_minutes))
        self.vars["phone_login_name"] = tk.StringVar(value=s.phone_login_name)
        boxes = (("pl_minutes", ttk.Spinbox(adv, from_=pl.MINUTES[1], to=pl.MINUTES[2], increment=1, width=8, command=save,
                                            textvariable=self.vars["phone_login_minutes"])),
                 ("pl_name", ttk.Entry(adv, textvariable=self.vars["phone_login_name"], width=34)))
        for row, (text, box) in enumerate(boxes):
            ttk.Label(adv, text=t(text), wraplength=420, justify="left").grid(row=row, column=0, sticky="w", pady=2)
            box.grid(row=row, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())

        def toggle() -> None:
            shown = bool(adv.winfo_manager())
            adv.grid_remove() if shown else adv.grid(row=5, column=0, sticky="we", pady=(6, 0))
            adv_btn.configure(text=t("schedule_advanced") + (" ▸" if shown else " ▾"))
        adv_btn.configure(command=toggle)

    def _phone_login_apply(self) -> None:
        s, v = self.settings, self.vars
        if "phone_login_name" not in v:
            return
        for key in _TEXTS.values():
            setattr(s, key, bool(v[key].get()))
        s.phone_login_minutes = pl.qr_login.clamp_timeout(v["phone_login_minutes"].get())
        s.phone_login_name = pl.clean_name(v["phone_login_name"].get())
        v["phone_login_minutes"].set(str(s.phone_login_minutes))
        v["phone_login_name"].set(s.phone_login_name)

    def _phone_login_save(self) -> None:
        self._phone_login_apply()
        self._save_settings(self.settings)
        self.phone_login.options_changed()
