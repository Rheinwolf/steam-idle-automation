"""Settings box and notification of :mod:`limit_watch` for the classic window (v4.4.2)."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import __version__, limit_watch as lw, tray

NOTE_ICON_MS = 25_000       # without a permanent icon, a borrowed one stays this long for the notification
NUMBERS = {"limit_watch_total": ("lw_total", 1), "limit_watch_after_seconds": ("lw_after", 5),
           "limit_watch_repeat_minutes": ("lw_repeat", 5), "limit_watch_seconds": ("lw_seconds", 1)}
CHOICES = {"limit_watch_action": ("lw_action", {"tell": "lw_action_tell", "room": "lw_action_room"}),
           "limit_watch_pick": ("share_pick", {p: "share_pick_" + p for p in lw.PICKS})}
SWITCHES = {"limit_watch": "lw_on", "limit_watch_desktop": "lw_desktop", "limit_watch_phone": "lw_phone"}


class LimitWatchMixin:
    """Expects the attributes of :class:`app.App`."""

    def _limit_init(self) -> None:
        self._limit_desk = lw.Desk(
            settings=lambda: self.settings, tr=lambda: self.t, pool=self.slot_pool, runners=self._idle_runners,
            name=self._game_name, log=self._limit_log, desktop=self._system_note, phone=self._events_phone)

    def _limit_log(self, text: str) -> None:
        self._append(text)
        self.status.set(text)

    def _limit_tick(self, now: float) -> None:
        self._limit_desk.tick(now, self._own_appids(), bool(self._idle_runners()) or self.card_farmer is not None)

    def _system_note(self, title: str, text: str) -> None:
        """A Windows notification even without a permanent icon next to the clock."""
        if self._tray_icon is not None:
            self._tray_icon.notify(title, text)
            return
        if not tray.is_supported():
            return              # the line in the log and in the status bar has to do
        from .app import _find_icon

        def click(kind: str, _x: int, _y: int) -> None:
            if kind in ("double", "balloon"):
                self.events.put(("call", self._show_from_tray))
        icon = tray.TrayIcon(f"{self.t('title')} v{__version__}", _find_icon("icon.ico"), on_click=click,
                             on_action=lambda _action: None)
        if icon.start():
            icon.notify(title, text)
            self.root.after(NOTE_ICON_MS, icon.stop)
        else:
            icon.stop()

    # -- settings ------------------------------------------------------------------------------
    def _build_limit_box(self, parent: ttk.Frame, row: int) -> None:
        t, opts = self.t, lw.options_from(self.settings)
        box = ttk.Frame(parent)
        box.grid(row=row, column=0, columnspan=3, sticky="w", pady=(6, 2))
        self._limit_labels = {key: {c: t(name) for c, name in names.items()} for key, (_l, names) in CHOICES.items()}
        for key, value in opts.items():
            if key in SWITCHES:
                self.vars[key] = tk.BooleanVar(value=value)
            else:
                self.vars[key] = tk.StringVar(value=self._limit_labels[key][value] if key in CHOICES else f"{value:g}")

        def line(place, key: str) -> None:
            if key in SWITCHES:
                ttk.Checkbutton(place, text=t(SWITCHES[key]), variable=self.vars[key]).pack(anchor="w", pady=1)
                return
            frame = ttk.Frame(place)
            frame.pack(anchor="w", pady=1)
            if key in CHOICES:
                ttk.Label(frame, text=t(CHOICES[key][0])).pack(side="left")
                ttk.Combobox(frame, values=list(self._limit_labels[key].values()), width=44, state="readonly",
                             textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
                return
            text, step = NUMBERS[key]
            low, high = lw.LIMITS[key]
            ttk.Spinbox(frame, from_=low, to=high, increment=step, width=8, textvariable=self.vars[key]
                        ).pack(side="left")
            ttk.Label(frame, text=t("pace_rec", label=t(text), value=f"{lw.DEFAULTS[key]:g}")
                      ).pack(side="left", padx=(6, 0))

        line(box, "limit_watch")
        ttk.Label(box, text=t("lw_on_hint"), style="Muted.TLabel", wraplength=780, justify="left").pack(anchor="w")
        body = ttk.Frame(box)
        holder = ttk.Frame(box, height=1)
        holder.pack(anchor="w", fill="x")
        line(body, "limit_watch_action")
        note = ttk.Label(body, text=t("lw_pause_note"), style="Hint.TLabel", wraplength=780, justify="left")
        button = ttk.Button(body, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        button.pack(anchor="w", pady=(2, 0))
        advanced = ttk.Frame(body)
        for key in ("limit_watch_pick", *NUMBERS, "limit_watch_desktop", "limit_watch_phone"):
            line(advanced, key)

        def toggle() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w", pady=(2, 0))
            button.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        button.configure(command=toggle)

        def refresh(*_args) -> None:
            if self.vars["limit_watch"].get():
                body.pack(in_=holder, anchor="w", fill="x")
                body.lift()
            else:
                body.pack_forget()
                holder.configure(height=1)
            if self.vars["pause_when_playing"].get():
                note.pack(anchor="w", before=button)
            else:
                note.pack_forget()
        for key in ("limit_watch", "pause_when_playing"):
            self.vars[key].trace_add("write", refresh)
        refresh()

    def _limit_apply(self) -> None:
        """Form -> settings; unreadable numbers keep the saved value."""
        if "limit_watch" not in self.vars:
            return
        values = lw.options_from(self.settings)
        for key in SWITCHES:
            values[key] = bool(self.vars[key].get())
        for key, labels in self._limit_labels.items():
            chosen = self.vars[key].get()
            values[key] = next((c for c, label in labels.items() if label == chosen), values[key])
        for key in NUMBERS:
            try:
                values[key] = float(str(self.vars[key].get()).strip().replace(",", "."))
            except ValueError:
                pass
        for key, value in lw.normalize_options(values).items():
            setattr(self.settings, key, value)
