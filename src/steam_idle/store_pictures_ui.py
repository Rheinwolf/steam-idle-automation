"""Settings group "Pictures of the whole Steam store" (v4.1.7) of the classic window.

A mixin like the Steam family, so ``app.py`` only calls a few methods of it. This window draws no game
pictures itself (Tk reads no JPEG), but it can fill the archive both other windows show pictures from.
"""
from __future__ import annotations

import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any, Callable

from . import config as cfg, store_pictures as sp
from .cache_manager import describe_bytes
from .engine_catalog import num
from .engine_pictures import PlayWatch, disk_text, estimate_text, measured, state_text, wishes

BASIC = ("spic_scope", "spic_size", "spic_cap_gb")
ADVANCED = (*sp.KIND_KEYS, "spic_soon", "spic_min_reviews", "spic_when", "spic_from_hour", "spic_to_hour",
            "spic_pause_playing", "spic_min_free_gb", "spic_parallel", "spic_per_second", "spic_mbit",
            "spic_refresh_days")

SAYS_IT = ("spic_parallel", "spic_per_second")         # the label names the recommended value itself


class StorePicturesMixin:
    store_pictures = None                            # class default for light-weight test doubles

    def _spic_init(self) -> None:
        self._spic_next, self._spic_busy = 0.0, False
        self.store_pictures = sp.StorePictures(sp.Sources(
            self.settings, catalog=lambda: self._catalog, library=lambda: [g.appid for g in self.games or ()],
            wishes=lambda: wishes(self.settings, self.log),
            need_catalog=lambda: self._spic_later(self._load_catalog_async),
            busy=lambda: bool(self._idle_runners() or self.pipeline_active or self.card_farmer is not None),
            playing=PlayWatch(lambda: self.settings.pause_ignore, lambda: self.slot_pool.active_appids()),
            log=self.log, save=lambda: self._spic_later(self._save_settings)))

    def _spic_later(self, call: Callable[[], Any]) -> None:
        self.events.put(("call", call))              # done by the window's own thread

    def _spic_tick(self, now: float) -> None:
        if self.store_pictures is not None and now >= self._spic_next:
            self._spic_next = now + 1.0
            self.store_pictures.held = self._stop_holds("pictures")
            self.store_pictures.tick()
            self._spic_show()

    def _spic_close(self) -> None:
        if self.store_pictures is not None:
            self.store_pictures.close()

    # -- the form ------------------------------------------------------------------------------
    def _build_store_pictures_group(self, inner: ttk.Frame) -> None:
        t = self.t
        grp = ttk.Labelframe(inner, text=t("spic_title"), padding=(10, 6))
        self._settings_groups["store_pictures_group"] = grp
        self._spic_labels = {k: {v: t(f"{k}_{v}") for v in values} for k, values in sp.CHOICES.items()}
        for key in (*BASIC, *ADVANCED):
            self.vars[key] = tk.BooleanVar() if isinstance(sp.DEFAULTS[key], bool) else tk.StringVar()
        self._spic_reload()

        def row(parent: ttk.Frame, key: str) -> None:
            if isinstance(sp.DEFAULTS[key], bool):
                ttk.Checkbutton(parent, text=t(key), variable=self.vars[key]).pack(anchor="w", pady=1)
                return
            line = ttk.Frame(parent)
            line.pack(anchor="w", pady=1)
            if key in sp.CHOICES:
                labels = list(self._spic_labels[key].values())
                ttk.Label(line, text=t(key)).pack(side="left")
                ttk.Combobox(line, state="readonly", values=labels, width=min(52, max(map(len, labels)) + 2),
                             textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
            else:
                low, high = sp.LIMITS[key]
                ttk.Spinbox(line, from_=low, to=high, width=7, textvariable=self.vars[key]).pack(side="left")
                text = t(key) if key in SAYS_IT else t("pace_rec", label=t(key), value=sp.DEFAULTS[key])
                ttk.Label(line, text=text, wraplength=740, justify="left").pack(side="left", padx=(6, 0))

        ttk.Label(grp, text=t("spic_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        for key in BASIC:
            row(grp, key)
        self._spic_buttons = {}
        line = ttk.Frame(grp)
        line.pack(anchor="w", pady=(4, 2))
        for name, command in (("start", self._spic_measure), ("pause", lambda: self._spic_set(spic_paused=True)),
                              ("resume", lambda: self._spic_set(spic_paused=False)),
                              ("stop", lambda: self._spic_set(spic_on=False, spic_paused=False)),
                              ("delete", self._spic_delete)):
            button = ttk.Button(line, text=t("spic_" + name), style="Compact.TButton", command=command)
            button.pack(side="left", padx=(0, 6))
            self._spic_buttons[name] = button
        self._spic_bar = ttk.Progressbar(grp, style="Green.Horizontal.TProgressbar", maximum=1000)
        self._spic_bar.pack(anchor="w", fill="x", pady=2)
        for key in ("spic_line", "spic_disk", "spic_path"):
            self.vars[key] = tk.StringVar()
        for key in ("spic_line", "spic_disk"):
            ttk.Label(grp, textvariable=self.vars[key], style="Hint.TLabel", wraplength=820, justify="left"
                      ).pack(anchor="w")
        place = ttk.Frame(grp)
        place.pack(anchor="w", pady=(4, 0))
        ttk.Label(place, text=t("spic_folder")).pack(side="left")
        ttk.Button(place, text=t("storage_browse"), style="Compact.TButton", command=self._spic_browse
                   ).pack(side="left", padx=(6, 0))
        ttk.Button(place, text=t("cache_dir_default_btn"), style="Compact.TButton",
                   command=lambda: self._spic_move("")).pack(side="left", padx=(6, 0))
        ttk.Label(grp, textvariable=self.vars["spic_path"], style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w")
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
        self._spic_shown = None
        if self.store_pictures is not None:
            threading.Thread(target=self.store_pictures.count, daemon=True).start()
        self._spic_show()

    def _spic_show(self) -> None:
        """State, progress and the buttons that make sense now; touches a widget only when something changed."""
        if "spic_line" not in self.vars or self.store_pictures is None:
            return
        s, st = self.settings, self.store_pictures.status
        folder = str(sp.folder_for(self.store_pictures.options))
        now = (st, s.spic_on, s.spic_paused, self._spic_busy, folder)
        if now == self._spic_shown:
            return
        self._spic_shown = now
        text = self.t("spic_measuring") if self._spic_busy else state_text(self.t, st) if s.spic_on else ""
        self.vars["spic_line"].set(text)
        self.vars["spic_disk"].set(disk_text(self.t, st))
        self.vars["spic_path"].set(folder)
        self._spic_bar.configure(value=round(1000 * st.done / max(1, st.total)) if s.spic_on else 0)
        for name, on in (("start", not s.spic_on and not self._spic_busy), ("pause", s.spic_on and not s.spic_paused),
                         ("resume", s.spic_on and s.spic_paused), ("stop", s.spic_on),
                         ("delete", st.files > 0 and not self._spic_busy)):
            self._spic_buttons[name].state(["!disabled" if on else "disabled"])

    def _spic_reload(self) -> None:
        """Settings -> form."""
        if "spic_scope" not in self.vars:
            return
        for key, value in sp.options_from(self.settings).items():
            if key in self.vars:
                self.vars[key].set(self._spic_labels[key][value] if key in sp.CHOICES else value)

    def _spic_apply(self) -> None:
        """Form -> settings; an unreadable number keeps the saved value."""
        if "spic_scope" not in self.vars:
            return
        values = sp.options_from(self.settings)
        for key in (*BASIC, *ADVANCED):
            got = self.vars[key].get()
            if key in sp.CHOICES:
                values[key] = next((v for v, label in self._spic_labels[key].items() if label == got), values[key])
            elif key in sp.LIMITS:
                values[key] = int(got) if str(got).strip().isdigit() else values[key]
            else:
                values[key] = bool(got)
        for key, value in sp.options_from(values).items():
            setattr(self.settings, key, value)

    # -- orders --------------------------------------------------------------------------------
    def _spic_set(self, **values: Any) -> None:
        self._spic_apply()
        for key, value in values.items():
            setattr(self.settings, key, value)
        self._save_settings(self.settings)
        self._spic_next = 0.0
        self._spic_tick(time.monotonic())

    def _spic_work(self, work: Callable[[], Any], done: Callable[[Any], None]) -> None:
        """Off the window's thread; ``done`` gets the answer or the error."""
        self._spic_busy = True
        self._spic_show()

        def run() -> None:
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001 - shown to the user
                value = exc

            def finish() -> None:
                self._spic_busy = False
                self._spic_show()
                if isinstance(value, Exception):
                    messagebox.showerror(self.t("spic_title"), str(value), parent=self.root)
                else:
                    done(value)
            self._spic_later(finish)

        threading.Thread(target=run, name="store-pictures-order", daemon=True).start()

    def _spic_measure(self) -> None:
        self._spic_apply()
        self._save_settings(self.settings)
        self._spic_work(lambda: measured(self.store_pictures), self._spic_measured)

    def _spic_measured(self, estimate: sp.Estimate) -> None:
        text, question = estimate_text(self.t, estimate, self.settings)
        title = self.t("spic_title")
        if not question:
            messagebox.showinfo(title, text, parent=self.root)
            if estimate.error:
                return
        elif not messagebox.askyesno(title, text, parent=self.root):
            return
        if estimate.error == sp.W_CATALOG_OFF:
            self.on_catalog_update()                 # says so itself when the Web API key is missing
            if not self.settings.catalog_cache:
                return
        self._spic_set(spic_on=True, spic_paused=False)

    def _spic_browse(self) -> None:
        chosen = filedialog.askdirectory(parent=self.root, initialdir=str(self.store_pictures.archive.path.parent),
                                         title=self.t("spic_folder"))
        if chosen:
            self._spic_move(chosen)

    def _spic_move(self, folder: str) -> None:
        if folder and cfg.check_cache_dir(folder) is None:
            messagebox.showwarning(self.t("spic_folder"), self.t("cache_dir_refused", path=folder), parent=self.root)
            return
        self._spic_set(spic_folder=folder)

    def _spic_delete(self) -> None:
        st = self.store_pictures.status
        if not messagebox.askyesno(self.t("spic_title"), self.t("spic_delete_ask", files=num(self.t, st.files),
                                                                size=describe_bytes(st.size)), parent=self.root):
            return
        self._spic_set(spic_on=False, spic_paused=False)
        self._spic_work(self.store_pictures.delete, lambda _r: self._append(self.t("spic_deleted")))
