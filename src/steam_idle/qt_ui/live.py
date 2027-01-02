"""The engine behind the Qt window: :class:`steam_idle.headless.Engine` on its own thread.

The window never touches a running game itself. It posts a job to the engine and gets
Qt signals back, so a slow Steam answer can never freeze the interface.

Analogy: the window is the dashboard, the engine sits under the bonnet; between them
there are only cables (``post`` in one direction, signals in the other).
"""
from __future__ import annotations

import queue
import random
import threading
import time
import webbrowser
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QAbstractEventDispatcher, QObject, Signal

from .. import (__version__, beat_times, browser_link, card_farming, config as cfg, demo_check, dlc_sets, give_way, hidden_games, kept, licence, market, mcp_setup, other_device, pc_power, plans, play_history, playlists, price_target, remote_details, remote_server, remote_settings, safe_store,
               slot_share, steam_state, update_auto)
from ..config import STEAM_PARALLEL_LIMIT, Settings
from ..debug_log import get_logger
from ..start_order import StartOrder, Step
from ..engine_accounts import AccountsMixin
from ..engine_catalog import CatalogMixin
from ..engine_extras import ExtrasMixin
from ..engine_lifecycle import LifecycleMixin
from ..engine_market import MarketCatalogMixin
from ..engine_market_history import MarketHistoryMixin
from ..engine_market_watch import MarketWatchMixin
from ..engine_packages import PackagesMixin
from ..engine_pictures import PicturesMixin
from ..engine_stop import StopMixin
from ..eta import FreeInflow, achievements_load, free_load, playtime_load
from ..eta_text import EtaText, inflow_of, mode_text, standby_text, total_text
from ..event_desk import EventDesk
from ..free_engine import FreeEngine
from ..freepackages import FreeItem
from ..headless import ACHIEVEMENTS, LOAD_KEYS, PLAYTIME, TICK_SECONDS, Engine, Options
from ..i18n import Translator
from ..library import Game, detect_local_steam_id, find_steam_folder
from ..phone_login import PhoneLogin
from ..progress import LibraryView, build_achievement_view, build_view, without_protected
from ..rgb_sync import RgbSync
from ..scheduler import MODE_ACHIEVEMENTS, MODE_IDLE, Scheduler
from .common import Reply, plain
from .rows import demo_games
from .stall_log import StallLog
from .sweep import Sweeper

__all__ = ["ACHIEVEMENTS", "PLAYTIME", "Live", "QtEngine", "RunState", "Snapshot"]

SERVER_KEYS = ("remote_", "ai_", "browser_")   # settings that restart phone remote / AI access
# … except these: they count at once without a restart
QUIET_KEYS = {"browser_control", "browser_prices", "browser_market", "browser_lock_tries", "browser_lock_seconds", "ai_control", "ai_plugin_link", "ai_blocked_tools", "ai_max_page", "ai_lock_tries", "ai_lock_seconds",
              "remote_phones", "remote_new_role", "remote_control_login", "remote_control_settings", "remote_sync_phones", "remote_read_log", "remote_friends", "remote_friend_achievements", "remote_night", "remote_paid", "remote_wishes", "remote_saves", "remote_shots", "remote_shot_pics", "remote_room", "remote_diary", "remote_trophies", "remote_pile", "remote_downloads", "remote_gone", "remote_addons", "remote_cloud", "remote_mods", "remote_launch", "remote_players", "remote_jotter", "remote_companions", "remote_shops", "remote_level", "remote_steam_check", "remote_relay_admin",
              "remote_phone_note", "remote_away_days", "remote_relay_pair", "remote_invite_minutes", "remote_invite_phones",
              "remote_patch_show", "remote_patch_days"}
# These rebuild the queue of a running run. The kind boxes and the search only count at the next start.
TARGET_KEYS = {"hours_per_game", "skip_above_hours", "excluded", "target_mode", "price_goal",
               "price_max_hours", "hide_alone"}


@dataclass(frozen=True)
class RunState:
    on: bool = False          # a run exists
    starting: bool = False    # asked for, still waiting for Steam or the library
    active: int = 0
    queued: int = 0
    slots: int = 0
    standby: bool = False     # everything done, waits for new games
    endless: bool = False
    paused: bool = False
    takeover: int = 0         # games of the previous version, running until the library is there


@dataclass(frozen=True)
class Snapshot:
    """One consistent picture for the overview, made on the engine thread."""
    mode: str
    view: LibraryView
    playtime: RunState
    achievements: RunState
    eta: EtaText
    loaded: bool
    loading: bool
    steam: str = steam_state.UNKNOWN
    waiting_for_steam: bool = False
    own_play: tuple[str, ...] = ()
    schedule_paused: frozenset[str] = field(default_factory=frozenset)
    ach_line: str = ""        # counts of the achievements view, one line
    ach_table: Any = None     # ach_reach.Table, only in the achievements view
    other_play: str = ""      # the game on another device that pauses the run
    total: EtaText = EtaText()   # all modes side by side
    kept: float = 0.0         # v2.1.4: the list comes from the cache and is from then; Steam has not answered yet
    cost: float = 0.0         # seconds it took: huge libraries are counted less often
    used: int = 0             # places at Steam in use, whoever holds them
    cards_held: bool = False  # the runs wait until the trading cards are there
    hidden: int = 0           # v3.2.2: games that ``view`` leaves out
    hidden_open: int = 0      # those of them that still wait: they count as well
    loads: bool = False       # v3.4.6: the runs make way for Steam's downloads
    unlocked: int = 0         # v4.0.0: achievements unlocked since the run began, for the knot


class QtEngine(StopMixin, AccountsMixin, LifecycleMixin, CatalogMixin, PicturesMixin, PackagesMixin, MarketCatalogMixin, MarketHistoryMixin, MarketWatchMixin, ExtrasMixin,
               Engine):
    def __init__(self, settings: Settings, emit: Callable[[str, Any], None]) -> None:
        super().__init__(Options(modes=(), wait_minutes=0, check_seconds=settings.server_check_seconds,
                                 status_minutes=0), echo=lambda _line: None)
        self.settings = settings   # one object for window and engine: a changed option counts at once
        self.t = Translator(settings.language)
        self.demo: list[Game] = []
        self.listeners.append(emit)
        self.sale_desk: Callable[[], Any] = lambda: None       # v3.2.5: the desk of the inventory page
        self._protected_retry: set[int] = set()
        self._cert_seen = self._beat_busy = False
        self._schedule_first = False   # a schedule may start a run right away
        self._demo_asked: set[int] = set()       # started by hand, Steam is being asked whether it is a demo
        self._new_games: dict[int, Game] = {}    # just added free games Steam does not list yet
        self._feed_at = self._reload_at = 0.0    # 0 = nothing planned
        self.login_busy = False        # set by the window while it reads or asks for the sign-in
        self._start_order = StartOrder(settings, (
            Step("login", lambda: self._emit("login_wanted", None), lambda: self.login_busy),
            Step("catalog", self._maybe_start_catalog),
            Step("profile", self.start_profile_scan)))
        self._active_since: Optional[float] = None
        self._accounts_init()
        self._total_text, self._total_for, self._total_until = EtaText(), (), 0.0
        self._lifecycle_init()
        self._catalog_init()
        self.phone_login = PhoneLogin(
            lambda: self.settings, lambda: self.t, lambda sid, secure, _user: self._emit("free_login", (sid, secure)),
            folder=lambda: cfg.LOGIN_PROFILE_DIR, log=self.log, post=self.post, tell=self._phone_note,
            warn=lambda title, text: self._emit("event_note", (title, text)), show=lambda on: self._emit("login_code", on),
            waiting=lambda: self.free.status.waits_for_login, blocked=lambda: self.account_busy)
        self.free = FreeEngine(
            settings, tr=lambda: self.t, log=self._show, emit=lambda kind, data: self._emit("free_" + kind, data),
            games=lambda: self.games or (), active_appids=self.slot_pool.active_appids,
            claimed=lambda item: self.post(lambda: self._free_claimed(item)),
            new_login=lambda *login: self._emit("free_login", login), eta_stats=lambda: self.eta_stats,
            catalog_source=lambda: self.catalog,
            take_apps=lambda items: self.post(lambda: self.take_live_apps(items)),
            login_needed=lambda: self.post(self.phone_login.needed),
            login_ends=lambda hours: self.phone_login.ends_soon(hours),
            take_packages=lambda *news: self.packages.take(*news), open_link=webbrowser.open)
        self.free.net_gone = lambda: self.net.offline
        self._extras_init()
        self._pictures_init()
        self._packages_init()
        self._market_init()
        self._history_init()
        self._watch_init()
        self.rgb = RgbSync(
            lambda: self.settings, lambda: self.t, log=self._show, changed=lambda: self._emit("rgb", None),
            games=lambda: bool(self.slot_pool.active_appids()), blocked=lambda: self.account_busy)
        self.steam_events = EventDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post,
            changed=lambda: self._emit("events", None), desktop=lambda *note: self._emit("event_note", note),
            phone=self._phone_note, out=lambda title, text: self.outlets.send("event", title, text),
            blocked=lambda: self.account_busy)
        self._free_was = False
        self._stop_init()
        self.stop_tools["friends"] = (self.friends.stop, lambda: self.friends.running)
        self.stop_tools["card_buy"] = (self.card_buy.stop, lambda: self.card_buy.running)
        self.stop_tools["friend_ach"] = (self.friend_ach.stop, lambda: self.friend_ach.running)
        self.stop_tools["night"] = (self.night.stop, lambda: self.night.running)

    # The window has already opened the log file, so this is Engine.run() without that part.
    def run(self) -> int:
        self._report_repairs()
        self._sync_secrets()
        self._sync_servers()
        play_history.start_for(self.settings)
        self._safely(self._boom_look_back)
        self.free.start()
        self.rgb.options_changed()
        next_tick = 0.0
        try:
            while not self.stop_event.is_set():
                try:
                    self._safely(self.events.get(timeout=0.1))
                    continue
                except queue.Empty:
                    pass
                now = time.monotonic()
                if now >= next_tick:
                    next_tick = now + TICK_SECONDS
                    self._safely(lambda: self._tick(now))
        finally:
            self._shutdown()
        return self.exit_code

    def _report_repairs(self) -> None:
        """Say so when a damaged file was replaced by its last good copy."""
        for path in (cfg.CONFIG_FILE, cfg.DONE_FILE, cfg.ACHIEVEMENTS_DONE_FILE):
            status = safe_store.last_status(path)
            if status in (safe_store.STATUS_RECOVERED, safe_store.STATUS_CORRUPT):
                text = self.t("store_recovered" if status == safe_store.STATUS_RECOVERED else "store_corrupt",
                              file=path.name)
                self.log(text)
                self._emit("answer", text)
        try:
            safe_store.cleanup_stray_temp_files(cfg.DATA_DIR)
        except OSError:
            pass     # leftovers of crashed saves are harmless

    def _safely(self, fn: Callable[[], None]) -> None:
        """One broken action must not take the running games down with it."""
        give_way.breathe()
        try:
            fn()
        except Exception as exc:  # noqa: BLE001
            get_logger().error("engine", f"{exc.__class__.__name__}: {exc}", exc_info=True)
            self._show(f"{exc.__class__.__name__}: {exc}")

    def _shutdown(self) -> None:
        self.rgb.close()
        self._stop_first()
        self._control_stop()
        self.phone_login.stop()
        self.steam_events.stop(wait=5.0)
        self._accounts_shutdown()
        self.free.close(wait=5.0)
        self._catalog_shutdown()
        self._pictures_shutdown()
        self.packages.close()
        self.market_watch.close()
        self.market_history.close()
        self.market.close()
        super()._shutdown()

    def _power_work(self) -> dict[str, str]:
        out, status = super()._power_work(), self.free.status
        run = self.runners.get("cards")
        if run is not None and run.is_alive():
            out["cards"] = pc_power.ENDING if run.farmer.stopping else \
                self._power_paused("cards") if run.is_paused else pc_power.BUSY
        if self.free.claiming:
            out["free"] = pc_power.ENDING if self.free.claim_stop.is_set() else \
                pc_power.PAUSED if status.waits_for_login else pc_power.BUSY
        elif self._free_was and self.free.claim_stop.is_set():
            self.power.stopped("free")
        self._free_was = self.free.claiming
        if self.selling():          # the PC is not put to sleep in the middle of a sale
            out[pc_power.SALE] = pc_power.TEST
        return out

    def _net_waiting(self) -> bool:
        return self.free.claiming or (self.settings.free_watch_hours > 0 and not self.free.held)

    def _tick(self, now: float) -> None:
        self._stop_tick(now)
        if self.account_busy:       # everything ends, nothing begins
            self.steam_events.stop()
            self.giveaways.stop()
            self.releases.stop()
            self.perfect.stop()
            self.paid.stop()
            self.wishes.stop()
            self.level.stop()
            self.card_buy.stop_round()
            self.trophies.stop()
            self.gone.stop()
            self.addons.stop()
            self.players.stop()
            self.cloud.stop()
            self.mods.stop()
            self.shops.stop()
            self.steam_check.stop()
            self.news.stop()
            self.phone_login.stop()
            self.power.rest()
            self.invisible.tick(now, leaving=True)        # the games are ending: the old status comes back while Steam still runs
            self._reap()
            self._reap_cards()
            self._accounts_tick()
            return
        self._start_order.tick(self.games is not None and not self.loading and not self._want)
        super()._tick(now)
        self._lifecycle_tick(now)
        self._reap_cards()
        self._extras_tick(now)
        if not self.net.offline:        # all of this only reads from the internet
            if not self._holds("events"):
                self.steam_events.tick(now)
            self._catalog_tick(now)
            self._pictures_tick(now)
            self._packages_tick(now)
            self._market_tick(now)
            self._watch_tick(now)
            self._history_tick(now)
        self.free.tick(now)
        if self.runners or self.free.claiming:     # the daily rhythm behind "done by …"
            if self._active_since is not None:
                self.eta_stats.record_activity(max(0.0, min(10.0, now - self._active_since)))
            self._active_since = now
        else:
            self._active_since = None
        if self._feed_at and now >= self._feed_at:
            self._feed_at = 0.0
            if self.games is not None:
                self._feed(self.games)
        if self._reload_at and now >= self._reload_at and not self.loading:
            self._reload_at = 0.0
            if self.games is not None:
                self._load_library(None, silent=True)

    # -- free packages ------------------------------------------------------------
    def _free_claimed(self, item: FreeItem) -> None:
        """A package was just added: its game goes straight into the lists and the running runs."""
        now = time.monotonic()
        if self._remote is not None:
            self.note_bundle.claimed(item.display_name)
        if not item.appid:       # only a SubID is known: Steam's library tells which game it is
            self._reload_at = self._reload_at or now + 12.0
            return
        if item.dlc_of is not None:      # v2.4.6: not a game of its own, it opens achievements of one
            dlc_sets.opened(item.appid)
            self._reload_at = self._reload_at or now + 20.0
            return
        total = item.achievements
        game = Game(appid=item.appid, name=item.display_name, playtime_minutes=0, has_stats=total is None or total > 0,
                    kind=demo_check.kind_for("free", item.appid), achievements_unlocked=0, achievements_total=total)
        if demo_check.type_of(item.appid) == "" and not demo_check.env_disabled():
            self._ask_type(item.appid)
        self._new_games[game.appid] = game
        if total is None:
            self._reload_at = self._reload_at or now + 20.0
        if self.games is None:
            return
        if all(g.appid != game.appid for g in self.games):
            self.games = sorted([*self.games, game], key=lambda g: g.name.lower())
            self.log(self.t("free_realtime_pushed", name=game.name, appid=game.appid))
            self._emit("library", self.games)
        # Steam needs a moment until its client knows the new licence.
        self._feed_at = self._feed_at or now + 2.5

    def _ask_type(self, appid: int) -> None:
        """v4.0.6: is the new one a demo? Until Steam has said so it waits."""
        def ready() -> None:
            if self.games is None or not demo_check.type_of(appid):
                return
            self.games = demo_check.sort_kinds(self.games)
            self._new_games = {g.appid: g for g in demo_check.sort_kinds(self._new_games.values())}
            self._family_rules(False)
            self._emit("library", self.games)
            self._feed_at = self._feed_at or time.monotonic() + 2.5

        def work() -> None:
            try:
                demo_check.look([appid])
            finally:
                self.post(ready)

        threading.Thread(target=work, daemon=True, name="demo-check").start()

    def _merge(self, fresh: list[Game]) -> list[Game]:
        merged = super()._merge(fresh)
        known = {g.appid for g in merged}
        for appid in known & set(self._new_games):
            del self._new_games[appid]
        return sorted([*merged, *self._new_games.values()], key=lambda g: g.name.lower()) if self._new_games else merged

    def remote_status(self) -> dict:
        desk = self.sale_desk()
        return {**super().remote_status(), "free": {**self.free.remote_status(), "login": self.phone_login.state(), "login_ends": self.phone_login.ends()},
                "steam_events": self.steam_events.status(), "sale": desk.sale_state() if desk is not None else None}

    def remote_snapshot(self, appid: int = 0) -> remote_details.Snapshot:
        snap = super().remote_snapshot(appid)
        snap.blocks["steam_events"] = self.steam_events.status()
        snap.blocks["cards"] = self.card_block()
        return snap

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        if list_name == "free":
            return remote_server.page(self.free.remote_rows(flt, query), offset, limit)
        return super().remote_list(list_name, flt, query, offset, limit)

    def remote_steam_login(self, encrypted: bool) -> dict:
        return self.phone_login.answer(encrypted)

    def remote_action(self, action: str, body: dict) -> dict:
        if self.account_busy:
            return {"ok": False, "error": self.t("acc_busy")}
        signed = self.phone_login.action(action, body.get("encrypted") is True)
        if signed is not None:
            return signed
        if action == "free_start" and not self.stop_event.is_set():
            why = self.start_free()
            if why in ("", "busy"):
                return {"ok": True, "message": self.t("remote_msg_free_started")}
            return {"ok": False, "error": self.t("free_need_cookies" if why == "login" else "free_need_source")}
        if action == "stop_all":
            self.stop_all()
            return {"ok": True, "message": self.t("stopall_btn")}
        if action.startswith("cards_"):         # v3.0.4
            return self._card_action(action)
        if action.startswith("sale_"):          # v3.2.5
            return self._sale_action(action, body)
        if action == "free_stop":
            self.free.stop_claiming()
            return {"ok": True, "message": self.t("remote_msg_free_stopped")}
        return super().remote_action(action, body)

    def _more_presses(self) -> dict[str, Callable[[], Any]]:
        return {"card_watch:gw_look": self.load_cards, "market_watch:mw_look": self.look_at_prices, "market_watch:mw_test": self.watch_test, "prices:price_reload": self.reload_prices,
                "beat_times:beat_reload": self.reload_beat, "family:fam_refresh": self.reload_family,
                "events:ev_check": lambda: self.steam_events.start(False), "catalog:catalog_update_btn": self._press_catalog}

    def _press_catalog(self) -> None:
        why = self.update_catalog()
        if why:
            self.log(why)

    def selling(self) -> bool:
        """Things of the inventory are being listed one after the other. Any thread."""
        desk = self.sale_desk()
        return desk is not None and desk.busy in desk.PACED

    def _sale_action(self, action: str, body: dict) -> dict:
        """A phone may slow a running sale down, pause or stop it. Starting one needs the list at the PC."""
        desk, t = self.sale_desk(), self.t
        if action not in ("sale_hold", "sale_go_on", "sale_stop", "sale_pace"):
            return {"ok": False, "error": "unknown action"}
        if desk is None or desk.sale_state() is None:
            return {"ok": False, "error": t("sp_idle")}
        if action == "sale_pace":
            low, high = market._RANGES["market_sell_pause"]
            wanted = body.get("seconds")
            if isinstance(wanted, bool) or not isinstance(wanted, (int, float)) or not low <= wanted <= high:
                return {"ok": False, "error": f"seconds: {low:g} to {high:g}"}
            self.remote_set("market_sell_pause", float(wanted))
            return {"ok": True, "message": t("sp_every", n=f"{wanted:g}")}
        if action == "sale_stop":
            desk.stop()
            return {"ok": True, "message": t("mk_stopped")}
        desk.hold(action == "sale_hold")
        return {"ok": True, "message": t("sp_held" if action == "sale_hold" else "sp_go_on")}

    def _card_action(self, action: str) -> dict:
        t, missing = self.t, ""
        if action == "cards_start":
            missing = self.start_cards_by_hand() if not self.stop_event.is_set() else "closing"
        elif action == "cards_stop":
            self.stop_cards_by_hand()
        elif action == "cards_load":
            self.load_cards()
        else:
            return {"ok": False, "error": "unknown action"}
        return {"ok": False, "error": missing} if missing else {
            "ok": True, "message": t({"cards_start": "cards_msg_on", "cards_stop": "cards_msg_off"}.get(action, "cards_loading"))}

    def remote_set(self, key: str, value: Any, patience: float = 8.0) -> None:
        """v2.9.8: a phone changes a setting. The window does it, the same way as its own settings page."""
        if self.account_busy:
            raise remote_settings.Refused(409, "busy", self.t("acc_busy"))
        self._to_window({key: value}, False, patience)

    def remote_save(self, values: dict[str, Any], patience: float = 8.0) -> None:
        """v3.1.6: "Save" on a phone, all changes in one go."""
        if self.account_busy:
            raise remote_settings.Refused(409, "busy", self.t("acc_busy"))
        self._to_window(dict(values), True, patience)

    def _to_window(self, values: dict[str, Any], fresh: bool, patience: float) -> None:
        done = threading.Event()
        self._emit("setting", (values, fresh, done))
        if not done.wait(patience):
            raise TimeoutError("the app is busy, try again")

    def start_free(self) -> str:
        """Started by hand. Returns "" or why not, see :meth:`FreeEngine.start_claiming`."""
        self.by_hand("free")
        return self.free.start_claiming()

    def start_cards_by_hand(self) -> str:
        if self.boom_phase:
            return self.t("boom_busy")
        self.by_hand("cards")
        self.card_watch.by_hand()
        return self.start_cards()

    def _check_schedule(self, now: float) -> None:
        super()._check_schedule(now)
        self._extras_schedule()

    def _check_steam(self, now: float) -> None:
        """Asking Steam starts a small helper process: only do it when a run needs the answer."""
        if self._want or self.runners or self._boom_plan is not None:
            super()._check_steam(now)

    # -- library ----------------------------------------------------------------
    def _family_catch_up(self) -> None:
        if not self._start_order.holds("login") and not self.login_busy:
            super()._family_catch_up()

    def _load_library(self, then=None, *, silent=False, achievements=None) -> None:
        if self.account_busy:
            return
        was = self.loading
        super()._load_library(then, silent=silent, achievements=achievements)
        if not was:
            self._emit("loading", True)
        if self.games is None and not self.kept.games:
            self._show_kept()

    def _show_kept(self) -> None:
        """v2.1.4: the library of the last time stands in the lists until Steam has answered. Nothing runs from it."""
        s, account = self.settings, self._account

        def work() -> None:
            found = kept.load_library(s)
            if found.games:
                self.post(lambda: show(found))

        def show(found: kept.Library) -> None:
            if self.games is None and account == self._account and not self.account_busy:
                self.kept = found
                self._emit("loading", self.loading)

        threading.Thread(target=work, name="kept-library", daemon=True).start()

    def _load_failed(self, text: str) -> None:
        super()._load_failed(text)
        self._emit("failed", text)

    def _loaded(self, fresh, targets, silent) -> None:
        if self._protected_retry:
            fresh = without_protected(fresh, self._protected_retry) or []
        super()._loaded(fresh, targets, silent)
        self._beat_column()
        self.free.forget_owned()
        self.free._changed()
        if not self._start_order.holds("profile"):    # v2.0.4: right after the start the overview comes first
            self._catalog_library()
        self.store_pictures.refresh()

    # -- settings ---------------------------------------------------------------
    def options_changed(self, keys: set[str], fresh: bool = False) -> None:
        """The window has changed (and saved) these settings. ``fresh``: with the Save button, see :meth:`begin_anew`."""
        if "language" in keys:
            self.t = Translator(self.settings.language)
            self.languages.chosen()
        if "qt_demo_rows" in keys:
            self.set_demo(self.settings.qt_demo_rows)
        if all(k.startswith("qt_") for k in keys):
            return
        self._sync_secrets()
        self.free.options_changed(keys)
        self._extras_options(keys)
        self._catalog_options(keys)
        self._pictures_options(keys)
        self._packages_options(keys)
        self._market_options(keys)
        self._history_options(keys)
        self._watch_options(keys)
        if any(k.startswith("event_") for k in keys):
            self.steam_events.options_changed()
        if any(k.startswith(("awake_", "after_")) for k in keys):
            self.power.options_changed()
        if any(k.startswith("inv_") for k in keys):
            self.invisible.options_changed()
        if any(k.startswith("gw_") for k in keys):
            self.giveaways.options_changed()
        if "steam_id" in keys or any(k.startswith("cal_") for k in keys):
            self.releases.options_changed()
        if "steam_id" in keys or any(k.startswith("perfect_") for k in keys):
            self.perfect.options_changed()
        if keys & {"steam_id", "free_sessionid", "free_steam_login_secure"} or any(k.startswith("paid_") for k in keys):
            self.paid.options_changed()
        if keys & {"steam_id", "api_key", "itad_key"} or any(k.startswith(("wp_", "wishlist_")) for k in keys):
            self.wishes.options_changed()
        if any(k.startswith("asv_") for k in keys):
            self.save_guard.options_changed()
        if any(k.startswith("ssg_") for k in keys):
            self.shot_guard.options_changed()
        if any(k.startswith("room_") for k in keys):
            self.room.options_changed()
        if any(k.startswith("diary_") for k in keys):
            self.diary.options_changed()
        if "steam_id" in keys:
            self.trophies.other_account()
        elif "api_key" in keys or any(k.startswith("trophy_") for k in keys):
            self.trophies.options_changed()
        if "steam_id" in keys or any(k.startswith(("pile_", "beat_", "igdb_")) for k in keys):
            self.pile.options_changed()
        if any(k.startswith("dl_") for k in keys):
            self.downloads.options_changed()
        if keys & {"steam_id", "wishlist_country"} or any(k.startswith("gone_") for k in keys):
            self.gone.options_changed()
        if keys & {"steam_id", "wishlist_country"} or any(k.startswith("addon_") for k in keys):
            self.addons.options_changed()
        if any(k.startswith("players_") for k in keys):
            self.players.options_changed()
        if "steam_id" in keys or any(k.startswith("jot_") for k in keys):
            self.jotter.options_changed()
        if any(k.startswith("comp_") for k in keys):
            self.companions.options_changed()
        if "steam_id" in keys or any(k.startswith("shops_") for k in keys):
            self.shops.options_changed()
        if keys & {"steam_id", "steam_path"} or any(k.startswith("lo_") for k in keys):
            self.launch.options_changed()
        if keys & {"steam_id", "steam_path", "free_sessionid", "free_steam_login_secure"} or any(k.startswith("cl_") for k in keys):
            self.cloud.options_changed()
        if "steam_path" in keys or any(k.startswith("mods_") for k in keys):
            self.mods.options_changed()
        if keys & {"steam_id", "api_key"} or any(k.startswith("lv_") for k in keys):
            self.level.options_changed()
        if any(k.startswith("buy_") for k in keys):
            self.card_buy.options_changed()
        if keys & {"steam_id", "api_key", "free_sessionid", "free_steam_login_secure"} or any(k.startswith("sc_") for k in keys):
            self.steam_check.options_changed()
        if any(k.startswith("gn_") for k in keys):
            self.news.options_changed()
        if "steam_id" in keys or any(k.startswith(("party_", "rank_count_")) or k in ("rank_goals", "rank_far_goal", "rank_goal_mode") for k in keys):
            self.milestones.options_changed()
        if any(k.startswith("push_") for k in keys):
            self.phone_push.options_changed()
        if any(k.startswith("out_") for k in keys):
            self.outlets.options_changed()
        if any(k.startswith("phone_login") for k in keys):
            self.phone_login.options_changed()
        if any(k.startswith("tripwire") for k in keys):
            self.tripwire.options_changed()
        if any(k.startswith("net_") for k in keys):
            self.net.options_changed()
        if any(k.startswith("rgb_") for k in keys):
            self.rgb.options_changed()
        if any(k.startswith("morning_") for k in keys):
            self.morning.options_changed()
        if any(k.startswith("schedule_") for k in keys):
            self._next_schedule = 0.0
        if any(k.startswith("refund_") for k in keys) and self.games:
            self._refund_guard(self.games, True)
        if fresh:
            self.begin_anew()
        if keys & {"playtime_order", "achievements_order"}:
            self.order_changed()
            for key, name in (("playtime_order", "pt_order_"), ("achievements_order", "ach_order_")):
                if key in keys:             # v3.8.5
                    self.log(self.t(name + "changed", order=plain(self.t(name + getattr(self.settings, key)))))
        if "ai_control" in keys and self.settings.ai_enabled:
            self.log(self.t("ai_log_control_on" if self.settings.ai_control else "ai_log_control_off"))
        # v3.1.6: the list is built once, however many of these settings have changed
        rules = self.games is not None and any(k.startswith(("family_", "licence_", "dlc_")) and k != "family_owner_column" or k in ("include_demos", "include_unclear") for k in keys)
        lists = bool(keys & {*playlists.KEYS, *plans.KEYS})
        if keys & LOAD_KEYS and self.games is not None:
            self._load_library(lambda _games: self._playlist_changed(True) if lists else self._retarget(), silent=True)
        else:
            if rules:
                self._family_rules(True)
            if lists:
                self._playlist_changed()
            elif rules or fresh or keys & TARGET_KEYS:
                self._retarget()
        self._hidden_changed(keys)
        if "hidden_games" in keys and self.settings.hide_alone:
            self._extras_options({"hide_alone"})        # the trading cards leave it alone as well
        if any(k.startswith("other_device_") for k in keys):
            self._other_next_check = 0.0
            self._apply_pauses()
        if "cli_enabled" in keys:
            self._control_sync()
        if any(k.startswith(SERVER_KEYS) and k not in QUIET_KEYS for k in keys):
            self._sync_servers()
        elif "ai_plugin_link" in keys:
            self._sync_plugin_link()
        if self._ai is not None and keys & {"ai_lock_tries", "ai_lock_seconds"}:
            self._ai.max_failures = int(self.settings.ai_lock_tries)
            self._ai.lockout_seconds = float(self.settings.ai_lock_seconds)
        if self._browser is not None:
            self._browser.max_failures = int(self.settings.browser_lock_tries)
            self._browser.lockout_seconds = float(self.settings.browser_lock_seconds)

    def _sync_servers(self) -> None:
        super()._sync_servers()
        self._sync_plugin_link()
        browser_link.refresh_folders(__version__)

    def _sync_plugin_link(self) -> None:
        """The file in which Claude's extension or plugin finds port and key."""
        s = self.settings
        try:
            if s.ai_enabled and s.ai_plugin_link and s.ai_key:
                mcp_setup.write_connection(s.ai_port, s.ai_key)
            else:
                mcp_setup.remove_connection()
        except (OSError, ValueError) as exc:
            self._show(self.t("ai_wiz_failed", error=exc))

    def _certificate(self, starting: bool):
        """"Renew at every start" means the start of the program, not every restart of the remote."""
        starting, self._cert_seen = starting and not self._cert_seen, True
        return super()._certificate(starting)

    # -- playthrough times ---------------------------------------------------------
    def _prices(self, games: list[Game], s: Settings) -> Optional[dict]:
        if not s.beat_column and not plans.uses_beat(s):
            beat_times.set_shown({})
        return super()._prices(games, s)

    def _beat_column(self) -> None:
        """The times are only shown, not the target: the library does not wait for them."""
        if self.settings.beat_column and not plans.uses_beat(self.settings):
            self._beat_work(force=False)

    def reload_beat(self) -> None:
        self.log(self.t("beat_loading", count=len(self.games or [])))
        self._beat_work(force=True)

    def _beat_work(self, force: bool) -> None:
        s, ids = replace(self.settings), [g.appid for g in self.games or []]
        if self._beat_busy or not ids:
            return
        self._beat_busy = True

        def work() -> None:
            text = ""
            try:
                text = beat_times.status(self.t, beat_times.refresh(ids, cfg.CACHE_DIR, cfg.DATA_DIR, s, force=force,
                                                                    log=self._show))
            except Exception as exc:  # noqa: BLE001 - the times are a bonus
                text = f"{exc.__class__.__name__}: {exc}"
            self.post(lambda: ready(text))

        def ready(text: str) -> None:
            self._beat_busy = False
            if force:
                self.log(text)
                if plans.uses_beat(self.settings):
                    self._load_library(lambda _games: self._retarget(), silent=True)
            self._emit("library", self.games)

        threading.Thread(target=work, name="beat-times", daemon=True).start()

    def reload_prices(self) -> None:
        """Ask for all prices again, however fresh the saved ones are."""
        s, ids = replace(self.settings), [g.appid for g in self.games or [] if g.kind not in ("free", "family")]

        def work() -> None:
            try:
                for source in plans.price_sources(s):
                    price_target.refresh_prices(ids, cfg.CACHE_DIR, source=source, country=s.price_country,
                                                itad_key=s.itad_key, log=self._show, max_age=0)
            except Exception as exc:  # noqa: BLE001 - prices are a bonus
                self.log(f"{exc.__class__.__name__}: {exc}")
            self.post(lambda: self._load_library(lambda _games: self._retarget(), silent=True))

        self.log(self.t("price_loading", count=len(ids)))
        threading.Thread(target=work, name="prices", daemon=True).start()

    def _save_failed(self, file: str, exc: Exception) -> None:
        """The window shows it as well. What could not be written stays in memory and goes out with the next change."""
        super()._save_failed(file, exc)
        self._emit("answer", self.t("save_failed", file=file, error=type(exc).__name__))

    def forget_done(self) -> None:
        """Empty both "done" lists."""
        for done, file in ((self.done, cfg.DONE_FILE), (self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)):
            done.clear()
            self._save_done(done, file)
        self.log(self.t("reset_done"))

    def probe_other(self) -> other_device.Result:
        """The "test now" button; runs on a thread of the window."""
        s = replace(self.settings)
        steam_id = (s.steam_id.strip() or str(card_farming.steamid_from_login_secure(s.free_steam_login_secure) or "")
                    or detect_local_steam_id(find_steam_folder(s.steam_path)))
        return self._other_prober.probe(other_device.options_from(s), api_key=s.api_key, steam_id=steam_id,
                                        sessionid=s.free_sessionid, login_secure=s.free_steam_login_secure,
                                        ours=self._own_appids(), ignored=set(s.pause_ignore))

    def set_demo(self, count: int) -> None:
        count = max(0, min(int(count or 0), 200_000))
        if count != len(self.demo):
            self.demo = demo_games(count)

    # -- single games -----------------------------------------------------------
    def _demo_first(self, appid: int, name: str, again: Callable[[], str]) -> str:
        """v4.0.6: the answer when this title must not start, or not yet: what nobody has asked Steam about is asked first,
        in the background, and then started. "" = go ahead."""
        if demo_check.unsure(appid) and appid not in self._demo_asked:
            self._demo_asked.add(appid)

            def ready() -> None:
                text = again()
                self._demo_asked.discard(appid)
                if demo_check.held(appid):
                    self.log(text)
                self._emit("answer", text)

            def work() -> None:
                try:
                    demo_check.look([appid], force=True)
                finally:
                    self.post(ready)

            threading.Thread(target=work, daemon=True, name="demo-check").start()
            return self.t("demo_checking", name=name)
        if demo_check.unsure(appid):
            return f"{name}: " + self.t("demo_tip_unclear")
        return demo_check.refusal(self.t, appid, name)

    def start_single(self, mode: str, appid: int) -> str:
        """"Idle this game now" / "unlock this game now". Returns the text for the user."""
        t = self.t
        if self.account_busy:
            return t("acc_busy")
        if self.boom_phase:
            return t("boom_busy")
        game = next((g for g in self.games or [] if g.appid == appid), None)
        if game is None:
            return t("library_missing")
        ach = mode == ACHIEVEMENTS
        done, file = (self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE) if ach else (self.done, cfg.DONE_FILE)
        runner = self.runners.get(mode)
        if runner is not None and any(j.appid == appid for j in runner.snapshot().running):
            return t("single_already_running", name=game.name)
        no = self._demo_first(appid, game.name, lambda: self.start_single(mode, appid))
        if no:
            return no
        library = None if runner is not None else self._library_file()
        if runner is None and library is None:
            return t("dll_missing")
        self.by_hand(mode)
        dlc_sets.retry([appid])
        licence.retry([appid])      # started by hand: Steam is asked again, whatever it said before
        if not ach:
            plans.restart(appid)
        else:
            self.perfect.taken([appid])
        if appid in done:
            done.discard(appid)
            self._save_done(done, file)
        if runner is not None:
            runner.enqueue_games([game], force_requeue=True, front=True)
            msg = t("single_ach_queued_front" if ach else "single_playtime_queued_front", name=game.name)
        else:
            extra: dict = ({"mode": MODE_ACHIEVEMENTS, "done_file": file} if ach else {"allow_achievements": False})
            self._run(mode, Scheduler([game], self.settings if ach else self.run_settings, done, log=self._show, on_change=lambda *_a: None,
                                      dll=library, on_cleanup=self._cleanup(), slot_pool=self.slot_pool,
                                      on_job_done=self._job_done, **extra))
            msg = t("single_ach_started" if ach else "single_playtime_started", name=game.name)
        self.log(msg)
        return msg

    def requeue_achievements(self, appids: Iterable[int], *, protected: bool = False) -> int:
        """Check these games again; ``protected`` also forgets that the rest cannot be unlocked."""
        wanted = set(appids)
        games = [g for g in self.games or [] if g.appid in wanted]
        if not games:
            return 0
        licence.retry(wanted)
        dlc_sets.retry(wanted)
        self.perfect.taken(wanted)
        self.ach_done.difference_update(wanted)
        self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
        if protected:
            self._protected_retry |= wanted
            self.games = without_protected(self.games, wanted)
            games = [replace(g, achievements_protected=0) for g in games]
        runner = self.runners.get(ACHIEVEMENTS)
        if runner is not None:
            runner.enqueue_games(games, sort_order=self.settings.achievements_order, random_seed=self._seed,
                                 force_requeue=True)
        return len(games)

    def start_test(self) -> str:
        """The two-minute test with the AppID from the settings."""
        if self.account_busy:
            return self.t("acc_busy")
        if self.boom_phase:
            return self.t("boom_busy")
        appid = self.settings.test_appid
        library = self._library_file()
        if PLAYTIME in self.runners:
            return self.t("busy_playtime")
        if library is None:
            return self.t("dll_missing")
        name = next((g.name for g in self.games or [] if g.appid == appid),
                    "Spacewar" if appid == 480 else f"App {appid}")
        no = self._demo_first(appid, name, self.start_test)
        if no:
            return no
        self.by_hand(PLAYTIME)
        self._run(PLAYTIME, Scheduler([Game(appid, name)], self.settings, self.done, log=self._show,
                                      on_change=lambda *_a: None, dll=library, on_cleanup=self._cleanup(),
                                      slot_pool=self.slot_pool, allow_achievements=False, seconds=120,
                                      remember=False, on_job_done=self._job_done))
        self.log(self.t("test_started", appid=appid))
        return self.t("test_started", appid=appid)

    def order_changed(self, reshuffle: bool = False) -> None:
        """New order for the waiting games of the running runs."""
        if reshuffle:
            self._seed = random.randrange(1, 2**31)
            for runner in self.runners.values():
                runner.playtime_seed = self._seed
        pt, ach = self.runners.get(PLAYTIME), self.runners.get(ACHIEVEMENTS)
        by_id = {g.appid: g for g in self.games or []}
        if pt is not None:
            pt.refresh_playtime_queue(by_id)
        if ach is not None:
            ach.reorder_pending(self.settings.achievements_order, random_seed=self._seed, games_by_id=by_id)

    def achievement_rows(self) -> list:
        """The rows of the achievements view, for sums over the whole library."""
        return build_achievement_view(self.games or [], self.settings, self.ach_done, None, self._session_unlocked,
                                      False, self._session_totals, random_seed=self._seed).rows

    # -- picture for the window ---------------------------------------------------
    def _run_state(self, mode: str, snap) -> RunState:
        slots = slot_share.playtime_slots(self.run_settings) if mode == PLAYTIME else self.settings.achievements_max_parallel
        runner = self.runners.get(mode)
        if snap is None or runner is None:
            kept = self._handed_over(mode)
            return RunState(starting=mode in self._want or kept > 0, active=kept, slots=slots, takeover=kept)
        return RunState(True, False, len(snap.running), len(snap.pending), slots, snap.waiting_for_games,
                        snap.endless, runner.is_paused)

    def _inflow(self) -> Optional[FreeInflow]:
        free = self.free
        return inflow_of(free._last_eta, free._open_ach_share, free._open_avg_ach) if free.claiming else None

    def _parallel(self, ach: bool) -> Optional[int]:
        s = self.settings
        limit = s.achievements_max_parallel if ach else slot_share.playtime_slots(self.run_settings)
        others = self.slot_pool.counts()[1].get(MODE_IDLE if ach else MODE_ACHIEVEMENTS, 0)
        return min(limit, max(1, slot_share.pool_size(s) - others))

    def _eta_text(self, mode: str, snap) -> EtaText:
        s = self.settings
        if self.games is None:
            return EtaText()
        if snap is not None and snap.waiting_for_games:
            return standby_text(self.t, self.loading, self._next_refresh - time.monotonic()
                                if s.auto_refresh_minutes > 0 else None)
        ach = mode == ACHIEVEMENTS
        return mode_text(self.t, self._estimate(ach, snap), ach)

    def _total(self, snap_p, snap_a) -> EtaText:
        """Free Packages, achievements and playtime together: the simulation runs at most every 10 seconds."""
        running = (snap_p is not None, snap_a is not None, self.free.claiming)
        now = time.monotonic()
        if running == self._total_for and now < self._total_until:
            return self._total_text
        s, games = self.settings, self.games
        others = sum(n for owner, n in self.slot_pool.counts()[1].items() if owner not in (MODE_IDLE, MODE_ACHIEVEMENTS))
        est = self.free._last_eta if self.free.claiming or not any(running) else None
        ach = achievements_load(self._wanted_games(games or []), self.ach_done, s, snap_a, True, self.eta_stats,
                                inflow=self._inflow()) if snap_a is not None else None
        pt = playtime_load(self._wanted_games(games or []), self.done, self.run_settings, snap_p, True, self.eta_stats) \
            if snap_p is not None else None
        self._total_text = total_text(self.t, self.eta_stats, free_load(est), ach, pt,
                                      max(1, slot_share.pool_size(s) - others), any(running),
                                      est.confidence if est is not None else None)
        self._total_for, self._total_until = running, now + 10.0
        return self._total_text

    def snapshot(self, mode: str) -> Snapshot:
        began = time.perf_counter()
        pt, ach = self.runners.get(PLAYTIME), self.runners.get(ACHIEVEMENTS)
        snap_p, snap_a = pt.snapshot() if pt else None, ach.snapshot() if ach else None
        run = hidden_games.running(snap_p, snap_a)
        games = hidden_games.counted((self.kept.games if self.games is None else self.games) + self.demo, self.settings,
                                     hidden_games.LIBRARY, run)
        if mode == ACHIEVEMENTS:
            view = build_achievement_view(games, self.settings, self.ach_done, snap_a, self._session_unlocked,
                                          ach is not None, self._session_totals, random_seed=self._seed, other=snap_p)
        else:
            view = build_view(games, self.settings, self.done, snap_p, self._session_hours, pt is not None,
                              random_seed=self._seed, other=snap_a)
        names: tuple[str, ...] = ()
        if self._detector.paused:
            playing = set(self._detector.playing)
            names = tuple(g.name for g in self.games or [] if g.appid in playing) or tuple(map(str, sorted(playing)))
        gone = hidden_games.gone(self.settings, hidden_games.LIBRARY, run)
        out = [r for r in view.rows if r.appid in gone] if gone else []
        listed = replace(view, rows=[r for r in view.rows if r.appid not in gone]) if out else view
        return Snapshot(
            mode, listed, self._run_state(PLAYTIME, snap_p), self._run_state(ACHIEVEMENTS, snap_a),
            self._eta_text(mode, snap_a if mode == ACHIEVEMENTS else snap_p),
            self.games is not None, self.loading, self.steam,
            self._steam_down or bool(self._want and not self._ready() and not self._probing), names,
            frozenset(self._schedule_paused & set(self.runners)),
            self.achievement_line(view) if mode == ACHIEVEMENTS and view.achievements_total else "",
            self.achievement_table(view) if mode == ACHIEVEMENTS and view.achievements_total else None,
            self._other_games() if mode in self._other_paused() else "", self._total(snap_p, snap_a),
            0.0 if self.games is not None else self.kept.fetched, time.perf_counter() - began,
            self.slot_pool.counts()[0], bool(self._cards_held()), len(out),
            sum(1 for r in out if r.counts and r.fraction < 1.0 and r.state in ("open", "waiting")), loads=self.downloads.way.on,
            unlocked=ach.unlocked + sum(j.unlocked_now for j in snap_a.running) if snap_a is not None else 0)


class Live(QObject):
    """Owns the engine thread and turns its events into Qt signals (delivered in the window's thread)."""
    line = Signal(str)                # one finished log line of the engine
    loading = Signal(bool)
    library = Signal(object)          # list[Game]
    failed = Signal(str)
    run_changed = Signal(str, str)    # mode, "started" | "ended"
    steam = Signal(str)
    snapshot = Signal(object)         # Snapshot
    answer = Signal(str)              # text for a small notice
    free_view = Signal(object)        # free_engine.FreeView
    free_status = Signal(object)      # free_engine.FreeStatus
    free_notice = Signal(str, bool)   # text, is it an error?
    free_login = Signal(str, str)     # renewed cookies: session id, login token
    cards = Signal(object)            # engine_extras.CardStatus
    wishlist = Signal(object)         # engine_extras.WishResult
    tags = Signal(object)             # Steam's tag names have arrived
    catalog = Signal(object)          # engine_catalog.CatalogStatus
    ludusavi = Signal(object)         # ludusavi.FetchResult
    store_pictures = Signal(object)   # store_pictures.Status
    packages = Signal(object)         # steam_packages.Status
    market = Signal(object)           # market_catalog.Status
    market_history = Signal(object)   # market_history.Status
    market_watch = Signal(object)     # market_watch.Status
    account = Signal(object)          # engine_accounts.AccountNews
    events = Signal(object)           # the Steam event helper has news
    languages = Signal(str, str)      # a language was fetched: its code, "" or why it did not work
    giveaways = Signal(object)        # free games at Epic, GOG and Prime: the list changed
    releases = Signal(object)         # release calendar of the wishlist: something has changed
    news = Signal(object)             # news of the own games: something has changed
    party = Signal(object)            # a goal is reached and may be celebrated now: milestones.Reached
    milestones = Signal(object)       # the list of reached goals changed
    perfect = Signal(object)          # lost 100 %: the list changed
    paid = Signal(object)             # purchase history: something has changed
    wishes = Signal(object)           # wishlist: prices, wishes or the rules have changed
    save_guard = Signal(object)       # savegame backups: the list or what is going on has changed
    level = Signal(object)            # Steam level: Steam has answered
    shot_guard = Signal(object)       # screenshots: the list, or what is being copied, has changed
    room = Signal(object)             # drives: the free space or the list of the games has changed
    diary = Signal(object)            # a game of the person began or ended, or the hours of the library were read
    trophies = Signal(object)         # trophy cabinet: a question to Steam has been answered
    pile = Signal(object)             # pile of shame: read anew, or a game was marked
    downloads = Signal(object)        # Steam's downloads: something moved, was finished or is held back
    gone = Signal(object)             # no longer for sale: the shop has answered
    addons = Signal(object)           # DLCs of the own games: the shop has answered
    players = Signal(object)          # player numbers: Steam has answered
    jotter = Signal(object)           # game notes: something was written, or read from the file
    companions = Signal(object)       # programs for the games: one started or closed, or the list was changed
    shops = Signal(object)            # other shops: the launchers' files are being read or were read
    launch = Signal(object)           # launch options: the file was read or written, or a change waits
    cloud = Signal(object)            # Steam Cloud: the list, or how far the copying is
    mods = Signal(object)             # Workshop mods: the list, or how far the copying is
    steam_check = Signal(object)      # Steam check: a question has been asked or answered
    net = Signal(object)              # internet gone, back, or compared with Steam
    tripwire = Signal(object)         # the tripwire has checked
    chat = Signal(object)             # the messenger moved; number of new messages
    rgb = Signal(object)              # the PC lighting has another state
    login_code = Signal(bool)         # a phone wants to sign in: show the QR code, or close its window again
    login_wanted = Signal(object)     # the start has come to the sign-in
    morning = Signal(object)         # a finished preview, or None: something about the report changed
    event_note = Signal(str, str)     # title, text for the tray bubble
    desktop_note = Signal(str, str)   # the same, but always as a notification of the system
    stop_state = Signal(object)       # engine_stop.StopState
    invisible = Signal(object)        # friend_status.View: hidden from the friends or not
    power = Signal(object)            # pc_power.View: awake, waiting or counting down
    setting = Signal(object)          # a phone changes settings: {key: value}, with its Save button?, threading.Event for "done"
    boom = Signal(object)             # self-destruct mode: its new phase

    def __init__(self, settings: Settings, parent: Optional[QObject] = None) -> None:
        super().__init__(parent)
        self.engine = QtEngine(settings, self._event)
        self._thread: Optional[threading.Thread] = None
        self._sweeper = Sweeper(self)
        self._stalls = StallLog()
        self._give_way: list = []       # the links to Qt's loop, see start()
        self._asked: set[str] = set()       # views whose numbers are on the way

    def _event(self, kind: str, data: Any) -> None:   # engine thread (or a worker thread for "log")
        try:
            if kind in ("run", "languages", "free_notice", "free_login", "event_note", "desktop_note"):
                {"run": self.run_changed, "languages": self.languages, "free_notice": self.free_notice, "free_login": self.free_login,
                 "event_note": self.event_note, "desktop_note": self.desktop_note}[kind].emit(*data)
            else:
                {"log": self.line, "loading": self.loading, "library": self.library, "failed": self.failed,
                 "steam": self.steam, "cards": self.cards, "wishlist": self.wishlist, "login_wanted": self.login_wanted, "login_code": self.login_code, "tags": self.tags,
                 "catalog": self.catalog, "store_pictures": self.store_pictures, "packages": self.packages, "market": self.market,
                 "market_history": self.market_history, "market_watch": self.market_watch, "ludusavi": self.ludusavi, "account": self.account, "events": self.events, "giveaways": self.giveaways, "releases": self.releases, "news": self.news, "party": self.party, "milestones": self.milestones, "perfect": self.perfect, "paid": self.paid, "wishes": self.wishes, "save_guard": self.save_guard, "shot_guard": self.shot_guard, "room": self.room, "diary": self.diary, "trophies": self.trophies, "pile": self.pile, "downloads": self.downloads, "gone": self.gone, "addons": self.addons, "launch": self.launch, "players": self.players, "cloud": self.cloud, "mods": self.mods, "jotter": self.jotter, "companions": self.companions, "shops": self.shops, "level": self.level, "steam_check": self.steam_check,
                 "tripwire": self.tripwire, "net": self.net, "morning": self.morning, "rgb": self.rgb,
                 "stop": self.stop_state, "chat": self.chat, "boom": self.boom, "power": self.power, "invisible": self.invisible, "answer": self.answer, "setting": self.setting,
                 "free_view": self.free_view, "free_status": self.free_status}[kind].emit(data)
        except RuntimeError:   # the window is already gone
            pass

    # -- life cycle ---------------------------------------------------------------
    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self) -> None:
        if self._thread is None:
            loop = QAbstractEventDispatcher.instance()
            self._give_way = [loop.awake.connect(give_way.window_works), loop.aboutToBlock.connect(give_way.window_rests)]
            self._sweeper.start()
            self._stalls.start()
            self._thread = threading.Thread(target=self.engine.run, name="engine", daemon=True)
            self._thread.start()

    def stop(self, wait: float = 0.0) -> None:
        self._stalls.stop()
        for link in self._give_way:         # nothing of Python may hang on Qt's loop when the process ends
            QObject.disconnect(link)
        self._give_way = []
        give_way.window_rests()
        self.engine.request_stop()
        if self._thread is not None and wait > 0:
            self._thread.join(timeout=wait)
        if not self.running:        # otherwise Python must not start again by itself next to a thread that is still busy
            self._sweeper.stop()

    def busy(self) -> bool:
        return self.engine.account_busy or self.engine.free.claiming or self.engine.selling() or any(r.is_alive() for r in list(self.engine.runners.values()))

    def quit_question(self) -> str:
        """What to ask before the program ends while :meth:`busy`."""
        return self.engine.t("sp_quit" if self.engine.selling() and not self.playing() else "confirm_quit")

    def playing(self) -> int:
        """Games that run right now."""
        return sum(len(r.snapshot().running) for r in list(self.engine.runners.values()) if r.is_alive())

    def tied_up(self) -> bool:
        """Something runs that a new version could not carry on with: an account change, a test, cards, a sale."""
        return self.engine.account_busy or self.engine.stop_quitting or self.engine.selling() or any(
            r.is_alive() and (mode not in ("playtime", "achievements") or r.fixed_seconds is not None)
            for mode, r in list(self.engine.runners.items()))

    def free_state(self) -> str:
        """Free Packages for :meth:`steam_idle.update_auto.Auto.free_blocks`."""
        free = self.engine.free
        return "" if not free.claiming else update_auto.FREE_REST if free.rest else update_auto.FREE_BUSY

    def playtime_running(self) -> bool:
        """A real playtime run (not the two-minute test) that a new target would change."""
        return self.engine.playtime_running()

    # -- orders from the window -----------------------------------------------------
    def post(self, fn: Callable[[], Any]) -> None:
        self.engine.post(fn)

    def call(self, fn: Callable[[], Any], owner: QObject, done: Callable[[Any], None]) -> None:
        """Run ``fn`` on the engine thread and hand its answer (or its error) back to the window."""
        reply = Reply(owner, done)

        def work() -> None:
            try:
                value = fn()
            except Exception as exc:  # noqa: BLE001 - the caller decides what an error means
                value = exc
            try:
                reply.result.emit(value)
            except RuntimeError:
                pass

        self.post(work)

    def study(self, work: Callable[[], Any], owner: QObject, done: Callable[[Any], None]) -> None:
        """Run ``work`` on its own thread as soon as the Steam catalog (if it is on) is in memory."""
        reply, engine = Reply(owner, done), self.engine

        def run() -> None:
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001 - the caller decides what an error means
                value = exc
            try:
                reply.result.emit(value)
            except RuntimeError:
                pass

        def go() -> None:
            threading.Thread(target=run, name="study", daemon=True).start()

        self.post(lambda: engine._with_catalog(go) if engine.settings.catalog_cache else go())

    def reload_prices(self) -> None:
        self.post(self.engine.reload_prices)

    def reload_beat(self) -> None:
        self.post(self.engine.reload_beat)

    def refresh_targets(self) -> None:
        """Own prices or caches changed: work out again what every game still needs."""
        self.post(lambda: self.engine._load_library(lambda _games: self.engine._retarget(), silent=True))

    def ask(self, mode: str) -> None:
        """Send a fresh :class:`Snapshot`; a second question waits for the first answer."""
        if mode in self._asked:
            return
        self._asked.add(mode)

        def work() -> None:
            self._asked.discard(mode)
            snap = self.engine.snapshot(mode)
            try:
                self.snapshot.emit(snap)
            except RuntimeError:
                pass

        self.post(work)

    def load(self, achievements: bool, *, silent: bool = False) -> None:
        self.post(lambda: self.engine._load_library(None, achievements=achievements or None, silent=silent))

    def start_mode(self, mode: str) -> None:
        name = "playtime_start" if mode == PLAYTIME else "achievements_start"

        def work() -> None:
            busy = self.engine.boom_phase
            answer = self.engine.remote_action(name, {"confirm": True})
            if busy:
                self.answer.emit(answer["error"])

        self.post(work)

    def stop_mode(self, mode: str) -> None:
        self.post(lambda: self.engine._stop_mode(mode))

    def start_single(self, mode: str, appid: int) -> None:
        self.post(lambda: self.answer.emit(self.engine.start_single(mode, appid)))

    def start_test(self) -> None:
        self.post(lambda: self.answer.emit(self.engine.start_test()))

    def reshuffle(self, mode: str) -> None:
        def work() -> None:
            self.engine.order_changed(reshuffle=True)
            self.answer.emit(self.engine.t("pt_order_reshuffled" if mode == PLAYTIME else "ach_order_reshuffled"))

        self.post(work)

    def requeue(self, appids: Iterable[int], name: str = "", *, protected: bool = False) -> None:
        ids = list(appids)

        def work() -> None:
            n = self.engine.requeue_achievements(ids, protected=protected)
            t = self.engine.t
            self.answer.emit(t("ach_retry_protected_none") if not n
                             else t("ach_retry_protected_done", n=f"{n:,}") if protected
                             else t("lib_ctx_requeued_ach", name=name))

        self.post(work)

    def refresh_dlc_offers(self, then: Callable[[int], None]) -> None:
        """What the missing DLCs cost, right now; ``then`` runs on the engine's thread."""
        self.post(lambda: None if self.engine.dlc_offers(True, then) else then(0))

    def options_changed(self, keys: Iterable[str], fresh: bool = False) -> None:
        changed = set(keys)
        if changed:
            self.post(lambda: self.engine.options_changed(changed, fresh))
