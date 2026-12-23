"""Settings group "Steam family" (v4.1.2) of the classic window: the options of :mod:`family` and its table.

A mixin like the shared places, so ``app.py`` only calls a few methods of it. Read only: there is no button
here that changes anything in the family.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Callable

from . import config as cfg, family as fam, licence
from .other_device import parse_names
from .progress import ROW_CHECKED, ROW_FILTERED

NUMBERS = {"family_quiet_days": "fam_quiet", "family_max_parallel": "fam_max_parallel",
           "family_min_copies": "fam_min_copies", "family_guard_own_days": "fam_guard_own",
           "family_refresh_hours": "fam_refresh_hours"}
SWITCHES = {"family_enabled": "fam_enabled", "family_show_all": "fam_show_all", "family_owner_column": "fam_owner_column",
            "family_idle": "fam_idle", "family_achievements": "fam_achievements", "family_playtime": "fam_playtime"}
HINTS = {"family_idle": "fam_idle_hint", "family_achievements": "fam_achievements_hint",
         "family_quiet_days": "fam_quiet_hint", "family_skip_members": "fam_skip_members_hint"}
BASIC = ("family_show_all", "family_owner_column", "family_idle", "family_achievements", "family_quiet_days",
         "family_max_parallel")
ADVANCED = ("family_min_copies", "family_skip_members", "family_guard_own_days", "family_playtime",
            "family_refresh_hours")
RELOAD = ("family_enabled", "family_show_all", "family_playtime", "family_refresh_hours")   # Steam is asked again


class FamilyMixin:
    # -- the form ------------------------------------------------------------------------------
    def _build_family_group(self, inner: ttk.Frame) -> None:
        t = self.t
        grp = ttk.Labelframe(inner, text="👪 " + t("fam_title"), padding=(10, 6))
        self._settings_groups["family_group"] = grp
        for key in SWITCHES:
            self.vars[key] = tk.BooleanVar()
        for key in (*NUMBERS, "family_skip_members"):
            self.vars[key] = tk.StringVar()
        self._family_reload()

        def muted(parent, text: str, **kw) -> None:
            ttk.Label(parent, text=text, style="Muted.TLabel", wraplength=820, justify="left").pack(anchor="w", **kw)

        def row(parent, key: str) -> None:
            if key in SWITCHES:
                ttk.Checkbutton(parent, text=t(SWITCHES[key]), variable=self.vars[key]).pack(anchor="w", pady=1)
            else:
                line = ttk.Frame(parent)
                line.pack(anchor="w", pady=1)
                if key in NUMBERS:
                    low, high = fam.LIMITS[key]
                    ttk.Spinbox(line, from_=low, to=high, width=6, textvariable=self.vars[key]).pack(side="left")
                    ttk.Label(line, text=t("pace_rec", label=t(NUMBERS[key]), value=fam.DEFAULTS[key]),
                              wraplength=740, justify="left").pack(side="left", padx=(6, 0))
                else:
                    ttk.Label(line, text=t("fam_skip_members")).pack(side="left")
                    ttk.Entry(line, width=40, textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
            if key in HINTS:
                muted(parent, t(HINTS[key]), padx=(20, 0), pady=(0, 3))

        muted(grp, t("fam_hint"), pady=(0, 4))
        row(grp, "family_enabled")
        self.vars["family_state"] = tk.StringVar()
        ttk.Label(grp, textvariable=self.vars["family_state"], style="Hint.TLabel", wraplength=820,
                  justify="left").pack(anchor="w", pady=(2, 2))
        self._family_tree = ttk.Treeview(grp, columns=fam.TABLE_COLUMNS, show="headings", height=4,
                                         selectmode="none")
        for i, col in enumerate(fam.TABLE_COLUMNS):
            self._family_tree.heading(col, text=t(col))
            self._family_tree.column(col, width=180 if i == 0 else 100, anchor="w" if i < 2 else "e", stretch=i == 0)
        self._family_tree.pack(anchor="w", fill="x")
        ttk.Button(grp, text=t("fam_refresh"), style="Compact.TButton", command=self._family_ask_again
                   ).pack(anchor="w", pady=(4, 2))
        self.vars["family_unshared"] = tk.StringVar()
        ttk.Label(grp, textvariable=self.vars["family_unshared"], style="Muted.TLabel", wraplength=820,
                  justify="left").pack(anchor="w")
        muted(grp, t("fam_limits"), pady=(0, 4))
        for key in BASIC:
            row(grp, key)
        button = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        button.pack(anchor="w", pady=(2, 0))
        advanced = ttk.Frame(grp)
        for key in ADVANCED:
            row(advanced, key)

        def toggle() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w", pady=(2, 0))
            button.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        button.configure(command=toggle)
        self._family_show()

    def _family_show(self) -> None:
        """State line, table and the list of games that are not shared."""
        if "family_state" not in self.vars:
            return
        self.vars["family_state"].set(fam.about(self.t, self.games or []))
        self.vars["family_unshared"].set(fam.not_shared_text(self.t))
        self._family_tree.delete(*self._family_tree.get_children())
        for row in fam.table(self.t):
            self._family_tree.insert("", "end", values=row)

    def _family_reload(self) -> None:
        """Settings -> form."""
        if "family_enabled" not in self.vars:
            return
        for key, value in fam.options_from(self.settings).items():
            if key == "family_skip_members":
                value = ", ".join(value)
            if key in self.vars:
                self.vars[key].set(value)

    def _family_apply(self) -> None:
        """Form -> settings; an unreadable number keeps the saved value."""
        if "family_enabled" not in self.vars:
            return
        before = fam.options_from(self.settings)
        values = dict(before)
        for key in SWITCHES:
            values[key] = bool(self.vars[key].get())
        for key in NUMBERS:
            text = str(self.vars[key].get()).strip()
            if text.isdigit():
                values[key] = int(text)
        values["family_skip_members"] = parse_names(self.vars["family_skip_members"].get())
        values = fam.options_from(values)
        for key, value in values.items():
            setattr(self.settings, key, value)
        changed = {k for k in values if values[k] != before[k]}
        if not changed or self.games is None:
            return
        if changed.intersection(RELOAD):
            self._load_library(lambda _games: None, force=True, silent=True)
        else:
            self._family_rules(self.games, True)
            self._feed_active_schedulers(self.games)
            self._render()

    # -- the library ---------------------------------------------------------------------------
    def _family_hook(self) -> Callable:
        """What :func:`library.fetch_library` asks for the family (runs on the loading thread)."""
        if not hasattr(self, "_family_reader"):
            self._family_reader = fam.Reader(community=self._community_opener)
            self._family_force = False
        force, self._family_force = self._family_force, False
        return fam.library_hook(self.settings, cfg.CACHE_DIR, self._family_reader, force,
                                lambda: setattr(self, "_family_waits", True))

    def _family_ask_again(self) -> None:
        self._family_apply()
        self._family_hook()          # makes sure the reader exists
        self._family_force = True
        self._load_library(lambda _games: None, force=True)

    def _family_rules(self, games: list, announce: bool = False) -> None:
        """Decide which borrowed games stay out of the runs; running ones leave them, too."""
        fam.update_held(games, self.settings)
        for runner in (self.playtime_scheduler, self.ach_scheduler):
            count = runner.drop_held() if runner is not None else 0
            if count:
                self._append(self.t("fam_log_left", count=count))
        for text in (fam.status_line(self.t, games), licence.status_line(self.t, games)) if announce else ():
            if text:
                self._append(text)
        self._family_show()

    def _kind_label(self, row) -> str:
        """"Type" of a row; a borrowed game also names its owner there."""
        text = self.t("kind_" + row.kind)
        owner = fam.owner_text(row.appid) if self.settings.family_owner_column else ""
        return f"{text} · {owner}" if owner else text

    def _row_state(self, row) -> str:
        """Why a borrowed game or one without a licence stays out, instead of just "filtered"."""
        if row.state == ROW_CHECKED and row.detail:
            return self.t("lic_checked")
        held = row.state == ROW_FILTERED and row.detail
        return self.t("fam_hold_" + row.detail if held else self.ROW_KEYS[row.state])
