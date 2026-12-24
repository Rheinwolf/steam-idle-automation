"""The package catalog among the cache options of the classic window (v4.6.2).

A mixin like the store pictures, so ``app.py`` only calls a few methods of it.
"""
from __future__ import annotations

import threading
import time
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Any, Callable

from . import cache_store, config as cfg, engine_packages as ep, steam_packages as sp
from .i18n import steam_language


class SteamPackagesMixin:
    packages = None                                  # class default for light-weight test doubles

    def _pkgs_init(self) -> None:
        self._pkgs_next, self._pkgs_shown = 0.0, None
        self.packages = sp.PackageCatalog(
            lambda: cfg.CACHE_DIR / sp.CACHE_FILE, self.settings,
            save=lambda: self.events.put(("call", self._pkgs_save)), language=lambda: steam_language(self.t.language))
        self.packages.look_up()

    def _pkgs_save(self) -> None:
        self._save_settings(self.settings)
        self._pkgs_reload()

    def _pkgs_tick(self, now: float) -> None:
        if self.packages is not None and now >= self._pkgs_next:
            self._pkgs_next = now + 1.0
            self.packages.held = self._stop_holds("scans")
            self.packages.tick()
            self._pkgs_show()
            self._bd_follow()

    def _pkgs_close(self) -> None:
        if self.packages is not None:
            self.packages.close()

    # -- the form ------------------------------------------------------------------------------
    def _pkgs_build(self, grp: ttk.Frame, put: Callable[..., Any], hint: Callable[[str], Any]) -> None:
        """The block below the catalog with every app."""
        t = self.t
        put(ttk.Label(grp, text=t("pk_title"), style="Section.TLabel"), (10, 2))
        self._pkgs_scopes = {v: t("pkgs_scope_" + v) for v in sp.SCOPES}
        for key in ("pkgs_on", *ep.BASIC, *ep.ADVANCED):
            self.vars[key] = tk.BooleanVar() if key in sp.SWITCHES else tk.StringVar()
        self._pkgs_reload()

        def number(parent: ttk.Frame, key: str) -> None:
            default, low, high = sp.LIMITS[key]
            line = ttk.Frame(parent)
            line.pack(anchor="w", pady=1)
            spin = ttk.Spinbox(line, from_=low, to=high, width=9, textvariable=self.vars[key],
                               increment=max(1, default // 10), command=self._pkgs_changed)
            spin.pack(side="left")
            for event in ("<Return>", "<FocusOut>"):
                spin.bind(event, lambda _e: self._pkgs_changed())
            ttk.Label(line, text=t("pace_rec", label=t(key), value=default), wraplength=740, justify="left"
                      ).pack(side="left", padx=(6, 0))

        put(ttk.Checkbutton(grp, text=t("pkgs_on"), variable=self.vars["pkgs_on"], command=self._pkgs_changed))
        line = ttk.Frame(grp)
        self._pkgs_buttons = {}
        for name, command in (("start", self._pkgs_start), ("go_on", self._pkgs_start), ("update", self._pkgs_start),
                              ("pause", self._pkgs_pause), ("full", self._pkgs_full), ("delete", self._pkgs_delete)):
            self._pkgs_buttons[name] = ttk.Button(line, text=t("pk_" + name), style="Compact.TButton", command=command)
        put(line, (4, 2))
        self._pkgs_bar = ttk.Progressbar(grp, style="Green.Horizontal.TProgressbar", maximum=1000)
        put(self._pkgs_bar, (2, 2))
        for key in ("pk_line", "pk_stock"):
            self.vars[key] = tk.StringVar()
        put(ttk.Label(grp, textvariable=self.vars["pk_line"], style="Hint.TLabel", wraplength=820, justify="left"))
        put(ttk.Label(grp, textvariable=self.vars["pk_stock"], wraplength=820, justify="left"))
        row = ttk.Frame(grp)
        ttk.Label(row, text=t("pkgs_scope")).pack(side="left")
        labels = list(self._pkgs_scopes.values())
        box = ttk.Combobox(row, state="readonly", values=labels, width=min(66, max(map(len, labels)) + 2),
                           textvariable=self.vars["pkgs_scope"])
        box.pack(side="left", padx=(6, 0))
        box.bind("<<ComboboxSelected>>", lambda _e: self._pkgs_changed())
        put(row, (2, 2))
        put(ttk.Checkbutton(grp, text=t("pkgs_stream"), variable=self.vars["pkgs_stream"], command=self._pkgs_changed))
        toggle_button = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        put(toggle_button, (2, 2), "w")
        holder = ttk.Frame(grp)
        put(holder)
        advanced = ttk.Frame(holder)
        ttk.Frame(holder, height=1).pack()           # a frame that lost its last child would keep its height
        for key in ep.ADVANCED:
            if key in sp.LIMITS:
                number(advanced, key)
            else:
                ttk.Checkbutton(advanced, text=t(key), variable=self.vars[key], command=self._pkgs_changed
                                ).pack(anchor="w", pady=1)

        def toggle() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w")
            toggle_button.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        toggle_button.configure(command=toggle)
        hint(t("pk_hint"))
        self._pkgs_shown = None
        self._pkgs_show()

    def _pkgs_show(self) -> None:
        """Touches a widget only when something changed."""
        if "pk_line" not in self.vars or self.packages is None:
            return
        st, s = self.packages.status, self.settings
        now = (st, s.pkgs_on, s.pkgs_paused)
        if now == self._pkgs_shown:
            return
        self._pkgs_shown = now
        self.vars["pk_line"].set(ep.state_text(self.t, st))
        self.vars["pk_stock"].set(ep.stock_text(self.t, st))
        self._pkgs_bar.configure(value=ep.share(st))
        wanted = [name for name, on in ep.buttons(st, s).items() if on]
        shown = [name for name, button in self._pkgs_buttons.items() if button.winfo_manager()]
        order = [name for name in self._pkgs_buttons if name in wanted]
        if order != shown:
            for button in self._pkgs_buttons.values():
                button.pack_forget()
            for name in order:
                self._pkgs_buttons[name].pack(side="left", padx=(0, 6))

    def _pkgs_reload(self) -> None:
        """Settings -> form."""
        if "pkgs_scope" not in self.vars:
            return
        for key, value in sp.options_from(self.settings).items():
            if key in self.vars:
                self.vars[key].set(self._pkgs_scopes[value] if key == "pkgs_scope" else value)

    def _pkgs_apply(self) -> None:
        """Form -> settings; an unreadable number keeps the saved value."""
        if "pkgs_scope" not in self.vars:
            return
        for key in ("pkgs_on", *ep.BASIC, *ep.ADVANCED):
            got: Any = self.vars[key].get()
            if key == "pkgs_scope":
                got = next((v for v, label in self._pkgs_scopes.items() if label == got), self.settings.pkgs_scope)
            elif key in sp.LIMITS:
                got = int(got) if str(got).strip().isdigit() else getattr(self.settings, key)
            setattr(self.settings, key, got)
        for key, value in sp.options_from(self.settings).items():
            setattr(self.settings, key, value)

    # -- orders --------------------------------------------------------------------------------
    def _pkgs_changed(self) -> None:
        before = sp.options_from(self.settings)
        self._pkgs_apply()
        after = sp.options_from(self.settings)
        if after == before:
            return
        if after["pkgs_on"] and not before["pkgs_on"]:
            self._pkgs_start()                       # the tick in the box is the start
            return
        self._save_settings(self.settings)
        self.packages.options_changed()

    def _pkgs_start(self, full: bool = False) -> None:
        self._pkgs_apply()
        self._stop_by_hand("scans")
        self.settings.pkgs_on, self.settings.pkgs_paused, self.packages.held = True, False, False
        self._pkgs_save()
        self.packages.start(full)
        self._pkgs_next = 0.0
        self._pkgs_tick(time.monotonic())

    def _pkgs_full(self) -> None:
        if messagebox.askyesno(self.t("pk_title"), self.t("pk_full_ask"), parent=self.root):
            self._pkgs_start(full=True)

    def _pkgs_pause(self) -> None:
        self._pkgs_apply()
        self.packages.pause()
        self._pkgs_show()

    def _pkgs_delete(self) -> None:
        """Also the "Delete" of the cache table."""
        if not messagebox.askyesno(self.t("pk_title"), self.t("pk_delete_ask"), parent=self.root):
            return
        folder = cfg.CACHE_DIR
        self.packages.forget()

        def work() -> None:
            cache_store.delete(folder / sp.CACHE_FILE)
            cache_store.vacuum(folder)
            self.packages.refresh_status()

            def done() -> None:
                self._append(self.t("cache_deleted", name=self.t("cache_name_" + sp.DOC)), component="cache")
                self._refresh_cache_overview()
                self._pkgs_show()
            self.events.put(("call", done))
        threading.Thread(target=work, name="packages-delete", daemon=True).start()

    def _pkgs_refresh(self, manual: bool) -> bool:
        """The refresh of the cache table. A walk that is due by its rule starts by itself."""
        if self.packages is None or not manual:
            return False
        if not self.settings.pkgs_on:
            self._append(self.t("pk_off"), component="cache")
            return False
        self._pkgs_start()
        return True
