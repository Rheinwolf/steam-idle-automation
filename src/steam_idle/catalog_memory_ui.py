"""Settings > Cache & Steam catalog: how much of the catalog lies in memory (v4.4.5, classic window)."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import catalog_part
from .debug_log import dlog_info


class CatalogMemoryMixin:
    """Expects the attributes of :class:`app.App`."""

    def _cmem_build(self, grp: ttk.Labelframe, put, hint) -> None:
        t, s = self.t, self.settings
        row = ttk.Frame(grp)
        ttk.Label(row, text=t("cmem_title")).pack(side="left")
        self._cmem_labels = {mode: t("cmem_" + mode) for mode in catalog_part.MODES}
        self.vars["catalog_memory"] = tk.StringVar(value=self._cmem_labels[s.catalog_memory])
        box = ttk.Combobox(row, values=list(self._cmem_labels.values()), width=46, state="readonly",
                           textvariable=self.vars["catalog_memory"])
        box.pack(side="left", padx=(8, 0))
        box.bind("<<ComboboxSelected>>", lambda _e: self._cmem_changed())
        put(row, (4, 2))
        self._cmem_now = tk.StringVar(value=catalog_part.now_text(t, s))
        put(ttk.Label(grp, textvariable=self._cmem_now, wraplength=820, justify="left"))
        hint(t("cmem_hint"))

    def _cmem_build_advanced(self, adv: ttk.Frame) -> None:
        for key, label, low, high, step in (
                ("catalog_memory_auto_gb", "cmem_auto_gb", catalog_part.MIN_AUTO_GB, catalog_part.MAX_AUTO_GB, 2),
                ("catalog_memory_entries", "cmem_entries", catalog_part.MIN_ENTRIES, catalog_part.MAX_ENTRIES, 500)):
            row = ttk.Frame(adv)
            ttk.Label(row, text=self.t(label)).pack(side="left")
            self.vars[key] = tk.StringVar(value=str(getattr(self.settings, key)))
            spin = ttk.Spinbox(row, from_=low, to=high, increment=step, width=8, textvariable=self.vars[key],
                               command=self._cmem_changed)
            spin.pack(side="left", padx=(8, 0))
            spin.bind("<Return>", lambda _e: self._cmem_changed())
            spin.bind("<FocusOut>", lambda _e: self._cmem_changed())
            row.pack(anchor="w", pady=(2, 2))

    def _cmem_changed(self) -> None:
        s = self.settings
        chosen = self.vars["catalog_memory"].get()
        new = {
            "catalog_memory": next((m for m, text in self._cmem_labels.items() if text == chosen), s.catalog_memory),
            "catalog_memory_auto_gb": catalog_part.clamp(self.vars["catalog_memory_auto_gb"].get(), catalog_part.MIN_AUTO_GB,
                                                         catalog_part.MAX_AUTO_GB, s.catalog_memory_auto_gb),
            "catalog_memory_entries": catalog_part.clamp(self.vars["catalog_memory_entries"].get(), catalog_part.MIN_ENTRIES,
                                                         catalog_part.MAX_ENTRIES, s.catalog_memory_entries)}
        self.vars["catalog_memory_auto_gb"].set(str(new["catalog_memory_auto_gb"]))
        self.vars["catalog_memory_entries"].set(str(new["catalog_memory_entries"]))
        if all(getattr(s, key) == value for key, value in new.items()):
            return
        for key, value in new.items():
            setattr(s, key, value)
        self._save_settings(s)
        dlog_info("catalog", f"memory: {s.catalog_memory}, auto from {s.catalog_memory_auto_gb} GB, "
                             f"{s.catalog_memory_entries} entries")
        self._cmem_now.set(catalog_part.now_text(self.t, s))
        self._cmem_apply()

    def _cmem_apply(self) -> None:
        """Read the catalog again if it lies in memory another way than chosen (not during its update)."""
        catalog_part.configure(self.settings)
        cat = self._catalog
        if cat is None or self._catalog_running or self._catalog_loader is not None or cat.fits_memory():
            return
        cat.save()
        cat.detach()      # a thread that still holds it can read on, but not write
        self._catalog = None
        self._load_catalog_async(self._refresh_profile_status)
