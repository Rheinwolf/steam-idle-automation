"""Settings group "Steam events" of the classic window (v4.0.5) – the Tk side of :mod:`event_desk`."""

from __future__ import annotations

import time
import tkinter as tk
import webbrowser
from tkinter import messagebox, ttk

from . import event_helper as eh
from .event_desk import EventDesk


class EventsMixin:
    """Expects the attributes of :class:`app.App`."""

    _event_desk = None

    def _events_init(self) -> None:
        self._event_desk = EventDesk(
            lambda: self.settings, lambda: self.t, log=self._append,
            post=lambda fn: self.events.put(("call", fn)), changed=self._events_show, desktop=self._events_desktop,
            phone=self._events_phone, blocked=lambda: self._account_busy)

    def _events_desktop(self, title: str, text: str) -> None:
        icon = getattr(self, "_tray_icon", None)
        if icon is not None and getattr(self, "_in_tray", False):
            icon.notify(title, text)

    def _events_phone(self, title: str, text: str) -> None:
        server = getattr(self, "_remote_server", None)
        if server is not None:
            server.feed.emit("notice", title=title, text=text)
        self.phone_push.notice(title, text)

    def _build_events_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("ev_title"), padding=(10, 6))
        self._settings_groups["events_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._events_save
        self._ev_labels: dict[str, dict[str, str]] = {}

        def check(parent, key: str, text: str, value: bool) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=value)
            return ttk.Checkbutton(parent, text=text, variable=self.vars[key], command=save)

        def choose(parent, key: str, values, prefix: str) -> ttk.Combobox:
            labels = self._ev_labels[key] = {v: t(prefix + v) for v in values}
            self.vars[key] = tk.StringVar(value=labels[getattr(s, key)])
            box = ttk.Combobox(parent, textvariable=self.vars[key], state="readonly", width=46,
                               values=list(labels.values()))
            box.bind("<<ComboboxSelected>>", lambda _e: save())
            return box

        def button(parent, key: str, command, style: str = "Compact.TButton") -> ttk.Button:
            b = ttk.Button(parent, text=t(key), style=style, command=command)
            b.pack(side="left", padx=(0, 6))
            return b

        ttk.Label(grp, text=t("ev_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        row = ttk.Frame(grp)
        row.grid(row=1, column=0, sticky="w")
        ttk.Label(row, text=t("ev_mode")).pack(side="left", padx=(0, 6))
        choose(row, "event_mode", eh.MODES, "ev_mode_").pack(side="left")
        self._ev_state = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self._ev_state, wraplength=780, justify="left"
                  ).grid(row=2, column=0, sticky="w", pady=(6, 0))
        row = ttk.Frame(grp)
        row.grid(row=3, column=0, sticky="w", pady=(6, 0))
        self._ev_check = button(row, "ev_check", lambda: self._event_desk.start(False), "Accent.TButton")
        self._ev_run = button(row, "ev_run", self._events_run)
        self._ev_stop = button(row, "ev_stop", lambda: self._event_desk.stop())
        row = ttk.Frame(grp)
        row.grid(row=4, column=0, sticky="w", pady=(4, 0))
        button(row, "ev_open_queue", lambda: webbrowser.open(eh.QUEUE_PAGE))
        button(row, "ev_open_items", lambda: webbrowser.open(eh.ITEMS_PAGE))
        self._ev_awards = button(row, "ev_open_awards", self._events_open_awards)
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left")

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        self._ev_dates = tk.StringVar(value="")
        ttk.Label(adv, textvariable=self._ev_dates, style="Hint.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 4))
        line = 1

        def full(widget, indent: int = 0) -> None:
            nonlocal line
            widget.grid(row=line, column=0, columnspan=2, sticky="w", padx=(indent, 0))
            line += 1

        def number(key: str) -> None:
            nonlocal line
            _default, low, high = eh.LIMITS[key]
            ttk.Label(adv, text=t(key.replace("event_", "ev_")), wraplength=420, justify="left"
                      ).grid(row=line, column=0, sticky="w", pady=2)
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            box = ttk.Spinbox(adv, from_=low, to=high, increment=1, width=8, command=save, textvariable=self.vars[key])
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
            line += 1

        full(check(adv, "event_queue", t("ev_queue"), s.event_queue))
        ttk.Label(adv, text=t("ev_queue_type")).grid(row=line, column=0, sticky="w", pady=2)
        choose(adv, "event_queue_type", eh.QUEUE_TYPES, "ev_type_").grid(row=line, column=1, sticky="w", padx=(8, 0))
        line += 1
        number("event_queues_max")
        number("event_item_seconds")
        full(check(adv, "event_queue_always", t("ev_queue_always"), s.event_queue_always))
        full(check(adv, "event_sticker", t("ev_sticker"), s.event_sticker))
        number("event_check_hours")
        number("event_start_hour")
        full(ttk.Label(adv, text=t("ev_notify")))
        for kind in eh.NOTICES:
            full(check(adv, "event_tell_" + kind, t("ev_tell_" + kind), kind in s.event_notify), 12)
        number("event_days_before")
        number("event_last_days")
        full(check(adv, "event_desktop", t("ev_desktop"), s.event_desktop))
        full(check(adv, "event_phone", t("ev_phone"), s.event_phone))

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=5, column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._events_show()

    def _events_award(self):
        now = time.time()
        return next((e for e in self._event_desk.view().events if e.kind == eh.AWARDS and e.running(now)), None)

    def _events_open_awards(self) -> None:
        award = self._events_award()
        if award is not None:
            webbrowser.open(eh.awards_page(award))

    def _events_run(self) -> None:
        if not self._event_desk.signed_in:
            messagebox.showinfo(self.t("ev_title"), self.t("ev_err_login"))
        elif messagebox.askyesno(self.t("ev_title"), self.t("ev_run_ask")):
            self._event_desk.start(True)

    def _events_show(self) -> None:
        if not hasattr(self, "_ev_dates"):
            return
        desk = self._event_desk
        try:
            self._ev_state.set("\n".join(desk.lines()))
            self._ev_dates.set("\n".join([self.t("ev_dates") + ":", *desk.dates()]))
            for b, on in ((self._ev_check, not desk.running), (self._ev_run, not desk.running),
                          (self._ev_stop, desk.running), (self._ev_awards, self._events_award() is not None)):
                b.state(["!disabled"] if on else ["disabled"])
        except tk.TclError:     # the settings are being built again
            pass

    def _events_apply(self) -> None:
        s, v = self.settings, self.vars
        if "event_mode" not in v:
            return
        for key, labels in self._ev_labels.items():
            setattr(s, key, next((value for value, label in labels.items() if label == v[key].get()), ""))
        for key in eh.SWITCHES:
            setattr(s, key, bool(v[key].get()))
        for key in eh.LIMITS:
            setattr(s, key, v[key].get())
        s.event_notify = [n for n in eh.NOTICES if v["event_tell_" + n].get()]
        for key, value in eh.options_from(s).items():
            setattr(s, key, value)
        for key in eh.LIMITS:
            v[key].set(str(getattr(s, key)))

    def _events_save(self) -> None:
        self._events_apply()
        self._save_settings(self.settings)
        self._event_desk.options_changed()
        self._events_show()
