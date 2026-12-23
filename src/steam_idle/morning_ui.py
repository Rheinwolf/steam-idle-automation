"""Settings group "Good-morning report" of the classic window (v4.3.9) – the Tk side of :mod:`morning_desk`."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import morning_report as mr
from .morning_desk import MorningDesk, games_now
from .progress import ROW_OPEN, ROW_WAITING


class MorningMixin:
    """Expects the attributes of :class:`app.App`."""

    _morning = None

    def _morning_init(self) -> None:
        self._morning = MorningDesk(
            lambda: self.settings, lambda: self.t, measure=self._morning_now, log=self._append,
            busy=lambda: bool(self.loading), blocked=lambda: self._account_busy, changed=self._morning_show,
            desktop=self._events_desktop, phone=self._morning_phone)

    def _morning_phone(self, title: str, text: str, push: str) -> None:
        server = getattr(self, "_remote_server", None)
        if server is not None:
            server.feed.emit("notice", title=title, text=text)
        self.phone_push.send("morning", title, push)

    def _morning_now(self) -> mr.Now:
        pt_view, ach_view = self._remote_views()
        pt = self.playtime_snapshot if self.playtime_scheduler is not None else None
        ach = self.ach_snapshot if self.ach_scheduler is not None else None
        return mr.Now(games_now(pt_view.rows, ach_view.rows) if self.games is not None else None,
                      len(pt.running) if pt is not None else self._takeover_count("playtime"),
                      len(ach.running) if ach is not None else self._takeover_count("achievements"),
                      sum(1 for r in pt_view.rows if r.counts and r.state in (ROW_WAITING, ROW_OPEN)))

    def _build_morning_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("mr_title"), padding=(10, 6))
        self._settings_groups["morning_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._morning_save

        def check(parent, key: str, text: str, value: bool) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=value)
            return ttk.Checkbutton(parent, text=text, variable=self.vars[key], command=save)

        def number(parent, key: str) -> ttk.Spinbox:
            _default, low, high = mr.LIMITS[key]
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            box = ttk.Spinbox(parent, from_=low, to=high, increment=1, width=6, command=save, textvariable=self.vars[key])
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
            return box

        ttk.Label(grp, text=t("mr_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        check(grp, "morning_enabled", t("mr_enabled"), s.morning_enabled).grid(row=1, column=0, sticky="w")
        row = ttk.Frame(grp)
        row.grid(row=2, column=0, sticky="w", pady=(4, 0))
        for key in ("morning_hour", "morning_minute"):
            ttk.Label(row, text=t(key.replace("morning_", "mr_"))).pack(side="left", padx=(0, 6))
            number(row, key).pack(side="left", padx=(0, 12))
        self._mr_state = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self._mr_state, wraplength=780, justify="left"
                  ).grid(row=3, column=0, sticky="w", pady=(6, 0))
        row = ttk.Frame(grp)
        row.grid(row=4, column=0, sticky="w", pady=(6, 0))
        ttk.Button(row, text=t("mr_preview"), style="Accent.TButton", command=self._morning_preview
                   ).pack(side="left", padx=(0, 6))
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left")
        self._mr_sample = tk.StringVar(value="")
        self._mr_sample_label = ttk.Label(grp, textvariable=self._mr_sample, style="Hint.TLabel", wraplength=780,
                                          justify="left")

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        line = 0

        def full(widget, indent: int = 0) -> None:
            nonlocal line
            widget.grid(row=line, column=0, columnspan=2, sticky="w", padx=(indent, 0))
            line += 1

        def limit(key: str) -> None:
            nonlocal line
            ttk.Label(adv, text=t(key.replace("morning_", "mr_")), wraplength=420, justify="left"
                      ).grid(row=line, column=0, sticky="w", pady=2)
            number(adv, key).grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            line += 1

        full(ttk.Label(adv, text=t("mr_parts")))
        for part in mr.PARTS:
            full(check(adv, "morning_part_" + part, t("mr_part_" + part), part in s.morning_parts), 12)
        limit("morning_top")
        full(ttk.Label(adv, text=t("mr_days")))
        days = ttk.Frame(adv)
        for day, name in zip(mr.DAYS, t("schedule_days_short").split(",")):
            check(days, f"morning_day_{day}", name.strip(), day in s.morning_days).pack(side="left", padx=(0, 6))
        full(days, 12)
        limit("morning_late_hours")
        for key in ("morning_skip_empty", "morning_phone", "morning_push_names", "morning_desktop"):
            full(check(adv, key, t(key.replace("morning_", "mr_")), getattr(s, key)))

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=6, column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._morning_show()

    def _morning_preview(self) -> None:
        self._mr_sample.set(self._morning.preview())
        self._mr_sample_label.grid(row=5, column=0, sticky="w", pady=(6, 0))

    def _morning_show(self) -> None:
        if not hasattr(self, "_mr_state"):
            return
        try:
            self._mr_state.set("\n".join(self._morning.overview()))
        except tk.TclError:     # the settings are being built again
            pass

    def _morning_apply(self) -> None:
        s, v = self.settings, self.vars
        if "morning_enabled" not in v:
            return
        values = {key: bool(v[key].get()) for key in mr.SWITCHES}
        values.update({key: v[key].get() for key in mr.LIMITS})
        values["morning_parts"] = [p for p in mr.PARTS if v["morning_part_" + p].get()]
        values["morning_days"] = [d for d in mr.DAYS if v[f"morning_day_{d}"].get()]
        for key, value in mr.options_from(values).items():
            setattr(s, key, value)
        for key in mr.LIMITS:
            v[key].set(str(getattr(s, key)))

    def _morning_save(self) -> None:
        self._morning_apply()
        self._save_settings(self.settings)
        self._morning.options_changed()
