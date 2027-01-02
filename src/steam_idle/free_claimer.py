"""Adding free packages to the account, without a window.

:class:`ClaimMixin` is the claiming half of :class:`steam_idle.free_engine.FreeEngine`: adding one
package you picked, the checks before and after a claim, and waiting while you play yourself.
:class:`ClaimRun` is one press of "Start": it checks the login (and renews it from the saved
sign-in), adds packages in the order the list shows, sits out Steam's limit and starts over.
"""

from __future__ import annotations

import random
import re
import threading
import time
from typing import Any, Callable, Iterable, Iterator, Optional

from . import claim_reason, config as cfg, demo_check, free_filter as ff, handoff, login_pause, play_detect, problems, steam_login
from .debug_log import dlog_debug, dlog_info, dlog_warn
from .free_live import finds_first
from .freepackages import (CLAIM_AUTH_ERROR, CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_ERROR, CLAIM_OFFLINE, CLAIM_OK,
                           CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_SKIPPED, SKIP_CAT_BASE_GAME, SKIP_CAT_NO_FREE_SUB,
                           SKIP_CAT_OTHER, SKIP_CAT_OWNED, SKIP_CAT_PAID, SKIP_CAT_REJECTED, BatchClaimStats,
                           ClaimedHistory, FreeItem, FreeSearchFilter, SteamWebSession, base_not_added_reason,
                           claim_free_batch, claim_free_license, internet_available, join_playtest, load_claimed,
                           no_free_sub_detail, probe_cooldown_ready, resolve_free_subid, save_claimed,
                           sort_view_items, store_page_reason, verify_session, wait_for_internet)
from .steam_login import refresh_steam_cookies_headless, window_open
from .store_userdata import (PRE_BASE_GAME, USERDATA_TTL_SECONDS, AppDetailsCache, base_appid_from_reason,
                             base_game_is_free, cost_filter_reason, fetch_appdetails, fetch_store_parent,
                             fetch_userdata, paid_reason, precheck_reason)

# A login that really ran out needs one renewal. Dozens in a row mean that Steam refuses something
# else (a blocked package answering HTTP 403), and trying on would only hammer Steam.
RENEW_BRAKE_MAX = 3
RENEW_BRAKE_WINDOW = 600.0  # seconds
TRIAL_GAP, TRIAL_GAP_MAX = 60.0, 600.0     # seconds between two trials during a pause: twice as long each time
IN_WORK = (CLAIM_CHECKING, CLAIM_CLAIMING)

Verdict = tuple[Any, ...]     # category, reason, save it?[, free base game to add first]


def format_clock(seconds: float) -> str:
    """11:42:05"""
    seconds = int(round(max(0.0, seconds)))
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


class ClaimMixin:
    """Needs the attributes of :class:`~steam_idle.free_engine.FreeEngine`."""

    def _claim_init(self) -> None:
        self.claim_stop = threading.Event()
        self._claim_thread: Optional[threading.Thread] = None
        self._run: Optional[ClaimRun] = None
        self._early_renewal = login_pause.EarlyRenewal()
        self._end_warning = login_pause.EndWarning()
        self._live: Optional[ClaimedHistory] = None     # the history a running claimer works with
        self._single_keys: set[str] = set()
        self.gate = ff.PlayGate()
        self._detector = play_detect.PlayDetector()
        self._next_play_check = 0.0
        self._claim_tick: Optional[float] = None
        self._eta_saved = 0.0
        self.rest: Optional[dict] = None    # the running wait for Steam's limit, see handoff.free_note
        self.store_search = True        # v3.8.5: off = only the pasted list, until the program ends

    @property
    def claiming(self) -> bool:
        return self._status.claiming

    # -- start and stop --------------------------------------------------------------------------
    def baton(self) -> Optional[dict]:
        """What the next version needs to carry on with this run (v1.8.0); ``None``: nothing is running."""
        if not self.claiming or self.claim_stop.is_set():
            return None
        return handoff.free_note(self.rest, self._status.claimed, list(self.imported), self.store_search)

    def carry_on(self, note: dict) -> str:
        """The previous version was adding packages: go on, and sit out what is left of Steam's limit."""
        if note["imported"] and not self.imported:
            self.imported = list(note["imported"])
            self._set(imported=len(self.imported))
        self.store_search = note.get("store", True)
        return self.start_claiming(note)

    def start_claiming(self, note: Optional[dict] = None) -> str:
        """Start adding packages. Returns "" or why not: "busy", "login", "source"."""
        if self._blocked():
            return "busy"
        flt, session, use_store = self.current_filter(), self.session(), self.store_search and self.has_source()
        if not session.is_configured and not self.saved_login():
            return "login"
        if not use_store and not self.imported:
            return "source"
        with self._lock:
            if self._status.claiming or self.closed.is_set():
                return "busy"
            self.rest = handoff.free_rest(note)
            self._set(claiming=True, stopping=False, claimed=note["claimed"] if note else 0)
        self.claim_stop = threading.Event()
        self.log(self.t("free_pipeline_started"))
        self._check_play(time.monotonic(), force=True)     # already playing? then wait from the start
        if use_store:
            if not self.items:
                self.reload_from_cache()
            if not self.complete:
                self.scan()                                # new packages stream in while the first are added
        run = self._run = ClaimRun(self, flt, session, list(self.imported), use_store)
        run.claimed, run.carried = note["claimed"] if note else 0, self.rest
        self._claim_thread = threading.Thread(target=run.work, name="free-claim", daemon=True)
        self._claim_thread.start()
        return ""

    def stop_claiming(self) -> None:
        if self.claiming:
            if not self.claim_stop.is_set():
                self.log(self.t("stopping_free"))
            self.claim_stop.set()
            self._set(stopping=True)

    # -- once a second -----------------------------------------------------------------------------
    def _tick_claimer(self, now: float) -> None:
        """The estimate learns how long the claimer really runs, waiting included."""
        if not self.claiming or self._status.waits_for_login:
            self._claim_tick = None
            return
        if self._claim_tick is not None:
            with self._eta_lock:
                self._eta_stats().record_free_progress(active_sec=max(0.0, min(10.0, now - self._claim_tick)))
                if now - self._eta_saved >= 30.0:
                    self._eta_saved = now
                    self._save_eta()
        self._claim_tick = now

    def _renew_login_early(self) -> None:
        """Some hours before the web login ends: a fresh one in the background, nothing has to pause (v2.0.0)."""
        s, old = self.settings, self.settings.free_steam_login_secure
        if self.held:
            return
        hours = self._end_warning.due(old, steam_login.renewable)
        if hours:
            self._login_ends(hours)
        if self.rests() or window_open.is_set() or not self.saved_login():
            return
        # Once per start as well: a login that came along to a new PC says nothing until it is over (v3.7.3).
        look = self._end_warning.look(old, steam_login.renewable)
        if not self._early_renewal.due(old) and not look:
            return

        def work() -> None:
            dlog_info("login", "renewing the Steam login from the saved sign-in")
            res = refresh_steam_cookies_headless(cfg.LOGIN_PROFILE_DIR, stop_event=self.closed, timeout_seconds=22.0,
                                                 ignore_expired_token=old)
            if not res.ok or self.held or s.free_steam_login_secure != old:
                return
            run = self._run if self.claiming else None
            if run is not None and run.session.steam_login_secure == old:
                run.session.sessionid, run.session.steam_login_secure = res.sessionid, res.steam_login_secure
                run.session._opener = run.session._jar = None
            self._new_login(res.sessionid, res.steam_login_secure)
            self.log(self.t("free_login_restored", user=res.account_name))

        threading.Thread(target=work, name="login-renew", daemon=True).start()

    def _check_play(self, now: float, force: bool = False) -> None:
        """Every few seconds while claiming: is a game running that this program did not start?"""
        s, det = self.settings, self._detector
        if not self.claiming or not s.free_pause_when_playing or play_detect.env_disabled():
            if det.paused or self.gate.blocked:
                det.reset()
                self.gate.open()
            return
        if not force and now < self._next_play_check:
            return
        self._next_play_check = now + play_detect.CHECK_SECONDS
        det.ignored = set(play_detect.DEFAULT_IGNORED) | set(s.pause_ignore)
        action, playing = det.check(set(self._active_appids()))
        if playing:
            self.gate.playing(playing)
            if action == "pause":
                self.log(self.t("ff_pause_status", games=self._game_names(playing)))
        elif action == "resume":
            self.gate.quiet(s.free_pause_resume_minutes)
            if s.free_pause_resume_minutes <= 0:
                self.log(self.t("ff_pause_done"))

    def _game_names(self, appids: Iterable[int]) -> str:
        names = {g.appid: g.name for g in self._games() or ()}
        return ", ".join(names.get(a, f"App {a}") for a in sorted(appids))

    # -- account data --------------------------------------------------------------------------------
    def _refresh_userdata(self, session: SteamWebSession) -> None:
        """Ask Steam what the account owns, wishes for and ignores (at most every 15 minutes)."""
        s, ud = self.settings, self._userdata
        if not session.is_configured or not (s.free_owned_from_steam or s.free_skip_ignored or s.free_only_wishlist):
            return
        if ud is not None and time.time() - ud.fetched_at < USERDATA_TTL_SECONDS:
            return
        fresh = fetch_userdata(session.open)
        if fresh is None:
            return
        self._userdata = fresh
        self.forget_owned()
        self.log(self.t("free_userdata_loaded", apps=f"{len(fresh.owned_apps):,}", subs=f"{len(fresh.owned_subs):,}",
                        wish=f"{len(fresh.wishlist):,}", ignored=f"{len(fresh.ignored_apps):,}"))

    def _base_owned(self, fallback: set[int]) -> set[int]:
        """Apps that count as "you own the base game" for DLC, soundtracks and mods.

        The broad set also holds every app of the local ``packageinfo.vdf``, which lists cached
        packages too (Family Sharing, free weekends). Steam only hands out a DLC when the account
        itself owns the game, so the account's own list is used when it is known.
        """
        ud = self._userdata
        if ud is None or not ud.owned_apps:
            return fallback
        return set(ud.owned_apps) | {g.appid for g in self._games() or ()} | set(self.history().appids)

    # -- checks before and after a claim ----------------------------------------------------------------
    def details(self) -> AppDetailsCache:
        if self._details is None:
            cache = AppDetailsCache(cfg.CACHE_DIR / "appdetails_cache.json")
            if self.settings.catalog_cache:      # what the whole-Steam catalog knows needs no question
                def from_catalog(appid: int) -> Any:
                    cat = self._catalog()
                    return cat.app_info(appid) if cat is not None else None

                cache.fallback = from_catalog
            self._details = cache
        return self._details

    def _app_info(self, session: SteamWebSession, appid: int) -> Any:
        cache = self.details()
        info = cache.get(appid)
        if info is None:
            info = fetch_appdetails(appid, session.open)
            if info is not None:
                cache.put(appid, info)
                cache.save()
        return info

    def _base_verdict(self, session: SteamWebSession, item: FreeItem, owned_apps: set[int], when: str
                      ) -> Optional[Verdict]:
        """Missing base game or no store page; a base game that is free itself comes along as 4th value."""
        if item.appid is None:
            return None
        cache = self.details()
        hit = precheck_reason(item.appid, self._base_owned(owned_apps), cache,
                              lambda appid: fetch_appdetails(appid, session.open),
                              lambda appid: fetch_store_parent(appid, session.open), when=when,
                              fetch_page_reason=lambda appid: store_page_reason(appid, session.open))
        cache.save()
        if hit is None:
            return None
        if hit[0] != PRE_BASE_GAME:
            return SKIP_CAT_PAID if hit[1].startswith("costs money") else SKIP_CAT_REJECTED, hit[1], True
        base = self._free_base(session, hit[1])
        return (SKIP_CAT_BASE_GAME, hit[1], True) + ((base,) if base is not None else ())

    def _free_base(self, session: SteamWebSession, reason: str) -> Optional[FreeItem]:
        appid = base_appid_from_reason(reason)
        info = self._app_info(session, appid) if appid is not None else None
        if info is None or not base_game_is_free(info):
            return None
        name = re.search(r"needs the base game (.+?) \(AppID \d+\)", reason)
        return FreeItem(appid=appid, name=name.group(1) if name else "", source="base")

    def _postcheck(self, session: SteamWebSession, owned_apps: set[int]) -> Callable[[FreeItem], Optional[Verdict]]:
        """After a refusal without a reason (HTTP 500): is the missing base game behind it?"""
        def check(item: FreeItem) -> Optional[Verdict]:
            verdict = self._base_verdict(session, item, owned_apps, "after")
            return verdict if verdict is not None and verdict[0] == SKIP_CAT_BASE_GAME else None
        return check

    def _demo_reason(self, session: SteamWebSession, item: FreeItem) -> str:
        """v4.0.6: why this package is left out while demos are switched off, "" = it is no demo.

        Steam's product database decides, then the Store. It does not depend on ``free_precheck``, because the
        search and lists from elsewhere say "demo" only some of the time."""
        if self.settings.free_include_demos or item.playtest_of is not None or demo_check.env_disabled():
            return ""
        found = demo_check.package_verdict(item.appid, item.subid)
        if found == demo_check.UNCLEAR and item.appid is not None:
            info = self._app_info(session, item.appid)
            found = demo_check.package_verdict(item.appid, item.subid, info.type if info is not None and info.ok else "")
        return {demo_check.DEMO: claim_reason.DEMO, demo_check.UNCLEAR: claim_reason.DEMO_UNCLEAR}.get(found, "")

    def _precheck(self, session: SteamWebSession, owned_apps: set[int]) -> Callable[[FreeItem], Optional[Verdict]]:
        """Your own filters first (not saved as skipped), then the Store's facts (saved)."""
        def check(item: FreeItem) -> Optional[Verdict]:
            s = self.settings
            hit = self.filtered_out(item) or self._refine_now(item.filter_appid)
            if hit is not None:
                return SKIP_CAT_OTHER, hit[1], False
            if item.playtest_of is not None:
                return None     # no price, no SubID, no base game: the join button decides
            if item.appid is not None and (s.free_only_promos or s.free_precheck and not s.free_include_demos):
                cost = cost_filter_reason(self._app_info(session, item.appid), only_promos=s.free_only_promos,
                                          include_demos=s.free_include_demos)
                if cost is not None:
                    return SKIP_CAT_OTHER, cost[1], False
            demo = self._demo_reason(session, item)
            if demo:
                return SKIP_CAT_OTHER, demo, False
            if not s.free_precheck:
                return None
            if item.appid is not None and item.subid is None:
                # Found by the "free" search but with a price (free weekend, trial): no free licence exists.
                paid = paid_reason(self._app_info(session, item.appid))
                if paid is not None:
                    return SKIP_CAT_PAID, f"{paid} – checked before claiming", True
            return self._base_verdict(session, item, owned_apps, "before")
        return check

    def _refine_now(self, appid: Optional[int]) -> Optional[tuple[str, str]]:
        """The fine filter's answer; missing details are asked from Steam first."""
        if appid is None or not self.refine.options.active:
            return None
        if not self.refine.known(appid) and not self.refine.load([appid], delay=0):
            return ff.REASON_UNKNOWN, "rating, tags and languages could not be read – tried again in the next run"
        return self.refine.reason(appid)

    # -- one package you picked --------------------------------------------------------------------------
    def claim_single(self, item: FreeItem) -> bool:
        """Add this package now. ``False``: you are not signed in."""
        if self._blocked():
            return True
        session = self.session()
        if not session.is_configured:
            return False
        with self._lock:
            if item.key in self._single_keys:
                self.notice(self.t("free_single_already_busy", name=item.display_name))
                return True
            self._single_keys.add(item.key)
        self.tell(self.t("free_single_claiming", name=item.display_name))
        self._state(item, CLAIM_CLAIMING, "AddFreeLicense …")

        def work() -> None:
            try:
                self._single(item, session)
            except Exception as exc:  # noqa: BLE001 - shown in the list, the app goes on
                dlog_warn("free", f"single claim {item.key}: {exc.__class__.__name__}: {exc}")
                self._single_failed(item, CLAIM_ERROR, str(exc) or exc.__class__.__name__)
            finally:
                with self._lock:
                    self._single_keys.discard(item.key)

        self._spawn("free-single", work)
        return True

    def _state(self, item: FreeItem, code: str, detail: str) -> None:
        with self._lock:
            self.states[item.key] = (code, detail)
        self._changed()

    def _single_failed(self, item: FreeItem, code: str, detail: str) -> None:
        self._state(item, code, detail)
        self.tell(self.t("free_single_failed", name=item.display_name,
                             detail=claim_reason.shown(detail, self.t)), True)

    def _single_owned(self, item: FreeItem, detail: str) -> None:
        self.edit_history(lambda h: h.record_skipped(item, detail, category=SKIP_CAT_OWNED))
        self._state(item, CLAIM_OWNED, detail)
        self.tell(self.t("free_single_owned", name=item.display_name))

    def _single_login(self, item: FreeItem, detail: str) -> None:
        self._state(item, CLAIM_AUTH_ERROR, detail)
        self._set(badge=self.t("free_session_expired_badge"))
        self.tell(self.t("free_auth_failed"), True)

    def _single(self, item: FreeItem, session: SteamWebSession) -> None:
        if item.playtest_of is not None:
            self._single_playtest(item, session)
            return
        demo = self._demo_reason(session, item)
        if demo == claim_reason.DEMO:       # picked by hand: only a sure demo is turned away
            self._single_failed(item, CLAIM_SKIPPED, demo)
            return
        if self.settings.free_precheck and self._needs_base(item, session, "before") is None:
            return
        if item.subid is None and item.appid is not None:
            self._state(item, CLAIM_CHECKING, "Resolving SubID …")
            item.subid, status = resolve_free_subid(item.appid, session)
            if status == CLAIM_AUTH_ERROR:
                self._single_login(item, "session expired / invalid")
                return
            if status == CLAIM_OWNED:
                self._single_owned(item, "already in Steam library")
                return
            if item.subid is None:
                self._single_failed(item, CLAIM_SKIPPED,
                                    no_free_sub_detail(item.appid)[1] if status == CLAIM_SKIPPED else str(status))
                return
        if item.subid is None:
            self._single_failed(item, CLAIM_ERROR, "missing SubID")
            return
        self._state(item, CLAIM_CLAIMING, f"AddFreeLicense({item.subid}) …")
        status, detail = claim_free_license(item.subid, session)
        if status == CLAIM_ERROR:
            again = self._needs_base(item, session, "after", detail)
            if again is None:
                return
            if again:
                status, detail = claim_free_license(item.subid, session)
        if status == CLAIM_OK:
            self.edit_history(lambda h: h.record_success(item))
            self._state(item, CLAIM_OK, f"SubID {item.subid} added")
            self._set(claimed=self._status.claimed + 1, skipped=self._skipped_count())
            self.tell(self.t("free_single_ok", name=item.display_name))
            self._added(item)
            self.follow_dlcs()
        elif status == CLAIM_OWNED:
            self._single_owned(item, detail)
        elif status == CLAIM_RATE_LIMITED:
            self._state(item, status, detail)
            self.tell(self.t("free_single_cooldown", name=item.display_name,
                             detail=claim_reason.shown(detail, self.t)), True)
        elif status == CLAIM_AUTH_ERROR:
            self._single_login(item, detail)
        else:
            self._single_failed(item, status, detail)

    def _needs_base(self, item: FreeItem, session: SteamWebSession, when: str, said: str = "") -> Optional[bool]:
        """Is a base game missing? A free one is added first. ``None``: skipped, stop here;
        ``True``: the base game has just been added; ``False``: nothing is missing."""
        try:
            verdict = self._base_verdict(session, item, self.owned()[0], when)
        except Exception as exc:  # noqa: BLE001 - never spoil a claim you asked for
            dlog_debug("free", f"base game check failed for {item.display_name}: {exc}")
            return False
        if verdict is None or when == "after" and verdict[0] != SKIP_CAT_BASE_GAME:
            return False
        category, reason = verdict[0], verdict[1]
        if len(verdict) > 3:
            base = verdict[3]
            self._state(item, CLAIM_CHECKING, f"adding the free base game {base.display_name} first …")
            answer = self._add_base(base, session)
            if answer == "owned":
                self.log(f"🧩 {base.display_name} ✔ – {item.display_name}")
                return True
            reason = base_not_added_reason(reason, answer)
        self.edit_history(lambda h: h.record_skipped(item, reason, category=category))
        self._single_failed(item, CLAIM_SKIPPED, f"{reason} (Steam: {said})" if said else reason)
        self._set(skipped=self._skipped_count())
        return None

    def _add_base(self, base: FreeItem, session: SteamWebSession) -> str:
        """Add a free base game. ``"owned"`` or why not."""
        subid, status = resolve_free_subid(int(base.appid or 0), session)
        if status == CLAIM_OWNED:
            return "owned"
        if subid is None:
            if status != CLAIM_SKIPPED:
                return str(status)
            category, why = no_free_sub_detail(base.appid)
            self.edit_history(lambda h: h.record_skipped(base, why, category=category))
            return why
        base.subid = subid
        status, detail = claim_free_license(subid, session)
        if status == CLAIM_OK:
            self.edit_history(lambda h: h.record_success(base))
            self._added(base)
        elif status == CLAIM_OWNED:
            self.edit_history(lambda h: h.record_skipped(base, detail, category=SKIP_CAT_OWNED))
        else:
            return detail or status
        return "owned"

    def _single_playtest(self, item: FreeItem, session: SteamWebSession) -> None:
        """You picked it yourself, so access to a closed playtest is requested."""
        status, detail, state = join_playtest(int(item.playtest_of or 0), session, request_access=True)
        if status not in (CLAIM_OK, CLAIM_OWNED):
            if status == CLAIM_SKIPPED:
                self.edit_history(lambda h: h.record_skipped(item, detail, category=SKIP_CAT_NO_FREE_SUB))
                self._set(skipped=self._skipped_count())
            self._single_failed(item, status, detail)
            return
        self.edit_history(lambda h: h.record_playtest(item, state))
        self._state(item, status, detail)
        self.tell(f"🧪 {item.display_name}: {detail}")


class ClaimRun:
    """One run of the claimer, from "Start" until everything is added or you press "Stop"."""

    def __init__(self, engine: Any, flt: FreeSearchFilter, session: SteamWebSession, imported: list[int],
                 use_store: bool) -> None:
        self.e, self.flt, self.session, self.imported, self.use_store = engine, flt, session, imported, use_store
        self.s, self.t, self.log, self.stop = engine.settings, engine.t, engine.log, engine.claim_stop
        self.claimed = self.skipped = 0
        self.carried: Optional[dict] = None     # Steam's limit was already reached before an update
        self.early = 0                    # added by a trial claim during the last wait
        self.offline_since: Optional[float] = None
        self.offline_logged = False
        self.renewals: list[float] = []
        self.braked = ""            # text of the emergency brake once it was pulled
        self.history = ClaimedHistory()
        self.owned_apps: set[int] = set()
        self.owned_subs: set[int] = set()

    # -- what the page shows -------------------------------------------------------------------------
    def phase(self, text: str, line: Optional[str] = None) -> None:
        self.e._set(phase=text, **({} if line is None else {"line": line}))

    def phase_claim(self) -> None:
        self.phase(self.t("free_phase_claim", done=self.claimed))

    def on_offline(self, offline: bool, seconds: float, announce: bool = True) -> None:
        if offline:
            if self.offline_since is None:
                self.offline_since = time.monotonic() - max(0.0, seconds)
            if not self.offline_logged:
                self.offline_logged = True
                self.log(self.t("free_offline_log"))
            clock = format_clock(time.monotonic() - self.offline_since)
            self.phase(self.t("free_phase_offline", clock=clock), self.t("free_offline_banner", clock=clock))
            return
        since, self.offline_since, self.offline_logged = self.offline_since, None, False
        if since is not None:
            self.log(self.t("free_online_again", clock=format_clock(time.monotonic() - since)))
        if announce:
            self.phase_claim()

    def on_item(self, item: FreeItem, code: str, detail: str) -> None:
        e = self.e
        if code == "waiting":
            with e._lock:
                e.states.pop(item.key, None)
            e._changed()
            return
        e._state(item, code, detail)
        if code in (CLAIM_OK, CLAIM_SKIPPED):
            with e._eta_lock:
                e._eta_stats().record_free_progress(claimed=int(code == CLAIM_OK), processed=1)
        if code == CLAIM_OK:
            e._added(item)

    def on_progress(self, stats: BatchClaimStats, current: str) -> None:
        done = self.claimed + stats.claimed
        self.e._set(claimed=done, skipped=max(len(self.history.skipped),
                                              self.skipped + stats.already_owned + stats.skipped),
                    phase=self.t("free_phase_claim", done=done), line=current)

    # -- login -------------------------------------------------------------------------------------------
    def renew_login(self) -> bool:
        """Get fresh cookies from the saved sign-in, without a window."""
        e, t = self.e, self.t
        if not e.saved_login() or self.stop.is_set():
            return False
        now = time.monotonic()
        self.renewals = [ts for ts in self.renewals if now - ts < RENEW_BRAKE_WINDOW]
        if len(self.renewals) >= RENEW_BRAKE_MAX:
            self.braked = t("free_renew_brake", count=len(self.renewals), minutes=int(RENEW_BRAKE_WINDOW // 60))
            self.log(self.braked)
            return False
        self.renewals.append(now)
        self.log(t("free_auto_renew_trying"))
        self.phase(t("free_verify_checking"), t("free_auto_renew_trying"))
        res = refresh_steam_cookies_headless(cfg.LOGIN_PROFILE_DIR, stop_event=self.stop, timeout_seconds=22.0,
                                             ignore_expired_token=self.session.steam_login_secure)
        if not res.ok:
            return False
        self.session.sessionid, self.session.steam_login_secure = res.sessionid, res.steam_login_secure
        self.session._opener = self.session._jar = None      # the next request takes the fresh cookies
        text = t("free_auto_renew_ok", user=res.account_name)
        self.log(f"Free Packages: {text}")
        e._set(badge=t("free_verify_ok", user=res.account_name), line=text)
        e._new_login(res.sessionid, res.steam_login_secure)
        return True

    def check_login(self) -> None:
        t, checking = self.t, self.t("free_verify_checking")
        self.phase(checking, checking)
        ok, info = verify_session(self.session) if self.session.is_configured else (False, "missing")
        # No internet (the router restarts): wait for it instead of calling the login dead.
        while not ok and self.session.is_configured and not self.stop.is_set() and not internet_available():
            self.on_offline(True, 0.0)
            if wait_for_internet(self.stop, on_tick=lambda seconds: self.on_offline(True, seconds)) < 0:
                break
            self.on_offline(False, 0.0, announce=False)
            self.phase(checking, checking)
            ok, info = verify_session(self.session)
        if self.stop.is_set():
            return
        if not ok and self.renew_login():
            ok, info = verify_session(self.session)
        text = t("free_verify_ok", user=info) if ok else t("free_verify_fail", reason=info)
        self.log(f"Free Packages: {text}")
        self.e._set(badge=text)
        if not ok:
            self.wait_for_login()

    def wait_for_login(self) -> bool:
        """Only Free Packages pauses; it goes on by itself with the next working login (v2.0.0)."""
        problems.note(problems.LOGIN)
        if self.braked:
            return False            # Steam refuses something else, a new sign-in would not help
        e, t, text = self.e, self.t, self.t("free_login_paused")
        self.log(text)
        e._set(badge=t("free_session_expired_badge"), waits_for_login=True)
        e.notice(text, True)
        e._login_needed()

        def current() -> tuple[str, str]:
            return self.s.free_sessionid, self.s.free_steam_login_secure

        def accept(sessionid: str, secure: str) -> bool:
            session = SteamWebSession(sessionid, secure)
            ok, info = verify_session(session)
            if ok:
                self.session.sessionid, self.session.steam_login_secure = session.sessionid, secure
                self.session._opener = self.session._jar = None
                e._set(badge=t("free_verify_ok", user=info))
            return ok

        try:
            back = login_pause.wait_for_login(
                self.stop, self.session.steam_login_secure, current=current, accept=accept, renew=self.renew_login,
                online=internet_available, show=lambda: self.phase(t("free_login_phase"), text))
        finally:
            e._set(waits_for_login=False)
        if back:
            self.log(t("free_login_back"))
        return back

    # -- what is left to add -----------------------------------------------------------------------------------
    def read_account(self) -> None:
        apps, subs = self.e._read_owned()
        self.owned_apps, self.owned_subs = set(apps), set(subs)
        with self.e._claimed_lock:
            self.history = self.e._live = load_claimed(cfg.CLAIMED_FREE_FILE)

    def save(self, history: ClaimedHistory) -> None:
        with self.e._claimed_lock:
            save_claimed(history, cfg.CLAIMED_FREE_FILE)

    def open_items(self) -> list[FreeItem]:
        """In the order the list shows, so the visible top is taken first and moves."""
        e, hist = self.e, self.history
        with e._lock:
            items = list(e.items)
        left, seen = [], set()
        for it in e.live_items() + items:
            if it.key in hist.skipped or it.key in seen:
                continue
            seen.add(it.key)
            if self.flt.skip_owned and (
                    it.playtest_of is not None and it.playtest_of in hist.playtests
                    or it.appid is not None and (it.appid in self.owned_apps or it.appid in hist.appids)
                    or it.subid is not None and (it.subid in self.owned_subs or it.subid in hist.subids)
                    or e.filtered_out(it) is not None):
                continue
            left.append(it)
        return finds_first(sort_view_items(left, self.s.free_sort_by, e.seed), e.front(), lambda it: it.key)

    def next_item(self, tried: set[str]) -> Optional[FreeItem]:
        while not self.stop.is_set():
            found = next((it for it in self.open_items() if it.key not in tried), None)
            if found is not None or not self.e.scanning:
                return found
            self.stop.wait(0.3)      # the scan is still bringing more
        return None

    def random_item(self, without: set[str]) -> Optional[FreeItem]:
        """Any open package from anywhere in the list: does Steam still accept something?"""
        pool = [it for it in self.open_items() if it.key not in without and it.playtest_of is None] \
            if self.use_store else []
        if not pool:
            pool = [it for it in (FreeItem(subid=sid, source="import") for sid in self.imported
                                  if sid not in self.owned_subs and sid not in self.history.subids)
                    if it.key not in without and it.key not in self.history.skipped]
        fresh = [it for it in pool if not self.history.fail_counts.get(it.key)]
        return random.SystemRandom().choice(fresh or pool) if pool else None

    # -- the work ---------------------------------------------------------------------------------------------
    def work(self) -> None:
        failed = ""
        try:
            if self.s.pipeline_claim:
                self.check_login()
            again = False
            if self.carried is not None and not self.stop.is_set() and self.s.pipeline_claim:
                left = max(0.0, self.carried["until"] - time.time())
                if not Cooldown(self, time.monotonic() + left, self.carried["reason"], [],
                                probing=not self.carried["window"]).wait():
                    return
                again = True
            while not self.stop.is_set() and self.one_round(again):
                again = True
        except Exception as exc:  # noqa: BLE001 - the page must never hang in "running"
            failed = f"{exc.__class__.__name__}: {exc}"
            dlog_warn("free", f"claimer: {failed}")
        finally:
            self.finish(failed)

    def finish(self, failed: str) -> None:
        e, t = self.e, self.t
        with e._eta_lock:
            e._save_eta()
        with e._claimed_lock:
            e._live = None
        with e._lock:
            for key in [k for k, (code, _d) in e.states.items() if code in IN_WORK]:
                e.states.pop(key)
        numbers = {"claimed": self.claimed, "skipped": self.skipped}
        if self.braked or self.stop.is_set():
            phase, text = t("free_phase_stopped"), self.braked or t("free_pipeline_stopped", **numbers)
        else:
            phase, text = t("free_phase_done"), failed or t("free_pipeline_finished", **numbers)
        e.forget_owned()
        e.rest = None
        e._set(claiming=False, stopping=False, phase=phase, line=text, skipped=e._skipped_count())
        e._changed()
        self.log(text)
        self.log(t("steam_installed_log_hint"))
        if not e.closed.is_set():
            e.notice(text, bool(failed or self.braked))
            if not (failed or self.braked or self.stop.is_set() or self.use_store):
                e.follow_dlcs()      # a run with only a pasted list does not look at the list on the page

    def one_round(self, again: bool) -> bool:
        """Add until Steam says stop, then wait. ``True``: start over from the top of the list."""
        e, s, stop = self.e, self.s, self.stop
        if not s.pipeline_claim:
            return False
        e._refresh_userdata(self.session)
        self.read_account()
        with e._claimed_lock:
            back = self.history.revive_skips(e._base_owned(self.owned_apps), request_access=s.free_playtest_request)
        if back:
            self.save(self.history)
            with e._lock:
                for key in back:
                    e.states.pop(key, None)
            self.log(f"Free Packages: ↻ {len(back)} skipped package(s) back in the queue "
                     f"(base game now owned, or a week-old price check)")
        if self.use_store and not self.imported:
            until = time.monotonic() + 15.0       # the first packages of a fresh scan
            while not e.items and e.scanning and time.monotonic() < until and not stop.wait(0.2):
                pass
        if again:
            self.log(self.t("free_restarting_from_front"))
            with e._lock:
                for key in [k for k, (code, _d) in e.states.items()
                            if code in (CLAIM_RATE_LIMITED, CLAIM_ERROR, CLAIM_OFFLINE, *IN_WORK)]:
                    e.states.pop(key)
        e._changed()
        if stop.is_set():
            return False

        stats, early = self.claim(), self.early
        self.early = 0
        self.claimed += stats.claimed
        self.skipped += stats.already_owned + stats.skipped
        refused = list(stats.rejected_items)
        left = self.open_items() if self.use_store else []
        e._set(claimed=self.claimed, skipped=max(len(self.history.skipped), self.skipped))
        e._changed()
        if stats.auth_error:
            return self.renew_login() or self.wait_for_login()
        if stop.is_set() or not s.pipeline_loop:
            return False
        if refused or left:
            pass
        elif not self.use_store and stats.exhausted or self.use_store and not e.scanning and e.complete \
                or not (stats.claimed + early or stats.rate_limited):
            return False
        window = bool(stats.window_full and stats.resume_at > 0)
        # A full window of our own counting ends to the second; anything else waits the usual time.
        seconds = max(0.0, stats.resume_at - time.time()) + 15.0 if window else s.free_cooldown_minutes * 60.0
        return Cooldown(self, time.monotonic() + seconds, stats.rate_limit_reason, refused, probing=not window).wait()

    def claim(self) -> BatchClaimStats:
        e, s = self.e, self.s
        size = max(0, s.free_batch_size - self.early) if s.free_batch_size > 0 else 0    # 0 = until the limit
        if s.free_batch_size > 0 and not size:
            return BatchClaimStats()
        self.phase_claim()
        return claim_free_batch(
            self.flt, self.session, self.owned_apps, self.owned_subs, self.history,
            imported_subids=self.imported or None, item_provider=self.next_item if self.use_store else None,
            deep_probe_provider=self.random_item, use_store_search=False, batch_size=size,
            request_delay=s.free_request_delay, random_checks=s.free_random_checks,
            stop_event=self.stop, log=self.log, on_progress=self.on_progress, on_item_event=self.on_item,
            save_history=self.save, window_limit=s.free_window_limit, window_minutes=s.free_window_minutes,
            precheck=e._precheck(self.session, self.owned_apps), postcheck=e._postcheck(self.session, self.owned_apps),
            on_offline=self.on_offline, pause_gate=self.wait_while_playing,
            playtest_fn=lambda appid, session: join_playtest(appid, session, request_access=s.free_playtest_request))

    def wait_while_playing(self) -> None:
        t, e = self.t, self.e

        def tick(games: Iterable[int], left: float) -> None:
            self.phase(t("ff_pause_phase"), t("ff_pause_buffer", clock=format_clock(left)) if left > 0
                       else t("ff_pause_status", games=e._game_names(games)))

        if e.gate.wait(self.stop, tick) and not self.stop.is_set():
            self.phase_claim()


class Cooldown:
    """Steam's limit is reached: count down, and now and then try whether Steam accepts one again."""

    def __init__(self, run: ClaimRun, until: float, reason: str, refused: list[FreeItem], probing: bool) -> None:
        self.run, self.until, self.reason, self.probing = run, until, reason, probing
        run.read_account()
        # A package that never failed on its own comes first: a broken one must not hide that Steam is open again.
        refused = sorted((it for it in refused if it.playtest_of is None),
                         key=lambda it: run.history.fail_counts.get(it.key, 0))
        self.top = {it.key for it in refused}
        pool = [it for it in run.open_items() if it.playtest_of is None] if run.use_store else []
        pool = random.sample(pool, min(50, len(pool)))
        trials: dict[str, FreeItem] = {}
        for it in (*refused, *(FreeItem(subid=sid, source="import") for sid in run.imported), *pool):
            trials.setdefault(it.key, it)               # refused ones stay in front, also when the pool has them too
        self.trials = list(trials.values())
        self.attempt = 0

    @property
    def pause(self) -> float:
        """Seconds until the next trial: one minute, then twice as long each time, at most ten minutes."""
        return min(TRIAL_GAP_MAX, TRIAL_GAP * 2.0 ** min(self.attempt, 10))

    def draws(self) -> Iterator[FreeItem]:
        """Packages for one trial, each a random one that had no turn yet; then whatever else is open."""
        run, hist = self.run, self.run.history
        seen = set(self.top)
        for _ in range(6):                  # an owned one or a DLC says nothing, so there are some to spare
            item = hist.draw(run.random_item, seen)
            if item is None:
                break
            seen.add(item.key)
            yield item
        yield from (it for it in self.trials if it.key not in seen or it.key in self.top)

    def wait(self) -> bool:
        """``True``: try the whole list again; ``False``: nothing is left or you stopped."""
        self.run.e.rest = {"until": time.time() + max(0.0, self.until - time.monotonic()), "reason": self.reason,
                           "window": not self.probing}
        try:
            return self._wait()
        finally:
            self.run.e.rest = None

    def _wait(self) -> bool:
        run, t = self.run, self.run.t
        next_try = time.monotonic() + self.pause
        while not run.stop.is_set():
            now = time.monotonic()
            left = self.until - now
            if left <= 0:
                return True
            # No trial claim while you play yourself; the countdown goes on.
            trying = bool(self.probing and run.s.free_random_checks == 0 and not run.e.gate.blocked and self.trials)
            clock = format_clock(left)
            if trying and now >= next_try:
                answer = self.trial(clock)
                if answer is not None:
                    return answer
                next_try = time.monotonic() + self.pause
                continue
            if trying:
                line = t("free_cooldown_probe_banner", clock=clock,
                         reason=claim_reason.shown(self.reason, t) or t("free_limit_short"),
                         probe_clock=format_clock(next_try - now), attempt=self.attempt + 1)
            elif self.reason:
                line = t("free_cooldown_banner", reason=claim_reason.shown(self.reason, t), clock=clock)
            else:
                line = t("free_phase_cooldown", clock=clock)
            run.phase(t("free_phase_cooldown", clock=clock), line)
            run.stop.wait(min(1.0, max(0.2, left)))
        return False

    def trial(self, clock: str) -> Optional[bool]:
        """One trial claim. ``None``: Steam is still closed, wait on."""
        run, t, hist = self.run, self.run.t, self.run.history
        if not any(it.key not in hist.skipped and it.appid not in hist.appids and it.subid not in hist.subids
                   for it in self.trials):
            return False
        self.attempt += 1
        run.phase(t("free_phase_cooldown", clock=clock), t("free_cooldown_probing", attempt=self.attempt))
        outcome, item, detail = probe_cooldown_ready(
            (it for it in self.draws() if it.key not in hist.skipped), run.session, run.owned_apps, run.owned_subs, hist,
            skip_owned=run.flt.skip_owned, log=run.log, on_item_event=run.on_item, save_history=run.save)
        if outcome == "ready_claimed":
            run.claimed += 1
            run.early = 1
            run.e._set(claimed=run.claimed,
                       line=t("free_cooldown_early_ok", name=item.display_name if item else "Package"))
            return True
        if outcome == "ready_retry":
            return True
        if outcome == "exhausted":
            return False
        if outcome == "auth_error":
            return None if run.renew_login() or run.wait_for_login() else False
        if outcome == "offline":
            if run.offline_since is None:
                run.offline_since = time.monotonic()
            if not run.offline_logged:
                run.offline_logged = True
                run.log(t("free_offline_cooldown_log"))
            self.reason = t("free_offline_short")
            return None
        if run.offline_since is not None:
            run.on_offline(False, 0.0, announce=False)
        if item is not None and item.key not in self.top:
            run.on_item(item, "waiting", "")      # back to its place instead of sticking to the top
        self.reason = detail or self.reason
        return None
