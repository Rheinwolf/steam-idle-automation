"""The catalog of the Steam market as the window shows it (v4.7.6), and its place in the engine.

The rules are in :mod:`market_catalog`; here is what it says and :class:`MarketCatalogMixin`.
"""
from __future__ import annotations

import time
from typing import Any

from . import config as cfg, market as mk, market_catalog as mc
from .engine_catalog import num
from .eta import format_eta_duration


def _day(t: Any, stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp)) if stamp > 0 else t("pk_never")


def _clock(stamp: float) -> str:
    return time.strftime("%H:%M", time.localtime(stamp))


def state_text(t: Any, st: mc.Status) -> str:
    """What the catalog is doing; while it runs the game it is at comes first, on a line of its own."""
    if st.waits:
        return t("mc_st_waits")
    if st.state == mc.RUNNING:
        if not st.game:
            return t("mc_st_begin")
        done, total = min(st.done, st.total), max(1, st.total)
        now = t("mc_now", game=t("mc_steam") if st.app == mk.STEAM_APP else st.game, n=num(t, st.nth), all=num(t, st.wanted))
        return now + "\n" + t("mc_running", done=num(t, done), total=num(t, total), percent=int(100 * done / total),
                 left=format_eta_duration(t, st.seconds) if st.seconds > 0 else "…")
    if st.state == mc.RESTING:
        return t("mc_st_error", error=st.error, when=_clock(st.until)) if st.error else t("mc_st_resting", when=_clock(st.until))
    if st.state == mc.WAITING:
        return t("mc_st_error", error=st.error, when=_clock(st.until))
    return t("mc_st_" + st.state)


def stock_text(t: Any, st: mc.Status) -> str:
    """What is in the database, "" when nothing is."""
    return "\n".join((t("mc_counts_one" if st.games == 1 else "mc_counts", things=num(t, st.things), games=num(t, st.games)),
                      t("pk_dates", when=_day(t, st.updated), full=_day(t, st.full)))) if st.things else ""


def busy(st: mc.Status) -> bool:
    return st.state in (mc.RUNNING, mc.RESTING)


def buttons(st: mc.Status, settings: Any) -> dict[str, bool]:
    """Which buttons make sense now."""
    return {"start": not busy(st) and not st.open and not st.things, "go_on": not busy(st) and st.open,
            "update": not busy(st) and not st.open and bool(st.things),
            "pause": settings.mkt_on and (busy(st) or not settings.mkt_paused and (st.open or bool(st.things))),
            "delete": bool(st.things)}


def share(st: mc.Status) -> int:
    """Of 1000."""
    return round(1000 * min(st.done, st.total) / max(1, st.total)) if busy(st) else 0


class MarketCatalogMixin:
    def _market_init(self) -> None:
        self._mkt_next = 0.0
        self.wallet_currency = 0            # the inventory page says it as soon as it knows the wallet
        self.market = mc.MarketCatalog(
            lambda: cfg.CACHE_DIR / mc.CACHE_FILE, self.settings,
            changed=lambda: self._emit("market", self.market.status), save=lambda: cfg.save_settings(self.settings),
            busy=self._inventory_busy, currency=lambda: self.wallet_currency or self.settings.market_currency)
        self.market.look_up()

    def _inventory_busy(self) -> bool:
        """Steam counts the questions of the whole line: the person's own inventory goes first."""
        found = self.stop_tools.get("inventory")
        return bool(found and found[1]())

    def _market_tick(self, now: float) -> None:
        if now >= self._mkt_next:
            self._mkt_next = now + 1.0
            self.market.held = self._holds("scans")
            self.market.tick()

    def _market_options(self, keys: set[str]) -> None:
        if "mkt_on" in keys and self.settings.mkt_on:
            self.start_market()                      # the switch is the start
        elif any(k.startswith("mkt_") for k in keys):
            self.market.options_changed()

    def start_market(self) -> None:
        """By hand."""
        self.by_hand("scans")
        self.market.held = False
        self.market.start()

    def refresh_market(self, manual: bool) -> str:
        """The refresh of the cache table. A walk that is due by its rule starts by itself (:meth:`tick`)."""
        if not manual:
            return ""
        if not self.settings.mkt_on:
            return self.t("mc_st_off")
        self.start_market()
        return ""
