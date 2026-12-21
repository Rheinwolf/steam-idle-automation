"""Settings group "Unlock pace" (v3.9.7): the options of :mod:`unlock_pacing` in the window.

A mixin like the Store search tab, so ``app.py`` only has to call :meth:`_build_pace_group`,
:meth:`_pace_apply` and :meth:`_pace_summary`.
"""

from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk

from . import unlock_pacing as up
from .eta import format_eta_duration

EXAMPLE_OPEN = 40  # achievements in the live example
_CHOICE_TEXT = {"ach_pace_mode": "pace_mode_", "ach_pace_basis": "pace_basis_",
                "ach_pace_missing": "pace_missing_", "ach_pace_fallback": "pace_fallback_"}
_CHOICES = {"ach_pace_mode": up.MODES, "ach_pace_basis": up.BASES,
            "ach_pace_missing": up.MISSING, "ach_pace_fallback": up.FALLBACKS}
_NUMBERS = {  # key -> (text, from, to, step)
    "ach_pace_hours": ("pace_hours", 0.5, 2000, 0.5),
    "ach_pace_minutes": ("pace_minutes", 1, 10_000, 1),
    "ach_pace_friend_speed": ("pace_speed", 0.1, 1000, 0.5),
    "ach_pace_even_share": ("pace_even_share", 0, 100, 5),
    "ach_pace_jitter": ("pace_jitter", 0, 90, 5),
    "ach_pace_min_gap_seconds": ("pace_min_gap", 1, 86_400, 5),
    "ach_pace_max_gap_minutes": ("pace_max_gap", 0, 43_200, 15),
    "ach_pace_first_delay_minutes": ("pace_first_delay", 0, 1440, 1),
}


class UnlockPacingMixin:
    def _build_pace_group(self, inner: ttk.Frame) -> None:
        t = self.t
        opts = up.options_from(self.settings)
        grp = ttk.Labelframe(inner, text="🎯 " + t("pace_group"), padding=(10, 6))
        self._settings_groups["pace_group"] = grp
        ttk.Label(grp, text=t("pace_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        self._pace_labels = {key: {c: t(_CHOICE_TEXT[key] + c) for c in _CHOICES[key]} for key in _CHOICES}
        for key, labels in self._pace_labels.items():
            self.vars[key] = tk.StringVar(value=labels[opts[key]])
        for key in _NUMBERS:
            self.vars[key] = tk.StringVar(value=f"{opts[key]:g}")
        self.vars["ach_pace_friend"] = tk.StringVar(value=opts["ach_pace_friend"])

        def choice(parent, key: str, text: str) -> ttk.Frame:
            row = ttk.Frame(parent)
            ttk.Label(row, text=t(text)).pack(side="left")
            ttk.Combobox(row, values=list(self._pace_labels[key].values()), width=38, state="readonly",
                         textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
            return row

        def number(parent, key: str) -> ttk.Frame:
            text, lo, hi, step = _NUMBERS[key]
            row = ttk.Frame(parent)
            ttk.Spinbox(row, from_=lo, to=hi, increment=step, width=8,
                        textvariable=self.vars[key]).pack(side="left")
            ttk.Label(row, text=t("pace_rec", label=t(text), value=f"{up.DEFAULTS[key]:g}")
                      ).pack(side="left", padx=(6, 0))
            return row

        choice(grp, "ach_pace_mode", "pace_mode").pack(anchor="w", pady=1)
        # Rows of the chosen mode live in this frame, so showing/hiding never changes the order.
        body = ttk.Frame(grp)
        body.pack(anchor="w", fill="x")
        friend = ttk.Frame(body)
        ttk.Label(friend, text=t("pace_friend")).pack(anchor="w")
        row = ttk.Frame(friend)
        row.pack(anchor="w", pady=1)
        ttk.Entry(row, textvariable=self.vars["ach_pace_friend"], width=36).pack(side="left")
        self._pace_check_btn = ttk.Button(row, text=t("pace_check"), command=self._pace_check_friend)
        self._pace_check_btn.pack(side="left", padx=(6, 0))
        self.vars["pace_friend_status"] = tk.StringVar(value="")
        ttk.Label(friend, textvariable=self.vars["pace_friend_status"], style="Hint.TLabel",
                  wraplength=820, justify="left").pack(anchor="w")
        number(friend, "ach_pace_friend_speed").pack(anchor="w", pady=1)
        choice(friend, "ach_pace_missing", "pace_missing").pack(anchor="w", pady=1)
        choice(friend, "ach_pace_fallback", "pace_fallback").pack(anchor="w", pady=1)
        length = ttk.Frame(body)
        choice(length, "ach_pace_basis", "pace_basis").pack(anchor="w", pady=1)
        by_game = number(length, "ach_pace_hours")
        by_achievement = number(length, "ach_pace_minutes")

        self.vars["pace_preview"] = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self.vars["pace_preview"], style="Hint.TLabel",
                  wraplength=820, justify="left").pack(anchor="w", pady=(2, 0))

        adv_btn = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(anchor="w", pady=(2, 0))
        adv = ttk.Frame(grp)
        for key in ("ach_pace_first_delay_minutes", "ach_pace_even_share", "ach_pace_jitter",
                    "ach_pace_min_gap_seconds", "ach_pace_max_gap_minutes"):
            number(adv, key).pack(anchor="w", pady=1)

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.pack_forget()
                adv_btn.configure(text=t("pace_advanced") + " ▸")
            else:
                adv.pack(anchor="w", pady=(2, 0))
                adv_btn.configure(text=t("pace_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)

        def refresh(*_args) -> None:
            now = self._pace_form_options()
            for widget in (friend, length, by_game, by_achievement):
                widget.pack_forget()
            if now["ach_pace_mode"] == up.MODE_FRIEND:
                friend.pack(anchor="w", fill="x")
            if up.is_active(now):
                length.pack(anchor="w", fill="x")
                (by_game if now["ach_pace_basis"] == "game" else by_achievement).pack(anchor="w", pady=1)
            self.vars["pace_preview"].set(self._pace_preview_text(now))

        for key in up.DEFAULTS:
            self.vars[key].trace_add("write", refresh)
        self.vars["ach_pace_friend"].trace_add("write", lambda *_: self.vars["pace_friend_status"].set(""))
        refresh()

    def _pace_form_options(self) -> dict:
        """What is in the form; unreadable numbers keep the saved value."""
        saved = up.options_from(self.settings)
        if "ach_pace_mode" not in self.vars:
            return saved
        values = dict(saved)
        for key, labels in self._pace_labels.items():
            chosen = self.vars[key].get()
            values[key] = next((c for c, label in labels.items() if label == chosen), saved[key])
        for key in _NUMBERS:
            text = str(self.vars[key].get()).strip().replace(",", ".")
            try:
                float(text)
                values[key] = text
            except ValueError:
                pass
        values["ach_pace_friend"] = self.vars["ach_pace_friend"].get()
        return up.normalize_options(values)

    def _pace_reload(self) -> None:
        """Settings -> form (another account was loaded)."""
        if "ach_pace_mode" not in self.vars:
            return
        opts = up.options_from(self.settings)
        for key, value in opts.items():
            labels = self._pace_labels.get(key)
            self.vars[key].set(labels[value] if labels else f"{value:g}" if key in _NUMBERS else value)

    def _pace_apply(self) -> None:
        for key, value in self._pace_form_options().items():
            setattr(self.settings, key, value)

    def _pace_preview_text(self, opts: dict) -> str:
        t = self.t
        if not up.is_active(opts):
            return t("pace_preview_manual")
        if opts["ach_pace_mode"] == up.MODE_FRIEND:
            if up.parse_friend(opts["ach_pace_friend"]) is None:
                return t("pace_err_invalid")
            return t("pace_preview_friend")
        seconds = up.estimate_seconds(EXAMPLE_OPEN, EXAMPLE_OPEN, opts, self.settings.achievements_max)
        return t("pace_preview_active", time=format_eta_duration(t, seconds))

    def _pace_summary(self) -> str:
        """Text for the "Really start?" question; "" while the manual pause applies."""
        opts = up.options_from(self.settings)
        if not up.is_active(opts):
            return ""
        return (f"{self.t('pace_mode')} {self.t('pace_mode_' + opts['ach_pace_mode'])}\n"
                f"{self._pace_preview_text(opts)}")

    def _pace_check_friend(self) -> None:
        text = self.vars["ach_pace_friend"].get()
        key = self.vars["api_key"].get().strip()
        status, button = self.vars["pace_friend_status"], self._pace_check_btn
        status.set(self.t("pace_checking"))
        button.configure(state="disabled")

        def work() -> None:
            try:
                _, name, count = up.check_friend(key, text)
                message = self.t("pace_ok", name=name, n=count)
            except up.FriendError as exc:
                message = self.t("pace_err_" + ("private" if exc.code == "no_data" else exc.code))

            def show() -> None:
                if button.winfo_exists():
                    button.configure(state="normal")
                    if self.vars["ach_pace_friend"].get() == text:  # not edited meanwhile
                        status.set(message)
            self.events.put(("call", show))

        threading.Thread(target=work, daemon=True).start()
