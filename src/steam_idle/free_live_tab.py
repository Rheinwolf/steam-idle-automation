"""The "Live from Steam" box of the classic Free Packages tab (v4.2.7) - the Tk side of :mod:`free_live`.

A mixin of :class:`app.App`. The listener works on a thread of its own; everything that touches the
window comes back through the event queue.
"""
from __future__ import annotations

import collections
import threading
import time
import tkinter as tk
from tkinter import ttk
from typing import Any

from . import config as cfg, free_live as fl
from .freepackages import (CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED, FreeItem, fetch_free_achievement_counts,
                           load_claimed)
from .free_watch import select_new_giveaways

CHECKS = ("free_live", "free_live_claim", "free_live_unreleased", "free_live_catalog")
NUMBERS = {"free_live_minutes": ("fl_minutes", fl.MINUTES_MAX),
           "free_live_recheck_hours": ("fl_recheck", fl.RECHECK_HOURS_MAX),
           "free_live_keep_days": ("fl_keep", fl.KEEP_DAYS_MAX)}
CHOICES = {"free_live_first": "fl_first", "free_live_tell": "fl_tell"}
TRIES = 3
LATER_MAX = 2_000                 # changed apps kept while the catalog is being updated


class FreeLiveMixin:
    """Builds and drives the listener. Expects the attributes of :class:`app.App`."""

    def _fl_close(self) -> None:
        if hasattr(self, "_fl"):        # closed before the window was complete
            self._fl.close()

    def _fl_init(self) -> None:
        self._fl_vars: dict[str, Any] = {}
        self._fl_open = False
        self._fl_catalog_later: dict[int, dict] = {}
        self._fl_tries: collections.Counter = collections.Counter()
        self._fl = fl.LiveFinder(
            lambda: cfg.DATA_DIR / "free_live.json", lambda: fl.LiveOptions.from_settings(self.settings),
            on_change=lambda: self.events.put(("call", self._fl_changed)),
            on_look=lambda look: self.events.put(("call", lambda: self._fl_look(look))),
            count=lambda ids: fetch_free_achievement_counts(ids, self.settings.api_key, self.settings.steam_id,
                                                            stop_event=self._fl.stop),
            catalog_on=lambda: self.settings.catalog_cache and self._catalog is not None,
            take_apps=lambda items: self.events.put(("call", lambda: self._fl_catalog(items))),
            take_packages=lambda *news: self.packages is not None and self.packages.take(*news),
            rests=lambda: self._stop_holds("free"))

    # -- building ------------------------------------------------------------------------------
    def _fl_build(self, grp: ttk.Labelframe, row: int) -> None:
        t, s = self.t, self.settings
        v = self._fl_vars = {}
        head = ttk.Frame(grp)
        head.grid(row=row, column=0, columnspan=2, sticky="we", pady=(2, 1))
        self._fl_toggle_btn = ttk.Button(head, text="", style="Compact.TButton", command=self._fl_toggle)
        self._fl_toggle_btn.pack(side="left")
        self._fl_now_btn = ttk.Button(head, text=t("fl_now"), style="Compact.TButton",
                                      command=self._fl_look_now)
        self._fl_now_btn.pack(side="left", padx=(8, 0))
        v["status"] = tk.StringVar(value="")
        ttk.Label(head, textvariable=v["status"], style="Muted.TLabel").pack(side="left", padx=(8, 0))
        box = self._fl_box = ttk.Frame(grp)
        self._fl_box_row = row + 1

        def line() -> ttk.Frame:
            frame = ttk.Frame(box)
            frame.pack(fill="x", pady=1)
            return frame

        def check(name: str, text: str) -> None:
            v[name] = tk.BooleanVar(value=getattr(s, name))
            ttk.Checkbutton(line(), text=t(text), variable=v[name], command=self._fl_edited).pack(side="left")

        def spin(name: str) -> None:
            text, high = NUMBERS[name]
            frame = line()
            ttk.Label(frame, text=t(text)).pack(side="left", padx=(0, 4))
            v[name] = tk.StringVar(value=str(getattr(s, name)))
            sp = ttk.Spinbox(frame, from_=1, to=high, increment=1, width=6, textvariable=v[name],
                             command=self._fl_edited)
            sp.pack(side="left")
            sp.bind("<Return>", lambda _e: self._fl_edited())
            sp.bind("<FocusOut>", lambda _e: self._fl_edited())

        def choice(name: str) -> None:
            frame = line()
            ttk.Label(frame, text=t(CHOICES[name])).pack(side="left", padx=(0, 4))
            labels = self._fl_labels(name)
            v[name] = tk.StringVar(value=labels[getattr(s, name)])
            combo = ttk.Combobox(frame, textvariable=v[name], values=list(labels.values()), width=44, state="readonly")
            combo.pack(side="left")
            combo.bind("<<ComboboxSelected>>", lambda _e: self._fl_edited())

        ttk.Label(box, text=t("fl_hint"), style="Muted.TLabel", wraplength=800, justify="left").pack(anchor="w")
        check("free_live", "fl_enable")
        spin("free_live_minutes")
        choice("free_live_first")
        choice("free_live_tell")
        check("free_live_claim", "fl_claim")
        check("free_live_unreleased", "fl_unreleased")
        spin("free_live_recheck_hours")
        spin("free_live_keep_days")
        check("free_live_catalog", "fl_catalog")
        self._fl_status()

    def _fl_labels(self, name: str) -> dict[str, str]:
        return {c: self.t(f"{CHOICES[name]}_{c}") for c in fl.CHOICES}

    def _fl_toggle(self) -> None:
        self._fl_open = not self._fl_open
        if self._fl_open:
            self._fl_box.grid(row=self._fl_box_row, column=0, columnspan=2, sticky="we", pady=(0, 2))
        else:
            self._fl_box.grid_remove()
        self._fl_status()

    # -- options ---------------------------------------------------------------------------------
    def _fl_sync(self) -> None:
        """Form -> settings (wrong numbers become the nearest allowed one)."""
        v, s = self._fl_vars, self.settings
        if not v:
            return
        for name in CHECKS:
            setattr(s, name, bool(v[name].get()))
        for name in NUMBERS:
            setattr(s, name, v[name].get())
        for name in CHOICES:
            chosen = v[name].get()
            setattr(s, name, next((c for c, text in self._fl_labels(name).items() if text == chosen), fl.FIRST_ALL))
        fl.normalize(s)

    def _fl_edited(self) -> None:
        s = self.settings
        before = fl.LiveOptions.from_settings(s)
        self._fl_sync()
        for name in NUMBERS:
            if self._fl_vars[name].get() != str(getattr(s, name)):
                self._fl_vars[name].set(str(getattr(s, name)))
        now = fl.LiveOptions.from_settings(s)
        if now == before:
            return
        self._save_settings(s)
        if now.on != before.on:
            self._append(self.t("fl_on", n=now.minutes) if now.on else self.t("fl_off"))
        self._fl.options_changed()

    # -- what is found ------------------------------------------------------------------------------
    def _fl_items(self) -> list[FreeItem]:
        return self._fl.items(self._current_free_filter())

    def _fl_tick(self) -> None:
        if not self._account_busy:
            self._fl.tick()

    def _fl_look_now(self) -> None:
        self._stop_by_hand("free")
        self._fl.look_now()

    def _fl_status(self) -> None:
        if not self._fl_vars:
            return
        t, live = self.t, self._fl
        self._fl_toggle_btn.configure(text=f"{'▾' if self._fl_open else '▸'} {t('fl_title')}")
        self._fl_now_btn.state(["disabled" if live.busy else "!disabled"])
        if not self.settings.free_live:
            self._fl_vars["status"].set(t("free_watch_status_off"))
            return
        parts = [t("fl_busy") if live.busy else t("fl_failed", error=live.error) if live.error else t("fl_listening")]
        if live.last_check > 0:
            parts.append(t("free_watch_last", when=time.strftime("%d.%m. %H:%M", time.localtime(live.last_check))))
            parts.append(t("fl_numbers", finds=len(live.finds()), waiting=f"{live.waiting:,}"))
            if live.apps_kept:
                parts.append(t("fl_kept", n=f"{live.apps_kept:,}"))
        self._fl_vars["status"].set("  ·  ".join(parts))

    def _fl_changed(self) -> None:
        if getattr(self, "_closing", False):
            return
        self._fl_status()
        if not self._fl.busy and self.view_mode == "free":
            self._render_free_table(force=True)

    def _fl_catalog(self, items: dict[int, dict]) -> None:
        """Changed apps, fresh from the Store -> the Steam catalog in the cache."""
        cat = self._catalog
        if getattr(self, "_closing", False) or cat is None or not self.settings.catalog_cache:
            return
        if self._catalog_running:           # the update reads the same entries: try again when it is done
            self._fl_catalog_later.update(items)
            while len(self._fl_catalog_later) > LATER_MAX:
                self._fl_catalog_later.pop(next(iter(self._fl_catalog_later)))
            return
        taken, _free = cat.take_live(items, time.time())
        threading.Thread(target=cat.save_apps, args=(taken,), name="catalog-live", daemon=True).start()

    def _fl_catalog_done(self) -> None:
        """The catalog update is over: what came meanwhile."""
        later, self._fl_catalog_later = getattr(self, "_fl_catalog_later", {}), {}
        if later:
            self._fl_catalog(later)

    def _fl_open_finds(self) -> list[FreeItem]:
        owned_apps, owned_subs, _hist = self._owned_sets_fast()
        rows = select_new_giveaways(self._fl_items(), load_claimed(cfg.CLAIMED_FREE_FILE), owned_apps)
        return [i for i in rows if i.subid not in owned_subs and self._free_list_filter(i) is None]

    def _fl_look(self, look: fl.Look) -> None:
        """The listener is back: report what is new, and add it when that is wanted without "Start"."""
        if getattr(self, "_closing", False):
            return
        s, open_now = self.settings, self._fl_open_finds()
        fresh = {f.subid: f for f in look.fresh}
        new = [i for i in open_now if i.subid in fresh]
        if new:
            self._ff_load_missing()
            names = ", ".join(i.display_name for i in new[:10]) + (" …" if len(new) > 10 else "")
            text = self.t("fl_found", n=len(new), names=names)
            self._append(text)
            wanted = s.free_live_tell == fl.FIRST_ALL or (
                s.free_live_tell == fl.FIRST_TIMED and any(fresh[i.subid].ends for i in new))
            if wanted and self._tray_icon is not None:
                self._tray_icon.notify(self.t("title"), text)
        if s.free_live_claim and open_now:
            self._fl_claim([i for i in open_now if self._fl_tries[i.key] < TRIES])

    def _fl_claim(self, items: list[FreeItem]) -> None:
        """Add finds on their own; a running claimer takes them from the top of the list itself."""
        s = self.settings
        if not items or self.pipeline_active or self._account_busy or not s.free_sessionid \
                or not s.free_steam_login_secure or self._ff_playing_now() or self._stop_holds("free"):
            return
        hist = load_claimed(cfg.CLAIMED_FREE_FILE)
        if s.free_window_limit > 0 and hist.window_count(s.free_window_minutes) >= s.free_window_limit:
            return
        self._run_free_watch(found=items)

    def _fl_claimed(self, results: dict[str, str]) -> None:
        for key, status in results.items():
            if status not in (CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED):
                self._fl_tries[key] += 1
