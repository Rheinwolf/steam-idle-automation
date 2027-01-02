"""Changing the Steam account behind a window (v1.5.9) – no window in here.

A mixin of :class:`steam_idle.qt_ui.live.QtEngine`. What a switch does to Steam and to the files is
decided in :mod:`account_switch`; this is only the order around it: stop what runs -> switch on a
worker thread -> read the new account's files -> carry on if wanted. Nothing starts in between.

Analogy: a shift change. The old shift puts its tools into its own locker, only then may the new
shift open its one; the machines stand still until everybody is in place.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from dataclasses import dataclass
from typing import Any, Callable, Optional

from . import account_switch as acc, config as cfg, family, kept, plans, playlists, playtime_dice, price_target, safe_store, steam_state
from .debug_log import LVL_WARN, dlog_warn
from .engine_extras import CARDS, FREE
from .library import find_steam_folder

STOP_SECONDS = 90.0         # how long running functions may take to stop
GAMES = ("playtime", "achievements")
TOOLS = ("inventory", "packs", "cart", "card_buy", "friends", "friend_ach", "night")      # these act or read in the name of the account


@dataclass(frozen=True)
class AccountNews:
    """One line about a switch. ``done`` = it is over; ``changed`` = other lists are loaded now."""
    text: str
    done: bool = False
    good: bool = True
    changed: bool = False


class AccountsMixin:
    """Expects the attributes of :class:`headless.Engine`, ``free`` and the extras."""

    settings: cfg.Settings
    runners: dict
    free: Any
    stop_tools: dict[str, Any] = {}     # the window fills one of its own

    def _accounts_init(self) -> None:
        self.account_busy = False
        self.account_step = ""
        self._account_go: Optional[Callable[[], None]] = None      # what follows once everything stands still
        self._account_until = 0.0
        self._account_waits: Callable[[], Any] = lambda: False
        self._account_thread: Optional[threading.Thread] = None

    # -- questions, from any thread ----------------------------------------------------------------
    def account_list(self) -> tuple[list[acc.Account], str]:
        """The accounts Steam remembers, and whose lists are loaded."""
        accounts = acc.read_accounts(find_steam_folder(self.settings.steam_path))
        return accounts, acc.ProfileStore(cfg.DATA_DIR).owner(self.settings.steam_id, accounts)

    def account_moved(self) -> bool:
        """The files may belong to another account than the settings in memory: do not write them now."""
        store = acc.ProfileStore(cfg.DATA_DIR)
        return self.account_busy or store.busy() or store.active() != self._account

    # -- switching ---------------------------------------------------------------------------------
    def switch_account(self, steam_id: str, lists_only: bool = False,
                       waits: Callable[[], Any] = lambda: False) -> None:
        """Engine thread. ``waits`` says whether the window still has something to finish."""
        if self.account_busy:
            return
        accounts, old = self.account_list()
        target = next((a for a in accounts if a.steam_id == steam_id), None)
        if target is None:
            self._account_say(self.t("acc_res_" + acc.UNKNOWN_ACCOUNT), done=True, good=False)
            return
        modes = self._account_running()
        self.account_busy, self.account_step, self._account_waits = True, "stopping", waits
        self._want, self._after_load = [], []
        self._resume = []
        self._account_until = time.monotonic() + STOP_SECONDS
        self._account_go = lambda: self._account_work(target, old, modes, lists_only)
        self._account_stop_all()
        self._account_say(self.t("acc_stopping" if modes else "acc_busy"))

    def _account_running(self) -> list[str]:
        """What to carry on with later; a two-minute test does not count, and the card watch starts again by itself."""
        modes = [m for m, run in self.runners.items() if getattr(run, "fixed_seconds", None) is None and getattr(run, "watch", False) is not True]
        modes += [m for m in self._want if m not in modes]
        return [*modes, FREE] if self.free.claiming else modes

    def _account_stop_all(self) -> None:
        for mode in list(self.runners):
            self.stop_cards() if mode == CARDS else self._stop_mode(mode)
        for name in TOOLS:              # a sale would go on listing things of the account that is about to leave
            if name in self.stop_tools:
                self.stop_tools[name][0]()
        self.free.hold(True)

    def _account_tools(self) -> bool:
        return any(self.stop_tools[name][1]() for name in TOOLS if name in self.stop_tools)

    def _account_unfinished(self) -> bool:
        return bool(self.runners or self.loading or self.free.working or self._card_loading or self.wishes.running or self.save_guard.running or self.shot_guard.running or self.level.running or self.trophies.running or self.gone.running or self.addons.running or self.players.running or self.cloud.running or self.mods.running or self.shops.running or self.steam_check.running or self.card_buy.reading
                    or self._other_busy or self._account_tools() or self._account_waits())

    def _accounts_tick(self) -> None:
        """Once a second while a switch runs."""
        if self._account_go is None:
            return
        self.free.hold(True)            # again: a scan may have begun in the same moment
        if not self._account_unfinished():
            if self.invisible.returning():      # the friends status can only come back while this account is signed in
                return
            go, self._account_go = self._account_go, None
            go()
        elif time.monotonic() >= self._account_until:
            self._account_go = None
            self._account_release()
            self._account_say(self.t("acc_stop_timeout"), done=True, good=False)

    def _account_work(self, a: acc.Account, old: str, modes: list[str], lists_only: bool) -> None:
        """Everything stands still. The files get swapped, so they must hold all that is in memory."""
        try:
            cfg.save_settings(self.settings)
            for done, path in ((self.done, cfg.DONE_FILE), (self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)):
                cfg.save_done(done, path)
            playtime_dice.dice().save()
        except OSError as exc:
            self._account_release()
            self._account_say(f"{self.t('acc_res_profile_failed')} ({exc})", done=True, good=False)
            return
        steam, options = find_steam_folder(self.settings.steam_path), acc.options_from(self.settings)

        def on_step(name: str) -> None:
            self.account_step = name
            self.post(lambda: self._account_say(self.t("acc_step_" + name, name=a.name)))

        def work() -> None:
            try:
                if lists_only:
                    acc.ProfileStore(cfg.DATA_DIR).swap(old, a.steam_id, options["account_parts"], modes)
                    out = acc.Outcome("lists", a)
                elif steam is None:
                    out = acc.Outcome(acc.STEAM_NOT_FOUND, a)
                else:
                    out = acc.Switcher(steam, cfg.DATA_DIR, options).switch(a.steam_id, old, modes, on_step)
            except Exception as exc:  # noqa: BLE001 - the window must never stay locked
                dlog_warn("accounts", f"switch failed: {exc.__class__.__name__}: {exc}")
                out = acc.Outcome(acc.PROFILE_FAILED, a, str(exc))
            self.post(lambda: self._account_done(out, a, modes, lists_only))

        self.account_step = "profile"
        self._account_thread = threading.Thread(target=work, name="account-switch", daemon=True)
        self._account_thread.start()

    def _account_done(self, out: acc.Outcome, a: acc.Account, modes: list[str], lists_only: bool) -> None:
        changed = lists_only and out.code == "lists" or out.switched
        self._account_reload()          # also after a failure: the files were put back
        self._account_release()
        if not lists_only:
            self.steam, self._next_probe = steam_state.UNKNOWN, 0.0      # Steam was restarted: ask it again
        self._account_say(self.t("acc_res_" + out.code, name=a.name, detail=out.detail), done=True,
                          good=out.code in ("lists", acc.OK, acc.NOT_STARTED), changed=changed)
        if not changed:
            self._load_library(None, silent=True)
            return
        if not self.settings.api_key:
            self.log(self.t("acc_new_key"))
        after = self.settings.account_after
        if after == acc.AFTER_LAST:
            modes = acc.ProfileStore(cfg.DATA_DIR).last_modes(a.steam_id)
        if after == acc.AFTER_NONE or out.code not in ("lists", acc.OK):
            modes = []                  # never start anything on an account nobody confirmed
        stops = self.stops              # v1.9.7: "Stop everything" while the library loads calls it off
        self._load_library(lambda _games: self._account_resume(modes) if stops == self.stops else None)

    def _account_resume(self, modes: list[str]) -> None:
        self.resume(m for m in modes if m in GAMES)
        problem = self.start_cards() if CARDS in modes else ""
        if FREE in modes:
            problem = problem or {"login": self.t("free_need_cookies"), "source": self.t("free_need_source")
                                  }.get(self.free.start_claiming(), "")
        if problem:
            self.log(problem)

    def _account_release(self) -> None:
        self.account_busy, self.account_step, self._account_thread = False, "", None
        self._want = []
        self._resume = []
        self.free.hold(False)

    def _account_say(self, text: str, **about: bool) -> None:
        self.log(text)
        self._emit("account", AccountNews(text, **about))

    # -- the files of the other account --------------------------------------------------------------
    def _account_reload(self) -> None:
        """Files -> memory. What was only known about the previous account is dropped."""
        for path in (cfg.CONFIG_FILE, cfg.DONE_FILE, cfg.ACHIEVEMENTS_DONE_FILE):
            safe_store.forget(path)
        fresh = cfg.load_settings()
        if playlists.has_plan(self.settings):
            plans.adopt(fresh, self._plan_name)      # an account that was put away before v3.1.7
        for f in dataclasses.fields(fresh):      # in place: window and engine share this object
            setattr(self.settings, f.name, getattr(fresh, f.name))
        self._sync_secrets()
        for done, path in ((self.done, cfg.DONE_FILE), (self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)):
            now = cfg.load_done(path)
            done.clear()
            done.update(now)
        plans.other_account(self.done)
        price_target.clear()
        family.set_current(family.UNKNOWN, None)
        self.games, self.kept = None, kept.Library()
        self._session_hours, self._session_unlocked, self._session_totals = {}, {}, {}
        self._new_games = {}
        self._feed_at = self._reload_at = 0.0
        self._protected_retry = set()
        self._card_games, self._card_known, self._card_error = (), False, ""
        self.card_watch.options_changed()       # it keeps a book per account
        self._other_watch.reset()
        self._other_next_check = self._next_schedule = 0.0
        self._potential = None
        self.free.account_changed()
        self.net.forget()
        self.perfect.other_account()
        self.paid.other_account()
        self.wishes.other_account()
        self.save_guard.other_account()
        self.shot_guard.other_account()
        self.room.other_account()
        self.diary.other_account()
        self.trophies.other_account()
        self.pile.other_account()
        self.downloads.other_account()
        self.gone.other_account()
        self.addons.other_account()
        self.players.other_account()
        self.jotter.other_account()
        self.shops.other_account()
        self.launch.other_account()
        self.cloud.other_account()
        self.mods.other_account()
        self.level.other_account()
        self.steam_check.other_account()
        self.releases.options_changed()
        self.milestones.options_changed()
        self._account = acc.ProfileStore(cfg.DATA_DIR).active()
        self._cards_changed()

    def _check_account(self, now: float) -> None:
        """The other app or a server shares these files: follow it when it switched."""
        if self.account_busy or now < self._next_account:
            return
        self._next_account = now + 10
        store = acc.ProfileStore(cfg.DATA_DIR)
        if store.busy():
            return
        active = store.active()
        if not active or active == self._account:
            if self.free.held:
                self.free.hold(False)       # the other app went back before everything had ended
            return
        if self.loading:
            return
        if self.runners or self.free.working or self._account_tools():
            self._want = []
            self._account_stop_all()        # it belongs to the other account; load once it ended
            return
        self._account_reload()
        self._account_release()
        accounts, _owner = self.account_list()
        name = next((a.name for a in accounts if a.steam_id == active), active)
        self._account_say(self.t("acc_external", name=name), done=True, changed=True)
        self._load_library(None, silent=True)

    def _accounts_shutdown(self) -> None:
        """Closing in the middle: let the short part end, so Steam and the lists fit together."""
        thread, end = self._account_thread, time.monotonic() + 30.0
        if thread is not None and thread.is_alive():
            self.log(self.t("acc_busy"), LVL_WARN)
            while thread.is_alive() and self.account_step != "waiting" and time.monotonic() < end:
                thread.join(0.2)

    # -- closed while a switch runs ------------------------------------------------------------------
    def start_cards(self, watch: bool = False) -> str:
        return self.t("acc_busy") if self.account_busy else super().start_cards(watch)  # type: ignore[misc]

    def load_cards(self, watch: bool = False) -> None:
        if not self.account_busy:
            super().load_cards(watch)  # type: ignore[misc]
