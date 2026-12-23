"""The start in stages for the classic window, and starts that survive a restart (v4.4.7)."""

from __future__ import annotations

import threading
import time
import tkinter as tk
from tkinter import ttk

from . import community_login, config as cfg, profile_features, start_order
from .debug_log import dlog_info, dlog_warn
from .start_order import Step

FRESH_SECONDS = 120.0       # a library read this recently need not be read again to go on after an update


class StartOrderMixin:
    """Expects the attributes of :class:`app.App`."""

    # -- one after the other ---------------------------------------------------------------
    def _so_init(self) -> None:
        self._family_waits = self._family_asking = self._profile_reading = False
        self._start_order = start_order.StartOrder(self.settings, (
            Step("login", self._restore_login_from_profile, lambda: self._login_active),
            Step("catalog", self._maybe_start_catalog, lambda: self._catalog_loader is not None),
            Step("profile", self._profile_after_start, lambda: self._profile_reading)))

    def _so_tick(self) -> None:
        if self._closing:
            return
        ready = not self.loading and not self.ach_loading and not self._takeover_running
        self._start_order.tick(ready)
        if self._family_waits and not self.loading and not self._start_order.holds("login"):
            self._family_catch_up()

    def _profile_after_start(self) -> None:
        """Read the answers of the profile check in a thread: tens of thousands of them held the window up."""
        s, path = self.settings, cfg.CACHE_DIR / "profile_features_cache.json"
        if not s.ach_count_steam or self._profile_cache is not None:
            self._start_profile_scan()
            return
        self._profile_reading = True

        def work() -> None:
            cache, statuses = None, {}
            try:
                cache = profile_features.ProfileFeaturesCache(path)
                statuses = cache.statuses()
            except Exception as exc:  # noqa: BLE001 - then it is read the old way
                dlog_warn("profile", f"background load failed: {exc.__class__.__name__}: {exc}")
            self.events.put(("call", lambda: done(cache, statuses)))

        def done(cache, statuses: dict) -> None:
            self._profile_reading = False
            if self._closing:
                return
            if cache is not None and self._profile_cache is None and path.parent == cfg.CACHE_DIR:
                self._profile_cache, self._profile_statuses = cache, statuses
            self._start_profile_scan()

        threading.Thread(target=work, name="profile-load", daemon=True).start()

    def _family_catch_up(self) -> None:
        """The family needs a sign-in renewed by the invisible browser: the library did not wait for that."""
        if self._family_asking or self._login_active:
            return
        self._family_waits, self._family_asking = False, True
        login = self.settings.free_steam_login_secure

        def work() -> None:
            try:
                fresh = community_login.secure_for(login) != login
            except Exception as exc:  # noqa: BLE001 - then the last known family stays
                dlog_warn("lib", f"family sign-in: {exc.__class__.__name__}")
                fresh = False
            self.events.put(("call", lambda: done(fresh)))

        def done(fresh: bool) -> None:
            self._family_asking = False
            if not fresh or self._closing or self.settings.free_steam_login_secure != login:
                return
            self._family_force = True
            self._load_library(lambda _games: None, force=True, silent=True,
                               include_achievements=self.ach_scheduler is not None or self.view_mode == "achievements")

        threading.Thread(target=work, name="family-login", daemon=True).start()

    # -- a start that waits for the library --------------------------------------------------
    def _start_when_loaded(self, mode: str, dll: str, *, fresh_is_enough: bool = False) -> None:
        """Begin ``mode`` once the library is there. Until then it is a wish the next version takes over."""
        self._start_wishes[mode] = True

        def go(games: list) -> None:
            if mode in self._start_wishes and not self._leaving():
                (self._start_run if mode == "playtime" else self._start_achievements)(games, dll)

        go = self._unless_stopped(mode, go)     # "Stop everything" meanwhile: this start is off
        achievements = mode == "achievements"
        fresh = self.games is not None and not self.loading and time.monotonic() - self._library_at < FRESH_SECONDS
        if not (fresh_is_enough and fresh):
            self._load_library(go, force=True, include_achievements=achievements)
        elif achievements and self.ach_loading:
            self._ach_waiters.append(go)
        else:
            go(self.games)

    def _leaving(self) -> bool:
        """The window is closing. Whatever begins now would be lost, or run without anybody watching it."""
        return self._closing or getattr(self, "_closing_for_update", False)

    def _flush_ach_waiters(self) -> None:
        waiting, self._ach_waiters = self._ach_waiters, []
        for go in waiting:
            go(self.games)

    # -- settings ------------------------------------------------------------------------------
    def _so_build(self, parent: ttk.Frame) -> ttk.Frame:
        t, s = self.t, self.settings
        box = ttk.Frame(parent)
        row = ttk.Frame(box)
        ttk.Label(row, text=t("sto_title")).pack(side="left")
        self._so_labels = {mode: t("sto_" + mode) for mode in start_order.MODES}
        self.vars["start_order"] = tk.StringVar(value=self._so_labels[s.start_order])
        choice = ttk.Combobox(row, values=list(self._so_labels.values()), width=46, state="readonly",
                              textvariable=self.vars["start_order"])
        choice.pack(side="left", padx=(8, 0))
        choice.bind("<<ComboboxSelected>>", lambda _e: self._so_changed())
        row.pack(anchor="w")
        ttk.Label(box, text=t("sto_hint"), style="Muted.TLabel", wraplength=820, justify="left").pack(anchor="w", pady=(2, 0))
        more = ttk.Frame(box)
        for key, (low, high, _default) in start_order.LIMITS.items():
            line = ttk.Frame(more)
            ttk.Label(line, text=t("sto_" + key.split("_")[1])).pack(side="left")
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            spin = ttk.Spinbox(line, from_=low, to=high, width=5, textvariable=self.vars[key], command=self._so_changed)
            spin.pack(side="left", padx=(8, 0))
            spin.bind("<Return>", lambda _e: self._so_changed())
            spin.bind("<FocusOut>", lambda _e: self._so_changed())
            line.pack(anchor="w", pady=(2, 0))

        def toggle() -> None:
            shown = bool(more.winfo_manager())
            more.pack_forget() if shown else more.pack(anchor="w", pady=(2, 0))
            button.configure(text=t("pace_advanced") + (" ▸" if shown else " ▾"))

        button = ttk.Button(box, text=t("pace_advanced") + " ▸", style="Compact.TButton", command=toggle)
        button.pack(anchor="w", pady=(4, 0))
        return box

    def _so_changed(self) -> None:
        s, chosen = self.settings, self.vars["start_order"].get()
        new: dict = {key: start_order.clamp(key, self.vars[key].get()) for key in start_order.LIMITS}
        for key, value in new.items():
            self.vars[key].set(str(value))
        new["start_order"] = next((m for m, text in self._so_labels.items() if text == chosen), s.start_order)
        if all(getattr(s, key) == value for key, value in new.items()):
            return
        for key, value in new.items():
            setattr(s, key, value)
        self._save_settings(s)
        dlog_info("start", f"order: {s.start_order}, wait {s.start_wait_seconds}s, pause {s.start_pause_seconds}s, "
                           f"at the latest after {s.start_limit_seconds}s")
