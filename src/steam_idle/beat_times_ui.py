"""Settings box "Playthrough time" of the classic window (v4.0.7): the options of :mod:`beat_times`.

A mixin like the unlock pace: ``app.py`` calls :meth:`_build_beat_box`, :meth:`_beat_apply`,
:meth:`_beat_load` and the two entries of the game menu.
"""
from __future__ import annotations

import dataclasses
import threading
import tkinter as tk
import urllib.parse
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk
from typing import Callable, Optional

from . import beat_times as bt
from . import config as cfg

_CHOICES = {"beat_kind": ("beat_kind_", bt.KINDS), "beat_missing": ("beat_missing_", bt.MISSING)}
_STEPS = {"beat_factor": 5, "beat_extra_hours": 1, "beat_min_hours": 1, "beat_max_hours": 5,
          "beat_min_reports": 1, "beat_cache_days": 1}


class BeatTimesMixin:
    def _build_beat_box(self, parent, row: int) -> None:
        t, s, opts = self.t, self.settings, bt.options_from(self.settings)
        box = ttk.Labelframe(parent, text="⏱ " + t("group_beat"), padding=8)
        box.grid(row=row, column=0, columnspan=3, sticky="we", pady=(8, 2))
        ttk.Label(box, text=t("beat_intro"), style="Muted.TLabel", wraplength=820, justify="left").pack(anchor="w")
        self._beat_labels = {key: {v: t(prefix + v) for v in values} for key, (prefix, values) in _CHOICES.items()}

        def line(owner, text: str) -> ttk.Frame:
            frame = ttk.Frame(owner)
            frame.pack(anchor="w", pady=1)
            ttk.Label(frame, text=t(text)).pack(side="left", padx=(0, 6))
            return frame

        def choice(owner, key: str) -> None:
            self.vars[key] = tk.StringVar(value=self._beat_labels[key][opts[key]])
            ttk.Combobox(line(owner, key), values=list(self._beat_labels[key].values()), width=34, state="readonly",
                         textvariable=self.vars[key]).pack(side="left")

        def check(owner, key: str) -> None:
            self.vars[key] = tk.BooleanVar(value=opts[key])
            ttk.Checkbutton(owner, text=t(key), variable=self.vars[key]).pack(anchor="w", pady=1)

        choice(box, "beat_kind")
        check(box, "beat_column")
        self.vars["igdb_client_id"] = tk.StringVar(value=s.igdb_client_id)
        ttk.Entry(line(box, "igdb_client_id"), textvariable=self.vars["igdb_client_id"], width=40).pack(side="left")
        self.vars["igdb_client_secret"] = tk.StringVar(value=s.igdb_client_secret)
        secret = line(box, "igdb_client_secret")
        ttk.Entry(secret, textvariable=self.vars["igdb_client_secret"], show="•", width=40).pack(side="left")
        ttk.Button(secret, text=t("igdb_get_key"), command=lambda: webbrowser.open(bt.KEY_PAGE)
                   ).pack(side="left", padx=(8, 0))
        ttk.Label(box, text=t("hint_igdb"), style="Muted.TLabel", wraplength=820, justify="left").pack(anchor="w")
        buttons = ttk.Frame(box)
        buttons.pack(anchor="w", pady=(6, 2))
        ttk.Button(buttons, text=t("beat_import_csv"), command=self._import_own_times).pack(side="left")
        ttk.Button(buttons, text=t("beat_reload"), command=self._beat_reload).pack(side="left", padx=(8, 0))
        self.vars["beat_status"] = tk.StringVar(value="")
        ttk.Label(box, textvariable=self.vars["beat_status"], style="Hint.TLabel", wraplength=820,
                  justify="left").pack(anchor="w")

        toggle = ttk.Button(box, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        toggle.pack(anchor="w", pady=(2, 0))
        more = ttk.Frame(box)
        check(more, "beat_next_best")
        choice(more, "beat_missing")
        for key, step in _STEPS.items():
            low, high = bt.LIMITS[key]
            self.vars[key] = tk.StringVar(value=f"{opts[key]:g}")
            ttk.Spinbox(line(more, key), from_=low, to=high, increment=step, width=8,
                        textvariable=self.vars[key]).pack(side="left")

        def flip() -> None:
            shown = bool(more.winfo_manager())
            more.pack_forget() if shown else more.pack(anchor="w", pady=(2, 0))
            toggle.configure(text=t("pace_advanced") + (" ▸" if shown else " ▾"))

        toggle.configure(command=flip)

    def _beat_apply(self) -> None:
        """Form -> settings; unreadable numbers keep the saved value."""
        if "beat_kind" not in self.vars:
            return
        s = self.settings
        values = bt.options_from(s)
        for key, labels in self._beat_labels.items():
            chosen = self.vars[key].get()
            values[key] = next((v for v, label in labels.items() if label == chosen), values[key])
        for key in ("beat_next_best", "beat_column"):
            values[key] = bool(self.vars[key].get())
        for key in _STEPS:
            try:
                values[key] = float(str(self.vars[key].get()).strip().replace(",", "."))
            except ValueError:
                pass
        for key, value in bt.options_from(values).items():
            setattr(s, key, value)
        for key in ("igdb_client_id", "igdb_client_secret"):
            setattr(s, key, self.vars[key].get().strip())

    def _beat_restore(self, values: dict) -> None:
        """Put the old options back into the form (declined live change)."""
        for key, value in values.items():
            if key in self.vars:
                self.vars[key].set(self._beat_labels[key][value] if key in _CHOICES
                                   else value if isinstance(value, bool) else f"{value:g}")

    # -- loading -----------------------------------------------------------------
    def _beat_load(self, games, *, force: bool = False, then: Optional[Callable] = None) -> None:
        """Load the times in the background; ``then(result, message)`` runs in the window's thread."""
        s, ids = dataclasses.replace(self.settings), [g.appid for g in games]
        data_dir, cache_dir = cfg.DATA_DIR, cfg.CACHE_DIR
        self._beat_gen = gen = getattr(self, "_beat_gen", 0) + 1
        self._beat_say(self.t("beat_loading", count=len(ids)))

        def work() -> None:
            result = bt.refresh(ids, cache_dir, data_dir, s, force=force, log=self.log)

            def apply() -> None:
                if gen != self._beat_gen:
                    return   # a newer request is on its way
                message = bt.status(self.t, result)
                self._beat_say(message)
                self._beat_columns()
                if then is not None:
                    then(result, message)
                else:
                    self._render()

            self.events.put(("call", apply))

        threading.Thread(target=work, name="beat-times", daemon=True).start()

    def _beat_say(self, text: str) -> None:
        if "beat_status" in self.vars:
            self.vars["beat_status"].set(text)

    def _beat_columns(self) -> None:
        """The column only takes room when it is wanted and there is something in it; so does the counter."""
        s = self.settings
        self.lib_vtable.set_hidden([col for col, wanted in (("place", s.row_numbers),
                                                            ("beat", s.beat_column and bt.any_shown())) if not wanted])

    def _beat_reload(self) -> None:
        self._beat_apply()
        self._save_settings()
        self._refresh_price_targets(self.games, force=True)

    # -- own times ---------------------------------------------------------------
    def _beat_lookup(self, name: str) -> None:
        webbrowser.open(bt.LOOKUP_PAGE + urllib.parse.quote(name))

    def _ask_own_time(self, appid: int, name: str) -> None:
        path = cfg.DATA_DIR / bt.OWN_FILE_NAME
        own = bt.load_own(path)
        answer = simpledialog.askstring(self.t("beat_own_title"), self.t("beat_own_prompt", name=name),
                                        initialvalue=f"{own[appid]:g}" if appid in own else "", parent=self.root)
        if answer is None:
            return
        hours = bt.parse_hours(answer)
        if hours is None and answer.strip():
            messagebox.showerror(self.t("title"), self.t("beat_own_bad"))
            return
        own.pop(appid, None)
        if hours is not None:
            own[appid] = hours
        if self._beat_save_own(path, own):
            self._append(self.t("beat_own_saved", name=name, hours=bt.text(hours or 0)))

    def _import_own_times(self) -> None:
        file = filedialog.askopenfilename(parent=self.root, title=self.t("beat_import_csv"),
                                          filetypes=[("CSV", "*.csv *.txt"), ("*", "*")])
        if not file:
            return
        try:
            text = Path(file).read_text(encoding="utf-8-sig", errors="replace")
        except OSError as exc:
            messagebox.showerror(self.t("title"), str(exc))
            return
        found, bad = bt.parse_csv(text, {g.name: g.appid for g in (self.games or [])})
        path = cfg.DATA_DIR / bt.OWN_FILE_NAME
        if self._beat_save_own(path, {**bt.load_own(path), **found}):
            message = self.t("beat_imported", count=len(found), bad=len(bad))
            self._append(message)
            messagebox.showinfo(self.t("title"), message)

    def _beat_save_own(self, path: Path, own: dict) -> bool:
        try:
            bt.save_own(path, own)
        except OSError as exc:
            messagebox.showerror(self.t("title"), str(exc))
            return False
        self._refresh_price_targets(self.games)
        return True
