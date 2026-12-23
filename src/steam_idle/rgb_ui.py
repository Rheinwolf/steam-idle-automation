"""Settings group "PC lighting" of the classic window (v4.5.2) – the Tk side of :mod:`rgb_sync`."""

from __future__ import annotations

import tkinter as tk
import webbrowser
from collections import deque
from tkinter import ttk

from . import rgb_sync


def label_key(key: str, value: str) -> str:
    """Text key of one choice; styles and colours are called like in the settings of the running light."""
    if key in ("rgb_effect", "rgb_colors"):
        if value == "app":
            return "rgb_like_window"
        return ("qt_glow_style_" if key == "rgb_effect" else "qt_glow_colors_") + value
    return f"{key}_{value}"


class RgbMixin:
    """Expects the attributes of :class:`app.App`."""

    _rgb = None

    def _rgb_init(self) -> None:
        self._rgb_news: deque[str] = deque()        # the lighting has its own thread, Tk does not like that
        self._rgb_shown = None
        self._rgb = rgb_sync.RgbSync(
            lambda: self.settings, lambda: self.t, log=self._rgb_news.append,
            games=lambda: bool(self.slot_pool.active_appids()), blocked=lambda: self._account_busy)
        self._rgb.options_changed()

    def _rgb_tick(self) -> None:
        try:
            self._rgb.front = self.root.focus_displayof() is not None
        except (KeyError, tk.TclError):             # a list that is just open is unknown to tkinter
            self._rgb.front = True
        while self._rgb_news:
            self._append(self._rgb_news.popleft())
        if self._rgb.status is not self._rgb_shown:
            self._rgb_show()

    def _build_rgb_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("rgb_title"), padding=(10, 6))
        self._settings_groups["rgb_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._rgb_save
        self._rgb_labels: dict[str, dict[str, str]] = {}

        def check(parent, key: str) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            return ttk.Checkbutton(parent, text=t(key), variable=self.vars[key], command=save)

        def label(parent, key: str, line: int) -> None:
            ttk.Label(parent, text=t(key), wraplength=420, justify="left").grid(row=line, column=0, sticky="w", pady=2)

        def choose(parent, key: str, line: int) -> None:
            names = self._rgb_labels[key] = {v: t(label_key(key, v)) for v in rgb_sync.CHOICES[key]}
            self.vars[key] = tk.StringVar(value=names[getattr(s, key)])
            label(parent, key, line)
            box = ttk.Combobox(parent, textvariable=self.vars[key], values=list(names.values()), state="readonly",
                               width=44)
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<<ComboboxSelected>>", lambda _e: save())

        def number(parent, key: str, line: int) -> None:
            _default, low, high = rgb_sync.LIMITS[key]
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            label(parent, key, line)
            box = ttk.Spinbox(parent, from_=low, to=high, increment=1, width=7, command=save,
                              textvariable=self.vars[key])
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())

        ttk.Label(grp, text=t("rgb_hint") + "\n" + t("rgb_experimental"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        check(grp, "rgb_sync").grid(row=1, column=0, sticky="w")
        self._rgb_state = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self._rgb_state, wraplength=780, justify="left"
                  ).grid(row=2, column=0, sticky="w", pady=(6, 0))
        self._rgb_devices = ttk.Frame(grp)
        basic = ttk.Frame(grp)
        basic.grid(row=4, column=0, sticky="w", pady=(6, 0))
        for line, key in enumerate(("rgb_effect", "rgb_colors", "rgb_when")):
            choose(basic, key, line)
        number(basic, "rgb_brightness", 3)
        row = ttk.Frame(grp)
        row.grid(row=5, column=0, sticky="w", pady=(6, 0))
        ttk.Button(row, text=t("rgb_search"), command=self._rgb.options_changed).pack(side="left", padx=(0, 6))
        ttk.Button(row, text=t("rgb_report"), command=lambda: webbrowser.open(rgb_sync.REPORT_URL)
                   ).pack(side="left", padx=(0, 6))
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left")

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        choose(adv, "rgb_source", 0)
        ttk.Label(adv, text=t("rgb_source_hint"), style="Hint.TLabel", wraplength=760, justify="left"
                  ).grid(row=1, column=0, columnspan=2, sticky="w")
        choose(adv, "rgb_spread", 2)
        number(adv, "rgb_seconds", 3)
        number(adv, "rgb_fps", 4)
        check(adv, "rgb_reverse").grid(row=5, column=0, columnspan=2, sticky="w")
        check(adv, "rgb_restore").grid(row=6, column=0, columnspan=2, sticky="w")
        label(adv, "rgb_host", 7)
        self.vars["rgb_host"] = tk.StringVar(value=s.rgb_host)
        host = ttk.Entry(adv, textvariable=self.vars["rgb_host"], width=24)
        host.grid(row=7, column=1, sticky="w", padx=(8, 0), pady=2)
        host.bind("<FocusOut>", lambda _e: save())
        host.bind("<Return>", lambda _e: save())
        number(adv, "rgb_port", 8)

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=6, column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._rgb_boxes: dict[str, tk.BooleanVar] = {}
        self._rgb_show()

    def _rgb_show(self) -> None:
        if not hasattr(self, "_rgb_state"):
            return
        self._rgb_shown = status = self._rgb.status
        try:
            self._rgb_state.set("\n".join(self._rgb.lines()))
            names = list(dict.fromkeys(d[0] for d in status.devices))
            if names == list(self._rgb_boxes):
                return
            for child in self._rgb_devices.winfo_children():
                child.destroy()
            self._rgb_boxes = {}
            if not names:
                self._rgb_devices.grid_remove()
                return
            ttk.Label(self._rgb_devices, text=self.t("rgb_devices")).pack(anchor="w")
            for name in names:
                var = self._rgb_boxes[name] = tk.BooleanVar(value=name not in self.settings.rgb_skip)
                ttk.Checkbutton(self._rgb_devices, text=name, variable=var, command=self._rgb_save
                                ).pack(anchor="w", padx=(12, 0))
            self._rgb_devices.grid(row=3, column=0, sticky="w", pady=(4, 0))
        except tk.TclError:     # the settings are being built again
            pass

    def _rgb_apply(self) -> None:
        s, v = self.settings, self.vars
        if "rgb_sync" not in v:
            return
        values = {key: v[key].get() for key in (*rgb_sync.SWITCHES, *rgb_sync.LIMITS, "rgb_host")}
        for key, names in self._rgb_labels.items():
            shown = v[key].get()
            values[key] = next((value for value, name in names.items() if name == shown), getattr(s, key))
        # a device that is unplugged at the moment keeps its answer
        values["rgb_skip"] = [n for n in s.rgb_skip if n not in self._rgb_boxes]
        values["rgb_skip"] += [n for n, var in self._rgb_boxes.items() if not var.get()]
        for key, value in rgb_sync.options_from(values).items():
            setattr(s, key, value)
        for key in (*rgb_sync.LIMITS, "rgb_host"):
            v[key].set(str(getattr(s, key)))

    def _rgb_save(self) -> None:
        self._rgb_apply()
        self._save_settings(self.settings)
        self._rgb.options_changed()
