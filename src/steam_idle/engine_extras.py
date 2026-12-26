"""Card farming, wishlist check and store tag names for the windowed engine – no window in here.

A mixin of :class:`headless.Engine`. Card farming joins ``runners`` like the playtime and the
achievements run (:class:`CardRun` answers the same questions), so every pause – own play,
another device, schedule, Steam gone – and the clean shutdown apply to it without extra code.
"""

from __future__ import annotations

import random
import shutil
import tempfile
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import card_farming as cf, config as cfg, kept, schedule, slot_share, store_search as ss, wishlist
from .debug_log import dlog_warn
from .i18n import steam_language
from .library import Game, detect_local_steam_id, find_steam_folder
from .scheduler import Job, Snapshot

CARDS, FREE = "cards", "free"


@dataclass(frozen=True)
class CardStatus:
    games: tuple[cf.CardGame, ...] = ()        # with drops left
    running: frozenset[int] = frozenset()
    on: bool = False
    stopping: bool = False
    paused: bool = False
    loading: bool = False
    error: str = ""

    @property
    def drops(self) -> int:
        return sum(g.drops for g in self.games)


@dataclass(frozen=True)
class WishResult:
    items: list = field(default_factory=list)
    deals: list = field(default_factory=list)
    error: str = ""
    fetched: float = 0.0        # when Steam said so, 0 = just now


class CardRun:
    """A :class:`card_farming.CardFarmer` that behaves like a run of the scheduler."""
    jobs = (None,)      # never empty: ExtrasMixin takes the finished run away, not the engine

    def __init__(self, farmer: cf.CardFarmer, stop_dir: Path, wanted: int, warmup: int = 1) -> None:
        self.farmer, self._stop_dir, self.wanted = farmer, stop_dir, max(1, wanted)
        self.warmup = max(1, warmup)
        self.playtime_seed = 0
        self.unlocked = 0
        self._ended = threading.Event()

    def start(self) -> None:
        self.farmer.start()

    def ask_stop(self) -> None:
        self.farmer.stop()

    def card_jobs(self) -> list[Job]:
        return list(self.farmer.jobs.values())

    def stop(self, wait: float = 15.0) -> None:
        self.farmer.stop()
        self._ended.wait(wait)

    def ended(self) -> None:
        self._ended.set()
        shutil.rmtree(self._stop_dir, ignore_errors=True)

    def is_alive(self) -> bool:
        return not self._ended.is_set()

    @property
    def is_paused(self) -> bool:
        return self.farmer.paused

    def pause(self) -> int:
        self.farmer.set_paused(True)
        return 0

    def resume(self) -> None:
        self.farmer.set_paused(False)

    def set_schedule_cap(self, cap: int) -> None:
        self.farmer.max_parallel = max(1, min(cap or self.wanted, self.wanted))
        self.farmer.warmup_parallel = max(1, min(cap or self.warmup, self.warmup))

    def enqueue_games(self, *_args: Any, **_kw: Any) -> int:
        return 0     # the badges page decides which games run

    def snapshot(self) -> Snapshot:
        return Snapshot([], [], [], 0, 0, 0.0)


class _Watcher(schedule.ScheduleWatcher):
    """Keeps the last changes: the engine only acts on playtime and achievements itself."""

    def __init__(self) -> None:
        super().__init__()
        self.last: list[tuple[str, str]] = []

    def check(self, *args: Any, **kw: Any) -> list[tuple[str, str]]:
        self.last = super().check(*args, **kw)
        return self.last


class ExtrasMixin:
    """Expects the attributes of :class:`headless.Engine` and ``self.free`` (a FreeEngine)."""

    settings: cfg.Settings
    runners: dict
    free: Any

    def _extras_init(self) -> None:
        self._watcher = _Watcher()
        self._card_games: tuple[cf.CardGame, ...] = ()
        self._card_loading = False
        self._card_error = ""
        self._wish_busy = False
        self._wish_last: Optional[float] = None
        self._wish_next = 0.0
        self.tags = ss.TagNames(cfg.CACHE_DIR / ss.TAGS_FILE)
        self._tags_busy = False

    def _extras_tick(self, now: float) -> None:
        if now >= self._wish_next:
            self._wish_next = now + 60.0
            self._maybe_check_wishlist()

    def _extras_options(self, keys: Iterable[str]) -> None:
        run = self.runners.get(CARDS)
        if run is not None and {"cards_parallel", "cards_check_minutes", "cards_order", "cards_warmup_hours",
                                 "cards_warmup_parallel", "excluded"} & set(keys):
            run.wanted, run.warmup = self.settings.cards_parallel, self.settings.cards_warmup_parallel
            run.set_schedule_cap(0)
            run.farmer.check_seconds = cf.normalize_check_minutes(self.settings.cards_check_minutes) * 60
            run.farmer.excluded = set(self.settings.excluded)
            run.farmer.order = self.settings.cards_order
            run.farmer.warmup_hours = self.settings.cards_warmup_hours

    # -- trading cards ---------------------------------------------------------------------------
    def _card_login(self) -> tuple[Optional[cf.CommunitySession], Optional[int]]:
        s = self.settings
        session = cf.CommunitySession(s.free_sessionid, s.free_steam_login_secure)
        steamid = cf.steamid_from_login_secure(s.free_steam_login_secure)
        return (session, steamid) if session.is_configured and steamid is not None else (None, None)

    def card_status(self) -> CardStatus:
        run = self.runners.get(CARDS)
        farmer = run.farmer if run is not None else None
        games = tuple(farmer.todo) if farmer is not None and farmer.rounds else self._card_games
        return CardStatus(tuple(cf.with_drops(games, self.settings.excluded, self.settings.cards_order,
                                              farmer.seed if farmer is not None else 0)),
                          frozenset(farmer.running_appids()) if farmer is not None else frozenset(),
                          farmer is not None, farmer is not None and farmer.stopping,
                          farmer is not None and farmer.paused, self._card_loading, self._card_error)

    def _cards_changed(self) -> None:
        self._emit("cards", self.card_status())

    def load_cards(self) -> None:
        """Which games still have card drops, without farming them."""
        session, steamid = self._card_login()
        if self._card_loading:
            return
        if session is None or steamid is None:
            self._card_error = self.t("free_need_cookies")
            self._cards_changed()
            return
        self._card_loading, self._card_error = True, ""
        self._cards_changed()

        def work() -> None:
            games, error = None, ""
            try:
                games = cf.fetch_card_games(session, steamid)
                error = "" if games is not None else self.t("cards_auth")
            except Exception as exc:  # noqa: BLE001 - shown in the window
                error = self.t("cards_error", error=str(exc) or exc.__class__.__name__)

            def done() -> None:
                self._card_loading, self._card_error = False, error
                if games is not None:
                    self._card_games = tuple(games)
                self._cards_changed()

            self.post(done)

        threading.Thread(target=work, name="cards-list", daemon=True).start()

    def start_cards(self) -> str:
        """Farm trading cards. Returns "" or what is missing, as a text."""
        t, s = self.t, self.settings
        if CARDS in self.runners:
            return ""
        session, steamid = self._card_login()
        if session is None or steamid is None:
            return t("free_need_cookies")
        dll = self._library_file()
        if dll is None:
            return t("dll_missing")
        stop_dir = Path(tempfile.mkdtemp(prefix="steam_idle_cards_"))

        def start(game: cf.CardGame) -> Optional[Job]:
            if not self.slot_pool.wait_acquire(game.appid, CARDS, slot_share.ask_seconds(self.settings),
                                               lambda: farmer.stopping or farmer.paused):
                return None
            try:
                return Job(Game(game.appid, game.name), 0.0, False, dll, stop_dir, lambda _job, _line: None,
                           steam_path=s.steam_path)
            except OSError as exc:
                self.slot_pool.release(game.appid)
                self._show(t("cards_start_failed", name=game.name, error=exc))
                return None

        texts: dict[str, Callable[..., str]] = {
            cf.EV_ROUND: lambda todo: t("cards_round", games=len(todo), drops=sum(g.drops for g in todo)),
            cf.EV_STARTED: lambda g: t("cards_started_one", name=g.name, drops=g.drops),
            cf.EV_FINISHED: lambda g: t("cards_finished_one", name=g.name),
            cf.EV_AUTH: lambda: t("cards_auth"),
            cf.EV_ERROR: lambda text: t("cards_error", error=text),
            cf.EV_DONE: lambda: t("cards_all_done"),
        }

        def on_event(kind: str, *args: Any) -> None:       # the farmer's thread
            if kind in texts:
                self._show(texts[kind](*args))
            if kind == cf.EV_ENDED:
                run.ended()
            self.post(self._cards_changed)

        farmer = cf.CardFarmer(lambda: cf.fetch_card_games(session, steamid), start,
                               lambda game: self.slot_pool.release(game.appid), on_event,
                               max_parallel=s.cards_parallel, check_minutes=s.cards_check_minutes, excluded=s.excluded,
                               order=s.cards_order, warmup_hours=s.cards_warmup_hours,
                               warmup_parallel=s.cards_warmup_parallel, seed=random.randrange(1, 1 << 31))
        run = CardRun(farmer, stop_dir, s.cards_parallel, s.cards_warmup_parallel)
        self.runners[CARDS] = run
        self._apply_pauses()          # started outside a schedule window: begins paused
        run.start()
        self.log(t("cards_on", n=s.cards_parallel, minutes=s.cards_check_minutes))
        self._cards_changed()
        self._emit("run", (CARDS, "started"))
        return ""

    def stop_cards(self) -> None:
        run = self.runners.get(CARDS)
        if run is not None and not run.farmer.stopping:
            run.farmer.stop()
            self.log(self.t("cards_stopping"))
            self._cards_changed()

    def _reap_cards(self) -> None:
        run = self.runners.get(CARDS)
        if run is not None and not run.is_alive():
            self._card_games = tuple(run.farmer.todo) or self._card_games
            if run.farmer.stopping:
                self.power.stopped(CARDS)
            del self.runners[CARDS]
            self._cards_changed()
            self._emit("run", (CARDS, "ended"))

    # -- schedule for cards and free packages ------------------------------------------------------
    def _extras_schedule(self) -> None:
        """After the engine has looked at the schedule: the two functions it does not know."""
        changes, self._watcher.last = self._watcher.last, []
        if not changes:
            return
        s, t = self.settings, self.t
        opts = schedule.normalize_mode_options(s.schedule_modes)
        for mode, state in changes:
            if mode not in (CARDS, FREE):
                continue
            name = t("schedule_mode_" + mode)
            active = CARDS in self.runners if mode == CARDS else self.free.claiming
            if state == "allowed" and opts[mode]["auto_start"] and not active and not self._holds(mode):
                self.log(t("schedule_log_autostart", mode=name))
                problem = self.start_cards() if mode == CARDS else {
                    "login": t("free_need_cookies"), "source": t("free_need_source")}.get(self.free.start_claiming(), "")
                if problem:
                    self.log(t("schedule_problem", text=problem))
            elif state != "allowed" and opts[mode]["outside"] == "stop" and active:
                self.log(t("schedule_log_stopped", mode=name))
                self.power.plan_stops(mode)
                self.stop_cards() if mode == CARDS else self.free.stop_claiming()

    # -- wishlist ----------------------------------------------------------------------------------
    def _maybe_check_wishlist(self) -> None:
        hours = self.settings.wishlist_check_hours
        if hours <= 0 or self._wish_busy or self._holds("scans"):
            return
        if self._wish_last is None:
            self._wish_last = wishlist.load_last_check(cfg.DATA_DIR / wishlist.ALERTS_FILE)
        if wishlist.is_due(self._wish_last, hours):
            self.check_wishlist()

    def kept_wishlist(self) -> Optional[WishResult]:
        """The wishlist as it was last time (v4.5.7), to be shown before Steam is asked. Not for the window's thread."""
        s = self.settings
        found = kept.load_wishlist(kept.owner(s))
        return WishResult(wishlist.sort_items(found.items), fetched=found.fetched) if found.items else None

    def check_wishlist(self, manual: bool = False) -> None:
        """Wishlist with today's prices; every new deal is reported once."""
        if self._wish_busy:
            return
        self._wish_busy = True
        s, t = self.settings, self.t
        country, language = s.wishlist_country or wishlist.default_country(), steam_language(t.language)
        limits = s.wishlist_min_discount, s.wishlist_max_price
        alerts = cfg.DATA_DIR / wishlist.ALERTS_FILE

        def look() -> WishResult:
            steam_id = s.steam_id.strip()
            if not steam_id.isdigit():
                steam_id = detect_local_steam_id(find_steam_folder(s.steam_path))
            if not steam_id:
                return WishResult(error=t("wish_no_steamid"))
            wish = wishlist.fetch_wishlist(steam_id, s.api_key)
            if not wish:
                return WishResult(error=t("wish_error" if wish is None else "wish_empty"))
            items = wishlist.sort_items(wishlist.merge(wish, wishlist.fetch_prices([w.appid for w in wish], country,
                                                                                   language)))
            kept.save_wishlist(steam_id, items)
            deals, reported = wishlist.new_deals(items, wishlist.load_alerts(alerts), *limits)
            wishlist.save_alerts(alerts, reported, time.time())
            return WishResult(items, deals)

        def work() -> None:
            try:
                res = look()
            except Exception as exc:  # noqa: BLE001 - tried again next time
                dlog_warn("wishlist", f"{exc.__class__.__name__}: {exc}")
                res = WishResult(error=t("wish_error"))
            self.post(lambda: done(res))

        def done(res: WishResult) -> None:
            self._wish_busy, self._wish_last = False, time.time()
            if res.items:
                self.log(t("wish_checked", total=len(res.items), sale=sum(1 for i in res.items if i.on_sale),
                           new=len(res.deals)))
            for d in res.deals[:25]:
                self.log(t("wish_deal", name=d.display_name, pct=d.discount_pct, price=d.price_text,
                           was=d.original_text or "–"))
            if res.error and manual:
                self.log(res.error)
            self._emit("wishlist", res)

        threading.Thread(target=work, name="wishlist", daemon=True).start()

    # -- tag names -----------------------------------------------------------------------------------
    def refresh_tags(self, force: bool = False) -> None:
        """Steam's tag names in the language of the app, asked once a week."""
        lang = self.settings.store_search_tag_language or steam_language(self.t.language)
        if self._tags_busy or not force and not self.tags.is_due(lang):
            return
        self._tags_busy = True

        def work() -> None:
            error = ""
            try:
                self.tags.refresh(lang)
            except (OSError, ValueError) as exc:
                error = str(exc)
            self._tags_busy = False
            if error:
                self._show(self.t("ss_tags_failed", error=error))
            else:
                self._emit("tags", None)

        threading.Thread(target=work, name="store-tags", daemon=True).start()

