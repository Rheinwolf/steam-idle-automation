"""Free Packages without a window: list, Store scan, claiming, skips, giveaway watcher.

The pages of the Qt interface (and anything else without Tk) talk to :class:`FreeEngine`.
Every public method may be called from any thread and returns at once; the answers come
through ``emit(kind, data)``:

* ``"view"``    a :class:`FreeView`, the whole list with its numbers
* ``"status"``  a :class:`FreeStatus`, what is happening right now
* ``"notice"``  ``(text, is_error)`` for a short message

The list is put together on a thread of its own, so 30,000 packages never hold a window up.
The claiming itself lives in :mod:`free_claimer`.
"""

from __future__ import annotations

import collections
import os
import threading
import time
from dataclasses import dataclass, field, replace
from typing import Any, Callable, Iterable, Optional

from . import cache_store, catalog, claim_reason, config as cfg, demo_check, dlc_sets, free_dlc, free_filter as ff, free_live, free_watch, play_detect, safe_store, steam_login
from .debug_log import dlog_debug, dlog_warn
from .eta import (CONF_EXACT, EtaEstimate, EtaStats, estimate_free_eta, estimate_scan_eta, format_eta_duration,
                  format_eta_finish, save_eta_stats)
from .free_claimer import ClaimMixin, format_clock
from .freepackages import (CLAIM_AUTH_ERROR, CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_OFFLINE, CLAIM_OK, CLAIM_OWNED,
                           CLAIM_RATE_LIMITED, CLAIM_SKIPPED, PLAYTEST_GRANTED, PLAYTEST_GRANTED_TEXT,
                           PLAYTEST_REQUESTED_TEXT, RETRY_ALL_CATEGORIES, SKIP_CAT_BASE_GAME, SKIP_CAT_MANUAL, SKIP_CAT_NO_FREE_SUB,
                           SKIP_CAT_OWNED,
                           SORT_MOST_ACHIEVEMENTS, STATUS_TAB_CLAIMED, STATUS_TABS, ClaimedHistory, FreeItem, FreePackageCache,
                           FreePackagesError, FreeSearchFilter, SkippedEntry, SteamWebSession, cached_kinds_view,
                           claim_free_license, count_status_tabs, fetch_free_achievement_counts, internet_available,
                           load_claimed, load_free_cache, no_free_sub_detail, resolve_free_subid, rewalk_free_searches,
                           save_claimed, save_free_cache, scan_sort_for, sort_free_items, sort_view_entries,
                           stream_all_kinds)
from .give_way import breathe
from .library import Game, find_steam_folder, own_appids, owned_packages
from .store_userdata import FILTER_DEMO, AppDetailsCache, UserData, list_filter_reason

WAITING = "waiting"
Entry = tuple[FreeItem, str, str]      # package, status code, detail

# These options change which packages are searched for; the list is built from the cache again.
SCAN_KEYS = frozenset({
    "free_include_games", "free_include_demos", "free_include_dlc", "free_include_software", "free_include_soundtracks",
    "free_include_mods", "free_include_playtests", "free_only_achievements", "free_only_trading_cards",
    "free_skip_owned", "free_search_term", "free_store_sort_by"})
# These only decide about packages that are already in the list.
VERDICT_KEYS = frozenset({
    "free_owned_from_steam", "free_precheck", "free_skip_ignored", "free_only_wishlist", "free_only_promos"})
LIVE_KEYS = frozenset({
    "free_live", "free_live_minutes", "free_live_first", "free_live_claim", "free_live_tell", "free_live_unreleased",
    "free_live_recheck_hours", "free_live_keep_days", "free_live_catalog"})
DLC_KEYS = frozenset(free_dlc.DEFAULTS)
REFINE_KEYS = frozenset({
    "free_min_rating", "free_min_reviews", "free_keep_unrated", "free_rating_from_base", "free_tags_include",
    "free_tags_mode", "free_tags_exclude", "free_languages", "free_languages_mode", "free_language_audio",
    "free_keep_unknown"})


@dataclass(frozen=True)
class FreeView:
    entries: list[Entry] = field(default_factory=list)    # in the chosen order
    counts: dict[str, int] = field(default_factory=lambda: {tab: 0 for tab in STATUS_TABS})
    loaded: int = 0          # packages in the list
    total: int = 0           # what Steam says there is (its estimate while the scan runs)
    done: int = 0
    open: int = 0
    complete: bool = False
    eta: tuple[str, str, str] = ("–", "", "")   # value, line below, explanation

    @property
    def fraction(self) -> float:
        return min(1.0, self.done / self.total) if self.total else 0.0


@dataclass(frozen=True)
class FreeStatus:
    phase: str = ""
    line: str = ""
    badge: str = ""          # who is signed in
    claimed: int = 0         # added since the program started this run
    skipped: int = 0
    claiming: bool = False
    stopping: bool = False
    waits_for_login: bool = False    # the sign-in ran out; goes on by itself with a new one
    scanning: bool = False
    watching: bool = False   # the giveaway watcher is asking Steam right now
    refining: str = ""       # progress of the fine filter's questions
    imported: int = 0


class FreeEngine(ClaimMixin):
    def __init__(self, settings: cfg.Settings, *, tr: Callable[[], Any], log: Callable[[str], None],
                 emit: Callable[[str, Any], None], games: Callable[[], Iterable[Game]] = lambda: (),
                 active_appids: Callable[[], Iterable[int]] = lambda: (),
                 claimed: Callable[[FreeItem], None] = lambda _item: None,
                 new_login: Callable[[str, str], None] = lambda _sid, _secure: None,
                 eta_stats: Callable[[], EtaStats] = EtaStats,
                 catalog_source: Callable[[], Optional[catalog.SteamCatalog]] = lambda: None,
                 take_apps: Callable[[dict[int, dict]], None] = lambda _items: None,
                 login_needed: Callable[[], None] = lambda: None,
                 login_ends: Callable[[int], None] = lambda _hours: None,
                 take_packages: Callable[..., None] = lambda *_news: None,
                 open_link: Callable[[str], Any] = lambda _url: None) -> None:
        self.settings = settings
        self._tr, self.log, self._emit = tr, log, emit
        self._games, self._active_appids = games, active_appids
        self._hand_over, self._new_login, self._login_needed = claimed, new_login, login_needed
        self._login_ends = login_ends               # v3.7.3: cannot renew itself any more, so many hours are left
        self._eta_stats, self._catalog, self._open_link = eta_stats, catalog_source, open_link
        self.net_gone: Callable[[], bool] = lambda: False       # v2.5.1: the engine knows the internet is gone
        self.closed = threading.Event()
        self.held = False                         # the Steam account is changing: nothing may start

        self._lock = threading.RLock()            # list, states, counters
        self._claimed_lock = threading.RLock()    # claimed_free.json
        self._eta_lock = threading.Lock()
        self.cache: Optional[FreePackageCache] = None
        self.items: list[FreeItem] = []
        self.imported: list[int] = []
        self.states: dict[str, tuple[str, str]] = {}
        self.total = 0
        self.complete = False
        self.seed = int(time.time())
        self._generation = 0                      # a changed filter makes a running scan's answers worthless
        self._view = FreeView()
        self._last_eta: Optional[EtaEstimate] = None
        self._open_ach_share, self._open_avg_ach = 1.0, 12.0

        self._status = FreeStatus(phase=self.t("free_phase_idle"), line=self.t("free_pipeline_hint"))
        self._scan_stop = threading.Event()
        self._watch_stop = threading.Event()
        self.rests: Callable[[], bool] = lambda: False      # v1.9.7: automatic starts rest after "Stop everything"
        self._owned_cache: Optional[tuple[float, set[int], set[int]]] = None
        self._history_cache: Optional[tuple[float, ClaimedHistory]] = None
        self._client_count = 0      # free DLCs only Steam itself can add, counted before every "status"
        self._userdata: Optional[UserData] = None
        self._details: Optional[AppDetailsCache] = None

        self.refine = ff.RefineFilter(self._catalog)
        self.refine.set_options(ff.RefineOptions.from_settings(settings))
        self._refining = self._refine_again = False
        self.watch_state = free_watch.load_watch_state(cfg.FREE_WATCH_FILE)
        self._watch_after = 0.0
        self.live = free_live.LiveFinder(
            lambda: cfg.DATA_DIR / "free_live.json", lambda: free_live.LiveOptions.from_settings(self.settings),
            on_change=self._live_changed, on_look=self._live_look, count=self._count_achievements,
            catalog_on=lambda: self.settings.catalog_cache and self._catalog() is not None, take_apps=take_apps, take_packages=take_packages,
            rests=lambda: self.rests())
        self.dlc = free_dlc.DlcFinder(
            lambda: cfg.DATA_DIR / free_dlc.FILE_NAME, lambda: free_dlc.options_from(self.settings),
            games=self._dlc_games, wanted=lambda: self.session().is_configured or self.saved_login(),
            rests=lambda: self.held or self.rests(), on_change=self._live_changed, on_round=self._dlc_round)
        self._live_tries: collections.Counter = collections.Counter()
        self._claim_init()

        self._paint = threading.Condition()
        self._dirty_view = self._dirty_status = False
        self.visible = False                      # a page is showing the list
        self._painter: Optional[threading.Thread] = None

    # -- small helpers ---------------------------------------------------------------------------
    def t(self, key: str, **kw: Any) -> str:
        return self._tr()(key, **kw)

    def notice(self, text: str, error: bool = False) -> None:
        self._emit("notice", (text, error))

    def tell(self, text: str, error: bool = False) -> None:
        """Into the log and as a short message."""
        self.log(text)
        self.notice(text, error)

    @property
    def status(self) -> FreeStatus:
        return self._status

    @property
    def view(self) -> FreeView:
        return self._view

    def _set(self, **values: Any) -> None:
        with self._lock:
            self._status = replace(self._status, **values)
        with self._paint:
            self._dirty_status = True
            self._paint.notify_all()

    def _changed(self) -> None:
        """The list looks different now."""
        with self._paint:
            self._dirty_view = True
            self._paint.notify_all()

    def session(self) -> SteamWebSession:
        return SteamWebSession(self.settings.free_sessionid, self.settings.free_steam_login_secure)

    @staticmethod
    def _spawn(name: str, work: Callable[[], None]) -> None:
        threading.Thread(target=work, name=name, daemon=True).start()

    # -- life cycle ------------------------------------------------------------------------------
    def start(self) -> None:
        """Load what the last session knew and start the thread that puts the list together."""
        if self._painter is None:
            self._painter = threading.Thread(target=self._paint_loop, name="free-list", daemon=True)
            self._painter.start()

    def close(self, wait: float = 0.0) -> None:
        self.closed.set()
        self._scan_stop.set()
        self._watch_stop.set()
        self.claim_stop.set()
        self.live.close()
        self.dlc.close()
        with self._paint:
            self._paint.notify_all()
        if wait and self._claim_thread is not None:
            self._claim_thread.join(timeout=wait)

    def _paint_loop(self) -> None:
        self._set(skipped=self._skipped_count())
        self.reload_from_cache()
        ready_at = 0.0
        while not self.closed.is_set():
            with self._paint:
                self._paint.wait_for(lambda: self._dirty_view or self._dirty_status or self.closed.is_set())
                status, self._dirty_status = self._dirty_status, False
            if self.closed.is_set():
                return
            if status:
                self._count_client_only()
                self._emit("status", self._status)
            left = ready_at - time.monotonic()
            if self._dirty_view and left <= 0:
                self._dirty_view = False
                began = time.monotonic()
                try:
                    self._view = self._build_view()
                    self._emit("view", self._view)
                except Exception as exc:  # noqa: BLE001 - the next change tries again
                    dlog_warn("free", f"list: {exc.__class__.__name__}: {exc}")
                cost = time.monotonic() - began
                # A long list must not eat the window's time while packages stream in.
                ready_at = time.monotonic() + max(0.25 if self.visible else 2.0, 6 * cost)
            else:
                self.closed.wait(min(0.2, max(0.05, left)))

    # -- another Steam account -----------------------------------------------------------------------
    @property
    def working(self) -> bool:
        """Something still asks Steam or writes files with the present login."""
        return bool(self.claiming or self.scanning or self._status.watching or self._single_keys)

    def hold(self, on: bool) -> None:
        """Stop everything and start nothing until ``hold(False)``."""
        self.held = on
        if on:
            self.stop_claiming()
            self._scan_stop.set()

    def _blocked(self) -> bool:
        if self.held:
            self.notice(self.t("acc_busy"), True)
        return self.held

    def account_changed(self) -> None:
        """The files belong to another account now: forget what was only known about the last one."""
        with self._lock:
            self.states, self.imported, self.store_search = {}, [], True
        steam_login.set_renewable(None)
        self._userdata = None
        self.forget_owned()
        self.watch_state = free_watch.load_watch_state(cfg.FREE_WATCH_FILE)
        self._watch_after = 0.0
        self._live_tries.clear()
        self.dlc.reread()
        self._set(claimed=0, imported=0, skipped=self._skipped_count())
        self._drop_list()
        self.reload_from_cache()

    def tick(self, now: float) -> None:
        """Once a second from the engine: watcher, play check, running time for the estimate."""
        self._check_play(now)
        self._tick_claimer(now)
        if self.net_gone():             # v2.5.1: a claim run waits by itself, nothing new begins
            return
        self._maybe_watch(now)
        self._renew_login_early()
        if not self.held:
            self.live.tick()
            self.dlc.tick()

    # -- options -----------------------------------------------------------------------------------
    def options_changed(self, keys: Iterable[str]) -> None:
        keys, s = set(keys), self.settings
        if keys & SCAN_KEYS:
            self._drop_list()
            self.reload_from_cache()
        if keys & VERDICT_KEYS:
            self.forget_owned()
            self._changed()
        if keys & REFINE_KEYS:
            self.refine.set_options(ff.RefineOptions.from_settings(s))
            self._load_refine_details()
            self._changed()
        if keys & LIVE_KEYS:
            if "free_live" in keys:
                self.log(self.t("fl_on", n=s.free_live_minutes) if s.free_live else self.t("fl_off"))
            self.live.options_changed()
        if keys & DLC_KEYS:
            self.dlc.options_changed()
        if "free_watch_hours" in keys:
            self.log(self.t("free_watch_on", hours=s.free_watch_hours) if s.free_watch_hours > 0
                     else self.t("free_watch_off"))
            self._set()
        if keys & {"steam_path", "free_steam_login_secure"}:
            self._userdata = None
            self.forget_owned()
            self._changed()
        if "language" in keys:
            self._changed()

    def sort_changed(self, before: str) -> None:
        """Another order of the list; only "most achievements" needs other data from the scan."""
        s = self.settings
        if s.free_sort_by == "random":
            self.seed = int(time.time() * 1000) & 0x7FFFFFFF
        if scan_sort_for(s.free_sort_by, s.free_store_sort_by) != scan_sort_for(before, s.free_store_sort_by):
            self._drop_list()
            self.reload_from_cache()
        else:
            self._changed()

    def current_filter(self) -> FreeSearchFilter:
        s = self.settings
        return FreeSearchFilter(
            include_games=s.free_include_games, include_demos=s.free_include_demos, include_dlc=s.free_include_dlc,
            include_software=s.free_include_software, include_soundtracks=s.free_include_soundtracks,
            include_mods=s.free_include_mods, include_playtests=s.free_include_playtests,
            only_achievements=s.free_only_achievements, only_trading_cards=s.free_only_trading_cards,
            term=s.free_search_term, sort_by=scan_sort_for(s.free_sort_by, s.free_store_sort_by),
            skip_owned=s.free_skip_owned)

    def has_source(self) -> bool:
        flt = self.current_filter()
        return bool(flt.selected_category1()) or flt.all_types_selected()

    # -- what the account owns ---------------------------------------------------------------------
    def forget_owned(self, steam: bool = True) -> None:
        self._history_cache = None
        if steam:
            self._owned_cache = None

    def _read_owned(self) -> tuple[set[int], set[int]]:
        apps = own_appids(self._games() or ())
        subs: set[int] = set()
        steam = find_steam_folder(self.settings.steam_path)
        if steam is not None:
            steam_apps, steam_subs = owned_packages(steam)
            apps |= steam_apps
            subs |= steam_subs
        ud = self._userdata if self.settings.free_owned_from_steam else None
        if ud is not None:
            apps |= ud.owned_apps
            subs |= ud.owned_subs
            dlc_sets.set_owned(ud.owned_apps)
        return apps, subs

    def owned(self) -> tuple[set[int], set[int], ClaimedHistory]:
        now = time.monotonic()
        if self._owned_cache is None or now - self._owned_cache[0] >= 30.0:
            self._owned_cache = (now, *self._read_owned())
        if self._history_cache is None or now - self._history_cache[0] >= 2.0:
            self._history_cache = (now, self.history())
        return self._owned_cache[1], self._owned_cache[2], self._history_cache[1]

    def history(self) -> ClaimedHistory:
        with self._claimed_lock:
            return load_claimed(cfg.CLAIMED_FREE_FILE)

    def edit_history(self, change: Callable[[ClaimedHistory], Any]) -> Any:
        """Read, change and save the history in one go; ``False`` as answer = nothing to save."""
        with self._claimed_lock:
            # While packages are being added, the claimer's own copy is the truth.
            hist = self._live if self._live is not None else load_claimed(cfg.CLAIMED_FREE_FILE)
            answer = change(hist)
            if answer is not False:
                save_claimed(hist, cfg.CLAIMED_FREE_FILE)
        self.forget_owned(steam=False)
        return answer

    def _skipped_count(self) -> int:
        try:
            return len(self.history().skipped)
        except Exception:  # noqa: BLE001 - a broken file must not stop the page
            return 0

    # -- the list ------------------------------------------------------------------------------------
    def _drop_list(self) -> None:
        with self._lock:
            self._generation += 1
            self._scan_stop.set()
            self.items, self.total, self.complete = [], 0, False

    def _loaded_cache(self) -> FreePackageCache:
        if self.cache is None:
            self.cache = load_free_cache(cfg.FREE_CACHE_FILE)
        return self.cache

    def reload_from_cache(self) -> None:
        """Show at once what an earlier scan has found for these filters."""
        flt = self.current_filter()
        entry = cached_kinds_view(flt, self._loaded_cache())
        with self._lock:
            self.items, self.complete = list(entry.items), entry.complete
            self.total = max(entry.total, len(entry.items))
        if entry.items:
            if not self.claiming:
                self._set(line=self.t("free_cache_loaded", loaded=f"{len(entry.items):,}", total=f"{self.total:,}",
                                      state=self.t("free_cache_complete" if entry.complete else "free_cache_partial"),
                                      top=self._top(entry.items)))
            self._load_refine_details()
        self._changed()

    @staticmethod
    def _top(items: list[FreeItem]) -> str:
        best = next((it for it in items if it.achievements), None)
        if best is not None:
            return f"🏆 {best.achievements:,} {best.display_name[:28]}"
        return items[0].display_name[:28] if items else "–"

    def filtered_out(self, item: FreeItem) -> Optional[tuple[str, str]]:
        """Wish list, ignore list and the fine filter; unknown details leave out nothing here."""
        s = self.settings
        hit = list_filter_reason(item.filter_appid, item.subid, self._userdata, skip_ignored=s.free_skip_ignored,
                                 only_wishlist=s.free_only_wishlist)
        if hit is None and not s.free_include_demos and item.appid is not None and demo_check.type_of(item.appid) == "demo":
            hit = FILTER_DEMO, claim_reason.DEMO         # v4.0.6: known from Steam, whatever the search thought
        return hit if hit is not None else self.refine.reason(item.filter_appid)

    def _classify(self, item: FreeItem, state: Optional[tuple[str, str]], owned_apps: set[int], owned_subs: set[int],
                  hist: ClaimedHistory) -> tuple[str, str]:
        skipped = hist.skipped.get(item.key)
        if skipped is not None and skipped.category == SKIP_CAT_OWNED:
            skipped = None
        busy = (CLAIM_CLAIMING, CLAIM_CHECKING, CLAIM_OK, CLAIM_OWNED)
        if skipped is not None and (state is None or state[0] not in busy):
            return CLAIM_SKIPPED, skipped.reason     # saved as skipped beats an older "error" from this session
        if state is not None:
            return state
        if (item.appid is not None and (item.appid in owned_apps or item.appid in hist.appids)
                or item.subid is not None and (item.subid in owned_subs or item.subid in hist.subids)):
            return CLAIM_OWNED, "already in library"
        joined = hist.playtests.get(item.playtest_of) if item.playtest_of is not None else None
        if joined is not None:
            return CLAIM_OWNED, PLAYTEST_GRANTED_TEXT if joined[0] == PLAYTEST_GRANTED else PLAYTEST_REQUESTED_TEXT
        filtered = self.filtered_out(item)
        return (CLAIM_SKIPPED, filtered[1]) if filtered is not None else (WAITING, "")

    def _build_view(self) -> FreeView:
        with self._lock:
            catalog_items, states = list(self.items), dict(self.states)
            # Only a search that is not through yet leaves something out there to load.
            missing = 0 if self.complete else max(0, self.total - len(self.items))
            complete = self.complete
            imported = list(self.imported)
        owned_apps, owned_subs, hist = self.owned()
        groups: dict[str, list[Entry]] = {"active": [], "open": [], "done": [], "owned": []}
        place = {WAITING: "open", CLAIM_OWNED: "owned", CLAIM_OK: "done", CLAIM_SKIPPED: "done"}
        seen: set[str] = set()
        for item in [FreeItem(subid=sid, source="import") for sid in imported] + self.live_items() + catalog_items:
            if item.key in seen:
                continue
            seen.add(item.key)
            if len(seen) % 64 == 0:
                breathe()
            code, detail = self._classify(item, states.get(item.key), owned_apps, owned_subs, hist)
            groups[place.get(code, "active")].append((item, code, detail))
        entries = groups["active"] + groups["open"] + groups["done"] + groups["owned"]
        done = len(groups["done"]) + len(groups["owned"])
        known = [e[0].achievements for e in groups["open"] if e[0].achievements is not None]
        if known:
            some = [a for a in known if a > 0]
            self._open_ach_share, self._open_avg_ach = len(some) / len(known), sum(some) / len(some) if some else 12.0
        loaded = len(entries)      # finds of the listener, free DLCs and imports are in the list as well
        grand_total = loaded + missing
        shown = free_live.finds_first(sort_view_entries(entries, self.settings.free_sort_by, self.seed),
                                      self.front(), lambda e: e[0].key if e[1] == WAITING else "")
        return FreeView(shown, count_status_tabs(entries),
                        loaded, grand_total, done, len(entries) - done, complete,
                        self._eta(grand_total - done) if entries else ("–", "", ""))

    # -- remaining time --------------------------------------------------------------------------------
    def _eta(self, still_open: int) -> tuple[str, str, str]:
        t = self.t
        with self._eta_lock:
            est = estimate_free_eta(max(0, still_open), self.settings, self._eta_stats(), running_now=self.claiming)
        self._last_eta = est
        if est.done:
            return t("eta_done"), "", ""
        if est.endless or est.finish_ts is None:
            return "–", "", ""
        value = ("" if est.confidence == CONF_EXACT else "~") + format_eta_duration(self._tr(), est.remaining_seconds)
        when = format_eta_finish(self._tr(), est.finish_ts)
        rate = est.rate_per_hour or 0
        sub = t("eta_finish_rate", when=when, rate=f"{rate:.0f}" if rate >= 10 else f"{rate:.1f}",
                conf=t("eta_conf_" + est.confidence)) if rate > 0 else t("eta_finish_at", when=when)
        return value, sub, self._explain(est)

    def _explain(self, est: EtaEstimate) -> str:
        """Every step of the estimate in plain words."""
        t, tr, st = self.t, self._tr(), est.stages
        if not st:
            return ""
        lines = [t("eta_tip_title"), t("eta_tip_open", open=f"{int(st['open']):,}"),
                 t("eta_tip_mix", claims=f"{round(st['claims']):,}", skips=f"{round(st['skips']):,}",
                   pct=f"{st['skip_share'] * 100:.1f}"),
                 t("eta_tip_rate", steam=f"{st['steam_rate']:.0f}", rate=f"{st['claim_rate']:.1f}",
                   hours=f"{st['obs_hours']:.0f}"),
                 t("eta_tip_skip", sec=f"{st['skip_sec']:.1f}")]
        if est.work_seconds is not None:
            lines.append(t("eta_tip_work", dur=format_eta_duration(tr, est.work_seconds)))
        lines.append(t("eta_tip_rhythm", pct=f"{est.uptime * 100:.0f}", dur=format_eta_duration(tr, est.remaining_seconds))
                     if est.uptime is not None else t("eta_tip_no_rhythm"))
        if est.low_seconds is not None and est.high_seconds is not None:
            lines.append(t("eta_tip_range", low=format_eta_duration(tr, est.low_seconds),
                           high=format_eta_duration(tr, est.high_seconds)))
        return "\n".join(lines)

    def _save_eta(self) -> None:
        try:
            save_eta_stats(self._eta_stats(), cfg.ETA_STATS_FILE)
        except OSError:
            pass

    # -- Store scan ------------------------------------------------------------------------------------
    @property
    def scanning(self) -> bool:
        return self._status.scanning

    def toggle_scan(self) -> None:
        if self.scanning:
            self._scan_stop.set()
        else:
            self.scan(by_hand=True)

    def scan(self, fresh: bool = False, by_hand: bool = False) -> bool:
        """Search the whole Store; carries on where the last search stopped, or from the start (``fresh``).

        ``by_hand``: somebody clicked, so the result is also told while the status line belongs to the claimer."""
        if self._blocked():
            return False
        if not self.has_source():
            self.notice(self.t("free_need_source"), True)
            return False
        with self._lock:
            if self.scanning or self.closed.is_set():
                return False
            self._set(scanning=True)
        self._spawn("free-scan", lambda: self._scan(fresh, by_hand))
        return True

    def _scan(self, fresh: bool, by_hand: bool = False) -> None:
        t, s, flt = self.t, self.settings, self.current_filter()
        generation = self._generation
        stop = self._scan_stop = threading.Event()
        began, before = time.monotonic(), 0 if fresh else len(self.items)
        self._line(t("free_searching_ach" if flt.sort_by == SORT_MOST_ACHIEVEMENTS else "free_searching"))
        extra = self._catalog_items(flt)
        if extra:     # what the catalog already knows shows up at once, the Store search adds the rest
            with self._lock:
                self.items = self._with_extra([] if fresh else self.items, extra, flt.sort_by)
                self.total = max(self.total, len(self.items))
            self._changed()
            self._line(t("free_catalog_instant", n=f"{len(extra):,}"))

        def on_page(loaded: int, total: int, _new: list[FreeItem], found: list[FreeItem], complete: bool) -> None:
            if generation != self._generation:
                return
            shown = self._with_extra(found, extra, flt.sort_by)
            with self._lock:
                self.items, self.total, self.complete = shown, max(total, loaded), complete
            self._changed()
            whole = max(total, loaded)
            line = t("free_stream_live", loaded=f"{loaded:,}", total=f"{whole:,}",
                     percent=round(min(1.0, loaded / max(1, total)) * 100), top=self._top(shown))
            got = max(0, loaded - before)
            left = estimate_scan_eta(got, max(got, whole - before), time.monotonic() - began)
            if left is not None and not complete:
                line += t("free_scan_eta_suffix", dur=format_eta_duration(self._tr(), left.remaining_seconds))
            self._line(line)

        logged: list = ["", 0]

        def on_wait(kind: str, seconds: float, attempt: int, loaded: int, total: int) -> None:
            key = {"rate_limit": "free_scan_rate_limit", "offline": "free_scan_offline"}.get(kind, "free_scan_retry")
            line = t(key, attempt=attempt, loaded=f"{loaded:,}", total=f"{total:,}", clock=format_clock(seconds))
            if logged != [kind, attempt] and not (kind == "offline" and logged[0] == "offline"):
                logged[:] = [kind, attempt]
                self.log(line)
            self._line(line)

        entry = error = None
        try:
            entry = stream_all_kinds(flt, self._loaded_cache(), cache_path=cfg.FREE_CACHE_FILE, force_refresh=fresh,
                                     api_key=s.api_key, steam_id=s.steam_id, fetch_achievements=True, page_size=100,
                                     save_every_pages=5, stop_event=stop, on_page=on_page, on_wait=on_wait,
                                     connectivity_fn=internet_available)
        except Exception as exc:  # noqa: BLE001 - shown to the user, the app goes on
            error = str(exc) or exc.__class__.__name__
        same = generation == self._generation
        if same and entry is not None:
            shown = self._with_extra(entry.items, self._catalog_items(flt) if entry.complete else [], flt.sort_by)
            added = len(shown) - len(entry.items)
            if added:
                self.log(t("free_catalog_added", n=f"{added:,}"))
            with self._lock:
                self.items, self.complete = shown, entry.complete
                self.total = max(entry.total, len(shown))
            view = self._build_view()      # the same numbers as on the page
            line = t("free_stream_done" if entry.complete else "free_cache_loaded", loaded=f"{view.loaded:,}",
                     total=f"{view.total:,}", top=self._top(shown), open=f"{view.open:,}",
                     owned=f"{view.counts[STATUS_TAB_CLAIMED]:,}", state=t("free_cache_partial"))
            self._line(line)
            self.log(line)
            if by_hand and self.claiming:
                self.notice(line)
            self._load_refine_details()
        elif error:
            self._line(error)
            self.log(f"Free Packages scan error: {error}")
            if by_hand and self.claiming:
                self.notice(error, True)
        self._set(scanning=False)
        self._changed()

    def _line(self, text: str) -> None:
        """Status line of the scan; while packages are being added that line belongs to the claimer."""
        if not self.claiming:
            self._set(line=text)

    def _catalog_items(self, flt: FreeSearchFilter) -> list[FreeItem]:
        """Free apps the whole-Steam catalog knows and that fit the filter; no request to the Store."""
        cat = self._catalog() if self.settings.catalog_cache else None
        if cat is None:
            return []
        try:
            wanted = {catalog.FREE_KINDS[k] for k, on in (
                ("games", flt.include_games), ("demos", flt.include_demos), ("dlc", flt.include_dlc),
                ("software", flt.include_software), ("soundtracks", flt.include_soundtracks),
                ("mods", flt.include_mods)) if on}
            found = catalog.free_candidates(cat, wanted, only_achievements=flt.only_achievements,
                                            only_cards=flt.only_trading_cards, term=flt.term)
            if not found:
                return []
            owned_apps, _subs, hist = self.owned()
            counts = cat.known_counts()
            return [FreeItem(appid=appid, subid=package or None, name=name, source="catalog",
                             achievements=counts.get(appid)) for appid, package, name in found
                    if not (flt.skip_owned and (appid in owned_apps or appid in hist.appids))]
        except Exception as exc:  # noqa: BLE001 - the Store search alone is enough
            dlog_warn("free", f"catalog items: {exc}")
            return []

    @staticmethod
    def _with_extra(items: list[FreeItem], extra: list[FreeItem], sort_by: str) -> list[FreeItem]:
        seen = {it.appid for it in items if it.appid is not None}
        add = [it for it in extra if it.appid not in seen]
        return sort_free_items(list(items) + add, sort_by) if add else list(items)

    def catalog_changed(self) -> None:
        """The catalog has new achievement counts: they need not be asked again."""
        cat = self._catalog()
        if cat is not None and self.settings.catalog_cache:
            catalog.merge_into_free_cache(cat.known_counts(), self._loaded_cache().achievements)
            self._changed()

    def catalog_touched(self) -> None:
        """Something in the catalog became free, or no longer is."""
        self._changed()

    def rescan(self, *, search: bool, details: bool, auto_skips: bool, manual_skips: bool) -> None:
        """"Reload": forget the chosen parts, then search the whole Store from zero. Added titles stay."""
        if self.claiming or self.scanning:
            self.notice(self.t("busy_free"), True)
            return
        files = 0
        if search:
            self.cache = FreePackageCache()
            files += self._delete(cfg.FREE_CACHE_FILE)
        if details:
            self._details = None
            files += self._delete(cfg.CACHE_DIR / "appdetails_cache.json")
        self._userdata = None
        kinds = [*(RETRY_ALL_CATEGORIES if auto_skips else ()), *((SKIP_CAT_MANUAL,) if manual_skips else ())]
        dropped = self.edit_history(lambda h: sum(h.unskip_category(c) for c in kinds) or False) if kinds else 0
        self.forget_owned()
        self._drop_list()
        with self._lock:
            self.states.clear()
        text = self.t("free_rescan_wiped", files=files, skips=f"{int(dropped):,}")
        self.log(text)
        self._set(line=text, skipped=self._skipped_count())
        self._changed()
        self.scan(fresh=True)

    @staticmethod
    def _delete(path) -> int:
        try:
            return int(bool(cache_store.delete(path)))
        except Exception as exc:  # noqa: BLE001
            dlog_warn("free", f"Could not delete cache {path.name}: {exc}")
            return 0

    def clear_history(self) -> None:
        """Forget what was added and skipped, and the scanned list."""
        if self.claiming or self.scanning:
            self.notice(self.t("busy_free"), True)
            return
        with self._claimed_lock:
            save_claimed(ClaimedHistory(), cfg.CLAIMED_FREE_FILE)
        self.cache = FreePackageCache()
        save_free_cache(self.cache, cfg.FREE_CACHE_FILE)
        self.forget_owned()
        self._drop_list()
        with self._lock:
            self.states.clear()
        text = self.t("free_history_cleared")
        self._set(claimed=0, skipped=0, line=text)
        self._changed()
        self.tell(text)

    def set_imported(self, subids: Iterable[int]) -> None:
        with self._lock:
            self.imported = list(dict.fromkeys(subids))
        self._set(imported=len(self.imported))
        self._changed()

    # -- skipping ----------------------------------------------------------------------------------------
    def skip(self, item: FreeItem) -> None:
        """Leave one package out, also while packages are being added."""
        reason = self.t("free_manual_skip_reason")

        self.edit_history(lambda h: h.record_skipped(item, reason, category=SKIP_CAT_MANUAL, attempts=1))
        with self._lock:
            self.states[item.key] = (CLAIM_SKIPPED, reason)
        self._set(skipped=self._skipped_count())
        self._changed()
        ids = " / ".join(f"{k} {v}" for k, v in (("App", item.appid), ("Sub", item.subid)) if v is not None)
        self.tell(self.t("free_manual_skipped_log", name=item.display_name, id_label=ids or item.key))

    def unskip(self, key: str) -> None:
        entry = self.edit_history(lambda h: h.unskip(key) or False)
        if not entry:
            return
        with self._lock:
            self.states.pop(key, None)
        self._set(skipped=self._skipped_count())
        self._changed()
        self.tell(self.t("free_skipped_retried_one", name=entry.display_name))

    def skipped_kinds(self) -> dict[str, int]:
        """How many packages are skipped for which reason."""
        return dict(collections.Counter(e.category for e in self.history().skipped.values()))

    def retry_skipped(self, kinds: Iterable[str] = RETRY_ALL_CATEGORIES) -> int:
        wanted = set(kinds)

        def change(hist: ClaimedHistory) -> Any:
            keys = [k for k, e in hist.skipped.items() if e.category in wanted]
            for k in keys:
                hist.unskip(k)
            return keys or False

        keys = self.edit_history(change) or []
        with self._lock:
            for k in keys:
                self.states.pop(k, None)
        if keys:
            self._set(skipped=self._skipped_count())
            self._changed()
        self.tell(self.t("free_skipped_retried_many", count=len(keys)))
        return len(keys)

    def skip_entry(self, key: str) -> Optional[SkippedEntry]:
        return self.history().skipped.get(key)

    # -- fine filter ---------------------------------------------------------------------------------------
    def _load_refine_details(self) -> None:
        """Ask Steam in the background about listed titles the catalog cannot answer yet."""
        if not self.refine.options.active or self.closed.is_set():
            return
        with self._lock:
            if self._refining:
                self._refine_again = True
                return
            ids = [it.filter_appid for it in self.live_items() + self.items if it.filter_appid is not None]
            if not self.refine.missing(ids):
                return
            self._refining, self._refine_again = True, False

        def on_batch(done: int, total: int) -> None:
            self._set(refining=self.t("ff_loading", done=f"{done:,}", total=f"{total:,}"))
            self._changed()

        def work() -> None:
            try:
                ok = self.refine.load(ids, stop=self.closed, on_batch=on_batch)
            except Exception as exc:  # noqa: BLE001 - a filter must never take the app down
                dlog_warn("free", f"fine filter: {exc}")
                ok = False
            with self._lock:
                self._refining = False
            self._set(refining="" if ok else self.t("ff_load_failed"))
            self._changed()
            if ok and self._refine_again:
                self._load_refine_details()

        self._spawn("free-fine-filter", work)

    # -- giveaway watcher ------------------------------------------------------------------------------------
    def _maybe_watch(self, now: float) -> None:
        s = self.settings
        if self.rests() or s.free_watch_hours <= 0 or self._status.watching or self.claiming or now < self._watch_after \
                or not self.watch_state.is_due(s.free_watch_hours):
            return
        if s.free_watch_claim and self._playing_now():
            self._watch_after = now + 60.0     # you are playing: look again in a minute
            return
        self.watch_now(manual=False)

    def _playing_now(self) -> bool:
        s = self.settings
        if not s.free_pause_when_playing or play_detect.env_disabled():
            return False
        return bool(play_detect.PlayDetector(s.pause_ignore).foreign(set(self._active_appids())))

    def watch_now(self, manual: bool = True) -> None:
        """Ask Steam for current giveaways and add the new ones."""
        if self._status.watching or self._blocked():
            return
        if self.claiming:
            if manual:
                self.notice(self.t("busy_free"), True)
            return
        self._watch_stop.clear()
        self._set(watching=True)
        self._spawn("free-watch", self._watch)

    def stop_watching(self) -> None:
        """A look that is already running ends before the next package."""
        self._watch_stop.set()

    def _watch(self) -> None:
        t, session = self.t, self.session()
        claim = bool(self.settings.free_watch_claim) and session.is_configured
        results: dict[str, str] = {}
        items: list[FreeItem] = []
        try:
            items = free_watch.find_giveaways()
            new = free_watch.select_new_giveaways(items, self.history(), set(self.owned()[0]))
            self.tell(t("free_watch_found", total=len(items), new=len(new)))
            if new and not claim:
                names = ", ".join(i.display_name for i in new[:10])
                self.log(t("free_watch_report_only" if self.settings.free_watch_claim else "free_watch_report",
                           names=names))
                results.update((i.key, "found") for i in new)
            for item in new if claim else []:
                if self.closed.is_set() or self.held or self._watch_stop.is_set():
                    break
                if self.claiming:
                    self.log(t("free_watch_pipeline_took_over"))
                    break
                stop_line = self._watch_one(item, session, results)
                if stop_line:
                    self.log(stop_line)
                    break
                self._breathe()
        except FreePackagesError as exc:
            self.tell(t("free_watch_error", error=str(exc)), True)
        except Exception as exc:  # noqa: BLE001 - the watcher simply tries again next time
            dlog_warn("free", f"watcher: {exc.__class__.__name__}: {exc}")
        finally:
            self.watch_state.remember(items, results)
            try:
                free_watch.save_watch_state(self.watch_state, cfg.FREE_WATCH_FILE)
            except OSError:
                pass
            if CLAIM_OK in results.values():
                self.forget_owned(steam=False)
                self._changed()
            self._set(watching=False)
        if CLAIM_OK in results.values():
            self.follow_dlcs()

    def _watch_one(self, item: FreeItem, session: SteamWebSession, results: dict[str, str]) -> str:
        """Add one giveaway; a text means: stop here for now."""
        t, s = self.t, self.settings
        if s.free_window_limit > 0 and self.history().window_count(s.free_window_minutes) >= s.free_window_limit:
            return t("free_watch_window_full")
        if item.subid is None and item.appid is not None:
            item.subid, status = resolve_free_subid(item.appid, session)
            if status == CLAIM_AUTH_ERROR:
                return t("free_auth_failed")
            if status == CLAIM_OWNED:
                results[item.key] = CLAIM_OWNED
                return ""
        if item.subid is None:
            results[item.key] = CLAIM_SKIPPED
            self.log(t("free_single_failed", name=item.display_name, detail=no_free_sub_detail(item.appid)[1]))
            return ""
        status, detail = claim_free_license(item.subid, session)
        results[item.key] = status
        if status == CLAIM_OK:
            self.edit_history(lambda h: h.record_success(item))
            self.log(t("free_watch_claimed", name=item.display_name))
            self._set(claimed=self._status.claimed + 1)      # v2.9.6: the phone hears of these as well
            self._added(item)
        elif status == CLAIM_OWNED:
            self.edit_history(lambda h: h.record_skipped(item, detail, category=SKIP_CAT_OWNED))
            self.log(t("free_single_owned", name=item.display_name))
        elif status in (CLAIM_RATE_LIMITED, CLAIM_OFFLINE, CLAIM_AUTH_ERROR):
            return t({CLAIM_RATE_LIMITED: "free_watch_window_full", CLAIM_OFFLINE: "free_watch_offline",
                      CLAIM_AUTH_ERROR: "free_auth_failed"}[status])
        else:
            self.log(t("free_single_failed", name=item.display_name, detail=detail))
        return ""

    def _breathe(self) -> None:
        self._watch_stop.wait(max(0.5, float(self.settings.free_request_delay)))      # close() sets it as well

    # -- Steam's list of changes ---------------------------------------------------------------------------------
    def live_items(self) -> list[FreeItem]:
        """What the listener has found and the chosen filters want."""
        return self.live.items(self.current_filter()) + self.dlc_items()

    def _count_achievements(self, ids: list[int]) -> dict[int, int]:
        return fetch_free_achievement_counts(ids, self.settings.api_key, self.settings.steam_id, stop_event=self.closed)

    def _live_changed(self) -> None:
        self._set()
        self._changed()

    def _live_look(self, look: free_live.Look) -> None:
        """The listener is back: report what is new, and add it when that is wanted without "Start"."""
        if self.closed.is_set():
            return
        s, open_now = self.settings, self._open_finds()
        fresh = {f.subid: f for f in look.fresh}
        new = [i for i in open_now if i.subid in fresh]
        if new:
            self._load_refine_details()
            timed = [i for i in new if fresh[i.subid].ends]
            names = ", ".join(i.display_name for i in new[:10]) + (" …" if len(new) > 10 else "")
            text = self.t("fl_found", n=len(new), names=names)
            self.log(text)
            if s.free_live_tell == free_live.FIRST_ALL or s.free_live_tell == free_live.FIRST_TIMED and timed:
                self.notice(text)
        if s.free_live_claim and open_now:
            self._add_finds(open_now)

    def _open_finds(self) -> list[FreeItem]:
        owned_apps, owned_subs, hist = self.owned()
        return [i for i in self.live.items(self.current_filter())
                if self._classify(i, self.states.get(i.key), owned_apps, owned_subs, hist)[0] == WAITING]

    def _add_finds(self, items: list[FreeItem]) -> None:
        """Add finds on their own; a running claimer takes them from the top of the list itself."""
        session = self.session()
        with self._lock:
            if (self.claiming or self._status.watching or self.held or self.closed.is_set()
                    or self.rests() or not session.is_configured or self._playing_now()):
                return
            self._watch_stop.clear()
            self._set(watching=True)
        results: dict[str, str] = {}
        try:
            for item in items:
                if self.closed.is_set() or self.held or self.claiming or self._watch_stop.is_set():
                    break
                if self._live_tries[item.key] >= 3 or self.filtered_out(item) is not None:
                    continue
                self._live_tries[item.key] += 1
                stop_line = self._watch_one(item, session, results)
                if item.dlc_of is not None and item.subid is None and results.get(item.key) == CLAIM_SKIPPED:
                    category, why = no_free_sub_detail(item.appid)
                    self.edit_history(lambda h, i=item, c=category, w=why: h.record_skipped(i, w, category=c))
                if stop_line:
                    self._live_tries[item.key] -= 1       # Steam's limit, not the package's fault
                    dlog_debug("free", f"live: {stop_line}")
                    break
                self._breathe()
        except FreePackagesError as exc:
            self.log(self.t("free_watch_error", error=str(exc)))
        finally:
            if results:
                self.forget_owned(steam=False)
                self._changed()
            self._set(watching=False)
        if any(i.dlc_of is None and results.get(i.key) == CLAIM_OK for i in items):
            self.follow_dlcs()

    # -- free DLCs of the games in the account ------------------------------------------------------------------
    def dlc_items(self) -> list[FreeItem]:
        return [d.item() for d in self.dlc.rows(self.current_filter())]

    def front(self) -> dict[str, int]:
        """Place of everything that is added before the long list: DLCs of new games, finds, then other DLCs."""
        new = {d.item().key for d in self.dlc.all() if d.new}
        dlcs = self.dlc.front()
        keys = [k for k in dlcs if k in new] + list(self.live.front()) + [k for k in dlcs if k not in new]
        return {key: place for place, key in reversed(list(enumerate(keys)))}

    def _dlc_games(self) -> set[int]:
        return {g.appid for g in self._games() or ()} | set(self.history().appids)

    def _added(self, item: FreeItem) -> None:
        """A package is in the account now. Its free DLCs are looked up at once, so they come right behind it."""
        self._hand_over(item)
        if item.appid is None or item.dlc_of is not None:
            return
        fresh = self.dlc.added(item.appid)
        if not fresh:
            return
        back = {d.item().key for d in fresh}

        def unskip(h: ClaimedHistory) -> bool:     # they waited for exactly this game
            keys = [k for k in back if k in h.skipped and h.skipped[k].category == SKIP_CAT_BASE_GAME]
            for key in keys:
                h.unskip(key)
            return bool(keys)

        self.edit_history(unskip)
        with self._lock:
            for key in back:
                if self.states.get(key, ("",))[0] == CLAIM_SKIPPED:
                    self.states.pop(key)
        self.log(self.t("fd_found_for", game=item.display_name, n=len(fresh), names=self._dlc_names(fresh)))

    @staticmethod
    def _dlc_names(dlcs: list[free_dlc.Dlc]) -> str:
        return ", ".join(d.name or str(d.appid) for d in dlcs[:10]) + (" …" if len(dlcs) > 10 else "")

    def _dlc_round(self, fresh: list[free_dlc.Dlc]) -> None:
        """The finder went through some games: report, tidy up, add what should not wait for "Start"."""
        if self.closed.is_set():
            return
        owned_apps, _subs, hist = self.owned()
        open_now = {i.key for i in self._open_dlcs()}
        shown = [d for d in fresh if d.item().key in open_now]
        if shown:
            self._load_refine_details()
            text = self.t("fd_found", n=f"{len(shown):,}", names=self._dlc_names(shown))
            self.log(text)
            if self.settings.free_dlc_tell:
                self.notice(text)
        there = [d.item().key for d in self.dlc.all() if d.appid in owned_apps and d.item().key in hist.skipped]
        if there:                                  # added in Steam itself meanwhile
            self.edit_history(lambda h: len([h.unskip(k) for k in there]))
            self._changed()
        self.follow_dlcs()
        self._open_in_steam()

    def _open_dlcs(self, new_only: bool = False) -> list[FreeItem]:
        owned_apps, owned_subs, hist = self.owned()
        new = {d.appid for d in self.dlc.all() if d.new}
        return [i for i in self.dlc_items() if (not new_only or i.appid in new)
                and self._classify(i, self.states.get(i.key), owned_apps, owned_subs, hist)[0] == WAITING]

    def follow_dlcs(self) -> None:
        """Add free DLCs without "Start". A running claimer takes them from the top of the list itself."""
        how = self.settings.free_dlc_claim
        if how == free_dlc.OFF or self.claiming:
            return
        items = self._open_dlcs(how == free_dlc.NEW)
        if items:
            self._add_finds(items)

    def client_only(self) -> list[free_dlc.Dlc]:
        """Free DLCs without a package on the web: only Steam's own program can add them."""
        owned_apps, _subs, hist = self.owned()
        return [d for d in self.dlc.all() if d.appid not in owned_apps and (
            entry := hist.skipped.get(d.item().key)) is not None and entry.category == SKIP_CAT_NO_FREE_SUB]

    def _count_client_only(self) -> None:
        """Counted here on the list's thread: it reads Steam's files, and the page asks for its text all the time."""
        try:
            self._client_count = len(self.client_only()) if self.settings.free_dlc else 0
        except Exception as exc:  # noqa: BLE001 - only a number; the old one stays
            dlog_warn("free", f"DLCs for Steam: {exc.__class__.__name__}: {exc}")

    def _open_in_steam(self) -> None:
        if not self.settings.free_dlc_steam or self.held or self.rests() or self._playing_now():
            return
        found = next((d for d in self.client_only() if not d.opened), None)     # one per round, and never twice
        if found is not None:
            self.dlc.note_opened(found.appid)
            dlc_sets.opened(found.appid)
            self._open_link(dlc_sets.RUN_LINK.format(found.appid))
            self.log(self.t("fd_opened", name=found.name or found.appid))

    def dlc_text(self) -> str:
        """"12 free DLCs found, 3 only in Steam · 4,000 games still to ask" for the page."""
        t, dlc = self.t, self.dlc
        if not self.settings.free_dlc:
            return t("free_watch_status_off")
        parts = [t("fd_failed", error=dlc.error)] if dlc.error else []
        parts.append(t("fd_numbers", found=f"{len(dlc.all()):,}", client=f"{self._client_count:,}",
                       games=f"{len(dlc.asked):,}"))
        if dlc.left:
            parts.append(t("fd_left", n=f"{dlc.left:,}"))
        return "  ·  ".join(parts)

    def live_text(self) -> str:
        """"Listening · last look 14:20 · 3 finds, 271 not out yet" for the page."""
        t, live = self.t, self.live
        if not self.settings.free_live:
            return t("free_watch_status_off")
        parts = [t("fl_busy") if live.busy else t("fl_failed", error=live.error) if live.error else t("fl_listening")]
        if live.last_check > 0:
            parts.append(t("free_watch_last", when=time.strftime("%d.%m. %H:%M", time.localtime(live.last_check))))
            parts.append(t("fl_numbers", finds=len(live.finds()), waiting=f"{live.waiting:,}"))
        if live.apps_kept:
            parts.append(t("fl_kept", n=f"{live.apps_kept:,}"))
        return "  ·  ".join(parts)

    def watch_text(self) -> str:
        """"Next look at 14:20 · last look …" for the page."""
        t, hours, st = self.t, self.settings.free_watch_hours, self.watch_state
        if self._status.watching:
            text = t("free_watch_checking")
        elif hours <= 0:
            text = t("free_watch_status_off")
        else:
            at = st.next_check_at(hours)
            text = t("free_watch_status_next", when=time.strftime("%H:%M", time.localtime(at)) if at > time.time()
                     else t("free_watch_soon"))
        if st.last_check > 0:
            text += "  ·  " + t("free_watch_last", when=time.strftime("%d.%m. %H:%M", time.localtime(st.last_check)))
        return text

    # -- for the phone remote and the AI access ------------------------------------------------------------------
    STATES = {WAITING: "waiting", CLAIM_CHECKING: "claiming", CLAIM_CLAIMING: "claiming", CLAIM_OK: "claimed",
              CLAIM_OWNED: "claimed", CLAIM_RATE_LIMITED: "cooldown", CLAIM_OFFLINE: "waiting"}

    @staticmethod
    def saved_login() -> bool:
        """Is there a sign-in from the Mini-Browser that new cookies can be read from?"""
        try:
            return os.path.isdir(safe_store.inside(cfg.DATA_DIR, cfg.LOGIN_PROFILE_DIR.name))
        except OSError:
            return False

    def remote_status(self) -> dict:
        counts = collections.Counter(self.STATES.get(code, "skipped") for _i, code, _d in self._view.entries)
        return {"running": self.claiming,
                "available": bool(self.session().is_configured or self.saved_login()),
                "waiting": counts["waiting"] + counts["claiming"] + counts["cooldown"],
                "claimed": counts["claimed"],
                "skipped": counts["skipped"], "total": len(self._view.entries),
                "claimed_session": self._status.claimed,
                "pause_reason": self.t("free_login_paused") if self._status.waits_for_login
                else self.t("free_offline_short") if self.net_gone() else "", "pause_until": None}

    def remote_rows(self, flt: str, query: str) -> list[dict]:
        q, rows = (query or "").strip().lower(), []
        for item, code, detail in self._view.entries:
            state = self.STATES.get(code, "skipped")
            if flt == "waiting" and state not in ("waiting", "claiming"):
                continue
            if flt in ("claimed", "cooldown", "skipped") and state != flt:
                continue
            if q and q not in item.display_name.lower() and q not in str(item.appid or item.subid or ""):
                continue
            rows.append({"appid": item.appid or 0, "subid": item.subid or 0, "name": item.display_name,
                         "state": state, "detail": claim_reason.shown(detail, self.t), "achievements": item.achievements or 0})
        return rows

    # -- the caches behind the list ----------------------------------------------------------------------
    def cache_wiped(self, name: str) -> None:
        """This cache was emptied in the settings: forget what is in memory, too."""
        if name == "free_cache":
            self.cache = FreePackageCache()
            self._drop_list()
        else:
            self._details = self._userdata = None
        self._changed()

    def save_cache(self) -> None:
        if self.cache is not None:
            try:
                save_free_cache(self.cache, cfg.FREE_CACHE_FILE)
            except OSError as exc:
                dlog_warn("free", f"cache not saved: {exc}")

    def rewalk(self) -> bool:
        """Keep the list, walk the Store again from the start and add what is new."""
        if self.scanning or self.claiming:
            return False
        rewalk_free_searches(self._loaded_cache())
        return self.scan()

    def known_apps(self) -> list[tuple[int, str, Optional[int]]]:
        """Every app of all scanned searches with its achievement count (``None`` = not known)."""
        cache = self._loaded_cache()
        return [(it.appid, it.name, it.achievements if it.achievements is not None else cache.achievements.get(it.appid))
                for entry in list(cache.searches.values()) for it in list(entry.items) if it.appid]
