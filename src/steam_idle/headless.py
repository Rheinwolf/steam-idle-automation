"""The program without a window (v1.5.5): ``steam-idle serve``.

Same engine as the window – scheduler, library, schedules, refund protection, price
targets, pause while playing, phone remote, AI access – but no Tk at all, so it runs
over SSH, as a service or in a container.

Everything that changes state runs on ONE thread (:meth:`Engine.run`), like in the
window: other threads only put work on ``Engine.events``. The phone remote, the AI
endpoint and the command line reach it through ``remote_server.UiThreadBridge``.

Not included: free packages and card farming. Both need the Steam *web* login that
the window captures with a browser.
"""
from __future__ import annotations

import dataclasses
import datetime as _dt
import queue
import random
import ssl
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import (__version__, account_switch, ach_extras, ai_server, autostart, beat_times, browser_link, cache_manager, cache_store, card_buy, card_farming, card_round, catalog_part,
               community_login, config as cfg,
               control, demo_check, dlc_sets, family, language_store, friend_achievements, friend_hours, friend_status, game_night, hidden_games, kept, licence, limit_watch, list_start, market_lookup, morning_desk, morning_report, net_history, note_bundle, other_device, outlets, paid_prices, pc_power, phone_push, phones, ping_history, play_detect, plans, playlists, playtime_dice, price_lookup, price_target, problems, refund_guard, relay_setup, remote_addons, remote_cloud, remote_companions, remote_details, remote_diary, remote_downloads, remote_friend_ach, remote_friends, remote_gone, remote_jotter, remote_launch, remote_level, remote_mods, remote_night, remote_paid, remote_pile, remote_players, remote_relay, remote_room, remote_saves, remote_server, remote_settings, remote_shops, remote_shots, remote_steam_check, remote_tls, remote_trophies, remote_wishes, play_history,
               safe_store, schedule, secret_box, slot_share, steam_state, version_news, wishlist)
from .cleanup import cleanup_steam_leftovers
from .debug_log import LVL_INFO, LVL_WARN, dlog_debug, dlog_info, dlog_warn, get_logger
from .eta import (EtaEstimate, FreeInflow, estimate_achievements_eta, estimate_playtime_eta, load_eta_stats,
                  save_eta_stats)
from .eta_text import phone_all, phone_text
from .i18n import Translator, steam_language
from .chat_desk import ChatDesk
from .engine_boom import BoomMixin
from .giveaway_desk import GiveawayDesk
from .game_news_desk import NewsDesk
from .release_desk import ReleaseDesk
from .freepackages import load_claimed
from .milestone_desk import MilestoneDesk
from .paid_desk import PaidDesk
from .wish_desk import WishDesk
from .save_guard_desk import GuardDesk
from .steam_check_desk import CheckDesk
from .shot_guard_desk import ShotDesk
from .room_desk import RoomDesk
from .diary_desk import DiaryDesk
from .trophies_desk import TrophyDesk
from .pile_desk import PileDesk
from .downloads_desk import DownloadsDesk
from .gone_desk import GoneDesk
from .addon_desk import AddonDesk
from .cloud_desk import CloudDesk
from .mod_desk import ModDesk
from .launch_desk import LaunchDesk
from .players_desk import PlayersDesk
from .jotter_desk import JotterDesk
from .shops_desk import ShopsDesk
from .companion_desk import CompanionDesk
from .steam_level_desk import LevelDesk
from .perfect_desk import PerfectDesk
from .real_games import open_link
from .net_desk import NetDesk
from .log_feed import LogFeed, PhoneLog, old_lines
from .library import (Game, LibraryError, apply_achievement_progress, detect_local_steam_id,
                      fetch_achievement_progress, fetch_library, find_steam_folder, own_appids, owned_packages, with_achievement_count)
from .progress import (ACH_TAB_OPEN, achievement_tab_of, build_achievement_view, build_view, ROW_CHECKED, ROW_DONE,
                       ROW_OPEN, ROW_RUNNING, ROW_WAITING)
from .rank_engine import RankMixin
from .scheduler import (MODE_ACHIEVEMENTS, MODE_IDLE, SKIP_DONE, SKIP_NO_STATS, Scheduler, SteamSlotPool,
                        at_target, game_target, is_endless_mode, note_hours, select_achievement_games, select_games)
from .steamworks import SteamworksError, find_dll
from .tripwire_desk import TripwireDesk

PLAYTIME = "playtime"
ACHIEVEMENTS = "achievements"
START_MODES = {"playtime": (PLAYTIME,), "achievements": (ACHIEVEMENTS,), "both": (PLAYTIME, ACHIEVEMENTS),
               "resume": (), "none": ()}
TICK_SECONDS = 1.0
# The library and the targets depend on these settings.
LOAD_KEYS = {"api_key", "steam_id", "steam_path", "extra_appids", "target_mode", "price_source", "price_goal",
             "price_max_hours", "price_country", "itad_key", "igdb_client_id", "igdb_client_secret",
             "family_enabled", "family_show_all", "family_playtime", "family_refresh_hours", *beat_times.DEFAULTS}
FAILED_CHECKS = 2  # so many negative answers in a row count as "Steam is gone"


@dataclasses.dataclass
class Options:
    """What only this start of the server wants; the rest comes from config.json."""
    modes: tuple[str, ...] = (PLAYTIME,)
    wait_minutes: float = 10.0        # 0 = wait for Steam forever
    check_seconds: float = 60.0       # 0 = never ask again whether Steam is still there
    status_minutes: float = 30.0      # 0 = no regular status line
    exit_when_done: bool = False
    remote: bool = True
    ai: bool = True
    browser: bool = True
    duration_hours: float = 0.0       # 0 = until stopped
    only: frozenset[int] = frozenset()
    overrides: dict = dataclasses.field(default_factory=dict)  # settings for this run, never saved


class Engine(BoomMixin, RankMixin):
    """Implements ``remote_server.RemoteBridge`` without a window."""

    def __init__(self, options: Optional[Options] = None, *, echo: Callable[[str], None] = print,
                 probe: Callable[[str], str] = steam_state.probe) -> None:
        self.options = options or Options()
        self.echo = echo
        self.probe = probe
        self.settings = cfg.load_settings()
        self._apply_overrides()
        self.t = Translator(self.settings.language)
        self.done = cfg.load_done()
        self.ach_done = cfg.load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        self.games: Optional[list[Game]] = None
        self.kept = kept.Library()        # v2.1.4: the library of the last time, only to be shown until Steam answers
        self.slot_pool = SteamSlotPool()
        self.runners: dict[str, Scheduler] = {}
        self.eta_stats = load_eta_stats(cfg.ETA_STATS_FILE)
        self.events: "queue.Queue[Callable[[], None]]" = queue.Queue()
        self.log_feed = LogFeed()
        for line in old_lines(cfg.LOG_FILE):    # v2.4.8: the end of the run before
            self.log_feed.append(get_logger().redact(line))
        self.lines = self.log_feed.lines
        self.phone_log = PhoneLog(self.log_feed, get_logger())
        # Other front ends may listen: fn("log", line) from any thread, fn("library", games),
        # fn("run", (mode, "started"|"ended")) and fn("steam", state) from the engine thread.
        self.listeners: list[Callable[[str, Any], None]] = []
        self.stop_event = threading.Event()
        self.exit_code = 0
        self.steam = steam_state.UNKNOWN
        self.loading = False
        self._seed = random.randrange(1, 2**31)
        self._rank_init()
        self._session_hours: dict[int, float] = {}  # reached by runs that ended
        self._session_unlocked: dict[int, int] = {}
        self._next_account = 0.0
        self._account = account_switch.ProfileStore(cfg.DATA_DIR).active()
        self._session_totals: dict[int, int] = {}
        self._after_load: list[Callable[[list[Game]], None]] = []
        self._anew = False                  # v3.1.6, see begin_anew
        self.stop_wait = 15.0             # seconds a game may take to end by itself
        self._want: list[str] = []        # modes to start as soon as Steam and the library are there
        self._wait_told = False           # said why that start has to wait
        self._standby: dict[str, bool] = {}     # runs that wait for new games, and said so
        self._save_told: dict[str, float] = {}  # file -> when a failed save may be told again
        self._ach_numbers: Optional[tuple[int, int]] = None     # (finished, with open achievements) of the load that just ended
        self._steam_down = False
        self._failed_checks = 0
        self._probing = False
        self._next_probe = 0.0
        self._next_refresh = 0.0
        self._next_status = 0.0
        self._next_cert = 0.0
        self._started = time.monotonic()
        self._detector = play_detect.PlayDetector()
        self._power_games = play_detect.PlayDetector()
        self._next_play_check = 0.0
        self._limit_desk = limit_watch.Desk(
            settings=lambda: self.settings, tr=lambda: self.t, pool=self.slot_pool,
            runners=lambda: [self.runners[m] for m in (PLAYTIME, ACHIEVEMENTS) if m in self.runners],
            name=self._game_name, log=self.log, desktop=lambda *note: self._emit("desktop_note", note),
            phone=self._phone_note, out=lambda title, text: self.outlets.send("limit", title, text, ""))
        self._other_watch = other_device.Watcher()
        self._other_prober = other_device.Prober(
            community=lambda sid, secure: card_farming.CommunitySession(sid, secure).open,
            memory=other_device.OwnMemory(path=lambda: cfg.DATA_DIR / other_device.OWN_FILE_NAME))
        self._family_reader = family.Reader(
            community=lambda sid, secure: card_farming.CommunitySession(sid, secure).open)
        self._family_force = False
        self._next_dlc = self._next_offers = 0.0        # v2.4.5: games that wait for a DLC, and what it costs
        self._offers_asking = False
        self._family_waits = self._family_asking = False    # v2.0.4: needs the sign-in renewed first
        self._other_next_check = 0.0
        self._other_busy = False
        self._other_blind = ""
        self._watcher = schedule.ScheduleWatcher()
        self._schedule_first = True
        self._schedule_paused: set[str] = set()
        self._next_schedule = 0.0
        self._seen_history: dict[str, int] = {}
        self._failed_games: dict[str, set[str]] = {}
        self._turned_away: set[int] = set()     # refused once although Steam was ready: one more try
        self._error_probe = False
        self._boom_init()
        self._remote: Optional[remote_server.RemoteServer] = None
        self._ai: Optional[ai_server.AiServer] = None
        self._browser: Optional[browser_link.BrowserServer] = None
        self.control: Optional[control.ControlServer] = None
        self._handing_over = False      # ends for another version that carries on
        self.phone_push = phone_push.PhonePush(
            lambda: self.settings, lambda: self.t, lambda: self.remote_status(), self._push_save, self.log,
            lambda: cfg.DATA_DIR)
        self.outlets = outlets.Outlets(lambda: self.settings, lambda: self.t, lambda: self.remote_status(), self.log)
        self.ping_history = ping_history.PingHistory(lambda: self.settings)
        self.note_bundle = note_bundle.Bundle(lambda: self.settings, lambda: cfg.DATA_DIR)
        self.version_news = version_news.VersionNews(self.note_bundle.options, lambda: cfg.DATA_DIR)
        self.friends = friend_hours.Seat(lambda: self.settings, self.rank_games, lambda: cfg.CACHE_DIR / friend_hours.DOC_FILE)
        self.friend_ach = friend_achievements.Seat(lambda: self.settings, self.friends.get, lambda: cfg.CACHE_DIR / friend_achievements.DOC_FILE,
                                                   lambda sid, appid: ach_extras.read_local_times(find_steam_folder(self.settings.steam_path), sid, appid))
        self.night = game_night.Seat(lambda: self.settings, self.friends.get,
                                     lambda ids: catalog_part.pick(self.catalog.apps, ids) if self.catalog is not None else {},
                                     lambda: self.settings.wishlist_country or wishlist.default_country())
        self.card_buy = card_buy.Seat(lambda: self.settings, self.rank_games, lambda: cfg.CACHE_DIR / card_buy.DOC_FILE)
        self.phones = phones.Phones(lambda: self.settings, self._push_save, self._renew_code)
        self.phones.on_new.append(self._phone_paired)
        self.chat = ChatDesk(
            lambda: self.settings, lambda: self.t, rows=self.phones.rows, folder=lambda: cfg.DATA_DIR, post=self.post,
            feed=lambda: self._remote.feed if self._remote is not None else None,
            changed=lambda news: self._emit("chat", news), desktop=lambda *note: self._emit("event_note", note), store=self._store)
        self.phones.on_out.append(self.chat.signed_out)
        self.phones.on_out.append(lambda gone: self.net_history.forget_phones(gone))
        self.net_history = net_history.NetHistory(
            lambda: self.settings, open_ones=lambda: self.net.open_parts(),
            read=lambda ident: self.post(lambda: self.net.mark_read(ident)))
        self.phone_relay = remote_relay.Relay(lambda: self.settings, lambda: self.t, lambda: self._remote, self.log)
        self.relay_setup = relay_setup.Setup(
            lambda: self.t, lambda got: self.post(lambda: self._push_save(remote_relay=True, **got)))
        self.tailscale_check = relay_setup.TailscaleCheck(lambda: self.t, lambda: self._remote)
        self.tripwire = TripwireDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post, running=self._tripwire_running,
            shown=lambda: {r.appid: (r.name, r.played_hours) for r in self._views(True)[0].rows},
            restart=self._tripwire_restart, catch_up=self._tripwire_catch_up,
            outages=lambda: self.net_history.history(20)["outages"], store=self._store, changed=lambda: self._emit("tripwire", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._phone_note,
            out=lambda title, text: self.outlets.send("check", title, text, ""),
            blocked=lambda: getattr(self, "account_busy", False), paused=lambda: self.net.watching)
        self.net = NetDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post, running=self._net_running,
            unlocks=self._net_unlocks, waiting=self._net_waiting, gone=self._net_gone, back=self._net_back,
            again=self._net_again, changed=lambda: self._emit("net", self.net.offline),
            desktop=lambda *note: self._emit("event_note", note), phone=self._net_phone,
            out=lambda title, text: self.outlets.send("net", title, text),
            blocked=lambda: getattr(self, "account_busy", False), history=self.net_history)
        self._net_failed: dict[str, set[str]] = {}      # could not start while Steam had no connection
        self._net_due = False                           # the line is back, Steam not yet
        self._net_done: set[int] = set()
        self._net_refused: set[int] = set()
        self._net_recheck: set[int] = set()
        steam_state.running_game = lambda: next(iter(self._own_appids()), 0)
        self.morning = morning_desk.MorningDesk(
            lambda: self.settings, lambda: self.t, measure=self._morning_now, log=self.log, busy=lambda: self.loading,
            changed=lambda: self._emit("morning", None), desktop=lambda *note: self._emit("event_note", note),
            phone=self._morning_phone, out=lambda *note: self.outlets.send("morning", *note))
        self.giveaways = GiveawayDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post,
            changed=lambda: self._emit("giveaways", None), desktop=lambda *note: self._emit("event_note", note),
            phone=self._phone_note, out=lambda *note: self.outlets.send("giveaway", *note),
            blocked=lambda: getattr(self, "account_busy", False))
        self.languages = language_store.LanguageDesk(
            lambda: self.settings, changed=lambda *news: self.post(lambda: self._language_here(*news)), log=self.log)
        self.releases = ReleaseDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post,
            changed=lambda: self._emit("releases", None), desktop=lambda *note: self._emit("event_note", note),
            phone=self._release_phone, out=lambda *note: self.outlets.send("release", *note),
            blocked=lambda: getattr(self, "account_busy", False))
        self.news = NewsDesk(
            lambda: self.settings, lambda: self.t, games=lambda: self.games or (), log=self.log, post=self.post,
            changed=lambda: self._emit("news", None), desktop=lambda *note: self._emit("event_note", note),
            phone=self._release_phone, out=lambda *note: self.outlets.send("news", *note),
            blocked=lambda: getattr(self, "account_busy", False))
        self.milestones = MilestoneDesk(
            lambda: self.settings, lambda: self.t, keeper=self.rank, games=self.rank_games, running=self.rank_playing,
            ready=lambda: bool(self.games) and not self.loading and not getattr(self, "account_busy", False),
            playing=self._power_playing, log=self.log, post=self.post, party=lambda row: self._emit("party", row),
            changed=lambda: self._emit("milestones", None), phone=self._phone_note,
            out=lambda title, text: self.outlets.send("party", title, text))
        self.perfect = PerfectDesk(
            lambda: self.settings, lambda: self.t, games=lambda: None if self.loading else self.games, ticked=lambda: self.ach_done,
            again=self.perfect_back, log=self.log, post=self.post, changed=lambda: self._emit("perfect", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("perfect", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.paid = PaidDesk(
            lambda: self.settings, lambda: self.t, games=lambda: None if self.loading else self.games, live=self.rank_games,
            log=self.log, post=self.post, changed=lambda: self._emit("paid", None), again=self._paid_again,
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("paid", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.wishes = WishDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post, changed=lambda: self._emit("wishes", None),
            found=lambda res: self._emit("wishlist", res), desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("wish", *note), blocked=lambda: getattr(self, "account_busy", False))
        self._guard_games = play_detect.PlayDetector()
        self.save_guard = GuardDesk(
            self, self._guard_playing, log=self.log, post=self.post, changed=lambda: self._emit("save_guard", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("saves", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.shot_guard = ShotDesk(
            self, self._guard_playing, log=self.log, post=self.post, changed=lambda: self._emit("shot_guard", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("shots", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.room = RoomDesk(
            self, log=self.log, post=self.post, changed=lambda: self._emit("room", None), store=lambda ids: self._store(room_never=ids),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("room", *note), blocked=lambda: getattr(self, "account_busy", False))
        self._diary_games = play_detect.PlayDetector()
        self.diary = DiaryDesk(
            self, self._diary_playing, log=self.log, post=self.post, changed=lambda: self._emit("diary", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("diary", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.trophies = TrophyDesk(
            lambda: self.settings, lambda: self.t, games=lambda: None if self.loading else self.games, ticked=lambda: self.ach_done,
            log=self.log, post=self.post, changed=lambda: self._emit("trophies", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("trophy", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.pile = PileDesk(
            self, log=self.log, post=self.post, changed=lambda: self._emit("pile", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("pile", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.downloads = DownloadsDesk(
            self, log=self.log, post=self.post, changed=lambda: self._emit("downloads", None), ours=self._own_appids, pauses=self._apply_pauses,
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("download", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.gone = GoneDesk(
            lambda: self.settings, lambda: self.t, games=lambda: self.games,
            log=self.log, post=self.post, changed=lambda: self._emit("gone", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("gone", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.addons = AddonDesk(
            lambda: self.settings, lambda: self.t, games=lambda: self.games, owned=self._on_account,
            log=self.log, post=self.post, changed=lambda: self._emit("addons", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("addon", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.players = PlayersDesk(
            lambda: self.settings, lambda: self.t, games=lambda: self.games, ours=self._own_appids,
            log=self.log, post=self.post, changed=lambda: self._emit("players", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("players", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.cloud = CloudDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post, changed=lambda: self._emit("cloud", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("cloud", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.mods = ModDesk(
            lambda: self.settings, lambda: self.t, lambda: self.games, log=self.log, post=self.post, changed=lambda: self._emit("mods", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("mods", *note), blocked=lambda: getattr(self, "account_busy", False))
        self._jotter_games = play_detect.PlayDetector()
        self.jotter = JotterDesk(
            self, self._jotter_playing, log=self.log, post=self.post, changed=lambda: self._emit("jotter", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone, blocked=lambda: getattr(self, "account_busy", False))
        self._companion_games = play_detect.PlayDetector()
        self.companions = CompanionDesk(
            self, self._companion_playing, log=self.log, post=self.post, changed=lambda: self._emit("companions", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone)
        self.shops = ShopsDesk(
            lambda: self.settings, lambda: self.t, games=lambda: self.games,
            log=self.log, post=self.post, changed=lambda: self._emit("shops", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("shops", *note), blocked=lambda: getattr(self, "account_busy", False))
        self.launch = LaunchDesk(
            self, log=self.log, post=self.post, changed=lambda: self._emit("launch", None),
            desktop=lambda *note: self._emit("event_note", note), blocked=lambda: getattr(self, "account_busy", False))
        self.level = LevelDesk(
            lambda: self.settings, lambda: self.t, self.card_buy, log=self.log, post=self.post, changed=lambda: self._emit("level", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone, out=lambda *note: self.outlets.send("level", *note),
            name=lambda appid: self.save_guard.tools.namer()(appid), blocked=lambda: getattr(self, "account_busy", False))
        self.card_buy.level = self.level        # v4.0.1: the list of missing cards says what it does for the level
        self.steam_check = CheckDesk(
            lambda: self.settings, lambda: self.t, log=self.log, post=self.post, changed=lambda: self._emit("steam_check", None),
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone, out=lambda *note: self.outlets.send("steam", *note),
            blocked=lambda: getattr(self, "account_busy", False))
        self.invisible = friend_status.InvisibleDesk(
            lambda: self.settings, lambda: self.t, book=friend_status.Book(Path(cfg.DATA_DIR) / friend_status.FILE_NAME),
            work=self._power_work, read=lambda: steam_state.persona(self.settings.steam_path), send=self._friend_status,
            account=lambda: detect_local_steam_id(find_steam_folder(self.settings.steam_path)),
            playing=self._power_playing, ready=lambda: self._ready() and not self.net.offline, log=self.log, post=self.post,
            changed=lambda view: self._emit("invisible", view), desktop=lambda *note: self._emit("event_note", note), phone=self._phone_note)
        self.power = pc_power.PowerDesk(
            lambda: self.settings, lambda: self.t, work=self._power_work, playing=self._power_playing, save=self._push_save,
            log=self.log, post=self.post, changed=lambda view: self._emit("power", view),
            desktop=lambda *note: self._emit("event_note", note), phone=self._phone_note,
            out=lambda title, text: self.outlets.send("power", title, text))

    # -- settings --------------------------------------------------------------
    def _language_here(self, code: str, reason: str) -> None:
        """A language was fetched, or could not be: from now on the log and the messages speak it."""
        self.t = Translator(self.settings.language)
        self._emit("languages", (code, reason))

    def _apply_overrides(self) -> None:
        for key, value in self.options.overrides.items():
            setattr(self.settings, key, value)
        plans.follow(self.settings, self.options.overrides, self._plan_name)     # --playlist, --hours … mean this run's blocks

    def _plan_name(self, ident: str) -> str:
        return playlists.label(self.t, self.settings, ident)

    def reload_settings(self) -> None:
        """Take over a changed config.json (``steam-idle config set``) while running."""
        fresh = cfg.load_settings()
        if playlists.has_plan(self.settings):       # another account, or somebody edited the file by hand
            plans.adopt(fresh, self._plan_name)
        lists = any(getattr(fresh, key) != getattr(self.settings, key) for key in (*playlists.KEYS, *plans.KEYS))
        for f in dataclasses.fields(fresh):  # in place: the running schedulers hold this object
            setattr(self.settings, f.name, getattr(fresh, f.name))
        self._apply_overrides()
        self._sync_secrets()
        self.log("Settings read again.")
        self._family_rules(False)
        if lists or playlists.has_plan(self.settings) and plans.waits(self.settings):
            self._playlist_changed()        # the settings may be in place already (a phone), but not the prices they ask for
        else:
            self._retarget()
        self._hidden_changed({"hidden_games"})
        self._next_schedule = 0.0
        self.languages.chosen()
        self.tripwire.options_changed()
        self.net.options_changed()
        self.giveaways.options_changed()
        self.releases.options_changed()
        self.news.options_changed()
        self.milestones.options_changed()
        self.perfect.options_changed()
        self.paid.options_changed()
        self.wishes.options_changed()
        self.save_guard.options_changed()
        self.shot_guard.options_changed()
        self.room.options_changed()
        self.diary.options_changed()
        self.trophies.options_changed()
        self.pile.options_changed()
        self.downloads.options_changed()
        self.gone.options_changed()
        self.addons.options_changed()
        self.players.options_changed()
        self.jotter.options_changed()
        self.companions.options_changed()
        self.shops.options_changed()
        self.launch.options_changed()
        self.cloud.options_changed()
        self.mods.options_changed()
        self.level.options_changed()
        self.card_buy.options_changed()
        self.steam_check.options_changed()
        self.power.options_changed()
        self.invisible.options_changed()
        self._sync_servers()
        self.phone_push.options_changed()
        self.outlets.options_changed()
        self.chat.wake()

    def _store(self, **values: Any) -> None:
        """Save single settings without writing this run's overrides into config.json."""
        disk = cfg.load_settings()
        for key, value in values.items():
            setattr(disk, key, value)
            if key not in self.options.overrides:
                setattr(self.settings, key, value)
        plans.follow(disk, values, self._plan_name)     # v3.1.7: an older phone app sets the keys of before
        plans.follow(self.settings, values, self._plan_name)
        try:
            cfg.save_settings(disk)
        except (OSError, RuntimeError) as exc:
            self._save_failed("config.json", exc)

    def _save_failed(self, file: str, exc: Exception) -> None:
        """Never silent (v3.8.5), but at most once a minute for each file."""
        get_logger().error("store", f"{file}: {exc}")
        now = time.monotonic()
        if now >= self._save_told.get(file, 0.0):
            self._save_told[file] = now + 60.0
            self.log(self.t("save_failed", file=file, error=type(exc).__name__), LVL_WARN)

    def _push_save(self, **values: Any) -> None:
        self._store(**values)
        self._sync_secrets()

    def _sync_secrets(self) -> None:
        get_logger().set_secrets([*secret_box.values_of(self.settings), *phones.secrets_in(self.settings.remote_phones)])

    # -- log ---------------------------------------------------------------------
    def log(self, message: str, level: str = LVL_INFO) -> None:
        get_logger().log(level, "server", message)
        self._show(message)

    def _show(self, message: str) -> None:
        """Any thread: one line for the console and the log view."""
        line = f"{time.strftime('%H:%M:%S')}  {get_logger().redact(message)}"
        self.log_feed.append(line)
        self.echo(line)
        self._emit("log", line)

    def _emit(self, kind: str, data: Any) -> None:
        for fn in list(self.listeners):
            try:
                fn(kind, data)
            except Exception as exc:  # noqa: BLE001 - a listener never breaks a run
                get_logger().log(LVL_WARN, "server", f"listener failed: {exc.__class__.__name__}")

    # -- life cycle ----------------------------------------------------------------
    def run(self) -> int:
        cfg.ensure_data_dir()
        cfg.set_cache_dir(self.settings.cache_dir)
        cfg.set_log_dir(self.settings.log_dir)
        cache_store.set_memory_only(self.settings.cache_storage == cache_manager.STORAGE_MEMORY)
        catalog_part.configure(self.settings)
        log = get_logger()
        self._sync_secrets()
        log.install_exception_hooks()
        log.configure(path=cfg.LOG_FILE, level=self.settings.debug_log_level, start_session=True,
                      app_version=f"{__version__} (server mode)", storage_mode=cfg.load_storage_choice()[0])
        log.set_rotation(self.settings.log_rotate_mb, self.settings.log_keep_files)
        self.log(f"Steam Idle Automation {__version__} – server mode, data folder {cfg.DATA_DIR}")
        play_history.start_for(self.settings)
        self._boom_look_back()
        self._want = list(self.options.modes)
        if self.options.status_minutes > 0:
            self._next_status = time.monotonic() + self.options.status_minutes * 60
        self._sync_servers()
        next_tick = 0.0
        try:
            while not self.stop_event.is_set():
                try:
                    self.events.get(timeout=0.2)()
                    continue  # empty the queue first
                except queue.Empty:
                    pass
                now = time.monotonic()
                if now >= next_tick:
                    next_tick = now + TICK_SECONDS
                    self._tick(now)
        finally:
            self._shutdown()
        return self.exit_code

    def post(self, fn: Callable[[], None]) -> None:
        self.events.put(fn)

    def _tripwire_running(self) -> list[int]:
        runner = self.runners.get(PLAYTIME)
        if runner is None or runner.fixed_seconds is not None:      # the Test button is no real run
            return []
        return [j.appid for j in runner.snapshot().running if j.state == "running"]

    def _tripwire_restart(self, appids: list[int]) -> int:
        runner = self.runners.get(PLAYTIME)
        return runner.restart_games(appids) if runner is not None and not self._holds(PLAYTIME) else 0

    def _tripwire_catch_up(self, minutes: dict[int, int]) -> set[int]:
        """Steam has only so many minutes of these games: count from there. Returns the games that make up for the rest."""
        before = {g.appid: g for g in self._believed(minutes)}
        done = {a for a, g in before.items() if a in self.done or at_target(g, self.run_settings)}
        self.games = games = [dataclasses.replace(g, playtime_minutes=minutes[g.appid]) if g.appid in minutes else g
                              for g in self.games or []]
        self._session_hours.update({a: m / 60 for a, m in minutes.items() if a in self._session_hours})
        for runner in self.runners.values():
            runner.correct(minutes)
        again = [g for g in games if g.appid in done and not at_target(g, self.run_settings)]
        if self.done & {g.appid for g in again}:
            self.done -= {g.appid for g in again}
            self._save_done(self.done, cfg.DONE_FILE)
        runner = self.runners.get(PLAYTIME)
        waiting: set[int] = set()
        if runner is not None:
            todo = select_games(again, self.done, self.run_settings, random_seed=self._seed).todo
            waiting = {g.appid for g in todo}
            runner.enqueue_games(todo, force_requeue=True)      # nothing that a person stopped
            waiting |= {a for a in (*(j.game.appid for j in list(runner.jobs)), *(g.appid for g in list(runner.pending))) if a in minutes}
        self._emit("library", self.games)
        return waiting

    def _believed(self, appids: Iterable[int]) -> list[Game]:
        """These games with the hours the app shows."""
        hours = {r.appid: r.played_hours for r in self._views(True)[0].rows}
        return [dataclasses.replace(g, playtime_minutes=round(hours.get(g.appid, g.playtime_hours) * 60))
                for g in self.games or [] if g.appid in set(appids)]

    def _phone_note(self, title: str, text: str) -> None:
        if self._remote is not None:
            self._remote.feed.emit("notice", title=title, text=text)
        self.phone_push.notice(title, text)

    def _release_phone(self, title: str, text: str, plain: str) -> None:
        """The own phone app reads the names from this PC; ntfy may be a foreign server."""
        if self._remote is not None:
            self._remote.feed.emit("notice", title=title, text=text)
        self.phone_push.notice(title, text if self.settings.push_names else plain)

    # -- the PC itself (v2.7.9) ------------------------------------------------------------------
    def _power_work(self) -> dict[str, str]:
        """What every function is doing, see :mod:`pc_power`; the ones that are not running are left out."""
        out = {}
        for mode in (PLAYTIME, ACHIEVEMENTS):
            runner = self.runners.get(mode)
            if runner is None:
                if mode in self._want or self._handed_over(mode):
                    out[mode] = pc_power.PAUSED         # begins as soon as Steam and the library are there
            elif runner is self.boom or runner.fixed_seconds is not None:
                out[mode] = pc_power.TEST
            elif runner._stop.is_set():
                out[mode] = pc_power.ENDING
            elif runner.is_paused:
                out[mode] = self._power_paused(mode)
            else:
                out[mode] = pc_power.STANDBY if runner.snapshot().waiting_for_games else pc_power.BUSY
        if self.boom_phase:
            out[PLAYTIME] = pc_power.TEST
        if self.save_guard.pending or self.shot_guard.pending or self.cloud.copying or self.mods.copying:     # the PC is not switched off before the savegames and screenshots are safe
            out[pc_power.SALE] = pc_power.TEST
        if loads := self.downloads.power():
            out[pc_power.LOADS] = loads
        return out

    def _friend_status(self, status: str) -> None:
        """v3.2.9, on a thread of its own: Steam's own link, like a click in the friends list."""
        open_link(friend_status.LINK.format(status), find_steam_folder(self.settings.steam_path))

    def _power_paused(self, mode: str) -> str:
        other = self._steam_down or self._detector.paused or mode in self._other_paused() or self.downloads.way.on
        return pc_power.SCHEDULE if mode in self._schedule_paused and not other else pc_power.PAUSED

    def _power_playing(self) -> bool:
        """Is a game of the person's own running? Asked anew: the pause for own games may be off."""
        return not play_detect.env_disabled() and bool(self._power_games.foreign(self.slot_pool.active_appids()))

    def _guard_playing(self) -> set[int]:
        """v3.3.4: the person's own games that run now."""
        self._guard_games.ignored = set(play_detect.DEFAULT_IGNORED) | set(self.settings.pause_ignore)
        return self._guard_games.foreign(self.slot_pool.active_appids())

    def _diary_playing(self) -> set[int]:
        """v3.4.1: the same for the diary. A game that shall not pause the idling is played all the same; the self-destruct mode plays nothing."""
        found = self._diary_games.foreign(self.slot_pool.active_appids())
        return set() if self.boom_phase else found

    def _jotter_playing(self) -> set[int]:
        """v3.5.5: the same for the notes."""
        found = self._jotter_games.foreign(self.slot_pool.active_appids())
        return set() if self.boom_phase else found

    def _companion_playing(self) -> Optional[set[int]]:
        """v3.5.8: the same for the programs; ``None`` while the program destroys itself, then nothing is started or closed."""
        found = self._companion_games.foreign(self.slot_pool.active_appids())
        return None if self.boom_phase else found

    # -- internet outage (v2.5.1) ----------------------------------------------------------------
    def _net_running(self) -> dict[int, str]:
        return {j.appid: j.name for runner in self.runners.values() if runner.fixed_seconds is None
                for j in runner.snapshot().running if j.state == "running"}

    def _net_unlocks(self) -> dict[int, tuple[str, int]]:
        return {} if self.games is None else {r.appid: (r.name, r.unlocked) for r in self._views(True)[1].rows}

    def _net_waiting(self) -> bool:
        """Does Free Packages have to wait? Only behind a window."""
        return False

    def _net_phone(self, title: str, text: str) -> None:
        if self._remote is not None:
            self._remote.feed.emit("notice", title=title, text=text)
        self.phone_push.send("net", title, text)

    def _net_gone(self) -> None:
        self._net_done, self._net_refused = set(self.ach_done), licence.refused()

    def _net_back(self) -> None:
        now = time.monotonic()
        self._net_due, self._next_probe, self._other_next_check = True, 0.0, 0.0
        self._next_refresh = min(self._next_refresh, now + 60.0)    # Steam's client signs in first
        # Without a connection Steam cannot tell a missing licence from a missing answer, and a game whose
        # achievements are not on the disk looks as if it had none. Both are asked again.
        licence.retry(licence.refused() - self._net_refused)
        doubtful = self.ach_done - self._net_done
        if doubtful:
            self._net_recheck |= doubtful
            self.ach_done -= doubtful
            self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)

    def _net_settle(self) -> None:
        """Steam is online again: what could not start without it gets another try."""
        self._net_due = False
        failed, self._net_failed = self._net_failed, {}
        recheck, self._net_recheck = self._net_recheck, set()
        count = 0
        for mode, runner in self.runners.items():
            back = [g for g in self.games or [] if g.name in failed.get(mode, ())
                    or (mode == ACHIEVEMENTS and g.appid in recheck)]
            count += len(runner.enqueue_games(back, force_requeue=True))
        if count:
            dlog_info("net", f"{count} game(s) are tried again after the outage")

    def _net_again(self, minutes: dict[int, int], unlocks: list[int]) -> bool:
        """Steam never got these minutes or achievements. ``True`` = the runs make up for them."""
        games = self.games or []
        less = {a: m for a, m in minutes.items() if m > 0}
        if less:
            self.games = games = [
                dataclasses.replace(g, playtime_minutes=max(0, g.playtime_minutes - less[g.appid]))
                if g.appid in less else g for g in games]
            for a, m in less.items():
                if a in self._session_hours:
                    self._session_hours[a] = max(0.0, self._session_hours[a] - m / 60)
            for runner in self.runners.values():
                runner.take_back(less)
            self.tripwire.taken_back(less)
            short = {g.appid for g in games if g.appid in less and g.appid in self.done
                     and game_target(g.appid, self.run_settings, g.playtime_hours) > 0 and not at_target(g, self.run_settings)}
            if short:
                self.done -= short
                self._save_done(self.done, cfg.DONE_FILE)
        pt, ach = self.runners.get(PLAYTIME), self.runners.get(ACHIEVEMENTS)
        if pt is not None and less:
            pt.enqueue_games(select_games([g for g in games if g.appid in less], self.done, self.run_settings,
                                          random_seed=self._seed).todo, force_requeue=True)
        if ach is not None and unlocks:
            self.ach_done -= set(unlocks)
            self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
            ach.enqueue_games([g for g in games if g.appid in unlocks], force_requeue=True)
        self._emit("library", self.games)
        return bool((less and pt is not None) or (unlocks and ach is not None))

    def _save_done(self, done: set[int], path: Path) -> None:
        try:
            cfg.save_done(done, path)
        except OSError as exc:
            self._save_failed(path.name, exc)

    def request_stop(self, *_args: Any) -> None:
        """Safe from a signal handler and from any thread."""
        self.stop_event.set()

    def _holds(self, _part: str) -> bool:
        """A window may keep automatic starts back for a while (v1.9.7)."""
        return False

    def by_hand(self, part: str) -> None:
        """Somebody started ``part`` themselves."""

    def _shutdown(self) -> None:
        self.log("Stopping: closing the running games cleanly …")
        self.power.rest()
        # The game stop can take some seconds; do both runs at the same time.
        threads = [threading.Thread(target=r.stop, args=(self.stop_wait,), daemon=True) for r in self.runners.values()]
        threads.append(threading.Thread(target=self.phone_push.close, kwargs={"update": self._handing_over}, daemon=True))
        threads.append(threading.Thread(target=self.outlets.close, daemon=True))
        threads.append(threading.Thread(target=self.phone_relay.close, daemon=True))
        self.phones.close()
        self.chat.close()
        self.giveaways.stop()
        self.releases.stop()
        self.news.stop()
        self.milestones.close()
        self.perfect.stop()
        self.paid.stop()
        self.wishes.stop()
        self.save_guard.close()
        self.shot_guard.close()
        self.room.stop()
        self.diary.close()
        self.trophies.stop()
        self.pile.close()
        self.downloads.close()
        self.gone.stop()
        self.addons.stop()
        self.players.close()
        self.jotter.close()
        self.companions.close()
        self.shops.stop()
        self.launch.close()
        self.cloud.close()
        self.mods.close()
        self.level.stop()
        self.card_buy.close()
        self.steam_check.stop()
        for th in threads:
            th.start()
        for th in threads:
            th.join(timeout=self.stop_wait + 15)
        self._boom_close()
        self.invisible.close(update=self._handing_over)
        for server in (self._remote, self._ai, self._browser):
            if server is not None:
                server.stop()
        try:
            save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
        except OSError:
            pass
        play_history.stop()
        self.log("Stopped.")
        get_logger().end_session("clean shutdown")

    # -- every second ------------------------------------------------------------------
    def _tick(self, now: float) -> None:
        if self.boom_phase:             # v2.6.6: nothing else matters now, but the phone must still reach us
            self._boom_tick(now)
            for desk in (self.phone_push, self.outlets, self.chat, self.phone_relay):
                desk.tick(now)
            self.phones.tick()
            self.power.tick(now)
            self.invisible.tick(now)
            return
        if self._boom_reload and now >= self._boom_reload and not self.loading:
            self._boom_reload = 0.0
            self._load_library(None, silent=True)
        self._check_steam(now)
        self._check_account(now)
        self._reap()
        self._note_standby()
        self._check_errors(now)
        self.net.tick(now)
        self.tripwire.tick(now)
        self._check_schedule(now)
        self._limit_desk.tick(now, self._own_appids(), bool(self.runners))
        self._check_own_play(now)
        self._check_other_device(now)
        self.phone_push.tick(now)
        self.outlets.tick(now)
        self.phones.tick()
        self.chat.tick(now)
        self.phone_relay.tick(now)
        self._rank_tick(now)
        self.milestones.tick(now)
        self.morning.tick(now)
        if not self.net.offline:
            self.languages.tick(now)
        if not self.net.offline and not self._holds("events"):
            self.giveaways.tick(now)
            self.releases.tick(now)
            self.perfect.tick(now)
            self.paid.tick(now)
            self.news.tick(now)
        if not self.net.offline and not self._holds("scans"):
            self.wishes.tick(now)
            self.level.tick(now)
            self.steam_check.tick(now)
            self.trophies.tick(now)
            self.gone.tick(now)
            self.addons.tick(now)
            self.players.tick(now)
            self.cloud.tick(now)
            self.mods.tick(now)
        self.card_buy.tick(self._cards_block())
        self.save_guard.tick(now)
        self.shot_guard.tick(now)
        self.room.tick(now)
        self.diary.tick(now)
        self.jotter.tick(now)
        self.companions.tick(now)
        if not self._holds("scans"):
            self.shops.tick(now)            # only files of this computer, so also without internet
        self.pile.tick(now)
        self.downloads.tick(now)
        self.launch.tick(now)
        self.power.tick(now)
        self.invisible.tick(now)
        reachable = not self.net.offline or not self.settings.api_key.strip()      # without a key all is on the disk
        if self._want and self._ready() and not self.loading and reachable:
            self._start_wanted()
        if self._family_waits and not self.loading:
            self._family_catch_up()
        if now >= self._next_dlc:
            self._next_dlc = now + 10.0
            self._dlc_back()
            self.dlc_offers()
        minutes = self.settings.auto_refresh_minutes
        if self.runners and minutes > 0 and now >= self._next_refresh and not self.loading and not self._steam_down \
                and not self.net.offline:
            self._next_refresh = now + minutes * 60
            self._load_library(None, silent=True)
        if self._next_status and now >= self._next_status:
            self._next_status = now + self.options.status_minutes * 60
            self.log(self.status_line())
        if self._remote is not None and now >= self._next_cert:
            self._next_cert = now + 600
            info = self._certificate(False)
            if info is not None and info.renewed:
                self._remote.reload_tls(info)
        hours = self.options.duration_hours
        if hours > 0 and now - self._started >= hours * 3600:
            self.log(f"The chosen running time of {hours:g} h is over.")
            self.request_stop()
        elif self.options.exit_when_done and not self._want and not self.loading and self._all_done() \
                and not self.power.due:
            self.log("Everything is done.")
            self.request_stop()

    def _cards_block(self) -> str:
        """v3.9.8: why the prices of the missing cards may not be read right now, "" = they may."""
        return card_round.HELD if self._holds("scans") else card_round.OFFLINE if self.net.offline else card_round.BUSY if self._market_busy() else ""

    def _market_busy(self) -> bool:
        """Somebody else asks Steam's market. Only the program with a window reads more of it."""
        return False

    def _check_account(self, now: float) -> None:
        """v1.5.9: a window switched the Steam account. Stop, then load that account's lists.
        Nothing starts by itself: the person at the window decides what happens on that account."""
        if now < self._next_account:
            return
        self._next_account = now + 10
        store = account_switch.ProfileStore(cfg.DATA_DIR)
        if store.busy():
            return
        active = store.active()
        if active == self._account or self.loading:
            return
        if self.runners:
            for mode in list(self.runners):
                self._stop_mode(mode)
            return
        self._account, self._want = active, []
        for path in (cfg.CONFIG_FILE, cfg.DONE_FILE, cfg.ACHIEVEMENTS_DONE_FILE):
            safe_store.forget(path)
        self.reload_settings()
        self.done, self.ach_done = cfg.load_done(), cfg.load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        plans.other_account(self.done)
        self.games, self.kept = None, kept.Library()
        family.set_current(family.UNKNOWN, None)
        self._session_hours, self._session_unlocked, self._session_totals = {}, {}, {}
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
        self.log(self.t("acc_external", name=active))
        self._load_library(None, silent=True)

    def _all_done(self) -> bool:
        return all(r.snapshot().waiting_for_games for r in self.runners.values())

    def _ready(self) -> bool:
        return self.steam in steam_state.READY and not self._steam_down

    # -- Steam -----------------------------------------------------------------------------
    def _check_steam(self, now: float) -> None:
        if self._probing or now < self._next_probe:
            return
        waiting = not self._ready()
        if not waiting and self.options.check_seconds <= 0 and not self._net_due:
            return
        self._probing = True
        path = self.settings.steam_path

        def work() -> None:
            state = self.probe(path)
            self.post(lambda: self._steam_answer(state))

        threading.Thread(target=work, daemon=True).start()

    def _steam_answer(self, state: str) -> None:
        self._probing = False
        now = time.monotonic()
        before, was_ready = self.steam, self._ready()
        self.steam = state
        if state != before:
            self._emit("steam", state)
        if state in steam_state.READY:
            self._failed_checks = 0
            self._next_probe = now + max(5.0, self.options.check_seconds)
            if not was_ready:
                self.log(steam_state.TEXTS[state] + ".")
                if self._steam_down:
                    self._steam_down = False
                    self._apply_pauses()
            if state == steam_state.OFFLINE and before == steam_state.OK and not self.net.offline:
                self.net.check()        # usually the first sign of an outage
            elif state == steam_state.OFFLINE and self._net_due:
                self._next_probe = now + 10.0
            elif state == steam_state.OK and (self._net_due or self._net_failed) and not self.net.offline:
                self._net_settle()
            return
        self._next_probe = now + 5.0
        if self.runners and not self._steam_down:
            self._failed_checks += 1
            if self._failed_checks < FAILED_CHECKS:
                self.steam = before
                return
            self._steam_down = True
            problems.note(problems.STEAM)
            self.log(steam_state.TEXTS[state] + ". The run waits and carries on when Steam is back.", LVL_WARN)
            self._apply_pauses()
        elif before != state:
            self.log(steam_state.TEXTS[state] + " – waiting.", LVL_WARN)
        limit = self.options.wait_minutes
        if not self.runners and self._want and limit > 0 and now - self._started >= limit * 60:
            self.log(f"Steam was not ready within {limit:g} minutes. Giving up.", LVL_WARN)
            self.exit_code = 4
            self.request_stop()

    def _check_errors(self, now: float) -> None:
        """Games that fail because Steam restarts go back into the queue instead of being lost."""
        for mode, runner in self.runners.items():
            history = runner.snapshot().history
            fresh = history[self._seen_history.get(mode, 0):]
            self._seen_history[mode] = len(history)
            self._failed_games.setdefault(mode, set()).update(n for n, state, _detail in fresh if state == "error")
        if self._error_probe or not any(self._failed_games.values()):
            return
        if self._steam_down:
            self._requeue_failed(steam_state.NOT_RUNNING)
            return
        # Asking Steam takes up to half a minute: on its own thread, or the window waits for its numbers.
        self._error_probe = True
        path = self.settings.steam_path

        def work() -> None:
            try:
                state = self.probe(path)
            except Exception as exc:  # noqa: BLE001 - no answer: the games stay failed, the next error asks again
                dlog_warn("steam", f"check after an error failed: {exc.__class__.__name__}")
                state = steam_state.OFFLINE      # counts as ready, but proves nothing about a game
            self.post(lambda: self._requeue_failed(state))

        threading.Thread(target=work, name="steam-check", daemon=True).start()

    def _requeue_failed(self, state: str) -> None:
        self._error_probe = False
        everything, self._failed_games = self._failed_games, {}
        for mode, failed in everything.items():
            runner = self.runners.get(mode)
            if runner is None or not failed:
                continue
            if state in steam_state.READY:
                if state == steam_state.OK:
                    self._sort_out_refused(runner)
                else:       # v2.5.1: without a connection some games cannot start; they get their turn later
                    self._net_failed.setdefault(mode, set()).update(failed)
                    runner.turned_away.clear()
                continue
            runner.turned_away.clear()          # Steam was gone: that says nothing about the game
            back = [g for g in self.games or [] if g.name in failed]
            runner.pause()
            runner.enqueue_games(back, force_requeue=True, front=True)
            if not self._steam_down:
                problems.note(problems.STEAM)
            self._steam_down = True
            self.steam = steam_state.NOT_RUNNING
            self._next_probe = time.monotonic() + 5.0
            self.log(f"Steam is gone: {len(back)} game(s) are back in the queue. Waiting for Steam.", LVL_WARN)
            self._apply_pauses()

    def _sort_out_refused(self, runner: Scheduler) -> None:
        """Steam is online and still did not let these games connect (v2.3.6).

        The worker asks for a second opinion itself, but its own answer can be wrong: on a real PC three games
        without a licence stayed plain errors for hours while every other game connected. So the program asks,
        too. Each game gets one more try at the end of the queue; refused twice, it is left out (licence.py).
        """
        away, runner.turned_away = runner.turned_away, {}
        again = [g for a, g in away.items() if a not in self._turned_away]
        refused = [g for a, g in away.items() if a in self._turned_away and licence.note_refused(g)]
        self._turned_away.difference_update(away)
        self._turned_away.update(g.appid for g in again)
        if again:
            dlog_info("steam", f"refused although Steam is ready, one more try: {[g.appid for g in again]}")
            runner.enqueue_games(again, force_requeue=True)
        if refused:
            self.log(licence.status_line(self.t, refused))

    def _library_file(self) -> Optional[str]:
        try:
            return str(find_dll(steam_path=self.settings.steam_path, mode=self.settings.steam_library))
        except SteamworksError as exc:
            self.log(f"{self.t('dll_missing')} {exc}", LVL_WARN)
            return None

    # -- library -------------------------------------------------------------------------------
    def _load_library(self, then: Optional[Callable[[list[Game]], None]], *, silent: bool = False,
                      achievements: Optional[bool] = None) -> None:
        if then is not None:
            self._after_load.append(then)
        if self.loading:
            return
        self.loading = True
        if not silent:
            self.log(self.t("loading"))
        s = dataclasses.replace(self.settings)
        with_ach = ACHIEVEMENTS in self.runners or ACHIEVEMENTS in self._want if achievements is None else achievements

        borrowed = family.library_hook(s, cfg.CACHE_DIR, self._family_reader, self._family_force,
                                       lambda: setattr(self, "_family_waits", True))
        self._family_force = False

        def work() -> None:
            try:
                games = fetch_library(s.api_key, s.steam_id, s.steam_path, s.extra_appids, log=self._show,
                                      family=borrowed)
                if with_ach:
                    ids = [g.appid for g in games if g.has_stats]
                    found = fetch_achievement_progress(s.api_key, s.steam_id, ids, steam_path=s.steam_path,
                                                       log=self._show) if ids else {}
                    numbers = [(got, total) for got, total in found.values() if total > 0]
                    finished = sum(1 for got, total in numbers if got >= total)
                    self._ach_numbers = (finished, len(numbers) - finished) if numbers else None
                    games = apply_achievement_progress(games, found) if found else games
                self.paid.learn(games, s)           # v3.3.0: before anybody asks for a price or for the refund protection
                planned = playlists.has_plan(s)
                # with a plan every block has a goal of its own, so the one of the settings counts for nothing
                targets = self._prices(games, dataclasses.replace(s, target_mode="hours") if planned else s)
                ready = self._plan_needs(games, s) if planned else None
                paid = self._paid_games(games, s) if not planned and playlists.needs_prices(s) else None
            except LibraryError as exc:
                text = str(exc)
                self.post(lambda: self._load_failed(text))
            except Exception as exc:  # noqa: BLE001 - a server must survive a bad answer
                text = f"The library could not be loaded: {exc.__class__.__name__}"
                self.post(lambda: self._load_failed(text))
            else:
                self.post(lambda: answer(games, targets, paid, ready))
                kept.save_library(s, games)

        def answer(games: list[Game], targets: Optional[dict], paid: Optional[tuple], ready: Optional[Callable[[], None]]) -> None:
            if ready is not None:
                plans.learn(games)
                ready()
            if paid is not None:
                playlists.set_paid(paid[0])
                playlists.set_groups(paid[1])
            if all(getattr(s, k) == getattr(self.settings, k) for k in LOAD_KEYS) \
                    and not plans.waits(self.settings) \
                    and (paid is not None or not playlists.needs_prices(self.settings) or playlists.has_plan(self.settings)):
                self._loaded(games, targets, silent)
                return
            self.loading = False   # v1.7.0: changed meanwhile, so these targets are no longer the wanted ones
            self._load_library(None, silent=True, achievements=with_ach or None)

        threading.Thread(target=work, daemon=True).start()

    def _prices(self, games: list[Game], s: cfg.Settings) -> Optional[dict]:
        if beat_times.is_beat(s.target_mode):
            result = beat_times.refresh([g.appid for g in games], cfg.CACHE_DIR, cfg.DATA_DIR, s, log=self._show)
            self._show(beat_times.status(self.t, result))
            return dict(result.targets)
        if not price_target.uses_prices(s.target_mode):
            return None
        own = price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME)
        ids = [g.appid for g in games if g.kind not in ("free", "family")]
        store = price_target.refresh_prices(ids, cfg.CACHE_DIR, source=s.price_source, country=s.price_country,
                                            itad_key=s.itad_key, log=self._show, max_age=price_target.CACHE_MAX_AGE)
        targets: dict = dict(price_target.compute_targets(ids, store, own, s.price_source, s.price_goal,
                                                          s.price_max_hours))
        targets.update({g.appid: None for g in games if g.kind in ("free", "family")})
        text = self.t("price_loaded", priced=sum(1 for v in targets.values() if v), total=len(targets), own=len(own))
        if s.price_source == price_target.SOURCE_LOWEST and not s.itad_key.strip():
            text += " " + self.t("price_no_itad_key")
        self._show(text)
        return targets

    def _plan_needs(self, games: list[Game], s: cfg.Settings) -> Callable[[], None]:
        """v3.1.7: the prices and playthrough times the blocks of the plan ask for."""
        times = beat_times.load_cache(cfg.CACHE_DIR / beat_times.CACHE_FILE_NAME)
        playtime_dice.learn_beat({a: e.main or e.extra or 0.0 for a, e in times.items()})

        def prices(source: str) -> dict:
            ids = [g.appid for g in games if g.kind not in ("free", "family")]
            return price_target.refresh_prices(ids, cfg.CACHE_DIR, source=source, country=s.price_country, itad_key=s.itad_key,
                                               log=self._show, max_age=price_target.CACHE_MAX_AGE)

        def beat() -> tuple[dict, dict]:
            result = beat_times.refresh([g.appid for g in games], cfg.CACHE_DIR, cfg.DATA_DIR, s, log=self._show)
            self._show(beat_times.status(self.t, result))
            return result.times, result.own

        return plans.compute(s, games, prices, lambda: price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME), beat)

    def _paid_games(self, games: list[Game], s: cfg.Settings) -> tuple[frozenset[int], dict[int, str]]:
        """v2.0.8: the games that cost money, for "paid games only" (asks Steam for missing prices).
        v3.0.3: also the side of every game, for free and paid games one after the other."""
        own = price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME)
        ids = [g.appid for g in games if g.kind not in ("free", "family")]
        store = price_target.refresh_prices(ids, cfg.CACHE_DIR, source=s.price_source, country=s.price_country,
                                            itad_key=s.itad_key, log=self._show, max_age=price_target.CACHE_MAX_AGE)
        return (playlists.paid_ids(games, store, own, playlists.normalize_paid(s.playlist_paid)["unsold"]),
                playlists.group_all(games, store, own, playlists.normalize_split(s.playlist_split)))

    @property
    def done(self) -> set[int]:
        """The games that are through (done.json). The plan reads the same set."""
        return self._done

    @done.setter
    def done(self, games: set[int]) -> None:
        self._done = games
        plans.use_done(games)

    def roll_again(self) -> None:
        """v3.1.7: new random hours for every game, also for a run that is on."""
        plans.roll_again()
        self.log(self.t("plan_rolled"))
        self._playlist_changed()

    @property
    def run_settings(self) -> Any:
        """The settings as the Playtime run reads them: with the chosen playlist laid over them.

        ``--only`` on the command line names its games itself, so no playlist joins in."""
        if self.boom is not None:
            return self.boom.settings
        return self.settings if self.options.only else playlists.view(self.settings)

    def _playlist_changed(self, loaded: bool = False) -> None:
        """Another playlist was chosen or one was changed: the running games follow at once. ``loaded``: with fresh prices."""
        def go(_games: Optional[list[Game]] = None) -> None:
            self._retarget()
            runner = self.runners.get(PLAYTIME)
            if runner is None or runner.fixed_seconds is not None or runner._stop.is_set():
                return
            if not playlists.chosen(self.settings):
                self.log(self.t("pl_back"))
            else:
                snap = runner.snapshot()
                self.log(playlists.start_text(self.t, self.settings, len(snap.running) + len(snap.pending),
                                              slot_share.playtime_slots(self.run_settings)))

        missing = plans.waits(self.settings) if playlists.has_plan(self.settings) else playlists.needs_prices(self.settings)
        if missing and self.games is not None and not loaded:
            self._load_library(go, silent=True)
        else:
            go()

    def _load_failed(self, text: str) -> None:
        def loud() -> None:
            problems.note(problems.LIBRARY)
            self.log(text, LVL_WARN)

        self.loading = False
        self.net.explain(loud, lambda: self.log(self.t("net_log_later")))
        self._after_load.clear()
        self._next_probe = max(self._next_probe, time.monotonic() + 30.0)
        if self._want:  # try again later instead of giving up
            self.steam = steam_state.UNKNOWN

    def _loaded(self, fresh: list[Game], targets: Optional[dict], silent: bool) -> None:
        self.loading = False
        self.games, self.kept = self._merge(fresh), kept.Library()
        self._refund_guard(self.games, not silent)
        if targets is None:
            price_target.clear()
        else:
            price_target.set_targets(targets, active=True)
        if not silent:
            counts = {k: sum(1 for g in self.games if g.kind == k) for k in ("game", "free", "app", "tool", "demo", "extra")}
            self.log(self.t("loaded_detail", count=len(self.games), **counts))
            if self._ach_numbers is not None:
                finished, still = self._ach_numbers
                self.log(self.t("ach_progress_loaded", done=finished, open=still, total=finished + still))
        self._ach_numbers = None
        self._family_rules(not silent)
        self._feed(self.games)
        self._emit("library", self.games)
        callbacks, self._after_load = self._after_load, []
        for cb in callbacks:
            cb(self.games)
        playtime_dice.dice().save()             # games that were rolled for the first time

    def _merge(self, fresh: list[Game]) -> list[Game]:
        """Steam's fresh numbers never fall behind what was idled here (Steam reports late)."""
        old = {g.appid: g for g in self.games or []}
        reached, unlocked, totals = self._session_hours, self._session_unlocked, self._session_totals
        self._session_hours, self._session_unlocked, self._session_totals = {}, {}, {}
        for mode in (PLAYTIME, ACHIEVEMENTS):
            if mode in self.runners:
                hours, counts = self.runners[mode].flush_completed_deltas()
                note_hours(reached, hours)
                note_hours(unlocked, counts)
        if ACHIEVEMENTS in self.runners:
            totals.update(self.runners[ACHIEVEMENTS].snapshot().known_totals)
        out = []
        for g in fresh:
            was = old.get(g.appid)
            total = g.achievements_total
            if total is None:
                total = totals.get(g.appid, was.achievements_total if was else None)
            minutes, count = g.playtime_minutes, g.achievements_unlocked
            if was is not None:
                minutes = max(minutes, was.playtime_minutes, round(reached.get(g.appid, 0.0) * 60))
                count = max(count, was.achievements_unlocked, unlocked.get(g.appid, 0))
            if total is not None and total >= 0:
                count = min(count, total)
            out.append(dataclasses.replace(
                g, playtime_minutes=minutes, achievements_unlocked=count, achievements_total=total,
                has_stats=g.has_stats or bool(total),
                achievements_protected=g.achievements_protected or (was.achievements_protected if was else 0)))
        return out

    def achievements_read(self, appid: int, unlocked: int, total: int) -> None:
        """Steam's client just told the exact numbers of one game. They count even when they are
        lower: achievements can be locked again (v2.1.8)."""
        self._session_unlocked.pop(appid, None)
        for runner in self.runners.values():
            runner.forget_unlocked(appid)
        if self.games is not None:
            self.games = with_achievement_count(self.games, appid, unlocked, total)
        self.perfect.own_doing(appid, unlocked, total)

    def _paid_again(self) -> None:
        """v3.3.0: other prices are known, so every game needs other hours."""
        self._load_library(lambda _games: self._retarget(), silent=True)

    def perfect_back(self, found: dict[int, tuple[int, int]]) -> None:
        """v3.2.0: these games were at 100 % and have open achievements again. Once ticked off, the achievements
        mode would never look at them again."""
        for appid, (unlocked, total) in found.items():
            self.games = with_achievement_count(self.games or [], appid, unlocked, total) if self.games is not None else None
        if not self.ach_done.isdisjoint(found):
            self.ach_done.difference_update(found)
            self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
        runner = self.runners.get(ACHIEVEMENTS)
        if runner is not None and self.games is not None:
            back = [g for g in self._wanted_games(self.games) if g.appid in found]
            added = runner.enqueue_games(select_achievement_games(back, self.ach_done, self.settings, random_seed=self._seed).todo,
                                         sort_order=self.settings.achievements_order, random_seed=self._seed, force_requeue=True)
            if added:
                self.log(self.t("auto_refresh_enqueued_ach", count=len(added)))
        self._emit("library", self.games)

    def _refund_guard(self, games: list[Game], announce: bool) -> None:
        path = Path(cfg.DATA_DIR) / refund_guard.FIRST_SEEN_FILE_NAME
        try:
            first, changed = refund_guard.update_first_seen(refund_guard.load_first_seen(path),
                                                            (g.appid for g in games))
            if changed:
                refund_guard.save_first_seen(path, first)
        except OSError as exc:
            self.log(f"first_seen.json: {exc.__class__.__name__}", LVL_WARN)
            first = {}
        s = self.settings
        held = refund_guard.compute_held(games, paid_prices.first_days(first), days=s.refund_guard_days,
                                         hours=s.refund_guard_hours) if s.refund_guard else {}
        refund_guard.set_held(held)
        if held and announce:
            names = sorted(g.name for g in games if g.appid in held)
            self.log(self.t("refund_held", count=len(held), days=s.refund_guard_days, hours=f"{s.refund_guard_hours:g}",
                            names=", ".join(names[:5]) + (" …" if len(names) > 5 else "")))

    def _family_rules(self, announce: bool) -> None:
        """v1.6.9: decide which borrowed games stay out of the runs; running ones leave them, too."""
        games = self.games or []
        family.update_held(games, self.settings)
        for runner in self.runners.values():
            count = runner.drop_held()
            if count:
                self.log(self.t("fam_log_left", count=count))
        if announce:
            for text in (family.status_line(self.t, games), licence.status_line(self.t, games), demo_check.status_line(self.t, games)):
                if text:
                    self.log(text)

    def reload_family(self) -> None:
        """Ask Steam for the family again, however fresh the saved answer is."""
        self._family_force = True
        self._load_library(lambda _games: self._retarget(), silent=False)

    def _dlc_back(self) -> None:
        """v2.4.5: games that waited for a DLC long enough, or got it meanwhile, join the run again."""
        if not self.games or self.loading:
            return
        due = set(dlc_sets.take_due())
        names = sorted((g.name for g in self.games if g.appid in due), key=str.lower)
        if names:
            self.log(self.t("dlcs_log_back", names=", ".join(names[:5]) + (" …" if len(names) > 5 else "")))
            self._feed(self.games)

    def dlc_offers(self, force: bool = False, then: Optional[Callable[[int], None]] = None) -> bool:
        """Ask the store what the missing DLCs cost. ``then`` learns how many answers came."""
        now = time.monotonic()
        if self._offers_asking or (now < self._next_offers and not force):
            return False
        wanted = dlc_sets.prices_due(force=force)
        if not wanted:
            return False
        self._offers_asking, self._next_offers = True, now + 600.0      # after a failure not again at once
        country, language = self.settings.price_country, steam_language(self.t.language)

        def work() -> None:
            try:
                found = dlc_sets.fetch_offers(wanted, country, language)
            except Exception as exc:  # noqa: BLE001 - a price is never worth a crash
                dlog_warn("lib", f"DLC prices: {exc.__class__.__name__}")
                found = {}
            dlc_sets.set_offers(found)

            def done() -> None:
                self._offers_asking = False
                if len(found) == len(wanted):
                    self._next_offers = 0.0
                if then is not None:
                    then(len(found))

            self.post(done)

        threading.Thread(target=work, daemon=True).start()
        return True

    def _family_catch_up(self) -> None:
        """The library did not wait for the invisible browser that renews the sign-in: do that now."""
        if self._family_asking:
            return
        self._family_waits, self._family_asking = False, True
        login = self.settings.free_steam_login_secure

        def work() -> None:
            try:
                fresh = community_login.secure_for(login) != login
            except Exception as exc:  # noqa: BLE001 - then the last known family stays
                dlog_warn("lib", f"family sign-in: {exc.__class__.__name__}")
                fresh = False
            self.post(lambda: done(fresh))

        def done(fresh: bool) -> None:
            self._family_asking = False
            if fresh and self.settings.free_steam_login_secure == login:
                self._family_force = True
                self._load_library(lambda _games: self._retarget(), silent=True)

        threading.Thread(target=work, name="family-login", daemon=True).start()

    def _wanted_games(self, games: list[Game]) -> list[Game]:
        return [g for g in games if g.appid in self.options.only] if self.options.only else games

    def _feed(self, games: list[Game]) -> None:
        by_id = {g.appid: g for g in games}
        pt, ach = self.runners.get(PLAYTIME), self.runners.get(ACHIEVEMENTS)
        if pt is not None:
            added = pt.enqueue_games(select_games(self._wanted_games(games), self.done, self.run_settings,
                                                  random_seed=self._seed).todo)
            pt.refresh_playtime_queue(by_id)
            if added:
                self.log(self.t("auto_refresh_enqueued_playtime", count=len(added)))
        if ach is not None:
            order = self.settings.achievements_order
            added = ach.enqueue_games(select_achievement_games(self._wanted_games(games), self.ach_done, self.settings,
                                                               random_seed=self._seed).todo,
                                      sort_order=order, random_seed=self._seed)
            ach.reorder_pending(order, random_seed=self._seed, games_by_id=by_id)
            if added:
                self.log(self.t("auto_refresh_enqueued_ach", count=len(added)))

    def _retarget(self) -> None:
        if PLAYTIME not in self.runners:
            self._anew = False
        elif self.games:
            fresh = self._anew
            if not playlists.waits_for_prices(self.run_settings):       # else it comes back here with the prices
                self._anew = False
            restarted, waiting = self.runners[PLAYTIME].retarget(self._wanted_games(self.games), fresh)
            if restarted:
                self.log(self.t("save_done" if fresh else "retarget_done", restarted=restarted, waiting=waiting))

    def begin_anew(self) -> None:
        """v3.1.6: settings were saved with the button, so the next :meth:`_retarget` stops all games and begins again."""
        self._anew = self.settings.run_save_restart == "all" and self.playtime_running()

    # -- runs ----------------------------------------------------------------------------------
    def _handed_over(self, _mode: str) -> int:
        """Games that run already because another program left them behind (only behind a window)."""
        return 0

    def _start_wanted(self) -> None:
        def go(games: list[Game]) -> None:
            modes, self._want, self._wait_told = self._want, [], False
            for mode in modes:
                self._start(mode, games)

        self._load_library(go)
        self._say_wait()

    def _say_wait(self) -> None:
        """v3.8.5: the start of the playtime run waits for prices or playthrough times, so say that, once."""
        missing = plans.missing(self.settings) if self.loading and PLAYTIME in self._want else ""
        if missing and not self._wait_told:
            self._wait_told = True
            self.log(self.t("start_waits_for_beat" if missing == "beat" else "start_waits_for_prices"))

    def _start(self, mode: str, games: list[Game]) -> None:
        if mode in self.runners or self.boom_phase:
            return
        library = self._library_file()
        if library is None:
            self.exit_code = 4
            if self.options.exit_when_done:
                self.request_stop()
            return
        s, t, watch = self.settings, self.t, bool(self.settings.watch_for_new_games)
        pool = self._wanted_games(games)
        if mode == PLAYTIME:
            s = self.run_settings
            plans.begin()
            sel = select_games(pool, self.done, s, random_seed=self._seed)
            playtime_dice.dice().save()
            if not sel.todo and not watch and not self._handed_over(mode):
                self.log(t("nothing") if not playlists.chosen(self.settings)
                         else t("pl_nothing", name=playlists.label(t, self.settings)))
                return
            if not sel.todo:
                self.log(t("standby_started_playtime"))
                self._standby[mode] = True
            elif playlists.chosen(self.settings):
                self.log(playlists.start_text(t, s, len(sel.todo), slot_share.playtime_slots(s)))
            elif is_endless_mode(s):
                self.log(t("started_endless", todo=len(sel.todo), parallel=slot_share.playtime_slots(s)))
            elif s.skip_above_hours > 0:
                key = "started_target_unlimited" if s.hours_per_game <= 0 else "started_target"
                self.log(t(key, todo=len(sel.todo), parallel=slot_share.playtime_slots(s), target=f"{s.skip_above_hours:g}"))
            else:
                self.log(t("started", todo=len(sel.todo), parallel=slot_share.playtime_slots(s), hours=f"{s.hours_per_game:g}"))
            extra: dict = {"allow_achievements": False, "mode": MODE_IDLE}
            done = self.done
        else:
            sel = select_achievement_games(pool, self.ach_done, s, random_seed=self._seed)
            if not sel.todo and not watch and not self._handed_over(mode):
                self.log(t("ach_nothing"))
                return
            if sel.todo:
                self.log(t("ach_started", todo=len(sel.todo), parallel=s.achievements_max_parallel,
                           no_stats=len(sel.skipped[SKIP_NO_STATS]), done=len(sel.skipped[SKIP_DONE])))
            else:
                self.log(t("standby_started_ach"))
                self._standby[mode] = True
            extra = {"mode": MODE_ACHIEVEMENTS, "done_file": cfg.ACHIEVEMENTS_DONE_FILE}
            done = self.ach_done
        self._run(mode, Scheduler(sel.todo, s, done, log=self._show, on_change=lambda *_a: None, dll=library,
                                  on_cleanup=self._cleanup(), slot_pool=self.slot_pool,
                                  on_job_done=self._job_done, watch_mode=watch, **extra))

    def _run(self, mode: str, runner: Scheduler) -> None:
        runner.playtime_seed = self._seed
        runner.hold = lambda: self.invisible.hold(mode)
        self.runners[mode] = runner
        self._seen_history[mode] = 0
        self._next_refresh = time.monotonic() + max(1, self.settings.auto_refresh_minutes) * 60
        autostart.mark_running(mode)
        self._apply_pauses()   # started outside a schedule window: begins paused
        runner.start()
        self._emit("run", (mode, "started"))

    def _stop_mode(self, mode: str, forget: bool = True) -> None:
        """``forget`` False: the self-destruct mode takes the place, the next autostart may still carry on with it."""
        self._want, self._wait_told = [m for m in self._want if m != mode], False
        if forget:
            autostart.mark_stopped(mode)
            if self.boom_phase and mode == PLAYTIME:
                self.log(self.t("boom_msg_stopping"))
                self.boom_stop("stopped")
                return
        runner = self.runners.get(mode)
        if runner is not None:
            self.log(self.t("stopping_playtime" if mode == PLAYTIME else "stopping_ach"))
            threading.Thread(target=runner.stop, daemon=True).start()

    def _note_standby(self) -> None:
        """v3.8.5: a run that has done everything and now waits for new games says so, once."""
        for mode, runner in self.runners.items():
            waiting = runner is not self.boom and runner.is_waiting_for_games
            if waiting and not self._standby.get(mode):
                self.log(self.t("standby_entered_playtime" if mode == PLAYTIME else "standby_entered_ach"))
            self._standby[mode] = waiting

    def _reap(self) -> None:
        for mode, runner in list(self.runners.items()):
            if runner.is_alive() or runner.jobs:
                continue
            del self.runners[mode]
            self._standby.pop(mode, None)
            self._emit("run", (mode, "ended"))
            if runner is self.boom:
                self._boom_over(runner)
                continue
            stopped = runner._stop.is_set()
            if stopped:
                self.power.stopped(mode)
            snap = runner.snapshot()
            note_hours(self._session_hours, snap.completed)
            note_hours(self._session_unlocked, snap.completed_unlocked)
            if mode == PLAYTIME:
                self.log(self.t("stopped_playtime" if stopped else "finished_playtime"))
            else:
                self.log(self.t("ach_summary", count=runner.unlocked))
                self._session_totals.update(snap.known_totals)
                self.log(self.t("stopped_ach" if stopped else "finished_ach"))

    def _cleanup(self) -> Optional[Callable[[set[int]], None]]:
        if not self.settings.cleanup_steam_leftovers:
            return None
        path = self.settings.steam_path

        def clean(appids: set[int]) -> None:
            steam = find_steam_folder(path)
            res = cleanup_steam_leftovers(steam, appids=appids) if steam is not None else None
            if res is not None and res.total > 0:
                self._show(self.t("cleanup_auto_log", shader=res.shadercache_removed, reg=res.registry_removed))

        return clean

    def _job_done(self, _appid: int, mode: str, planned: float, actual: float, unlocked: int) -> None:
        def apply() -> None:
            if mode == MODE_ACHIEVEMENTS:
                self.eta_stats.record_achievement_game(actual, unlocked, self.settings.achievements_delay_seconds)
            else:
                self.eta_stats.record_playtime_sample(planned, actual)
            try:
                save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
            except OSError:
                pass

        self.post(apply)

    # -- pauses: own play, other device, schedule, Steam gone ----------------------------------------------------
    def _game_name(self, appid: int) -> str:
        return next((g.name for g in self.games or [] if g.appid == appid), f"App {appid}")

    def _check_own_play(self, now: float) -> None:
        det = self._detector
        if not self.settings.pause_when_playing or play_detect.env_disabled() or not self.runners:
            if det.paused:
                det.reset()
                self._apply_pauses()
            return
        if now < self._next_play_check:
            return
        self._next_play_check = now + play_detect.CHECK_SECONDS
        det.ignored = set(play_detect.DEFAULT_IGNORED) | set(self.settings.pause_ignore)
        ours = self.slot_pool.active_appids()
        action, playing = det.check(ours)
        if action == "pause":
            self._limit_desk.before_pause(now, playing, len(ours))
            names = [g.name for g in self.games or [] if g.appid in playing] or [str(a) for a in sorted(playing)]
            self.log(self.t("play_paused", games=", ".join(names)))
        elif action == "resume":
            self.log(self.t("play_resumed"))
        self._apply_pauses()

    def _other_paused(self) -> set[str]:
        """The functions that wait because a game runs on another device (v1.5.2)."""
        s = self.settings
        if not self._other_watch.active or not s.other_device_enabled or s.other_device_action != "pause":
            return set()
        return set(s.other_device_modes)

    def _other_games(self) -> str:
        """What runs where: "Portal 2 on Steam Deck"."""
        t, known = self.t, {g.appid: g.name for g in self.games or []}
        return ", ".join(t("od_on", game=h.name or known.get(h.appid) or
                           (f"App {h.appid}" if h.appid else t("od_nonsteam_game")),
                           device=h.device or t("od_elsewhere")) for h in self._other_watch.hits)

    def _own_appids(self) -> set[int]:
        """The games this program runs right now."""
        return set(self.slot_pool.active_appids())

    def _check_other_device(self, now: float) -> None:
        self._other_prober.memory.add(self._own_appids())     # also those that end before the next question
        if not self.settings.other_device_enabled or play_detect.env_disabled() or not self.runners:
            self._other_next_check = 0.0
            self._other_blind = ""
            if self._other_watch.active:
                self._other_watch.reset()
                self._apply_pauses()
            return
        if self._other_busy or now < self._other_next_check or self.net.offline:
            return
        self._other_next_check = now + self.settings.other_device_check_seconds
        self._other_busy = True
        s = dataclasses.replace(self.settings)
        ours, ignored = self._own_appids(), set(s.pause_ignore)

        def work() -> None:
            try:
                steam_id = (s.steam_id.strip() or str(card_farming.steamid_from_login_secure(s.free_steam_login_secure)
                                                      or "") or detect_local_steam_id(find_steam_folder(s.steam_path)))
                res = self._other_prober.probe(other_device.options_from(s), api_key=s.api_key, steam_id=steam_id,
                                               sessionid=s.free_sessionid, login_secure=s.free_steam_login_secure,
                                               ours=ours, ignored=ignored)
            except Exception as exc:  # noqa: BLE001 - a failed look must not stop later ones
                get_logger().log(LVL_WARN, "server", f"other device check failed: {exc.__class__.__name__}")
                res = other_device.Result(states={src: other_device.ERROR for src in other_device.SOURCES})
            self.post(lambda: self._other_answer(res))

        threading.Thread(target=work, name="other-device", daemon=True).start()

    def _other_answer(self, res: other_device.Result) -> None:
        self._other_busy = False
        s, t = self.settings, self.t
        if not s.other_device_enabled or not self.runners:
            return
        blind = "" if res.answered or other_device.ERROR in res.states.values() else " · ".join(
            f"{t('od_src_' + src)}: {t('od_state_' + res.states[src])}" for src in other_device.SOURCES
            if src in res.states)
        if blind and blind != self._other_blind:
            self.log(t("od_blind", reason=blind))
        self._other_blind = blind
        action = self._other_watch.update(res, s.other_device_resume_minutes, s.other_device_error_minutes)
        pausing = s.other_device_action == "pause"
        if action == "pause":
            games = self._other_games()
            self.log(t("od_paused" if pausing else "od_noticed", games=games))
        elif action and pausing:
            self.log(t("od_resumed") if action == "resume" else t("od_gave_up", minutes=s.other_device_error_minutes))
        self._apply_pauses()

    def _apply_pauses(self) -> None:
        other = self._other_paused()
        for mode in sorted(self.runners, key=lambda m: m != "cards"):       # the others look at them
            runner = self.runners[mode]
            if runner is self.boom:
                continue
            want = (self._steam_down or self._detector.paused or self.downloads.way.on or mode in other or mode in self._schedule_paused
                    or mode in self._cards_held())
            if want and not runner.is_paused:
                runner.pause()
            elif not want and runner.is_paused:
                runner.resume()

    def _cards_held(self) -> set[str]:
        """The functions that wait because Steam only hands out trading cards while one game runs alone (v3.0.4)."""
        run = self.runners.get("cards")
        needed = run is not None and self.settings.cards_hold_others and not run.is_paused and run.farmer.alone
        return {PLAYTIME, ACHIEVEMENTS} if needed else set()

    def _pause_reason(self, mode: str) -> str:
        """Why ``mode`` waits, for the remotes (v1.9.2); "" = it does not."""
        if mode not in self.runners:
            return ""
        return remote_server.pause_reason(mode, own_play=self._detector.paused, other=self._other_paused(),
                                          schedule=self._schedule_paused, steam_down=self._steam_down, cards=self._cards_held(),
                                          downloads=self.downloads.way.on)

    def _check_schedule(self, now: float) -> None:
        s = self.settings
        if now < self._next_schedule:
            return
        self._next_schedule = now + schedule.CHECK_SECONDS
        rules = schedule.normalize_rules(s.schedule_rules)
        if not s.schedule_enabled or not rules:
            self._watcher.reset()
            for runner in self.runners.values():
                runner.set_schedule_cap(0)
            if self._schedule_paused:
                self._schedule_paused = set()
                self.log(self.t("schedule_off_resumed"))
                self._apply_pauses()
            return
        wall = _dt.datetime.now()
        opts = schedule.normalize_mode_options(s.schedule_modes)
        first, self._schedule_first = self._schedule_first, False
        for mode, state in self._watcher.check(rules, wall, report_start=first):
            if mode not in (PLAYTIME, ACHIEVEMENTS):
                continue
            name, active = self.t("schedule_mode_" + mode), mode in self.runners or mode in self._want
            change = schedule.next_change(rules, mode, wall)
            until = change.strftime("%Y-%m-%d %H:%M") if change else "–"
            if s.schedule_log and not first:
                self.log(self.t("schedule_log_allowed" if state == "allowed" else "schedule_log_blocked",
                                mode=name, until=until))
            if state == "allowed" and opts[mode]["auto_start"] and not active and not self._holds(mode):
                self.log(self.t("schedule_log_autostart", mode=name))
                self._want.append(mode)
            elif state != "allowed" and opts[mode]["outside"] == "stop" and active and not first:
                self.log(self.t("schedule_log_stopped", mode=name))
                if mode in self.runners:
                    self.power.plan_stops(mode)
                self._stop_mode(mode)
        self._schedule_paused = {m for m in schedule.PAUSABLE if opts[m]["outside"] == "pause"
                                 and not schedule.is_allowed(rules, m, wall)}
        self._apply_pauses()
        for mode, runner in self.runners.items():
            runner.set_schedule_cap(schedule.parallel_limit(rules, mode, wall) if s.schedule_apply_parallel else 0)

    # -- phone remote, AI, command line ---------------------------------------------------------------
    def _certificate(self, starting: bool) -> Optional[remote_tls.CertInfo]:
        s = self.settings
        if not s.remote_tls:
            return None
        if not s.remote_pair_secret:
            self._store(remote_pair_secret=remote_tls.new_pair_secret())
        try:
            info = remote_tls.CertStore(cfg.DATA_DIR).ensure(s.remote_cert_renew, s.remote_cert_every,
                                                            s.remote_cert_unit, starting=starting)
        except (OSError, RuntimeError) as exc:
            self.log(self.t("remote_tls_failed", error=exc), LVL_WARN)
            return None
        if info.renewed:
            self.log(self.t("remote_log_cert_new", fp=remote_tls.pretty_fingerprint(info.fingerprint, 4)))
        return info

    def _renew_code(self) -> None:
        """Any thread (v2.5.7): a new shared code, because somebody knows the old one who should not. The server
        takes it at once, phones with a key of their own notice nothing."""
        token, secret = remote_server.generate_token(), remote_tls.new_pair_secret()
        if self._remote is not None:
            self._remote.renew(token, secret)
        self.post(lambda: self._push_save(remote_token=token, remote_pair_secret=secret))

    def new_code(self, secret: str = "") -> None:
        """"New code" or an own password: every phone has to be paired again."""
        self.phones.sign_off_all(renew=False)
        token, secret = remote_server.generate_token(), secret or remote_tls.new_pair_secret()
        self._push_save(remote_token=token, remote_pair_secret=secret)
        if self._remote is not None:
            self._remote.renew(token, secret)
        self.phones.tick()

    def _phone_paired(self, row: dict) -> None:
        """Any thread: a phone has got a key of its own."""
        name, role = row["name"], self.t("ph_role_" + row["role"])

        def tell() -> None:
            self.log(self.t("ph_log_new", name=name, role=role))
            if self.settings.remote_phone_note:
                self._emit("event_note", (self.t("ph_new_title"), self.t("ph_new_text", name=name, role=role)))
        self.post(tell)

    def _sync_servers(self) -> None:
        """Start or stop phone remote and AI endpoint so they match the settings."""
        s = self.settings
        bridge = remote_server.UiThreadBridge(self, self.post)
        if self._remote is not None:
            self._remote.stop()
            self._remote = None
            if not s.remote_enabled:
                self.log(self.t("remote_log_stopped"))
        if s.remote_enabled and self.options.remote:
            if not s.remote_token:
                self._store(remote_token=remote_server.generate_token())
                self._sync_secrets()
            server = remote_server.RemoteServer(bridge, version=__version__, app_kind="python", phones=self.phones,
                                                tr=lambda key, **kw: self.t(key, **kw), feed=note_bundle.PhoneFeed(self.note_bundle, versions=self.version_news))
            tls = self._certificate(True)
            try:
                try:
                    server.start(int(s.remote_port), s.remote_token, tls=tls, pair_secret=s.remote_pair_secret)
                except (ssl.SSLError, ValueError) as exc:
                    self.log(self.t("remote_tls_failed", error=exc), LVL_WARN)
                    server.start(int(s.remote_port), s.remote_token)
                self._remote = server
                self._next_cert = time.monotonic() + 600
                ips = ", ".join(ip for ip, _ in remote_server.local_addresses()) or "–"
                self.log(self.t("remote_log_started", port=s.remote_port, ips=ips))
            except OSError as exc:
                self.log(f"{self.t('remote_port_busy', port=s.remote_port)} ({exc})", LVL_WARN)
        if self._ai is not None:
            self._ai.stop()
            self._ai = None
            if not s.ai_enabled:
                self.log(self.t("ai_log_stopped"))
        if s.ai_enabled and self.options.ai:
            if not s.ai_key:
                self._store(ai_key=ai_server.generate_key())
                self._sync_secrets()
            ai = ai_server.AiServer(bridge, version=__version__,
                                    control_allowed=lambda: bool(self.settings.ai_enabled and self.settings.ai_control),
                                    blocked=lambda: self.settings.ai_blocked_tools,
                                    max_page=lambda: self.settings.ai_max_page,
                                    language=lambda: self.t.language)
            ai.max_failures, ai.lockout_seconds = int(s.ai_lock_tries), float(s.ai_lock_seconds)
            try:
                ai.start(int(s.ai_port), s.ai_key)
                self._ai = ai
                self.log(self.t("ai_log_started", url=ai_server.endpoint_url(s.ai_port)))
            except OSError as exc:
                self.log(f"{self.t('remote_port_busy', port=s.ai_port)} ({exc})", LVL_WARN)
        self._sync_browser(bridge)

    @staticmethod
    def _price_log(text: str) -> None:
        dlog_debug("browser", text)

    def _sync_browser(self, bridge) -> None:
        """v2.7.8: the door for the browser extension."""
        s = self.settings
        if self._browser is not None:
            self._browser.stop()
            self._browser = None
        if not (s.browser_enabled and self.options.browser):
            return
        if not s.browser_key:
            self._store(browser_key=browser_link.generate_key())
            self._sync_secrets()
        door = browser_link.BrowserServer(bridge, version=__version__, language=lambda: self.t.language,
                                          control_allowed=lambda: bool(self.settings.browser_control),
                                          prices=price_lookup.PriceLookup(lambda: self.settings, lambda: cfg.CACHE_DIR, log=self._price_log),
                                          market=market_lookup.MarketLookup(lambda: self.settings, lambda: cfg.CACHE_DIR, self.card_buy.get))
        door.max_failures, door.lockout_seconds = int(s.browser_lock_tries), float(s.browser_lock_seconds)
        try:
            door.start(int(s.browser_port), s.browser_key)
            self._browser = door
            self.log(self.t("bx_log_on", port=s.browser_port))
        except OSError as exc:
            self.log(f"{self.t('remote_port_busy', port=s.browser_port)} ({exc})", LVL_WARN)

    # RemoteBridge – same answers as the window, so phone, AI and command line see no difference
    def _views(self, every: bool = False):
        """``every``: with the hidden games, also when they do not count in the sums of the phones."""
        pt, ach = self.runners.get(PLAYTIME), self.runners.get(ACHIEVEMENTS)
        snap_p, snap_a = pt.snapshot() if pt else None, ach.snapshot() if ach else None
        games = self._wanted_games(self.games or [])
        if not every:
            games = hidden_games.counted(games, self.settings, hidden_games.PHONE, hidden_games.running(snap_p, snap_a))
        return (build_view(games, self.settings, self.done, snap_p, self._session_hours, pt is not None,
                           random_seed=self._seed, other=snap_a),
                build_achievement_view(games, self.settings, self.ach_done, snap_a, self._session_unlocked,
                                       ach is not None, self._session_totals, random_seed=self._seed, other=snap_p),
                snap_p, snap_a)

    def _morning_now(self) -> morning_report.Now:
        """v1.9.6: this moment in numbers, for the good-morning report."""
        pt_view, ach_view, snap_p, snap_a = self._views()
        games = morning_desk.games_now(pt_view.rows, ach_view.rows, hidden_games.gone(self.settings, hidden_games.TOOLS)) if self.games is not None else None
        return morning_report.Now(games, len(snap_p.running) if snap_p else self._handed_over(PLAYTIME),
                                  len(snap_a.running) if snap_a else self._handed_over(ACHIEVEMENTS),
                                  sum(1 for r in pt_view.rows if r.counts and r.state in (ROW_WAITING, ROW_OPEN)))

    def _morning_phone(self, title: str, text: str, push: str) -> None:
        """The own phone app reads the whole report from this PC; ``push`` may pass a foreign server."""
        if self._remote is not None:
            self._remote.feed.emit("notice", title=title, text=text)
        self.phone_push.send("morning", title, push)

    @staticmethod
    def _state(row_state: str) -> str:
        return {ROW_RUNNING: "running", ROW_WAITING: "queued", ROW_OPEN: "queued", ROW_DONE: "done",
                ROW_CHECKED: "done"}.get(row_state, "excluded")

    def _row(self, row) -> dict:
        total = row.total_achievements
        return {"appid": row.appid, "name": row.name, "state": self._state(row.state), "hours": row.played_hours,
                "target_hours": row.target or (0.0 if playlists.has_plan(self.settings) else float(self.run_settings.skip_above_hours or 0)), "progress": row.fraction,
                "ach_unlocked": row.unlocked, "ach_total": -1 if total is None else total,
                "ach_tab": achievement_tab_of(row.state)}

    def _inflow(self) -> Optional[FreeInflow]:
        """The games that Free Packages still brings. Only the window has Free Packages."""
        return None

    def _parallel(self, ach: bool) -> Optional[int]:
        """How many games this mode can really run at once, ``None``: as many as its setting says."""
        return None

    def _estimate(self, ach: bool, snap) -> EtaEstimate:
        """One estimate for the window, the phones and the browser, so that all of them show the same time (v3.7.2)."""
        fn, done = (estimate_achievements_eta, self.ach_done) if ach else (estimate_playtime_eta, self.done)
        return fn(self._wanted_games(self.games), done, self.settings if ach else self.run_settings, snap, snap is not None,
                  self.eta_stats, effective_parallel=self._parallel(ach), inflow=self._inflow())

    def remote_status(self) -> dict:
        pt_view, ach_view, snap_p, snap_a = self._views()
        s, t = self.settings, self.t
        run_p = {j.appid for j in snap_p.running} if snap_p else set()
        run_a = {j.appid for j in snap_a.running} if snap_a else set()
        active = [{**self._row(r), "state": "running", "mode": mode}
                  for view, ids, mode in ((pt_view, run_p, PLAYTIME), (ach_view, run_a, ACHIEVEMENTS))
                  for r in view.rows if r.appid in ids]
        gone = self._gone(snap_p, snap_a)
        active = sorted((g for g in active if g["appid"] not in gone), key=lambda g: -g["progress"])
        est_p, est_a = (self._estimate(ach, snap) if self.games is not None else EtaEstimate()
                        for ach, snap in ((False, snap_p), (True, snap_a)))
        eta_p, eta_a = phone_text(t, est_p), phone_text(t, est_a)
        return {
            "library": {"total": len(self.games or []), "loading": self.loading,
                        "source": t("remote_source_api") if s.api_key else t("remote_source_local")},
            "playtime": {
                "active": len(run_p) or self._handed_over(PLAYTIME), "done": pt_view.done, "total": pt_view.counted, "progress": pt_view.fraction,
                "open": sum(1 for r in pt_view.rows if r.counts and r.state in (ROW_RUNNING, ROW_WAITING, ROW_OPEN)),
                "eta": eta_p[0], "eta_sub": eta_p[1], "running": snap_p is not None or self._handed_over(PLAYTIME) > 0, "slots": slot_share.playtime_slots(s),
                "standby": bool(snap_p and snap_p.waiting_for_games), "paused": self._pause_reason(PLAYTIME),
                **phone_all(t, est_p, self._inflow(), pt_view.done, pt_view.counted)},
            "achievements": {
                "active": len(run_a) or self._handed_over(ACHIEVEMENTS),
                "open_games": sum(1 for r in ach_view.rows if r.counts and achievement_tab_of(r.state) == ACH_TAB_OPEN),
                "unlocked": ach_view.unlocked_total, "total": ach_view.achievements_total, "eta": eta_a[0],
                "eta_sub": eta_a[1], "running": snap_a is not None or self._handed_over(ACHIEVEMENTS) > 0, "slots": s.achievements_max_parallel,
                "standby": bool(snap_a and snap_a.waiting_for_games), "paused": self._pause_reason(ACHIEVEMENTS)},
            "free": {"running": False, "available": False, "waiting": 0, "claimed": 0, "skipped": 0, "total": 0,
                     "claimed_session": 0, "pause_reason": "", "pause_until": None, "login": "off"},
            "active": active,
            "hidden": len(hidden_games.gone(s, hidden_games.PHONE)),
            "tripwire": self.tripwire.status(),
            "net": self.net.status(),
            "boom": self.boom_status(),
            "lists": list_start.for_phone(s),
            "server": {"steam": self.steam, "steam_down": self._steam_down, "own_play": self._detector.paused,
                       "other_device": sorted(self._other_paused() & set(self.runners)),
                       "schedule_paused": sorted(self._schedule_paused & set(self.runners)),
                       "downloads": self.downloads.way.on, "starting": list(self._want), "uptime": int(time.monotonic() - self._started)},
        }

    def remote_snapshot(self, appid: int = 0) -> remote_details.Snapshot:
        """v2.0.5: for the detail views of the phone, see ``remote_details``."""
        snap = remote_details.snapshot(self.settings, self.t.language, self.rank_games(), self.done, self.rank,
                                       self.rank_playing(), tripwire=self.tripwire.status(), party=self.milestones.for_phone(),
                                       perfect=self.perfect.for_phone(), invisible=self.invisible.for_phone())
        snap.extras = getattr(self, "extras", None)
        runner = self.runners.get(PLAYTIME)
        if runner is not None:
            snap.busy = snap.playing | {j.game.appid for j in list(runner.jobs)}
        if appid and self.games is not None:
            pt_view, ach_view, snap_p, snap_a = self._views(True)
            for mode, view, run in ((PLAYTIME, pt_view, snap_p), (ACHIEVEMENTS, ach_view, snap_a)):
                row = next((r for r in view.rows if r.appid == appid), None)
                if row is not None:
                    snap.rows[mode] = remote_details.game_row(row, self._row(row))
                    snap.runs[mode] = remote_details.run_of(run, appid)
        return snap

    def remote_friends(self, ask: dict[str, str]) -> dict:
        """v3.2.1, any thread: the hours of the friends, see ``remote_friends``."""
        return remote_friends.answer(self.friends.get(), ask, bool(self.settings.api_key.strip()), hidden_games.gone(self.settings, hidden_games.PHONE))

    def remote_night(self, ask: dict[str, str]) -> dict:
        """v3.6.7, any thread: the game night with friends, see ``remote_night``."""
        return remote_night.answer(self.night.get(), ask, self.t, bool(self.settings.api_key.strip()), hidden_games.gone(self.settings, hidden_games.PHONE))

    def remote_paid(self, ask: dict[str, str]) -> dict:
        """v3.3.0, any thread: what the games have cost, see ``remote_paid``."""
        return remote_paid.answer(self.paid, ask)

    def remote_wishes(self, ask: dict[str, str]) -> dict:
        """v3.3.3, any thread: the wishlist, see ``remote_wishes``."""
        return remote_wishes.answer(self.wishes, ask)

    def remote_saves(self, ask: dict[str, str]) -> dict:
        """v3.3.4, any thread: the savegame backups, see ``remote_saves``."""
        return remote_saves.answer(self.save_guard, ask)

    def remote_level(self, ask: dict[str, str]) -> dict:
        """v3.3.5, any thread: the Steam level, see ``remote_level``."""
        return remote_level.answer(self.level, ask)

    def remote_shots(self, ask: dict[str, str], pictures: bool = False) -> dict:
        """v3.3.8, any thread: the screenshots, see ``remote_shots``."""
        return remote_shots.answer(self.shot_guard, ask, pictures)

    def remote_room(self, ask: dict[str, str]) -> dict:
        """v3.4.0, any thread: the drives and what could go, see ``remote_room``."""
        return remote_room.answer(self.room, ask)

    def remote_diary(self, ask: dict[str, str]) -> dict:
        """v3.4.1, any thread: what was really played, see ``remote_diary``."""
        return remote_diary.answer(self.diary, ask)

    def remote_trophies(self, ask: dict[str, str]) -> dict:
        """v3.4.3, any thread: the rarest achievements, see ``remote_trophies``."""
        return remote_trophies.answer(self.trophies, ask)

    def remote_pile(self, ask: dict[str, str]) -> dict:
        """v3.4.4, any thread: what still waits to be played, see ``remote_pile``."""
        return remote_pile.answer(self.pile, ask)

    def remote_downloads(self, ask: dict[str, str]) -> dict:
        """v3.4.6, any thread: what Steam is downloading, see ``remote_downloads``."""
        return remote_downloads.answer(self.downloads, ask)

    def remote_gone(self, ask: dict[str, str]) -> dict:
        """v3.4.7, any thread: the games that can no longer be bought, see ``remote_gone``."""
        return remote_gone.answer(self.gone, ask)

    def remote_addons(self, ask: dict[str, str]) -> dict:
        """v3.4.9, any thread: the DLCs of the own games, see ``remote_addons``."""
        return remote_addons.answer(self.addons, ask)

    def _on_account(self) -> Optional[set[int]]:
        """v3.4.9, any thread: every AppID on the account, DLCs as well. ``None``: neither Steam's list of licences nor a web login is there."""
        free = getattr(self, "free", None)
        if free is not None:
            apps, subs, history = free.owned()
        else:                               # v3.5.1: the server has no Free Packages, but Steam's list is on this PC all the same
            apps, subs = own_appids(self.games or ()), set()
            steam = find_steam_folder(self.settings.steam_path)
            if steam is not None:
                licensed, subs = owned_packages(steam)
                apps |= licensed
            history = load_claimed(cfg.CLAIMED_FREE_FILE)
        return apps | history.appids if subs else None

    def remote_players(self, ask: dict[str, str]) -> dict:
        """v3.5.2, any thread: how many people are playing the own games, see ``remote_players``."""
        return remote_players.answer(self.players, ask)

    def remote_jotter(self, ask: dict[str, str]) -> dict:
        """v3.5.5, any thread: the own notes about the games, see ``remote_jotter``."""
        return remote_jotter.answer(self.jotter, ask)

    def remote_companions(self) -> dict:
        """v3.5.8, any thread: the programs that start with the games, see ``remote_companions``."""
        return remote_companions.answer(self.companions)

    def remote_shops(self, ask: dict[str, str]) -> dict:
        """v3.5.6, any thread: the games from other shops, see ``remote_shops``."""
        return remote_shops.answer(self.shops, ask)

    def remote_launch(self, ask: dict[str, str]) -> dict:
        """v3.5.0, any thread: Steam's launch options, see ``remote_launch``."""
        return remote_launch.answer(self.launch, ask)

    def remote_cloud(self, ask: dict[str, str]) -> dict:
        """v3.5.3, any thread: the files in the Steam Cloud, see ``remote_cloud``."""
        return remote_cloud.answer(self.cloud, ask)

    def remote_mods(self, ask: dict[str, str]) -> dict:
        """v3.5.9, any thread: the mods from the Workshop, see ``remote_mods``."""
        return remote_mods.answer(self.mods, ask)

    def remote_steam_check(self, ask: dict[str, str]) -> dict:
        """v3.3.7, any thread: the Steam check, see ``remote_steam_check``."""
        return remote_steam_check.answer(self.steam_check, ask, self.settings.language)

    def remote_friend_ach(self, ask: dict[str, str]) -> dict:
        """v3.2.6, any thread: the achievements of the friends, see ``remote_friend_ach``."""
        return remote_friend_ach.answer(self.friend_ach.get(), ask, bool(self.settings.api_key.strip()), hidden_games.gone(self.settings, hidden_games.PHONE),
                                        self.t.language)

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        if list_name == "free" or self.games is None:
            return remote_server.page([], offset, limit)
        q = (query or "").strip().lower()
        pt_view, ach_view, snap_p, snap_a = self._views(flt == hidden_games.EVERY)
        if list_name == "hidden":               # v3.2.2
            return remote_server.page(self._hidden_rows(q), offset, limit)
        rows, gone = [], self._gone(snap_p, snap_a) if flt != hidden_games.EVERY else hidden_games.NONE
        for r in (ach_view if list_name == ACHIEVEMENTS else pt_view).rows:
            if r.appid in gone:
                continue
            if q and q not in r.name.lower() and q not in str(r.appid):
                continue
            state = self._state(r.state)
            if list_name == ACHIEVEMENTS:
                keep = flt in ("", "all") or achievement_tab_of(r.state) == flt
            else:
                keep = {"running": state == "running", "open": state in ("running", "queued"),
                        "done": state == "done"}.get(flt, True)
            if keep:
                rows.append(self._row(r))
        return remote_server.page(rows, offset, limit)

    def _gone(self, *snaps: Any) -> frozenset[int]:
        """What phones and the AI do not get to see."""
        return hidden_games.gone(self.settings, hidden_games.PHONE, hidden_games.running(*snaps))

    def _hidden_rows(self, q: str) -> list[dict]:
        """The hidden games, also those that are not in the library any more: else nobody could show them again."""
        games = {g.appid: g for g in self.games or []}
        rows = [{"appid": a, "name": games[a].name if a in games else f"App {a}",
                 "hours": round(games[a].playtime_hours, 2) if a in games else 0.0} for a in hidden_games.ids(self.settings)]
        return sorted((r for r in rows if not q or q in r["name"].lower() or q in str(r["appid"])), key=lambda r: r["name"].lower())

    def hide_games(self, appids: Iterable[int], hide: bool = True) -> None:
        self._store(hidden_games=hidden_games.with_game(self.settings, appids, hide))
        self._hidden_changed({"hidden_games"})
        if self.settings.hide_alone and hasattr(self, "_extras_options"):
            self._extras_options({"hide_alone"})        # the trading cards leave it alone as well
        if self.games is not None:
            self._emit("library", self.games)       # the window shows its list again

    def _hidden_changed(self, keys: Iterable[str]) -> None:
        """``hide_alone``: hidden games leave what runs, and come back once somebody shows them again."""
        s, keys = self.settings, set(keys) & {"hidden_games", "hide_alone"}
        if not keys or not (s.hide_alone or "hide_alone" in keys):
            return
        if s.hide_alone:
            hidden, run = hidden_games.ids(s), self.run_settings
            plan, alone = playlists.plan(run), hidden_games.left_alone(run)
            if PLAYTIME in self.runners:
                self.runners[PLAYTIME].drop(a for a in hidden.intersection(alone) if plan is None or not plan.contains(a))
            if ACHIEVEMENTS in self.runners:
                self.runners[ACHIEVEMENTS].drop(hidden)
        if self.games:
            self._feed(self.games)

    def _hide_action(self, action: str, body: dict) -> dict:
        """v3.2.2: a phone hides a game, or shows it (or all of them) again."""
        t, hidden = self.t, hidden_games.ids(self.settings)
        if action == "game_unhide" and body.get("all") is True:
            self.hide_games(hidden, False)
            return {"ok": True, "message": t("hide_none")}
        appid = body.get("appid")
        if not isinstance(appid, int) or isinstance(appid, bool) or appid <= 0:
            return {"ok": False, "error": "appid"}
        name = next((g.name for g in self.games or [] if g.appid == appid), "")
        if not name and appid not in hidden:
            return {"ok": False, "error": "unknown game"}
        self.hide_games([appid], action == "game_hide")
        return {"ok": True, "message": t("hide_done" if action == "game_hide" else "hide_undone", name=name or f"App {appid}")}

    def remote_log(self, n: int) -> list[str]:
        return self.log_feed.newest(n)

    def remote_log_page(self, n: int, after: Optional[int] = None, src: str = "") -> dict:
        return self.phone_log.page(n, after, src)

    def remote_log_wait(self, after: int, src: str, seconds: float, alive: Callable[[], bool]) -> None:
        self.phone_log.wait(after, src, seconds, alive)

    def remote_push(self, encrypted: bool) -> dict:
        return {**self.phone_push.answer(encrypted), "when": self.note_bundle.answer()}

    def remote_pings(self) -> ping_history.PingHistory:
        return self.ping_history

    def remote_net(self) -> net_history.NetHistory:
        return self.net_history

    def remote_buy(self) -> card_buy.Seat:
        return self.card_buy

    def remote_news(self) -> NewsDesk:
        return self.news

    def remote_relay(self, encrypted: bool, phone: str = "") -> dict:
        return self.phone_relay.answer(encrypted, phone)

    def remote_chat_on(self) -> bool:
        return self.chat.on()

    def remote_chat(self, phone: str, method: str, what: str, body: dict) -> tuple[int, dict]:
        return self.chat.answer(phone, method, what, body)

    def remote_invitation(self) -> dict:
        return self.phone_relay.invitation()

    def remote_invite(self, phone: str, body: dict) -> tuple[int, dict]:
        """Any thread: an admin phone lets another one in (v2.8.8)."""
        status, out = self.phone_relay.invite_for(phone, body)
        if out["ok"]:
            name = next((r["name"] for r in self.phones.rows() if r["id"] == phone), "?")
            self.post(lambda: self.log(self.t("ph_log_invite", name=name, role=self.t("ph_role_" + out["invite"]["role"]))))
        return status, out

    def remote_road(self, phone: str) -> str:
        return self.phone_relay.road(phone)

    # v2.9.8: the settings of the program on the phone. Any thread: they are only read, a change is waited for.
    def remote_settings(self, language: str) -> remote_settings.Desk:
        return remote_settings.Desk(self.settings, language, store=self.remote_set, playing=self.playtime_running,
                                    log=self.log, log_language=self.t.language, presses=self.presses(), save=self.remote_save)

    def presses(self) -> dict[str, Callable[[], None]]:
        """v3.1.5: the buttons of the settings that a phone may press (``remote_settings.BUTTONS``). They run on this thread."""
        work: dict[str, Callable[[], Any]] = {
            "tripwire:tw_check": lambda: self.tripwire.check(), "net:net_check": lambda: self.net.check(), "plan_dice:plan_roll": self.roll_again, "net:net_read": lambda: self.net.mark_read(),
            "power:pw_cancel": lambda: self.power.cancel(), "invisible:inv_show": lambda: self.invisible.skip(), "invisible:inv_hide": lambda: self.invisible.skip(False), "giveaways:gw_look": lambda: self.giveaways.start(), "releases:cal_look": lambda: self.releases.start(), "perfect:perfect_look": lambda: self.perfect.start(), "paid:paid_look": lambda: self.paid.start(), "wishes:wish_check_now": lambda: self.wishes.start(), "save_guard:asv_now": lambda: self.save_guard.start(), "shot_guard:ssg_now": lambda: self.shot_guard.start(), "shot_guard:ssg_again": lambda: self.shot_guard.start(True), "trophies:trophy_look": lambda: self.trophies.start(), "room:room_look": lambda: self.room.start(), "diary:diary_look": lambda: self.diary.start(), "pile:pile_look": lambda: self.pile.start(), "downloads:dl_look": lambda: self.downloads.start(), "gone:trophy_look": lambda: self.gone.start(), "addons:trophy_look": lambda: self.addons.start(), "cloud:trophy_look": lambda: self.cloud.start(), "cloud:cl_now": lambda: self.cloud.copy(), "mods:trophy_look": lambda: self.mods.start(), "mods:mods_now": lambda: self.mods.copy(), "shops:shops_look": lambda: self.shops.start(), "launch:med_scan": lambda: self.launch.start(), "launch:lo_write": lambda: self.launch.write(), "players:trophy_look": lambda: self.players.start(), "level:lv_look": lambda: self.level.start(), "steam_check:sc_look": lambda: self.steam_check.start(), "news:cal_look": lambda: self.news.start(),
            "push_own:pp_test": lambda: self.remote_action("notify_test", {}), "push:pp_test": lambda: self.phone_push.test(),
            "relay_tools:rl_test": lambda: self.phone_relay.test(),
            **{f"out_{target}:pp_test": lambda target=target: self.outlets.test(target) for target in outlets.TARGETS}, **self._more_presses()}
        return {key: lambda fn=fn: self.post(lambda: fn() and None) for key, fn in work.items()}

    def _more_presses(self) -> dict[str, Callable[[], Any]]:
        return {}

    def playtime_running(self) -> bool:
        """A real playtime run (not the two-minute test) that a new target would change."""
        runner = self.runners.get(PLAYTIME)
        return runner is not None and runner.is_alive() and not runner.fixed_seconds and runner is not self.boom

    def remote_set(self, key: str, value: Any, patience: float = 8.0) -> None:
        """A phone has changed this setting: save it and wait until it counts."""
        self._remote_wait(lambda: self._take_setting(key, value), patience)

    def remote_save(self, values: dict[str, Any], patience: float = 8.0) -> None:
        """v3.1.6: "Save" on a phone, all changes in one go."""
        def work() -> None:
            for key in values:
                self.options.overrides.pop(key, None)
            self._store(**values)
            self.begin_anew()
            self.reload_settings()
        self._remote_wait(work, patience)

    def _remote_wait(self, change: Callable[[], None], patience: float) -> None:
        done = threading.Event()

        def work() -> None:
            try:
                change()
            finally:
                done.set()

        self.post(work)
        if not done.wait(patience):
            raise TimeoutError("the app is busy, try again")

    def _take_setting(self, key: str, value: Any) -> None:
        self.options.overrides.pop(key, None)       # asked for by hand, so it beats what this run was started with
        self._store(**{key: value, **({"update_auto_download": value != "off"} if key == "update_mode" else {})})
        self.reload_settings()

    def remote_action(self, action: str, body: dict) -> dict:
        t = self.t
        if self.stop_event.is_set():
            return {"ok": False, "error": "closing"}
        pushed = self.phone_push.action(action)
        if pushed is not None:
            return pushed
        boom = self.boom_action(action, body)
        if boom is not None:
            return boom
        if action == "notify_test":         # v2.3.7: arrives in the phone app itself
            if self._remote is not None:
                self._remote.feed.at_once("notice", test=True, title=t("pp_title"), text=t("pp_test_text"))
            return {"ok": True, "message": t("pp_own_sent")}
        if action == "notify_when":         # v2.9.6: one by one or combined
            self._push_save(**self.note_bundle.wish(body))
            return {"ok": True, "message": ""}
        if action in ("playtime_start", "achievements_start"):
            mode = PLAYTIME if action == "playtime_start" else ACHIEVEMENTS
            if mode == ACHIEVEMENTS and body.get("confirm") is not True:
                return {"ok": False, "error": "confirm required"}
            self.by_hand(mode)
            if mode not in self.runners and mode not in self._want:
                self._want.append(mode)
                self._say_wait()           # the library may be loading already
            return {"ok": True, "message": t("remote_msg_pt_started" if mode == PLAYTIME else "remote_msg_ach_started")}
        if action in ("playtime_stop", "achievements_stop"):
            mode = PLAYTIME if action == "playtime_stop" else ACHIEVEMENTS
            self._stop_mode(mode)
            return {"ok": True, "message": t("remote_msg_pt_stopped" if mode == PLAYTIME else "remote_msg_ach_stopped")}
        if action == "library_reload":
            if self.loading:
                return {"ok": True, "message": t("remote_msg_loading")}
            self._load_library(None)
            return {"ok": True, "message": t("remote_msg_reload")}
        if action == "set_playtime_slots":
            try:
                value = max(1, min(int(body.get("value")), cfg.STEAM_PARALLEL_LIMIT))  # type: ignore[arg-type]
            except (TypeError, ValueError):
                return {"ok": False, "error": "value"}
            key = slot_share.slots_key(self.settings)
            self.options.overrides.pop(key, None)
            self._store(**{key: value})
            return {"ok": True, "message": t("remote_msg_slots", n=value)}
        if action.startswith("tripwire_"):      # v2.8.6
            return self.tripwire.action(action, body)
        if action.startswith("inv_"):           # v3.2.9
            return self.invisible.action(action)
        if action.startswith("paid_"):          # v3.3.0
            return self.paid.action(action)
        if action.startswith("wish_"):          # v3.3.3
            return self.wishes.action(action, body)
        if action.startswith("saves_"):         # v3.3.4
            return self.save_guard.action(action, body)
        if action.startswith("shots_"):         # v3.3.8
            return self.shot_guard.action(action)
        if action.startswith("room_"):          # v3.4.0
            return self.room.action(action, body)
        if action.startswith("diary_"):         # v3.4.1
            return self.diary.action(action)
        if action.startswith("trophy_"):        # v3.4.3
            return self.trophies.action(action)
        if action.startswith("pile_"):          # v3.4.4
            return self.pile.action(action, body)
        if action.startswith("down_"):          # v3.4.6
            return self.downloads.action(action, body)
        if action.startswith("gone_"):          # v3.4.7
            return self.gone.action(action)
        if action.startswith("addon_"):         # v3.4.9
            return self.addons.action(action)
        if action.startswith("players_"):       # v3.5.2
            return self.players.action(action)
        if action.startswith("jot_"):           # v3.5.5
            return self.jotter.action(action, body)
        if action.startswith("comp_"):          # v3.5.8
            return self.companions.action(action, body)
        if action.startswith("shops_"):         # v3.5.6
            return self.shops.action(action)
        if action.startswith("launch_"):        # v3.5.0
            return self.launch.action(action)
        if action.startswith("cloud_"):         # v3.5.3
            return self.cloud.action(action, body)
        if action.startswith("mods_"):          # v3.5.9
            return self.mods.action(action, body)
        if action.startswith("level_"):         # v3.3.5
            return self.level.action(action, body)
        if action.startswith("check_"):         # v3.3.7
            return self.steam_check.action(action, body)
        if action.startswith("perfect_"):       # v3.2.0
            return self.perfect.action(action, body)
        if action in ("ladder_ask", "ladder_load"):     # v3.0.0, v4.0.7
            return self.ladder_action(only_load=action == "ladder_load")
        if action.startswith("friends_"):       # v3.2.1
            return remote_friends.action(self.friends.get(), action, body, bool(self.settings.api_key.strip()), t)
        if action.startswith("friend_ach_"):    # v3.2.6
            return remote_friends.action(self.friend_ach.get(), action, body, bool(self.settings.api_key.strip()), t, "friend_ach_")
        if action.startswith("night_"):         # v3.6.7
            return remote_night.action(self.night.get(), action, body, bool(self.settings.api_key.strip()), t, lambda groups: self._push_save(ng_groups=groups))
        if action == "game_toggle":
            return self._toggle(body)
        if action in ("game_hide", "game_unhide"):
            return self._hide_action(action, body)
        if action == "stop_all":                # v3.1.1; the window has more to stop
            for mode in (PLAYTIME, ACHIEVEMENTS):
                self._stop_mode(mode)
            return {"ok": True, "message": t("stopall_btn")}
        if action in ("free_start", "free_stop"):
            return {"ok": False, "error": "free packages need the window (Steam web login)"}
        return {"ok": False, "error": "unknown action"}

    def _toggle(self, body: dict) -> dict:
        try:
            appid = int(body.get("appid"))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return {"ok": False, "error": "appid"}
        game = next((g for g in self.games or [] if g.appid == appid), None)
        if game is None:
            return {"ok": False, "error": "unknown game"}
        runner = self.runners.get(PLAYTIME)
        job = next((j for j in list(runner.jobs) if j.game.appid == appid), None) if runner else None
        want = body.get("want")             # v3.1.1: "start" or "stop"; without it the game changes over
        if want in ("start", "stop") and (job is not None) == (want == "start"):
            return {"ok": True, "message": "", "already": True}
        if job is not None:
            job.request_stop()
            return {"ok": True, "message": self.t("remote_msg_game_stopped", name=game.name)}
        no = demo_check.refusal(self.t, appid, game.name)       # v4.0.6
        if no:
            return {"ok": False, "error": no}
        self.by_hand(PLAYTIME)
        plans.restart(appid)
        if appid in self.done:
            self.done.discard(appid)
            cfg.save_done(self.done)
        if runner is not None:
            runner.enqueue_games([game], force_requeue=True, front=True)
        else:
            library = self._library_file()
            if library is None:
                return {"ok": False, "error": self.t("dll_missing")}
            self._run(PLAYTIME, Scheduler([game], self.run_settings, self.done, log=self._show,
                                          on_change=lambda *_a: None, dll=library, on_cleanup=self._cleanup(),
                                          slot_pool=self.slot_pool, allow_achievements=False,
                                          on_job_done=self._job_done))
        return {"ok": True, "message": self.t("remote_msg_game_started", name=game.name)}

    def status_line(self) -> str:
        return status_line(self.remote_status())


def status_line(st: dict) -> str:
    """One line for logs: ``playtime 12 running, 340/512 done, ~3 d · achievements off``."""
    p, a = st["playtime"], st["achievements"]
    parts = []
    if p["running"]:
        parts.append(f"playtime: {'waiting for new games' if p['standby'] else str(p['active']) + ' running'}, "
                     f"{p['done']}/{p['total']} done, left {p['eta']}")
    else:
        parts.append("playtime: off")
    if a["running"]:
        parts.append(f"achievements: {'waiting for new games' if a['standby'] else str(a['active']) + ' running'}, "
                     f"{a['unlocked']}/{a['total']} unlocked, left {a['eta']}")
    else:
        parts.append("achievements: off")
    srv = st.get("server") or {}
    if srv.get("steam_down"):
        parts.append("waiting for Steam")
    if srv.get("own_play"):
        parts.append("paused while you play")
    if srv.get("other_device"):
        parts.append("paused: you play on another device")
    if srv.get("downloads"):
        parts.append("paused: Steam is downloading")
    if srv.get("schedule_paused"):
        parts.append("paused by schedule: " + ", ".join(srv["schedule_paused"]))
    return " · ".join(parts)
