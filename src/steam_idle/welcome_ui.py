"""Settings group "Welcome screen" (v4.2.7) of the classic window: the options of :mod:`welcome`.

A mixin like the shared places, so ``app.py`` only calls :meth:`_build_welcome_group` and
:meth:`_welcome_apply`.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import welcome
from .config import parse_excluded

BASIC = ("welcome_show", "welcome_animation", "welcome_style", "welcome_pick")
ADVANCED = ("welcome_intro", "welcome_tour", "welcome_words", "welcome_pictures", "welcome_speed",
            "welcome_word_seconds", "welcome_fps", "welcome_dim", "welcome_auto_seconds", "welcome_skip_games")
STEPS = {"welcome_speed": 25, "welcome_word_seconds": .2, "welcome_fps": 5, "welcome_dim": 5}


class WelcomeMixin:
    def _build_welcome_group(self, inner: ttk.Frame) -> None:
        t, opts = self.t, welcome.options_from(self.settings)
        grp = ttk.Labelframe(inner, text=t("wel_group"), padding=(10, 6))
        self._settings_groups["welcome_group"] = grp
        self._welcome_labels = {k: {v: t(f"{k}_{v}") for v in values} for k, values in welcome.CHOICES.items()}

        def row(parent: ttk.Frame, key: str) -> None:
            value = opts[key]
            if isinstance(value, bool):
                self.vars[key] = tk.BooleanVar(value=value)
                ttk.Checkbutton(parent, text=t(key), variable=self.vars[key]).pack(anchor="w", pady=1)
                return
            line = ttk.Frame(parent)
            line.pack(anchor="w", pady=1)
            if key in welcome.CHOICES:
                labels = list(self._welcome_labels[key].values())
                self.vars[key] = tk.StringVar(value=self._welcome_labels[key][value])
                ttk.Label(line, text=t(key)).pack(side="left")
                ttk.Combobox(line, state="readonly", values=labels, width=max(map(len, labels)) + 2,
                             textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
            elif isinstance(value, list):
                self.vars[key] = tk.StringVar(value=", ".join(map(str, value)))
                ttk.Label(line, text=t(key)).pack(side="left")
                ttk.Entry(line, width=30, textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
            else:
                low, high = welcome.LIMITS[key]
                self.vars[key] = tk.StringVar(value=f"{value:g}")
                ttk.Spinbox(line, from_=low, to=high, increment=STEPS.get(key, 1), width=7,
                            textvariable=self.vars[key]).pack(side="left")
                ttk.Label(line, text=t("pace_rec", label=t(key), value=f"{welcome.DEFAULTS[key]:g}"), wraplength=740,
                          justify="left").pack(side="left", padx=(6, 0))

        ttk.Label(grp, text=t("wel_group_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        for key in BASIC:
            row(grp, key)
        ttk.Button(grp, text=t("wel_replay"), style="Compact.TButton", command=self._welcome_replay
                   ).pack(anchor="w", pady=(4, 2))
        toggle_button = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        toggle_button.pack(anchor="w", pady=(4, 0))
        advanced = ttk.Frame(grp)
        for key in ADVANCED:
            row(advanced, key)

        def toggle() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w", pady=(2, 0))
            toggle_button.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        toggle_button.configure(command=toggle)

    def _welcome_apply(self) -> None:
        """Form -> settings; an unreadable number keeps the saved value."""
        if "welcome_show" not in self.vars:
            return
        values = welcome.options_from(self.settings)
        for key in (*BASIC, *ADVANCED):
            got = self.vars[key].get()
            if key in welcome.CHOICES:
                values[key] = next((v for v, label in self._welcome_labels[key].items() if label == got), values[key])
            elif isinstance(values[key], bool):
                values[key] = bool(got)
            elif isinstance(values[key], list):
                values[key] = parse_excluded(got)
            else:
                try:
                    values[key] = float(str(got).replace(",", "."))
                except ValueError:
                    pass
        for key, value in welcome.options_from(values).items():
            setattr(self.settings, key, value)

    def _welcome_replay(self) -> None:
        """Show it with what is set in the form right now."""
        self._welcome_apply()
        self._save_settings(self.settings)
        welcome.replay()
