"""The whole-Steam catalog, the Steam-profile check, catalog prices and the refresh rules of
every cache for the windowed engine – no window in here.

A mixin of :class:`headless.Engine`. Everything that changes state runs on the engine thread;
only reading Steam and loading the (big) catalog happen on helper threads, which hand their
answers back with ``post``. A generation number per topic makes late answers of a run that was
started over harmless.

Analogy: the catalog is the phone book of the whole town, the profile check rings every door
once and writes down who is home. Neither may keep the shop (the running games) waiting.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import (ach_extras, ach_reach, bundles, cache_manager as cm, cache_store, catalog, catalog_part, config as cfg, ludusavi, price_target,
               profile_features as pf, store_search as ss)
from .debug_log import dlog_debug, dlog_error, dlog_info, dlog_warn
from .freepackages import AchievementPotential, achievement_potential
from .i18n import TEXTS, decimal_comma
from .library import KIND_FAMILY, own_appids

PROFILE_FILE = "profile_features_cache.json"
MEMORY_KEYS = {"catalog_memory", "catalog_memory_auto_gb", "catalog_memory_entries"}
CATALOG_KEYS = {"catalog_cache", "api_key", "steam_id"}
PROFILE_KEYS = {"ach_count_steam", "profile_scan_scope", "profile_page_delay"}
LIVE_LATER_MAX = 2_000       # changed apps kept while the catalog is being updated
POTENTIAL_SECONDS = 60.0     # the sum over the whole catalog is work: once a minute is enough


def num(t: Any, value: float) -> str:
    """12345 -> "12.345" or "12,345", as the language of the app writes it."""
    text = f"{int(value):,}"
    return text.replace(",", ".") if decimal_comma(t.language) else text


@dataclass(frozen=True)
class CatalogStatus:
    """What the settings and the store search show about the catalog and the profile check."""
    ready: bool = False           # the catalog has apps to search in
    loading: bool = False         # it is being read from the cache
    running: bool = False         # Steam is being asked
    profile_running: bool = False
    prices_running: bool = False
    line: str = ""                # the catalog itself
    library_line: str = ""        # profile check: own games
    rest_line: str = ""           # profile check: the rest of Steam


class CatalogMixin:
    """Expects the attributes of :class:`headless.Engine`, ``self.free`` and ``self.tags``."""
    settings: cfg.Settings
    free: Any
    games: Any

    def _catalog_init(self) -> None:
        self.catalog: Optional[catalog.SteamCatalog] = None
        self._cat_waiting: list[Callable[[], None]] = []
        self._cat_loading = self._cat_running = self._cat_stop = False
        self._cat_gen = 0
        self._cat_later: dict[int, dict] = {}
        self._cat_prog: Optional[catalog.CatalogProgress] = None
        self.profile_cache: Optional[pf.ProfileFeaturesCache] = None
        self.profile_statuses: dict[int, str] = {}
        self._prof_gen = 0
        self._prof_running = self._prof_stop = self._prof_again = False
        self._prices_running = self._prices_stop = False
        self._ludusavi: Optional[ludusavi.Manifest] = None
        self._ludusavi_busy = False
        self._reach = ach_reach.Desk()
        self._rules = dict(self.settings.cache_refresh)
        self._cache_next = 0.0
        self._potential: Optional[tuple[float, AchievementPotential]] = None
        self.extras = ach_extras.Runner(lambda: cfg.CACHE_DIR / ach_extras.CACHE_FILE)

    # -- small helpers ------------------------------------------------------------------------------
    def _num(self, value: float) -> str:
        return num(self.t, value)

    def _web_login(self) -> bool:
        return self.settings.has_web_api and str(self.settings.steam_id).strip().isdigit()

    def _spawn(self, name: str, work: Callable[[], None]) -> None:
        threading.Thread(target=work, name=name, daemon=True).start()

    def _status_changed(self) -> None:
        self._emit("catalog", self.catalog_status())

    def _own_totals(self) -> dict[int, int]:
        return {g.appid: g.achievements_total for g in self.games or () if (g.achievements_total or 0) > 0}

    # -- events of the engine -----------------------------------------------------------------------
    def _catalog_library(self) -> None:
        """The library was read again."""
        self._potential = None
        self.start_profile_scan()
        self._maybe_start_catalog()

    def _catalog_options(self, keys: Iterable[str]) -> None:
        changed, s = set(keys), self.settings
        if "cache_refresh" in changed:
            for doc in cm.CACHES:     # count from now, no refresh burst
                rule = cm.rule_for(s.cache_refresh, doc)
                if rule != cm.rule_for(self._rules, doc) and rule.unit in cm.UNIT_SECONDS:
                    self._mark_refreshed(doc)
            self._rules = dict(s.cache_refresh)
            self._apply_rules()
        if changed & CATALOG_KEYS:
            if s.catalog_cache:
                self._with_catalog(lambda: (self._maybe_start_catalog(), self._scan_again()))
            else:
                self._cat_stop = True
        if changed & MEMORY_KEYS:
            self._catalog_memory()
        if "catalog_prices" in changed:
            self._prices_stop = not s.catalog_prices
            self._maybe_start_prices()
        if changed & PROFILE_KEYS:
            if self._prof_running:     # stop after this page, go on with the new options
                self._prof_stop = self._prof_again = True
            else:
                self.start_profile_scan()
        if changed & (CATALOG_KEYS | PROFILE_KEYS | {"language"}):
            self._status_changed()

    def _catalog_tick(self, now: float) -> None:
        """Once a minute: refresh the caches whose rule is due (only complete, idle ones)."""
        if now < self._cache_next:
            return
        first, self._cache_next = not self._cache_next, now + cm.TICK_SECONDS
        if first:
            return
        if self._holds("scans"):
            return
        rules = self.settings.cache_refresh
        if rules:
            refreshed = {}
            for doc in rules:
                refreshed[doc] = stamp = self._refreshed_at(doc)
                if stamp <= 0 and cm.rule_for(rules, doc).unit in cm.UNIT_SECONDS:
                    self._mark_refreshed(doc)
            complete = {"steam_catalog": self.catalog is not None and self.catalog.complete}
            for doc in cm.due_caches(rules, refreshed, complete=complete, busy=self.cache_busy()):
                dlog_info("cache", f"{doc}: refresh by rule")
                self.refresh_cache(doc, manual=False)
        self._maybe_start_prices()

    def _catalog_shutdown(self) -> None:
        self._cat_stop = self._prof_stop = self._prices_stop = True
        self.save_caches()

    # -- the catalog --------------------------------------------------------------------------------
    @staticmethod
    def catalog_path() -> Path:
        return cfg.CACHE_DIR / catalog.FILE_NAME

    def _with_catalog(self, then: Callable[[], Any]) -> None:
        """Run ``then`` once the catalog is in memory; ~200,000 apps take a few seconds to read."""
        if self.catalog is not None:
            then()
            return
        self._cat_waiting.append(then)
        if self._cat_loading:
            return
        self._cat_loading = True
        gen, path = self._cat_gen, self.catalog_path()

        def work() -> None:
            try:
                cat = catalog.load_gently(path)
            except Exception as exc:  # noqa: BLE001 - a broken cache must not end the program
                dlog_error("catalog", f"could not be read: {exc}", exc_info=exc)
                cat = catalog.SteamCatalog(None)
                cat.path = path

            def done() -> None:
                self._cat_loading = False
                waiting, self._cat_waiting = self._cat_waiting, []
                if gen != self._cat_gen:     # deleted or moved meanwhile: read it again
                    for fn in waiting:
                        self._with_catalog(fn)
                    return
                self.catalog = cat
                self.free.catalog_changed()
                for fn in waiting:
                    fn()
                self._status_changed()
                self._catalog_memory()      # the choice changed while it was read

            self.post(done)

        self._spawn("catalog-load", work)
        self._status_changed()

    def _catalog_memory(self) -> None:
        """v4.4.5: read the catalog again if it lies in memory another way than chosen (not during its update)."""
        catalog_part.configure(self.settings)
        cat = self.catalog
        if cat is None or self._cat_running or self._cat_loading or cat.fits_memory():
            return
        cat.save()
        cat.detach()      # a thread that still holds it can read on, but not write
        self.catalog = None
        self._with_catalog(self._status_changed)

    def open_catalog(self) -> None:
        """The store search is on screen: the catalog is needed now."""
        if self.settings.catalog_cache:
            self._with_catalog(self._maybe_start_catalog)
        self._status_changed()

    def _maybe_start_catalog(self) -> None:
        """On: bring the catalog up to date once a day, or finish an interrupted run."""
        if not self.settings.catalog_cache or self._cat_running or self._holds("scans"):
            return
        if self.catalog is None:
            self._with_catalog(self._maybe_start_catalog)
            return
        after = cm.catalog_refresh_after(cm.rule_for(self.settings.cache_refresh, "steam_catalog"))
        if self._web_login() and self.catalog.is_due(refresh_after=after):
            self._start_catalog()

    def update_catalog(self, rebuild: bool = False) -> str:
        """By hand. Returns "" or what is missing. ``rebuild`` starts from zero, profile check included."""
        if not self._web_login():
            return self.t("catalog_need_key")
        self.by_hand("scans")
        if rebuild:
            self._forget("steam_catalog")
            self._forget("profile_features_cache")
            removed = pf.delete_cache(self.catalog_path()) + pf.delete_cache(cfg.CACHE_DIR / PROFILE_FILE)
            dlog_info("catalog", f"catalog + profile cache deleted by user ({removed} file(s))")
            self.log(self.t("catalog_rebuild_log"))
        if not self.settings.catalog_cache:
            self.settings.catalog_cache = True
            cfg.save_settings(self.settings)
        self._with_catalog(self._start_catalog)
        if rebuild:
            self._scan_again()
        self._status_changed()
        return ""

    def _start_catalog(self) -> None:
        cat = self.catalog
        if self._cat_running or cat is None:
            return    # after "rebuild" the end of the old run starts the new one
        gen, key, sid = self._cat_gen, self.settings.api_key, str(self.settings.steam_id).strip()
        self._cat_running, self._cat_stop = True, False
        last, phase = 0.0, catalog.PHASE_IDLE

        def on_progress(prog: catalog.CatalogProgress) -> None:
            nonlocal last, phase
            counted = phase == catalog.PHASE_COUNTS and prog.phase != catalog.PHASE_COUNTS
            phase, now = prog.phase, time.monotonic()
            if not counted and prog.running and now - last < 2.0:
                return
            last, snap = now, catalog.CatalogProgress(**vars(prog))

            def apply() -> None:
                if gen == self._cat_gen:
                    self._cat_prog = snap
                    if counted:      # the profile check need not wait for the long details phase
                        self._scan_again()
                    self._status_changed()

            self.post(apply)

        def work() -> None:
            try:
                prog = catalog.update(cat, key, sid, on_progress=on_progress,
                                      should_stop=lambda: self._cat_stop or gen != self._cat_gen)
            except Exception as exc:  # noqa: BLE001 - the catalog never breaks the program
                dlog_error("catalog", f"catalog update failed: {exc}", exc_info=exc)
                prog = catalog.CatalogProgress(phase=catalog.PHASE_DONE, error=catalog.ERR_NETWORK)
            self.post(lambda: self._catalog_done(gen, prog))

        self.log(self.t("catalog_start"))
        self._spawn("catalog", work)

    def _catalog_done(self, gen: int, prog: catalog.CatalogProgress) -> None:
        self._cat_running = False
        if gen != self._cat_gen:     # "rebuild" (go on) or "delete" (stop) was pressed meanwhile
            if self.catalog is not None or self._cat_waiting:
                self._with_catalog(self._start_catalog)
            return
        t = self.t
        self._cat_prog = prog
        if prog.error == catalog.ERR_NO_KEY:
            self.log(t("catalog_need_key"))
        elif prog.error:
            self.log(t("catalog_failed"))
        else:
            self.log(t("catalog_done", apps=self._num(prog.apps), ach=self._num(prog.with_achievements),
                       new=self._num(prog.new_or_changed)))
        self._potential = None
        self.free.catalog_changed()
        later, self._cat_later = self._cat_later, {}
        if later:
            self.take_live_apps(later)
        if self.settings.catalog_cache:
            self._scan_again()
        self._status_changed()
        self._catalog_memory()      # the choice changed during the update

    def take_live_apps(self, items: dict[int, dict]) -> None:
        """Apps Steam has just changed, fresh from the Store (:mod:`free_live`)."""
        cat = self.catalog
        if cat is None or not self.settings.catalog_cache:
            return
        if self._cat_running:        # the update reads the same entries on its own thread
            self._cat_later.update(items)
            while len(self._cat_later) > LIVE_LATER_MAX:
                self._cat_later.pop(next(iter(self._cat_later)))
            return
        taken, free = cat.take_live(items, time.time())
        self._spawn("catalog-live", lambda: cat.save_apps(taken))
        if free:
            self.free.catalog_touched()
        self._status_changed()

    # -- the Steam-profile check --------------------------------------------------------------------
    def _open_profile(self) -> pf.ProfileFeaturesCache:
        if self.profile_cache is None:
            self.profile_cache = pf.ProfileFeaturesCache(cfg.CACHE_DIR / PROFILE_FILE)
            self.profile_statuses = self.profile_cache.statuses()
            self._apply_rules()
        return self.profile_cache

    def _scan_again(self) -> None:
        """Take new apps into the check without forgetting an answer."""
        if self._prof_running:
            self._prof_again = True
        else:
            self.start_profile_scan()

    def restart_profile_scan(self) -> None:
        """Forget every answer and check all games again."""
        self.by_hand("scans")
        self._forget("profile_features_cache")
        removed = pf.delete_cache(cfg.CACHE_DIR / PROFILE_FILE)
        dlog_info("profile", f"profile cache deleted by user ({removed} file(s))")
        self.log(self.t("ach_scan_restart_log"))
        self._scan_again()
        self._status_changed()

    def start_profile_scan(self) -> None:
        """Find out which games the Steam profile counts: own library first, then the catalog."""
        s = self.settings
        if not s.ach_count_steam or not self.games or self._prof_running or self._holds("scans"):
            return
        cache, totals = self._open_profile(), dict(self._own_totals())
        for g in self.games:            # the hours view needs an answer for games without achievements too
            if g.kind != KIND_FAMILY:
                totals.setdefault(g.appid, 1)
        if not totals:
            return
        if s.catalog_cache and s.profile_scan_scope == "catalog" and self.catalog is not None:
            for appid, count in self.catalog.profile_candidates().items():
                totals.setdefault(appid, count)
        gen, delay, last = self._prof_gen, float(s.profile_page_delay), 0.0
        self._prof_running, self._prof_stop, self._prof_again = True, False, False

        def on_progress(prog: pf.ScanProgress) -> None:
            nonlocal last
            now = time.monotonic()
            if prog.running and now - last < 3.0:
                return
            last, statuses = now, cache.statuses()

            def apply() -> None:
                if gen == self._prof_gen:
                    self.profile_statuses = statuses
                    self._status_changed()

            self.post(apply)

        def work() -> None:
            asked = False
            try:
                todo, _needed = pf.plan(totals, cache)
                asked = bool(todo)
                if asked:
                    self.log(self.t("ach_count_scan_start", n=len(todo)))
                pf.scan(totals, cache, on_progress=on_progress, page_delay=delay,
                        should_stop=lambda: self._prof_stop or gen != self._prof_gen or not s.ach_count_steam)
            except Exception as exc:  # noqa: BLE001 - counting is a bonus
                dlog_error("profile", f"profile scan failed: {exc}", exc_info=exc)
            self.post(lambda: self._profile_done(gen, cache, totals, asked))

        self._spawn("profile-scan", work)

    def _profile_done(self, gen: int, cache: pf.ProfileFeaturesCache, totals: dict[int, int], asked: bool) -> None:
        self._prof_running = False
        if gen == self._prof_gen:
            self.profile_statuses = cache.statuses()
        if self._prof_again:
            self._prof_again = False
            self.start_profile_scan()
        elif asked and gen == self._prof_gen and not self._prof_stop:
            limited = sum(1 for a in totals if self.profile_statuses.get(a) == pf.LIMITED)
            self.log(self.t("ach_count_scan_done", limited=limited, total=len(totals)))
        self._status_changed()

    # -- prices of the whole catalog ----------------------------------------------------------------
    def _maybe_start_prices(self) -> None:
        """Prices for every paid app of the catalog: slowly, and once a day at most."""
        s, cat = self.settings, self.catalog
        if self._holds("scans") or not s.catalog_prices or self._prices_running or self._cat_running or cat is None or not cat.complete:
            return
        last = self._refreshed_at("catalog_prices")
        if last and time.time() - last < price_target.CACHE_MAX_AGE:
            return
        folder, key, country = cfg.CACHE_DIR, s.itad_key, s.price_country or "DE"
        source = price_target.SOURCE_LOWEST if key.strip() else price_target.SOURCE_REGULAR
        self._prices_running, self._prices_stop = True, False

        def work() -> None:
            done, todo = 0, []
            try:
                have = price_target.load_cache(folder / price_target.CACHE_FILE_NAME)
                fresh = {a for a, p in have.items() if time.time() - p.fetched < price_target.CACHE_MAX_AGE
                         and (p.lowest is not None or not key.strip())}
                todo = [a for a in cm.catalog_price_apps(dict(cat.core), have) if a not in fresh]
                dlog_info("cache", f"catalog prices: {len(todo)} apps ({source})")
                for start in range(0, len(todo), cm.CATALOG_PRICE_CHUNK):
                    if self._prices_stop:
                        break
                    chunk = todo[start:start + cm.CATALOG_PRICE_CHUNK]
                    price_target.refresh_prices(chunk, folder, source=source, country=country, itad_key=key,
                                                log=lambda m: dlog_debug("cache", m))
                    done += len(chunk)
                    time.sleep(cm.CATALOG_PRICE_PAUSE_SECONDS)
            except Exception as exc:  # noqa: BLE001 - prices are a bonus
                dlog_warn("cache", f"catalog prices: {exc}")

            def finish() -> None:
                self._prices_running = False
                if done >= len(todo) and not self._prices_stop:
                    self._mark_refreshed("catalog_prices")
                dlog_info("cache", f"catalog prices: {done} of {len(todo)} apps")
                self._status_changed()

            self.post(finish)

        self._spawn("catalog-prices", work)
        self._status_changed()

    # -- rules and buttons of every cache -----------------------------------------------------------
    def _apply_rules(self) -> None:
        if self.profile_cache is not None:
            self.profile_cache.max_age = cm.max_age_for(
                cm.rule_for(self.settings.cache_refresh, "profile_features_cache"), "profile_features_cache")

    @staticmethod
    def _mark_refreshed(doc: str) -> None:
        try:
            cache_store.set_meta(cfg.CACHE_DIR, cm.META_REFRESHED + doc, f"{time.time():.1f}")
        except OSError:
            pass

    @staticmethod
    def _refreshed_at(doc: str) -> float:
        try:
            return float(cache_store.get_meta(cfg.CACHE_DIR, cm.META_REFRESHED + doc, "0") or 0)
        except (OSError, ValueError):
            return 0.0

    def cache_busy(self) -> dict[str, bool]:
        return {"steam_catalog": self._cat_running, "profile_features_cache": self._prof_running,
                "free_cache": bool(self.free.scanning or self.free.claiming), "prices_cache": self._prices_running,
                "ludusavi_manifest": self._ludusavi_busy, "ach_extras_cache": self.extras.running,
                "steam_packages": self.packages.running, "market_catalog": self.market.running,
                cm.HISTORY: self.market_history.running}

    def refresh_cache(self, doc: str, manual: bool = True) -> str:
        """Refresh one cache the way that fits it; nothing is deleted. Returns "" or why not."""
        action, s = cm.ACTION.get(doc), self.settings
        if manual:
            self.by_hand("scans")
        self._mark_refreshed(doc)
        if action == cm.ACTION_CATALOG:
            if manual:
                return self.update_catalog()
            if s.catalog_cache and self._web_login():
                self._with_catalog(self._start_catalog)
        elif action == cm.ACTION_PROFILE:
            cache = self._open_profile()
            if manual:
                cache.expire_all()
                cache.save()
            self._scan_again()
        elif action == cm.ACTION_FREE:
            if self.free.scanning or self.free.claiming:
                return self.t("busy_free")
            if manual or self.free.has_source():
                self.free.rewalk()
        elif action == cm.ACTION_LUDUSAVI:
            if manual or s.savegame_ludusavi:
                self.update_ludusavi()
        elif action == cm.ACTION_LIBRARY:
            self._load_library(lambda _games: self._retarget(), silent=not manual)
        elif action == cm.ACTION_WISHLIST:
            self.check_wishlist(manual)
        elif action == cm.ACTION_PICTURES:
            self._spawn("pictures-refresh", self.store_pictures.look_again)
        elif action == cm.ACTION_PACKAGES:
            return self.refresh_packages(manual)
        elif action == cm.ACTION_MARKET:
            return self.refresh_market(manual)
        elif action == cm.ACTION_HISTORY:
            return self.refresh_market_history(manual)
        elif doc == "prices_cache" and manual:
            self.reload_prices()
        elif action == cm.ACTION_NONE:
            pass
        else:     # filled on demand: every entry is old now, the next use asks Steam again
            self._forget(doc)
            cache_store.expire(cfg.CACHE_DIR / f"{doc}.json")
        return ""

    def refresh_all_caches(self) -> int:
        started = sum(1 for doc in cm.TABLE if not self.refresh_cache(doc))
        self.log(self.t("cache_refreshed_all", n=started))
        return started

    def delete_caches(self, docs: Iterable[str]) -> int:
        """Empty these caches; their files go too."""
        wanted, folder = list(docs), cfg.CACHE_DIR
        for doc in wanted:
            self._forget(doc)
        removed = sum(bool(cache_store.delete(folder / f"{doc}.json")) for doc in wanted)
        if set(wanted) >= set(cm.CACHES):
            removed = max(removed, cache_store.delete_all(folder))
        cache_store.vacuum(folder)
        dlog_info("cache", f"{', '.join(wanted)} deleted by user ({removed})")
        self._status_changed()
        return removed

    def _forget(self, doc: str) -> None:
        """Drop what is in memory; a run that still goes on may not write its old state back."""
        self._potential = None
        if doc == "steam_catalog":
            self._cat_gen += 1
            self._cat_stop = True
            if self.catalog is not None:
                self.catalog.detach()
            self.catalog = self._cat_prog = None
        elif doc == "profile_features_cache":
            self._prof_gen += 1
            if self.profile_cache is not None:
                self.profile_cache.detach()
            self.profile_cache, self.profile_statuses = None, {}
        elif doc in ("free_cache", "appdetails_cache"):
            self.free.cache_wiped(doc)
        elif doc == "prices_cache":
            self._prices_stop = True
        elif doc == "ludusavi_manifest":
            self._ludusavi = None
        elif doc == "ach_extras_cache":
            self.extras.forget()
        elif doc == "store_bundles":
            bundles.forget()
        elif doc == "steam_packages":
            self.packages.forget()
        elif doc == "market_catalog":
            self.market.forget()
        elif doc == "steam_tags":
            self.tags = ss.TagNames(None)
            self.tags.path = cfg.CACHE_DIR / ss.TAGS_FILE

    def save_caches(self) -> None:
        """Write what is only in memory yet, so an export or a move has the newest state."""
        for obj in (self.catalog, self.profile_cache, self.extras):
            if obj is not None:
                try:
                    obj.save()
                except Exception as exc:  # noqa: BLE001 - a cache can be made again
                    dlog_warn("cache", f"save: {exc}")
        self.free.save_cache()

    # -- savegame places (Ludusavi) -----------------------------------------------------------------
    def ludusavi_manifest(self) -> ludusavi.Manifest:
        if self._ludusavi is None or self._ludusavi.path.parent != Path(cfg.CACHE_DIR):
            self._ludusavi = ludusavi.Manifest(cfg.CACHE_DIR)
        return self._ludusavi

    def update_ludusavi(self, force: bool = False) -> bool:
        """Look for a new manifest. False when that is already happening."""
        if self._ludusavi_busy:
            return False
        self._ludusavi_busy = True
        man, url = self.ludusavi_manifest(), ludusavi.options_from(self.settings).url

        def work() -> None:
            try:
                res = man.update(url, force=force)
            except Exception as exc:  # noqa: BLE001 - never let a download break the program
                res = ludusavi.FetchResult(False, man.count, "", str(exc), True)
            self._ludusavi_busy = False
            self.log(self.t("lud_update_failed", detail=res.detail) if res.error
                     else self.t("lud_updated" if res.changed else "lud_unchanged", n=res.games))
            self._emit("ludusavi", res)

        self._spawn("ludusavi", work)
        return True

    # -- texts --------------------------------------------------------------------------------------
    def catalog_status(self) -> CatalogStatus:
        cat = self.catalog
        return CatalogStatus(cat is not None and bool(cat.apps), self._cat_loading, self._cat_running,
                             self._prof_running, self._prices_running, self._catalog_line(),
                             self._library_line(), self._rest_line())

    def _catalog_line(self) -> str:
        t, prog, cat = self.t, self._cat_prog, self.catalog
        if not self.settings.catalog_cache:
            return t("catalog_status_off")
        if not self._web_login():
            return t("catalog_need_key")
        if self._cat_loading:
            return t("library_loading")
        if self._cat_running and prog is not None and prog.running:
            if prog.phase == catalog.PHASE_LIST:
                return t("catalog_status_list", n=self._num(prog.done))
            return t("catalog_status_details" if prog.phase == catalog.PHASE_DETAILS else "catalog_status_counts",
                     done=self._num(prog.done), total=self._num(prog.total),
                     minutes=self._num(max(1, round(catalog.list_seconds_left(prog) / 60))))
        if cat is None or not cat.apps:
            return t("catalog_status_empty")
        return t("catalog_status_ready_short", apps=self._num(len(cat.apps)),
                 ach=self._num(len(cat.profile_candidates())))

    def _library_line(self) -> str:
        t, totals = self.t, self._own_totals()
        if not self.settings.ach_count_steam:
            return t("ach_scan_status_off")
        if not totals:
            return t("ach_scan_status_wait")
        summ = pf.summarize(totals, self.profile_statuses)
        if not summ.open:
            return t("ach_scan_status_done", total=self._num(summ.total), full=self._num(summ.full),
                     limited=self._num(summ.limited), unknown=self._num(summ.unknown))
        if not self._prof_running:
            return t("ach_scan_status_partial", done=self._num(summ.checked), total=self._num(summ.total))
        seconds = pf.remaining_seconds(summ.open, float(self.settings.profile_page_delay))
        return t("ach_scan_status_running", done=self._num(summ.checked), total=self._num(summ.total),
                 minutes=self._num(max(1, round(seconds / 60))))

    def _rest_line(self) -> str:
        t, s, cat = self.t, self.settings, self.catalog
        if not s.ach_count_steam:
            return ""
        if not s.catalog_cache:
            return t("profile_catalog_off_catalog")
        if s.profile_scan_scope != "catalog":
            return t("profile_catalog_off_scope")
        if cat is None or not cat.apps:
            return t("profile_catalog_wait")
        owned = own_appids(self.games or ())
        summ = pf.summarize({a: c for a, c in cat.profile_candidates().items() if a not in owned},
                            self.profile_statuses)
        if not summ.open:
            return t("profile_catalog_done", total=self._num(summ.total), limited=self._num(summ.limited))
        seconds = pf.remaining_seconds(summ.open, float(s.profile_page_delay))
        left = (t("catalog_left_h", n=self._num(round(seconds / 3600))) if seconds >= 5400
                else t("catalog_left_min", n=self._num(round(seconds / 60))))
        waits = pf.summarize(self._own_totals(), self.profile_statuses).open
        return t("profile_catalog_waits_library" if waits else "profile_catalog_running", done=self._num(summ.checked),
                 total=self._num(summ.total), limited=self._num(summ.limited), left=left)

    def achievement_line(self, view: Any) -> str:
        """The achievements in the overview, with the counts that are switched on."""
        t, s, rows = self.t, self.settings, view.rows
        parts = [t("overall_ach_base", percent=f"{view.fraction * 100:.1f}", done=self._num(view.done),
                   total=self._num(view.counted))]
        if s.ach_count_library:
            parts.append(t("overall_ach_library", unlocked=self._num(view.unlocked_total),
                           ach_total=self._num(view.achievements_total)))
        if s.ach_count_steam:
            if self.profile_cache is None:
                self._open_profile()
            counts = pf.steam_counts(((r.appid, r.unlocked, r.total_achievements) for r in rows), self.profile_statuses)
            text = t("overall_ach_steam", unlocked=self._num(counts.unlocked), total=self._num(counts.total),
                     perfect=self._num(counts.perfect))
            if counts.unchecked and self._prof_running:
                known = counts.games + counts.limited
                text += " " + t("overall_ach_steam_scan", done=self._num(known - counts.unchecked),
                                total=self._num(known))
            elif counts.unchecked:
                text += " " + t("overall_ach_steam_approx")
            parts.append(text)
        if not s.ach_table_on:       # the table says it as well
            now = time.monotonic()
            if self._potential is None or now - self._potential[0] >= POTENTIAL_SECONDS:
                self._potential = (now, self.achievement_potential(rows))
            pot = self._potential[1]
            if pot.free_achievements:
                parts.append(t("overall_ach_potential", total=self._num(pot.total),
                               free=self._num(pot.free_achievements)))
        parts.append(t("overall_ach_all", all=self._num(len(rows))))
        return "  ·  ".join(parts)

    # -- statistics ---------------------------------------------------------------------------------
    def achievement_potential(self, rows: Iterable[Any]) -> AchievementPotential:
        """Achievements with every free package redeemed (library + Free Packages + catalog)."""
        owned: dict[int, tuple[int, Optional[int]]] = {a: (0, None) for a in own_appids(self.games or ())}
        for r in rows:
            if getattr(r, "kind", "") != KIND_FAMILY:
                owned[r.appid] = (r.unlocked or 0, r.total_achievements)
        return achievement_potential(owned, self._free_apps())

    def _free_apps(self) -> list[tuple[int, str, Optional[int]]]:
        """Everything that is free right now, with its achievements (``None`` = not known yet)."""
        found: list[tuple[int, str, Optional[int]]] = self.free.known_apps()
        cat = self.catalog
        if cat is not None and cat.apps:
            for appid, _package, name in catalog.free_candidates(cat, set(catalog.FREE_KINDS.values())):
                e = cat.core[appid]
                found.append((appid, name, e.achievements if e.achievements is not None
                              else (0 if e.store_ach is False else None)))
        return found

    def achievement_table(self, view: Any) -> Optional[ach_reach.Table]:
        """v4.6.4: library, with every free package, all of Steam. The last two come from a thread of their own."""
        s, cat = self.settings, self.catalog
        if not s.ach_table_on:
            return None
        if self.profile_cache is None:
            self._open_profile()
        o, state, statuses = ach_reach.options_from(s), ach_reach.catalog_state(s, cat), self.profile_statuses
        own = own_appids(self.games or ()) | {r.appid for r in view.rows if r.kind != KIND_FAMILY}
        apps = cat if state == ach_reach.CATALOG_READY else None

        def work() -> ach_reach.Beyond:
            return ach_reach.beyond(own, ((a, n) for a, _name, n in self._free_apps()), apps.core if apps else {},
                                    statuses, gone=o["ach_table_gone"], only_games=o["ach_table_only_games"],
                                    complete=apps is None or apps.complete)

        rest = self._reach.get((frozenset(own), id(cat), state, bool(statuses), o["ach_table_gone"], o["ach_table_only_games"]), work)
        mine = ach_reach.own(((r.appid, r.unlocked or 0, r.total_achievements) for r in view.rows
                              if r.kind != KIND_FAMILY), statuses)
        return ach_reach.table(self.t, s, mine, rest, state, self._num, decimal_comma(self.t.language))

    def _percent(self, part: float, whole: float) -> str:
        text = f"{part * 100 / whole:.1f}" if whole else "0.0"
        return text.replace(".", ",") if decimal_comma(self.t.language) else text

    def potential_rows(self, pot: AchievementPotential) -> list[tuple[str, str]]:
        t, n = self.t, self._num
        rows = [(t("ach_pot_owned"), f"{n(pot.owned_unlocked)} / {n(pot.owned_total)}"),
                (t("ach_pot_owned_games"), n(pot.owned_games)), (t("ach_pot_free_apps"), n(pot.free_apps)),
                (t("ach_pot_free_with_ach"), n(pot.free_with_ach)),
                (t("ach_pot_free_ach"), "+" + n(pot.free_achievements))]
        if pot.free_unknown:
            rows.append((t("ach_pot_free_unknown"), n(pot.free_unknown)))
        return rows + [(t("ach_pot_total"), n(pot.total)), (t("ach_pot_open"), n(pot.open)),
                       (t("ach_pot_share"), self._percent(pot.fraction, 1) + " %")]

    def catalog_stats(self) -> list[tuple[str, str]]:
        """What the catalog knows, as rows of text."""
        t, n, cat = self.t, self._num, self.catalog
        if cat is None:
            return []
        st = catalog.stats(cat, own_appids(self.games or ()))

        def share(part: int, whole: int) -> str:
            return f"{n(part)} ({self._percent(part, whole)} %)" if whole else n(part)

        rows = [(t("catalog_stats_apps"), n(st.apps)), (t("catalog_stats_details"), share(st.with_details, st.apps))]
        for kind, count in st.by_kind.items():
            key = "catalog_kind_" + kind
            rows.append(("   " + (t(key) if key in TEXTS["en"] else kind), share(count, st.apps)))
        rows += [(t("catalog_stats_free_now"), n(st.free_now)), (t("catalog_stats_f2p"), n(st.free_to_play)),
                 (t("catalog_stats_giveaways"), n(st.giveaways)), (t("catalog_stats_discounted"), n(st.discounted)),
                 (t("catalog_stats_with_ach"), share(st.with_achievements, st.apps)),
                 (t("catalog_stats_ach_total"), n(st.achievements_total)),
                 (t("catalog_stats_cards"), share(st.with_cards, st.apps)),
                 (t("catalog_stats_owned"), share(st.owned, st.apps)),
                 (t("catalog_stats_owned_ach"), share(st.owned_with_achievements, st.with_achievements))]
        if self.settings.ach_count_steam:
            summ = pf.summarize(cat.profile_candidates(), self.profile_statuses)
            rows += [(t("catalog_stats_profile_checked"), share(summ.checked, summ.total)),
                     (t("catalog_stats_profile_limited"), n(summ.limited))]
        stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(st.synced_at)) if st.synced_at else "–"
        return rows + [(t("catalog_stats_synced"), stamp)]
