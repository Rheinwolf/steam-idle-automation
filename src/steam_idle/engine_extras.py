"""Card farming, wishlist check and store tag names for the windowed engine – no window in here.

A mixin of :class:`headless.Engine`. Card farming joins ``runners`` like the playtime and the
achievements run (:class:`CardRun` answers the same questions), so every pause – own play,
another device, schedule, Steam gone – and the clean shutdown apply to it without extra code.
"""

from __future__ import annotations

import datetime as _dt
import random
import shutil
import tempfile
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import card_farming as cf, card_log, card_watch, config as cfg, hidden_games, kept, refund_guard, schedule, slot_share, store_search as ss, wishlist
from .debug_log import dlog_warn
from .i18n import steam_language
from .library import Game, detect_local_steam_id, find_steam_folder
from .scheduler import Job, Snapshot

CARDS, FREE = "cards", "free"
CARD_OPTIONS = {"cards_mode", "cards_sweep_hours", "cards_quick_minutes", "cards_skip_hours", "cards_hold_others",
                "cards_parallel", "cards_check_minutes", "cards_order", "cards_warmup_hours", "cards_warmup_parallel",
                "excluded", "hide_alone"}
PLACE_SECONDS = 30.0        # so long the other functions may take to close their games
PHONE_GAMES, PHONE_CAME = 200, 30


@dataclass(frozen=True)
class CardStatus:
    games: tuple[cf.CardGame, ...] = ()        # with drops left
    running: frozenset[int] = frozenset()
    on: bool = False
    stopping: bool = False
    paused: bool = False
    loading: bool = False
    error: str = ""
    progress: dict[int, cf.Progress] = field(default_factory=dict)
    minutes: Optional[float] = None            # until the last card, about
    pace: float = cf.PACE_MINUTES
    held: bool = False                         # playtime and achievements wait for the cards
    came: tuple[dict, ...] = ()                # card_log rows, newest first
    now: int = 0                               # cards that arrived in this run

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

    def __init__(self, farmer: cf.CardFarmer, stop_dir: Path, wanted: int, warmup: int = 1, watch: bool = False) -> None:
        self.farmer, self._stop_dir, self.wanted = farmer, stop_dir, max(1, wanted)
        self.warmup = max(1, warmup)
        self.watch = watch          # started by the card watch, not by the person
        self.rests = False          # stopped by hand: a page that comes after that starts nothing new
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
        self._card_known = False        # the list has been read, so an empty one means none are left
        self._card_loading = False
        self._card_error = ""
        self._card_rows: Optional[list[dict]] = None        # what has arrived, read when it is asked for
        self._card_page: tuple[cf.CardGame, ...] = ()       # v3.3.1: the last whole badges page a run has read
        self._cw_next: Optional[float] = None
        self.card_watch = card_watch.CardWatch(
            lambda: self.settings, lambda: self.t, lambda: str(self._card_login()[1] or ""), log=self.log,
            desktop=lambda *note: self._emit("event_note", note), phone=self._release_phone,
            out=lambda *note: self.outlets.send("cards", *note))
        self._wish_busy = False
        self._wish_last: Optional[float] = None
        self._wish_next = 0.0
        self.tags = ss.TagNames(cfg.CACHE_DIR / ss.TAGS_FILE)
        self._tags_busy = False

    def _extras_tick(self, now: float) -> None:
        if now >= self._wish_next:
            self._wish_next = now + 60.0
            self._maybe_check_wishlist()
        if self._cw_next is None:
            self._cw_next = now + card_watch.FIRST_SECONDS
        if now >= self._cw_next:
            self._cw_next = now + card_watch.LOOK_SECONDS
            self._watch_cards()

    def _extras_options(self, keys: Iterable[str]) -> None:
        keys = set(keys)
        if keys & {"free_sessionid", "free_steam_login_secure"} or any(k.startswith("cw_") for k in keys):
            self.card_watch.options_changed()
            if self._cw_next is not None:
                self._cw_next = 0.0         # not in the first minutes after the start
            self._cards_changed()
        run = self.runners.get(CARDS)
        if run is not None and CARD_OPTIONS & keys:
            s, farmer = self.settings, run.farmer
            run.wanted, farmer.warmup_hours, run.warmup = self._card_plan()
            run.set_schedule_cap(0)
            farmer.check_seconds = cf.normalize_check_minutes(s.cards_check_minutes) * 60
            farmer.excluded, farmer.order = set(hidden_games.left_alone(s)), s.cards_order
            farmer.quick_seconds, farmer.skip_hours = s.cards_quick_minutes * 60, s.cards_skip_hours
            farmer.new_round()
            self._apply_pauses()

    # -- trading cards ---------------------------------------------------------------------------
    def _card_login(self) -> tuple[Optional[cf.CommunitySession], Optional[int]]:
        s = self.settings
        session = cf.CommunitySession(s.free_sessionid, s.free_steam_login_secure)
        steamid = cf.steamid_from_login_secure(s.free_steam_login_secure)
        return (session, steamid) if session.is_configured and steamid is not None else (None, None)

    def _card_plan(self) -> tuple[int, float, int]:
        s = self.settings
        return cf.plan(s.cards_mode, s.cards_sweep_hours, s.cards_parallel, s.cards_warmup_hours, s.cards_warmup_parallel)

    def _card_log(self) -> list[dict]:
        if self._card_rows is None:
            self._card_rows = card_log.load(cfg.DATA_DIR / card_log.FILE_NAME)
        return self._card_rows

    def _card_came(self, game: cf.CardGame, names: tuple[str, ...], count: int, minutes: float) -> None:
        """A card has arrived: write it down, say so and learn how long one takes."""
        t, run = self.t, self.runners.get(CARDS)
        account = str(cf.steamid_from_login_secure(self.settings.free_steam_login_secure) or "")
        rows = self._card_rows = [*self._card_log(), *card_log.rows_for(
            account, game.appid, game.name, names, count, game.drops, minutes, time.time())][-card_log.KEEP:]
        try:
            card_log.save(cfg.DATA_DIR / card_log.FILE_NAME, rows)
        except OSError as exc:
            dlog_warn("cards", f"{card_log.FILE_NAME}: {exc}")
        if run is not None:
            run.farmer.pace = card_log.pace(rows, account)
        text = t("cards_got_named", name=game.name, card=", ".join(names)) if len(names) == count else \
            t("cards_got", name=game.name, n=count)
        rest = t("cards_left_n", left=game.drops) if game.drops else t("cards_last")
        self.log(f"{text} {rest}")
        if self.settings.cards_tell == "card":
            self._release_phone(t("cards_open"), f"{text} {rest}", rest)      # no names for a foreign server

    def _card_tell(self, kind: str, text: str) -> None:
        tell = self.settings.cards_tell
        if kind == cf.EV_DONE and tell != "off" or kind == cf.EV_FINISHED and tell == "game":
            self._release_phone(self.t("cards_open"), text, self.t("cards_open"))

    def card_status(self) -> CardStatus:
        run = self.runners.get(CARDS)
        farmer = run.farmer if run is not None else None
        games = tuple(farmer.todo) if farmer is not None and farmer.rounds else self._card_games
        came = tuple(reversed(self._card_log()))
        order = tuple(cf.with_drops(games, hidden_games.left_alone(self.settings), self.settings.cards_order))
        if farmer is None:
            account = str(cf.steamid_from_login_secure(self.settings.free_steam_login_secure) or "")
            pace, (parallel, hours, warmup) = card_log.pace(self._card_log(), account), self._card_plan()
            return CardStatus(order, loading=self._card_loading, error=self._card_error, pace=pace, came=came,
                              minutes=cf.sweep_minutes(order, hours, warmup, pace) if parallel == 1 and order else None)
        running = frozenset(farmer.running_appids())
        if farmer.rounds:           # as it is worked through: what runs is on top
            order = tuple(sorted((g for g in games if g.appid not in farmer.excluded), key=lambda g: g.appid not in running))
        return CardStatus(order, running, True, farmer.stopping, farmer.paused, self._card_loading, self._card_error,
                          farmer.progress(), farmer.minutes_left(), farmer.pace, bool(self._cards_held()), came, farmer.cards)

    def card_block(self) -> dict:
        """``cards`` in the details of the phone, see docs/REMOTE_API.md."""
        st, s = self.card_status(), self.settings

        def whole(minutes: Optional[float]) -> Optional[int]:
            return None if minutes is None else round(minutes)

        games, gone = [], hidden_games.gone(s, hidden_games.PHONE, st.running)
        for g in [g for g in st.games if g.appid not in gone][:PHONE_GAMES]:
            p = st.progress.get(g.appid, cf.Progress())
            state = "waiting" if g.appid not in st.running else "warming" if p.warm is not None else "running"
            games.append({"appid": g.appid, "name": g.name, "drops": g.drops, "hours": round(g.hours, 1), "state": state,
                          "warm": whole(p.warm), "next": whole(p.next) if state == "running" else None})
        return {"on": st.on, "stopping": st.stopping, "paused": st.paused, "loading": st.loading, "error": st.error,
                "loaded": self._card_known or bool(st.games),
                "ready": self._card_login()[0] is not None, "mode": s.cards_mode, "hold": s.cards_hold_others, "held": st.held,
                "games": games, "count": len(st.games), "drops": st.drops, "minutes": whole(st.minutes), "pace": round(st.pace),
                "arrived": st.now, "today": card_log.today(st.came),
                "watch": self._watch_block(),
                "came": [{k: r[k] for k in ("at", "appid", "name", "card", "left")} for r in [r for r in st.came if r["appid"] not in gone][:PHONE_CAME]]}

    def _cards_changed(self) -> None:
        self._emit("cards", self.card_status())

    # -- the watch: looks by itself and starts a run (v3.3.1) ------------------------------------------
    def _watch_state(self) -> tuple[bool, bool]:
        """(playtime or achievements are running, the schedule keeps the cards closed)."""
        s = self.settings
        rules = schedule.normalize_rules(s.schedule_rules) if s.schedule_enabled else []
        return bool(set(self.runners) - {CARDS}), bool(rules) and not schedule.is_allowed(rules, CARDS, _dt.datetime.now())

    def _watch_cards(self) -> None:
        if CARDS in self.runners or self._card_loading or self.net.offline or self._holds(CARDS) or self.boom_phase:
            return
        if self.card_watch.look_due():
            self.load_cards(watch=True)
        elif self.card_watch.ready(*self._watch_state()):
            problem = self.start_cards(watch=True)
            if problem:
                self.log(f"{self.t('cw_title')}: {problem}")
                self.card_watch.ended(True)

    def _watch_took(self, games: Iterable[cf.CardGame], quiet: bool, account: int) -> None:
        """Somebody has read the badges page of ``account`` (any thread). ``quiet``: the person is looking at the list already."""
        self.card_watch.take(games, str(account))

        def news() -> None:
            if self.settings.cw_on:
                rows = self.card_watch.news()
                self.card_watch.tell([] if quiet else rows)

        self.post(news)

    def card_watch_text(self) -> str:
        """What the watch is doing, for the settings and the window."""
        if not self.settings.cw_on:
            return ""
        if self._card_loading:
            return self.t("cards_loading")
        text = self.card_watch.state_text(self.card_watch.view(*self._watch_state()))
        return f"{self._card_error}\n{text}" if self._card_error else text

    def _watch_block(self) -> dict:
        view = self.card_watch.view(*self._watch_state())
        return {"on": view.on, "do": self.card_watch.options["cw_do"], "at": int(view.at), "next": int(view.next), "games": view.games,
                "drops": view.drops, "why": view.why, "min": self.card_watch.options["cw_min"], "which": self.card_watch.options["cw_which"]}

    def load_cards(self, watch: bool = False) -> None:
        """Which games still have card drops, without farming them. ``watch``: nobody asked, so say what was found."""
        session, steamid = self._card_login()
        if self._card_loading:
            return
        if session is None or steamid is None:
            self._card_error = self.t("free_need_cookies")
            self.card_watch.failed()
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
                self._card_loading = False
                if self._card_login()[1] != steamid:        # somebody else has signed in meanwhile
                    self._cards_changed()
                    return
                self._card_error = error
                if games is not None:
                    self._card_games, self._card_known = tuple(games), True
                    self._watch_took(games, not watch, steamid)
                else:
                    self.card_watch.failed()
                self._cards_changed()

            self.post(done)

        threading.Thread(target=work, name="cards-list", daemon=True).start()

    def start_cards(self, watch: bool = False) -> str:
        """Farm trading cards. Returns "" or what is missing, as a text. ``watch``: started by the watch, which may leave games out."""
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
        waits = [float("-inf")]

        def place(game: cf.CardGame) -> bool:
            """A place at Steam. The functions that pause for the cards need a moment to close their games."""
            gone, seconds = lambda: farmer.stopping or farmer.paused, slot_share.ask_seconds(self.settings)
            if not (self.settings.cards_hold_others and farmer.alone):
                return self.slot_pool.wait_acquire(game.appid, CARDS, seconds, gone)
            if time.monotonic() - waits[0] > 2 * PLACE_SECONDS:      # once for all the games that start now
                waits[0] = time.monotonic()
            while not self.slot_pool.try_acquire(game.appid, CARDS):
                if gone() or time.monotonic() - waits[0] > PLACE_SECONDS:
                    return False
                time.sleep(0.2)
            return True

        def start(game: cf.CardGame) -> Optional[Job]:
            if not self.invisible.wait(CARDS, lambda: farmer.stopping or farmer.paused) or not place(game):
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
            cf.EV_SKIPPED: lambda g, hours: t("cards_skipped", name=g.name, hours=f"{hours:.0f}"),
            cf.EV_DONE: lambda: self._cards_done_text(watch),
        }

        def on_event(kind: str, *args: Any) -> None:       # the farmer's thread
            if kind == cf.EV_CARD:
                self.post(lambda: self._card_came(*args))
            if kind in texts:
                text = texts[kind](*args)
                self._show(text)
                self.post(lambda: self._card_tell(kind, text))
            if kind == cf.EV_ENDED:
                run.ended()
            self.post(self._cards_changed)

        def fetch() -> Optional[list[cf.CardGame]]:       # the farmer's thread
            games = cf.fetch_card_games(session, steamid)
            if games is None:
                return None
            self._card_page = tuple(games)
            self._watch_took(games, not watch and not farmer.rounds, steamid)
            if run.rests:           # it was stopped while this page was on its way
                self.card_watch.rest()
            return self.card_watch.wants(games) if watch else games

        parallel, hours, warmup = self._card_plan()
        farmer = cf.CardFarmer(fetch, start,
                               lambda game: self.slot_pool.release(game.appid), on_event,
                               max_parallel=parallel, check_minutes=s.cards_check_minutes, excluded=hidden_games.left_alone(s),
                               order=s.cards_order, warmup_hours=hours, warmup_parallel=warmup,
                               seed=random.randrange(1, 1 << 31),
                               look=lambda game: cf.fetch_game(session, steamid, game.appid),
                               quick_minutes=s.cards_quick_minutes, skip_hours=s.cards_skip_hours,
                               pace=card_log.pace(self._card_log(), str(steamid)), room=self.slot_pool.free,
                               on_alone=lambda: self.post(self._apply_pauses))
        run = CardRun(farmer, stop_dir, parallel, warmup, watch)
        self._card_page = ()
        self.runners[CARDS] = run
        self._apply_pauses()          # started outside a schedule window: begins paused
        run.start()
        self.log(t("cards_msg_on") if s.cards_mode == cf.SWEEP else t("cards_on", n=parallel, minutes=s.cards_check_minutes))
        if s.cards_hold_others:
            self.log(t("cards_hold_note"))
        self._cards_changed()
        self._emit("run", (CARDS, "started"))
        return ""

    def stop_cards(self) -> None:
        run = self.runners.get(CARDS)
        if run is not None and not run.farmer.stopping:
            run.farmer.stop()
            self.log(self.t("cards_stopping"))
            self._cards_changed()

    def stop_cards_by_hand(self) -> None:
        """The person wants quiet: the watch leaves these games alone until more cards come."""
        run = self.runners.get(CARDS)
        if run is not None:
            run.rests = True
            self.card_watch.rest(self._card_page, str(self._card_login()[1] or ""))
        self.stop_cards()

    def _cards_done_text(self, watch: bool) -> str:
        """A run is through. One of the watch may have left games out, so it must not say that every card is there."""
        t, alone = self.t, set(hidden_games.left_alone(self.settings))
        left = [g for g in self._card_page if g.drops > 0 and g.appid not in alone] if watch else []
        if not left:
            return t("cards_all_done")
        text = f"{t('cw_title')}: {t('cards_sum', games=len(left), drops=sum(g.drops for g in left))}"
        return f"{text} · {t('cw_why_refund')}" if any(refund_guard.is_held(g.appid) for g in left) and self.settings.cw_refund else text

    def _reap_cards(self) -> None:
        run = self.runners.get(CARDS)
        if run is not None and not run.is_alive():
            if run.farmer.rounds:       # an empty list means that every card is there
                left = {g.appid: g for g in run.farmer.todo}
                self._card_games = tuple(left.get(g.appid, g) for g in self._card_page) or tuple(run.farmer.todo)      # with the games the watch left out
                self._card_known = True
            if run.farmer.stopping:
                self.power.stopped(CARDS)
            self.card_watch.ended(not run.farmer.stopping and (bool(run.farmer.todo) or not run.farmer.rounds or run.farmer.auth_failed))
            del self.runners[CARDS]
            self._apply_pauses()          # playtime and achievements go on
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
        """The wishlist as it was last time (v2.1.4), to be shown before Steam is asked. Not for the window's thread."""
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

