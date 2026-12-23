"""Settings group "Steam accounts" (v4.0.2) – the Tk side of :mod:`account_switch`.

A mixin of :class:`app.App`. Everything that decides or changes something lives in
``account_switch``; here are only the widgets, the questions and the order "stop what runs ->
switch on a worker thread -> load the new account's data -> start again if wanted".
"""

from __future__ import annotations

import threading
import time
import tkinter as tk
from dataclasses import fields
from tkinter import messagebox, ttk
from typing import Optional

from . import account_switch as acc
from . import autostart, family, kept, price_target
from . import config as cfg
from . import safe_store
from .debug_log import dlog_warn
from .library import find_steam_folder

CHECK_SECONDS = 10.0        # how often to look whether the other app switched
STOP_SECONDS = 90.0         # how long running functions may take to stop


class AccountsMixin:
    """Expects the attributes of :class:`app.App`."""

    _account_busy = False
    _account_next_check = 0.0
    _account_active = ""

    # -- state ----------------------------------------------------------------------------
    def _accounts_store(self) -> acc.ProfileStore:
        return acc.ProfileStore(cfg.DATA_DIR)

    def _accounts_steam(self):
        return find_steam_folder(self.settings.steam_path)

    def _accounts_owner(self, accounts: list) -> str:
        return self._accounts_store().owner(self.settings.steam_id, accounts)

    def _account_blocked(self) -> bool:
        """Nothing may start while the account changes."""
        if self._account_busy:
            self._append(self.t("acc_busy"))
        return self._account_busy or self._stop_quitting

    # -- widgets --------------------------------------------------------------------------
    def _build_accounts_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("acc_title"), padding=(10, 6))
        self._settings_groups["accounts_group"] = grp
        grp.columnconfigure(0, weight=1)
        ttk.Label(grp, text=t("acc_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        cols = ("name", "login", "id", "last", "state")
        tree = ttk.Treeview(grp, columns=cols, show="headings", height=3, selectmode="browse")
        for col, key, width in (("name", "acc_col_name", 130), ("login", "acc_col_login", 110),
                                ("id", "steam_id", 165), ("last", "acc_col_last", 150), ("state", "acc_col_state", 170)):
            tree.heading(col, text=t(key), anchor="w")
            tree.column(col, width=width, minwidth=60, anchor="w", stretch=col in ("name", "state"))
        tree.grid(row=1, column=0, sticky="we")
        tree.bind("<<TreeviewSelect>>", lambda _e: self._accounts_buttons())
        tree.bind("<Double-1>", lambda _e: self._account_switch_selected())
        self._acc_tree = tree
        self._acc_list: list = []

        row = ttk.Frame(grp)
        row.grid(row=2, column=0, sticky="w", pady=(6, 0))
        self._acc_btn_switch = ttk.Button(row, text=t("acc_switch"), style="Accent.TButton",
                                          command=self._account_switch_selected)
        self._acc_btn_switch.pack(side="left")
        self._acc_btn_lists = ttk.Button(row, text=t("acc_lists_only"), style="Compact.TButton",
                                         command=lambda: self._account_switch_selected(lists_only=True))
        self._acc_btn_lists.pack(side="left", padx=(6, 0))
        ttk.Button(row, text=t("acc_refresh"), style="Compact.TButton",
                   command=self._accounts_refresh).pack(side="left", padx=(6, 0))
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left", padx=(6, 0))
        self._acc_state_var = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self._acc_state_var, style="Hint.TLabel", wraplength=780, justify="left"
                  ).grid(row=3, column=0, sticky="w", pady=(4, 0))
        ttk.Label(grp, text=t("acc_add_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=4, column=0, sticky="w", pady=(2, 0))

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        save = self._accounts_save

        def check(parent, key: str, text: str, value: bool) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=value)
            return ttk.Checkbutton(parent, text=text, variable=self.vars[key], command=save)

        ttk.Label(adv, text=t("acc_after")).grid(row=0, column=0, sticky="w", pady=2)
        self._acc_after_labels = {a: t("acc_after_" + a) for a in acc.AFTER_MODES}
        self.vars["account_after"] = tk.StringVar(value=self._acc_after_labels[s.account_after])
        combo = ttk.Combobox(adv, textvariable=self.vars["account_after"], state="readonly", width=46,
                             values=list(self._acc_after_labels.values()))
        combo.grid(row=0, column=1, sticky="w", padx=(8, 0), pady=2)
        combo.bind("<<ComboboxSelected>>", lambda _e: save())
        ttk.Label(adv, text=t("acc_after_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=1, column=0, columnspan=2, sticky="w")
        ttk.Label(adv, text=t("acc_parts")).grid(row=2, column=0, columnspan=2, sticky="w", pady=(4, 0))
        line = 3
        for part in acc.PARTS:
            check(adv, "account_part_" + part, t("acc_part_" + part), part in s.account_parts
                  ).grid(row=line, column=0, columnspan=2, sticky="w", padx=(12, 0))
            line += 1
        for key in ("confirm", "start_steam", "silent", "go_online", "show_login", "allow_unsaved", "force_close"):
            check(adv, "account_" + key, t("acc_opt_" + key), getattr(s, "account_" + key)
                  ).grid(row=line, column=0, columnspan=2, sticky="w", pady=(4 if key == "confirm" else 0, 0))
            line += 1
        for key, (_default, low, high) in acc.LIMITS.items():
            ttk.Label(adv, text=t(key.replace("account_", "acc_")), wraplength=420, justify="left"
                      ).grid(row=line, column=0, sticky="w", pady=2)
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            box = ttk.Spinbox(adv, from_=low, to=high, increment=1, width=8, command=save, textvariable=self.vars[key])
            box.grid(row=line, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
            line += 1
        ttk.Button(adv, text=t("acc_open_backups"), style="Compact.TButton", command=self._accounts_open_backups
                   ).grid(row=line, column=0, sticky="w", pady=(4, 0))

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=5, column=0, sticky="we", pady=(6, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._account_active = self._accounts_store().active()
        self._accounts_refresh()

    def _accounts_refresh(self) -> None:
        t, s = self.t, self.settings
        self._acc_list = acc.read_accounts(self._accounts_steam())
        owner = self._accounts_owner(self._acc_list)
        tree, chosen = self._acc_tree, self._acc_tree.selection()
        tree.configure(displaycolumns=("name", "login", "id", "last", "state") if s.account_show_login
                       else ("name", "id", "last", "state"), height=max(2, min(8, len(self._acc_list))))
        tree.delete(*tree.get_children())
        for a in self._acc_list:
            state = [t(key) for key, on in (("acc_state_steam", a.most_recent), ("acc_state_lists", a.steam_id == owner),
                                            ("acc_state_unsaved", not a.saved)) if on]
            last = time.strftime("%Y-%m-%d %H:%M", time.localtime(a.timestamp)) if a.timestamp else "–"
            tree.insert("", "end", iid=a.steam_id, values=(a.name, a.login, a.steam_id, last, " · ".join(state)))
        if chosen and tree.exists(chosen[0]):
            tree.selection_set(chosen[0])
        if not self._account_busy:
            recent = next((a for a in self._acc_list if a.most_recent), None)
            text = ""
            if not self._acc_list:
                text = t("acc_none")
            elif recent is not None and owner and recent.steam_id != owner:
                text = t("acc_mismatch", steam=recent.name, lists=self._account_name(owner))
            self._acc_state_var.set(text)
        self._accounts_buttons()

    def _account_name(self, steam_id: str) -> str:
        return next((a.name for a in self._acc_list if a.steam_id == steam_id), steam_id)

    def _account_selected(self) -> Optional[acc.Account]:
        chosen = self._acc_tree.selection()
        return next((a for a in self._acc_list if chosen and a.steam_id == chosen[0]), None)

    def _accounts_buttons(self) -> None:
        a = self._account_selected()
        ready = a is not None and not self._account_busy
        usable = ready and (a.saved or self.settings.account_allow_unsaved)
        self._acc_btn_switch.state(["!disabled"] if usable else ["disabled"])
        lists = ready and a.steam_id != self._accounts_owner(self._acc_list)
        self._acc_btn_lists.state(["!disabled"] if lists else ["disabled"])

    def _accounts_open_backups(self) -> None:
        folder = self._accounts_store().root / acc.BACKUP_DIR
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError:
            return
        self._open_path(folder)

    # -- options --------------------------------------------------------------------------
    def _accounts_apply(self) -> None:
        s, v = self.settings, self.vars
        if "account_after" not in v:
            return
        reverse = {label: a for a, label in self._acc_after_labels.items()}
        s.account_after = reverse.get(v["account_after"].get(), acc.AFTER_NONE)
        s.account_parts = [p for p in acc.PARTS if v["account_part_" + p].get()]
        for key in ("confirm", "start_steam", "silent", "go_online", "show_login", "allow_unsaved", "force_close"):
            setattr(s, "account_" + key, bool(v["account_" + key].get()))
        for key in acc.LIMITS:
            setattr(s, key, v[key].get())
        for key, value in acc.options_from(s).items():
            setattr(s, key, value)
        for key in acc.LIMITS:
            v[key].set(str(getattr(s, key)))

    def _accounts_save(self) -> None:
        self._accounts_apply()
        self._save_settings(self.settings)
        self._accounts_refresh()

    # -- switching ------------------------------------------------------------------------
    def _account_switch_selected(self, lists_only: bool = False) -> None:
        a = self._account_selected()
        if a is None or self._account_blocked():
            return
        t, s = self.t, self.settings
        if not lists_only and not (a.saved or s.account_allow_unsaved):
            messagebox.showinfo(t("acc_title"), t("acc_res_no_saved_login", name=a.name))
            return
        if s.account_confirm and not messagebox.askyesno(
                t("acc_title"), t("acc_confirm_lists" if lists_only else "acc_confirm", name=a.name)):
            return
        self._account_switch(a, lists_only)

    def _account_running(self) -> list[str]:
        on = (("playtime", self.playtime_scheduler is not None), ("achievements", self.ach_scheduler is not None),
              ("cards", self.card_farmer is not None), ("free", self.pipeline_active))
        return [mode for mode, active in on if active]

    def _account_stop_all(self) -> None:
        for sched, mode in ((self.playtime_scheduler, "playtime"), (self.ach_scheduler, "achievements")):
            if sched is not None:
                autostart.mark_stopped(mode)
                threading.Thread(target=sched.stop, daemon=True).start()
        if self.card_farmer is not None:
            self._stop_card_farming()
        if self.pipeline_active:
            self.pipeline_stop.set()

    def _account_switch(self, a: acc.Account, lists_only: bool) -> None:
        """Runs on the UI thread; the slow part goes to a worker thread."""
        self._account_busy = True
        self._accounts_buttons()
        old = self._accounts_owner(self._acc_list)
        modes = self._account_running()
        self._account_stop_all()
        self._free_scan_stop.set()
        self._login_stop.set()
        self.phone_login.stop()
        self._account_say(self.t("acc_stopping") if modes else self.t("acc_busy"))
        deadline = time.monotonic() + STOP_SECONDS

        def wait() -> None:
            if getattr(self, "_closing", False):
                return
            waiting = (self._account_running() or self.loading or self._login_active or self._free_scan_active
                       or self._free_watch_busy or self._single_claim_keys)
            if waiting and time.monotonic() < deadline:
                self.root.after(300, wait)
            elif waiting:
                self._account_end(self.t("acc_stop_timeout"), warn=True)
            else:
                self._account_work(a, old, modes, lists_only)

        wait()

    def _account_say(self, text: str) -> None:
        self._acc_state_var.set(text)
        self._append(text)
        self.status.set(text)

    def _account_end(self, text: str, warn: bool = False) -> None:
        self._account_busy = False
        self._login_stop.clear()
        self._accounts_refresh()
        self._account_say(text)
        if warn:
            messagebox.showwarning(self.t("acc_title"), text)

    def _account_work(self, a: acc.Account, old: str, modes: list[str], lists_only: bool) -> None:
        # The file is what gets swapped, so it must hold everything this window knows.
        self._read_form_silently()
        try:
            cfg.save_settings(self.settings)
            for done, path in ((self.done, cfg.DONE_FILE), (self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)):
                cfg.save_done(done, path)
        except OSError as exc:
            self._account_end(f"{self.t('acc_res_profile_failed')} ({exc})", warn=True)
            return
        steam, options = self._accounts_steam(), acc.options_from(self.settings)

        def on_step(name: str) -> None:
            self.events.put(("call", lambda: self._account_say(self.t("acc_step_" + name, name=a.name))))

        def work() -> None:
            try:
                if lists_only:
                    self._accounts_store().swap(old, a.steam_id, options["account_parts"], modes)
                    out = acc.Outcome("lists", a)
                elif steam is None:
                    out = acc.Outcome(acc.STEAM_NOT_FOUND, a)
                else:
                    out = acc.Switcher(steam, cfg.DATA_DIR, options).switch(a.steam_id, old, modes, on_step)
            except Exception as exc:  # noqa: BLE001 - the window must never stay locked
                dlog_warn("accounts", f"switch failed: {exc.__class__.__name__}: {exc}")
                out = acc.Outcome(acc.PROFILE_FAILED, a, str(exc))
            self.events.put(("call", lambda: self._account_done(out, a, modes, lists_only)))

        threading.Thread(target=work, name="account-switch", daemon=True).start()

    def _account_done(self, out: acc.Outcome, a: acc.Account, modes: list[str], lists_only: bool) -> None:
        if getattr(self, "_closing", False):
            return
        text = self.t("acc_res_" + out.code, name=a.name, detail=out.detail)
        changed = lists_only or out.switched
        self._accounts_reload()     # also after a failure: the files were put back
        good = out.code in ("lists", acc.OK, acc.NOT_STARTED)
        self._account_end(text, warn=not good)
        if not changed:
            return
        if not self.settings.api_key:
            self._append(self.t("acc_new_key"))
        after = self.settings.account_after
        if after == acc.AFTER_LAST:
            modes = self._accounts_store().last_modes(a.steam_id)
        if after == acc.AFTER_NONE or out.code not in ("lists", acc.OK):
            modes = []      # never start anything on an account nobody confirmed
        self._load_library(lambda _games: self._account_resume(modes), force=True,
                           include_achievements=self.view_mode == "achievements")

    def _account_resume(self, modes: list[str]) -> None:
        idle = [m for m in ("playtime", "achievements") if m in modes]
        if idle:
            self._autostart_resume(idle)
        if "cards" in modes:
            self._schedule_quiet(self._start_card_farming)
        if "free" in modes:
            self._schedule_quiet(self.on_start_pipeline)

    # -- taking over the files of the other account -----------------------------------------
    def _accounts_reload(self) -> None:
        """Files -> memory and form. RAM-only data of the previous account is dropped."""
        fresh = cfg.load_settings()
        for f in fields(fresh):
            setattr(self.settings, f.name, getattr(fresh, f.name))
        self._sync_log_secrets()
        s, v = self.settings, self.vars
        numbers = ("max_parallel", "achievements_max_parallel", "achievements_max", "achievements_delay_seconds",
                   "achievements_delay_max_seconds")
        texts = {"api_key": s.api_key, "steam_id": s.steam_id, "free_sessionid": s.free_sessionid,
                 "free_steam_login_secure": s.free_steam_login_secure,
                 "excluded": ", ".join(map(str, s.excluded)), "extra_appids": ", ".join(map(str, s.extra_appids)),
                 "achievements_natural": s.achievements_natural,
                 "achievements_order": self._ach_order_labels.get(s.achievements_order, ""),
                 "playtime_order": self._pt_order_labels.get(s.playtime_order, ""),
                 "include_games": s.include_games, "include_free": s.include_free,
                 "include_apps": s.include_apps, "include_family": s.include_family,
                 "include_extra": s.include_extra}
        texts.update({key: f"{getattr(s, key):g}" for key in numbers})
        name_filter = s.name_filter
        for key, value in texts.items():
            if key in v:
                v[key].set(value)
        self._restore_target_form(self._target_signature())
        self._pace_reload()
        self._share_reload()
        self._stop_reload()
        self._family_reload()
        self._spic_reload()
        family.set_current(family.UNKNOWN, None)
        if "name_filter" in v:      # last: its trace reads the other filters
            v["name_filter"].set(name_filter)
        price_target.clear()
        self.done = cfg.load_done()
        self.ach_done = cfg.load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        self.games, self.kept = None, kept.Library()
        self.session_hours, self.session_unlocked, self.session_ach_totals = {}, {}, {}
        self._realtime_claimed_games = {}
        self._store_userdata = None
        self._manual_skip_overlay = {}
        self._invalidate_owned_cache()
        from . import free_watch
        self._free_watch_state = free_watch.load_watch_state(cfg.FREE_WATCH_FILE)
        self._fl_tries.clear()
        self._account_active = self._accounts_store().active()
        self._invalidate_free_queue()
        self._refresh_free_session_badge()
        self._render()
        self.root.after(1500, self._restore_login_from_profile)

    def _check_accounts(self, now: float) -> None:
        """The other app shares these files: follow it when it switched."""
        if self._account_busy or now < self._account_next_check:
            return
        self._account_next_check = now + CHECK_SECONDS
        store = self._accounts_store()
        if store.busy():
            return      # the other app is in the middle of it
        active = store.active()
        if not active or active == self._account_active or self.loading:
            return
        if self._account_running():
            self._account_stop_all()    # what runs belongs to the other account; load once it ended
            return
        for path in (cfg.CONFIG_FILE, cfg.DONE_FILE, cfg.ACHIEVEMENTS_DONE_FILE):
            safe_store.forget(path)
        self._accounts_reload()
        self._accounts_refresh()
        self._append(self.t("acc_external", name=self._account_name(active)))
        self._load_library(lambda _games: None, force=True)
