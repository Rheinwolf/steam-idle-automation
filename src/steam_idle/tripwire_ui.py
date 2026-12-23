"""Settings group "Tripwire" of the classic window (v4.3.7) – the Tk side of :mod:`tripwire_desk`."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import tripwire as tw
from .tripwire_desk import TripwireDesk

_BASIC = ("tripwire", "tripwire_stall", "tripwire_diff")
_MORE = ("tripwire_learn", "tripwire_recovered")


def text_key(key: str) -> str:
    return "tw_on" if key == "tripwire" else key.replace("tripwire_", "tw_")


class TripwireMixin:
    """Expects the attributes of :class:`app.App` and :class:`events_ui.EventsMixin`."""

    _tripwire = None

    def _tripwire_init(self) -> None:
        self._tripwire = TripwireDesk(
            lambda: self.settings, lambda: self.t, log=self._append,
            post=lambda fn: self.events.put(("call", fn)), running=self._tripwire_running,
            shown=lambda: {r.appid: (r.name, r.played_hours) for r in self._remote_views()[0].rows},
            restart=lambda ids: self.playtime_scheduler.restart_games(ids)
            if self.playtime_scheduler and not self._stop_holds("playtime") else 0,
            changed=self._tripwire_show, desktop=self._events_desktop, phone=self._events_phone,
            blocked=lambda: self._account_busy)

    def _tripwire_running(self) -> list[int]:
        sched = self.playtime_scheduler
        if sched is None or sched.fixed_seconds is not None:     # the Test button is no real run
            return []
        return [j.appid for j in sched.snapshot().running if j.state == "running"]

    def _build_tripwire_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("tw_title"), padding=(10, 6))
        self._settings_groups["tripwire_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._tripwire_save

        def check(parent, key: str, text: str) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            return ttk.Checkbutton(parent, text=t(text), variable=self.vars[key], command=save)

        ttk.Label(grp, text=t("tw_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        for i, key in enumerate(_BASIC, 1):
            check(grp, key, text_key(key)).grid(row=i, column=0, sticky="w", padx=(0 if i == 1 else 12, 0))
        self._tw_state = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self._tw_state, wraplength=780, justify="left"
                  ).grid(row=4, column=0, sticky="w", pady=(6, 0))
        row = ttk.Frame(grp)
        row.grid(row=5, column=0, sticky="w", pady=(6, 0))
        self._tw_check = ttk.Button(row, text=t("tw_check"), style="Accent.TButton",
                                    command=lambda: self._tripwire.check())
        self._tw_check.pack(side="left", padx=(0, 6))
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left")

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        line = 0
        for key, (default, low, high) in tw.LIMITS.items():
            ttk.Label(adv, text=t(text_key(key)), wraplength=420, justify="left"
                      ).grid(row=line, column=0, sticky="w", pady=2)
            self.vars[key] = tk.StringVar(value=f"{getattr(s, key):g}")
            box = ttk.Spinbox(adv, from_=low, to=high, increment=0.5 if isinstance(default, float) else 1, width=8,
                              command=save, textvariable=self.vars[key])
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
            line += 1
        ttk.Label(adv, text=t("tw_action"), wraplength=420, justify="left").grid(row=line, column=0, sticky="w", pady=2)
        self._tw_actions = {a: t("tw_action_" + a) for a in tw.ACTIONS}
        self.vars["tripwire_action"] = tk.StringVar(value=self._tw_actions[s.tripwire_action])
        pick = ttk.Combobox(adv, textvariable=self.vars["tripwire_action"], state="readonly", width=46,
                            values=list(self._tw_actions.values()))
        pick.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
        pick.bind("<<ComboboxSelected>>", lambda _e: save())
        ttk.Label(adv, text=t("tw_ignore"), wraplength=420, justify="left"
                  ).grid(row=line + 1, column=0, sticky="w", pady=2)
        self.vars["tripwire_ignore"] = tk.StringVar(value=", ".join(map(str, s.tripwire_ignore)))
        ids = ttk.Entry(adv, textvariable=self.vars["tripwire_ignore"], width=30)
        ids.grid(row=line + 1, column=1, sticky="w", padx=(8, 0), pady=2)
        ids.bind("<FocusOut>", lambda _e: save())
        ids.bind("<Return>", lambda _e: save())
        line += 2
        for key, text in (*((k, text_key(k)) for k in _MORE),
                          ("tripwire_desktop", "ev_desktop"), ("tripwire_phone", "ev_phone")):
            check(adv, key, text).grid(row=line, column=0, columnspan=2, sticky="w")
            line += 1

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=6, column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._tripwire_show()

    def _tripwire_show(self) -> None:
        if not hasattr(self, "_tw_check"):
            return
        try:
            self._tw_state.set("\n".join(self._tripwire.lines()))
            self._tw_check.state(["disabled"] if self._tripwire.busy else ["!disabled"])
        except tk.TclError:     # the settings are being built again
            pass

    def _tripwire_apply(self) -> None:
        s, v = self.settings, self.vars
        if "tripwire_ignore" not in v:
            return
        raw = {key: v[key].get() for key in (*tw.SWITCHES, *tw.LIMITS, "tripwire_ignore")}
        raw["tripwire_diff_hours"] = raw["tripwire_diff_hours"].replace(",", ".")
        raw["tripwire_action"] = next((a for a, label in self._tw_actions.items()
                                       if label == v["tripwire_action"].get()), "")
        for key, value in tw.options_from(raw).items():
            setattr(s, key, value)
        for key in tw.LIMITS:
            v[key].set(f"{getattr(s, key):g}")
        v["tripwire_ignore"].set(", ".join(map(str, s.tripwire_ignore)))

    def _tripwire_save(self) -> None:
        self._tripwire_apply()
        self._save_settings(self.settings)
        self._tripwire.options_changed()
