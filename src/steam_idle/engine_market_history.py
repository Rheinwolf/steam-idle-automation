"""The price history of the whole market as the window shows it (v2.4.4), and its place in the engine.

The rules are in :mod:`market_history`; here is what it says and :class:`MarketHistoryMixin`.
"""
from __future__ import annotations

import time
from typing import Any

from . import config as cfg, kept, market_catalog as mc, market_history as mh, market_watch as mw
from .cache_manager import describe_bytes
from .engine_catalog import num
from .eta import format_eta_duration

MONTH_DAYS = 30


def state_text(t: Any, st: mh.Status) -> str:
    """What it is doing, or what exactly it waits for."""
    clock = time.strftime("%H:%M", time.localtime(st.until))
    if st.state == mh.RUNNING:
        done, total = min(st.done, st.total), max(1, st.total)
        text = t("mh_now", name=st.name) + "\n" + t(
            "mh_running", done=num(t, done), total=num(t, total), percent=f"{100 * done / total:.1f}".replace(".", t("mk_comma")),
            left=format_eta_duration(t, st.seconds) if st.seconds > 0 else "…", pause=f"{st.pause:.0f}")
        return text
    if st.state == mh.RESTING:
        return t("mc_st_resting", when=clock)
    if st.state == mh.WAITING:
        return t("mh_wait_" + st.waits) if st.waits else t("mc_st_error", error=st.error, when=clock)
    if st.state == mh.IDLE:
        return t("mh_complete") if st.total and st.done >= st.total else t("mh_ready")
    return t("mc_st_" + st.state)


def stock_text(t: Any, st: mh.Status) -> str:
    return t("mh_stock", n=num(t, st.kept), size=describe_bytes(st.size)) if st.kept else ""


def estimate_text(t: Any, e: mh.Estimate) -> str:
    return t("mh_estimate", n=num(t, e.things), time=format_eta_duration(t, e.seconds), size=describe_bytes(e.size)) \
        + (" " + t("mh_estimate_guess") if e.guess else "")


def busy(st: mh.Status) -> bool:
    return st.state in (mh.RUNNING, mh.RESTING) or st.state == mh.WAITING and st.waits in (
        mh.LISTING, mh.BUSY_INVENTORY, mh.BUSY_MARKET, mh.BUSY_WATCH, mh.BUSY_CARDS)


def share(st: mh.Status) -> int:
    """Of 1000."""
    return round(1000 * min(st.done, st.total) / max(1, st.total))


def market_traffic(t: Any, settings: Any) -> str:
    """What the chosen interval of the market list costs: download in a month and how long one walk takes."""
    opts = mc.options_from(settings)
    size, took = describe_bytes(mc.WALK_BYTES), format_eta_duration(t, mc.WALK_SECONDS).rstrip(".")      # ends the sentence
    if not opts["mkt_auto"]:
        return t("mkt_cost_once", size=size, time=took)
    return t("mkt_cost", size=size, time=took, month=describe_bytes(round(mc.WALK_BYTES * MONTH_DAYS / opts["mkt_days"])))


def market_heavy(settings: Any) -> bool:
    return bool(settings.mkt_auto and settings.mkt_days <= 1)


def market_daily_ask(t: Any) -> str:
    """The warning before the whole market is asked for every day."""
    return t("mkt_daily_ask", month=describe_bytes(mc.WALK_BYTES * MONTH_DAYS), time=format_eta_duration(t, mc.WALK_SECONDS))


class MarketHistoryMixin:
    def _history_init(self) -> None:
        self._mh_next = 0.0
        self.market_history = mh.MarketHistory(
            lambda: cfg.CACHE_DIR, self.settings, own=self._own_things,
            changed=lambda: self._emit("market_history", self.market_history.status),
            save=lambda: cfg.save_settings(self.settings), busy=self._history_waits)
        self.market_history.look_up()

    def _history_waits(self) -> str:
        """Steam counts the questions of the whole line, and this run is the one nobody is waiting for."""
        return mh.BUSY_INVENTORY if self._inventory_busy() else mh.BUSY_MARKET if self.market.running else \
            mh.BUSY_WATCH if self.market_watch.status.state in (mw.RUNNING, mw.RESTING) else \
            mh.BUSY_CARDS if self.card_buy.reading else ""

    def _market_busy(self) -> bool:
        """v3.9.8: the prices of the missing cards wait for these. The price history waits for the cards: it takes weeks, they take hours."""
        return bool(self._inventory_busy() or self.market.running or self.market_watch.status.state in (mw.RUNNING, mw.RESTING)
                    or self.market_history.status.state == mh.RESTING)

    @staticmethod
    def _own_things() -> list[str]:
        """Everything of the last known inventory that can be sold. From a thread."""
        try:
            return kept.own_things()
        except (OSError, ValueError):
            return []

    def _history_tick(self, now: float) -> None:
        if now >= self._mh_next:
            self._mh_next = now + 1.0
            self.market_history.held = self._holds("scans")
            self.market_history.tick()

    def _history_options(self, keys: set[str]) -> None:
        if "mh_on" in keys and self.settings.mh_on:
            self.start_market_history()                 # the switch is the start
        elif any(k.startswith("mh_") for k in keys):
            self.market_history.options_changed()

    def start_market_history(self) -> None:
        """By hand. Without the list of the market there is nothing to ask for, so that starts as well."""
        self.by_hand("scans")
        if not self.settings.mkt_on and self.settings.mh_scope != "own" and not self.market.status.things:
            self.start_market()
        self.market_history.held = False
        self.market_history.start()

    def refresh_market_history(self, manual: bool) -> str:
        """The refresh of the cache table: goes on loading. What is there is only asked for again by its own rule."""
        if not manual:
            return ""
        if not self.settings.mh_on:
            return self.t("mc_st_off")
        self.start_market_history()
        return ""
