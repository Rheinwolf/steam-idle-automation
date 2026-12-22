"""Settings group "Shared places" (v4.0.9) of the classic window: the options of :mod:`slot_share`.

A mixin like the unlock pace group, so ``app.py`` only calls :meth:`_build_share_group` and
:meth:`_share_apply`.
"""
from __future__ import annotations

import tkinter as tk
from dataclasses import replace
from tkinter import ttk

from . import slot_share as ss

NUMBERS = {  # key -> (text, step)
    "slot_share_total": ("share_total", 1),
    "slot_share_batch": ("share_batch", 1),
    "slot_share_wait_minutes": ("share_wait", 5),
    "slot_share_keep_minutes": ("share_keep", 1),
    "slot_share_min_run_minutes": ("share_min_run", 1),
    "slot_share_return_seconds": ("share_return", 5),
    "slot_share_slow_max": ("share_slow_max", 1),
    "slot_share_slow_minutes": ("share_slow_minutes", 5),
}
CHOICES = {"slot_share_pick": ("share_pick", ss.PICKS), "slot_share_resume": ("share_resume", ss.RESUMES)}
SWITCHES = {"slot_share": "share_on", "slot_share_same_game": "share_same_game"}
ADVANCED = ("slot_share_same_game", "slot_share_resume", "slot_share_batch", "slot_share_wait_minutes",
            "slot_share_keep_minutes", "slot_share_min_run_minutes", "slot_share_return_seconds",
            "slot_share_slow_max", "slot_share_slow_minutes")


class SlotShareMixin:
    def _build_share_group(self, inner: ttk.Frame) -> None:
        t = self.t
        opts = ss.options_from(self.settings)
        grp = ttk.Labelframe(inner, text="⇄ " + t("share_title"), padding=(10, 6))
        self._settings_groups["share_group"] = grp
        self._share_labels = {key: {c: t(f"{text}_{c}") for c in values} for key, (text, values) in CHOICES.items()}
        for key in ss.DEFAULTS:
            value = opts[key]
            if key in SWITCHES:
                self.vars[key] = tk.BooleanVar(value=value)
            else:
                self.vars[key] = tk.StringVar(value=self._share_labels[key][value] if key in CHOICES else f"{value:g}")

        def row(parent, key: str) -> None:
            if key in SWITCHES:
                ttk.Checkbutton(parent, text=t(SWITCHES[key]), variable=self.vars[key]).pack(anchor="w", pady=1)
                return
            line = ttk.Frame(parent)
            line.pack(anchor="w", pady=1)
            if key in CHOICES:
                ttk.Label(line, text=t(CHOICES[key][0])).pack(side="left")
                ttk.Combobox(line, values=list(self._share_labels[key].values()), width=34, state="readonly",
                             textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
                return
            text, step = NUMBERS[key]
            low, high = ss.LIMITS[key]
            ttk.Spinbox(line, from_=low, to=high, increment=step, width=8, textvariable=self.vars[key]
                        ).pack(side="left")
            ttk.Label(line, text=t("pace_rec", label=t(text), value=f"{ss.DEFAULTS[key]:g}")
                      ).pack(side="left", padx=(6, 0))

        row(grp, "slot_share")
        ttk.Label(grp, text=t("share_on_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        body = ttk.Frame(grp)       # the options, only while the switch is on
        holder = ttk.Frame(grp)     # keeps its place while the body comes and goes
        holder.pack(anchor="w", fill="x")
        row(body, "slot_share_total")
        row(body, "slot_share_pick")
        self.vars["share_note"] = tk.StringVar(value="")
        note = ttk.Label(body, textvariable=self.vars["share_note"], style="Hint.TLabel",
                         wraplength=820, justify="left")
        note.pack(anchor="w", pady=(2, 0))
        button = ttk.Button(body, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        button.pack(anchor="w", pady=(2, 0))
        advanced = ttk.Frame(body)
        for key in ADVANCED:
            row(advanced, key)

        def toggle() -> None:
            if advanced.winfo_manager():
                advanced.pack_forget()
                button.configure(text=t("pace_advanced") + " ▸")
            else:
                advanced.pack(anchor="w", pady=(2, 0))
                button.configure(text=t("pace_advanced") + " ▾")
        button.configure(command=toggle)

        def refresh(*_args) -> None:
            now = self._share_form_options()
            if now["slot_share"] and not body.winfo_manager():
                body.pack(in_=holder, anchor="w", fill="x")
                body.lift()
            elif not now["slot_share"]:
                body.pack_forget()
                holder.configure(height=1)
            self._share_update_note(note)
            if hasattr(self, "slot_pool_lbl"):
                self._update_slot_pool_preview()

        for key in ss.DEFAULTS:
            self.vars[key].trace_add("write", refresh)
        for key in ("achievements_max_parallel", "pause_when_playing", "ach_pace_mode", "ach_pace_basis",
                    "ach_pace_hours", "ach_pace_minutes"):
            if key in self.vars:
                self.vars[key].trace_add("write", refresh)
        refresh()

    def _share_form_options(self) -> dict:
        """What is in the form; unreadable numbers keep the saved value."""
        saved = ss.options_from(self.settings)
        if "slot_share" not in self.vars:
            return saved
        values = dict(saved)
        for key in SWITCHES:
            values[key] = bool(self.vars[key].get())
        for key, labels in self._share_labels.items():
            chosen = self.vars[key].get()
            values[key] = next((c for c, label in labels.items() if label == chosen), saved[key])
        for key in NUMBERS:
            text = str(self.vars[key].get()).strip().replace(",", ".")
            try:
                values[key] = float(text)
            except ValueError:
                pass
        return ss.normalize_options(values)

    def _share_update_note(self, label: ttk.Label) -> None:
        now = replace(self.settings, **self._share_form_options())
        if hasattr(self, "_pace_form_options"):
            now = replace(now, **self._pace_form_options())
        if "pause_when_playing" in self.vars:
            now.pause_when_playing = bool(self.vars["pause_when_playing"].get())
        if "achievements_max_parallel" in self.vars:
            try:
                now.achievements_max_parallel = max(1, int(str(self.vars["achievements_max_parallel"].get()).strip()))
            except ValueError:
                pass
        text, warn = ss.note(self.t, now)
        self.vars["share_note"].set(text)
        label.configure(style="Danger.TLabel" if warn else "Hint.TLabel")

    def _share_reload(self) -> None:
        """Settings -> form (another account was loaded)."""
        if "slot_share" not in self.vars:
            return
        for key, value in ss.options_from(self.settings).items():
            labels = self._share_labels.get(key)
            self.vars[key].set(labels[value] if labels else value if key in SWITCHES else f"{value:g}")

    def _share_apply(self) -> None:
        for key, value in self._share_form_options().items():
            setattr(self.settings, key, value)
