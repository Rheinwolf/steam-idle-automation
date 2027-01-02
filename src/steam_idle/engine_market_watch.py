"""The price alarm as the window and the messages show it (v2.6.1), and its place in the engine.

The rules are in :mod:`market_watch`; here is what it says and :class:`MarketWatchMixin`. An alarm only tells.
"""
from __future__ import annotations

import time
from typing import Any, Iterable, Optional

from . import config as cfg, market as mk, market_catalog as mc, market_history as mh, market_watch as mw, phone_push
from .engine_catalog import num
from .eta import format_eta_duration
from .price_history import percent

LINES = 8               # things named in one message
LATE = 600.0            # from here on a message says when it was


def clock(at: float) -> str:
    """The hour, with the day in front unless it is today."""
    when = time.localtime(at)
    return time.strftime("%H:%M" if time.strftime("%Y%j", when) == time.strftime("%Y%j") else "%Y-%m-%d %H:%M", when)


def money(t: Any, cents: int, currency: int) -> str:
    return mk.money_text(cents, currency, t("mk_comma") == ",") if cents else "–"


def alarm_text(t: Any, a: mw.Alarm) -> str:
    """"Glove Case: 4.20 EUR (wish price: at most 4.50 EUR)"."""
    price, limit = money(t, a.price, a.currency), money(t, a.limit, a.currency)
    if a.kind in (mw.BELOW, mw.ABOVE):
        return t("mw_msg_" + a.kind, name=a.name, price=price, limit=limit)
    return t("mw_msg_change", name=a.name, price=price, limit=limit, percent=percent(round(100 * a.price / max(1, a.limit) - 100)))


def message(t: Any, alarms: Iterable[mw.Alarm], late: bool = False) -> tuple[str, str]:
    """Title and text of one message for all of them."""
    rows = list(alarms)
    title = t("mw_msg_one") if len(rows) == 1 else t("mw_msg_many", n=num(t, len(rows)))
    lines = [(clock(a.time) + " · " if late else "") + alarm_text(t, a) for a in rows[:LINES]]
    if len(rows) > LINES:
        lines.append(t("mw_msg_more", n=num(t, len(rows) - LINES)))
    return title, "\n".join(lines)


def rules_text(t: Any, e: mw.Entry) -> str:
    """What it waits for: "≤ 4.50 EUR · −10 % / 7 d"."""
    parts = [f"{sign} {money(t, value, e.currency)}" for sign, value in (("≤", e.below), ("≥", e.above)) if value]
    change = " / ".join(f"{sign}{value} %" for sign, value in (("−", e.drop), ("+", e.rise)) if value)
    if change:
        parts.append(f"{change} ({t(f'mw_days_{e.days}')})")
    return " · ".join(parts) or t("mw_no_rule")


def change_of(e: mw.Entry, now: Optional[float] = None) -> Optional[int]:
    """How the price moved in the time of its rule: against the oldest price that is known of it."""
    first = (time.time() if now is None else now) - e.days * mw.DAY
    start = e.base if not e.days else next((low for at, low, _high in e.points if at >= first), 0)
    return round(100 * e.price / start - 100) if start and e.price else None


def state_text(t: Any, st: mw.Status) -> str:
    """What it is doing, or what exactly it waits for."""
    if st.state == mw.RUNNING:
        text = t("mw_st_running", name=st.name, done=num(t, st.done + 1), total=num(t, st.total))
    elif st.state == mw.RESTING:
        text = t("mc_st_resting", when=clock(st.until))
    elif st.state == mw.WAITING:
        text = t("mh_wait_inventory") if st.waits == mw.BUSY_INVENTORY else t("mw_wait_line") if st.waits == mw.BUSY_LINE \
            else t("mw_wait_net", when=clock(st.until))
    elif st.state == mw.IDLE:
        text = t("mw_st_idle", n=num(t, st.armed), when=clock(st.until))
    else:
        text = t("mw_st_" + st.state)
    return " · ".join(x for x in (text, t("mw_held", n=num(t, st.held)) if st.held else "") if x)


def pace_text(t: Any, settings: Any, armed: int) -> str:
    """How long a look at the whole list takes, and whether the chosen interval can be kept."""
    opts = mw.options_from(settings)
    seconds = armed * opts["mw_pause"]
    text = t("mw_pace", n=num(t, armed), time=format_eta_duration(t, seconds) if seconds >= 60 else f"{seconds:.0f} s")
    return text + (" " + t("mw_pace_slow") if seconds > opts["mw_minutes"] * 60 else "")


class MarketWatchMixin:
    def _watch_init(self) -> None:
        self._mw_next = 0.0
        self.market_watch = mw.Watch(
            lambda: cfg.DATA_DIR, self.settings, tell=lambda alarms: self.post(lambda: self._watch_tell(alarms)),
            changed=lambda: self._emit("market_watch", self.market_watch.status), busy=self._watch_waits)

    def _watch_waits(self) -> str:
        """The person's inventory goes first. The big walks only matter while Steam wants a rest from them."""
        if self._inventory_busy():
            return mw.BUSY_INVENTORY
        now = time.time()
        resting = any(st.state == rest and st.until > now for st, rest in (
            (self.market.status, mc.RESTING), (self.market_history.status, mh.RESTING))) or self.card_buy.resting
        return mw.BUSY_LINE if resting else ""

    def _watch_tick(self, now: float) -> None:
        if now >= self._mw_next:
            self._mw_next = now + 1.0
            self.market_watch.held = self._holds("scans")
            self.market_watch.tick()

    def _watch_options(self, keys: set[str]) -> None:
        if any(k.startswith("mw_") for k in keys):
            self.market_watch.look_again()

    def look_at_prices(self, keys: Optional[Iterable[str]] = None) -> None:
        """By hand."""
        self.by_hand("scans")
        self.market_watch.look_now(keys)

    def watch_currency(self) -> int:
        return getattr(self, "wallet_currency", 0) or self.settings.market_currency

    def _watch_tell(self, alarms: list[mw.Alarm]) -> None:
        late = any(time.time() - a.time > LATE for a in alarms)
        title, text = message(self.t, alarms, late)
        self._watch_say(title, text, self.t("mw_msg_unnamed", n=num(self.t, len(alarms))))

    def _watch_say(self, title: str, text: str, unnamed: str = "") -> None:
        """Only words: into the log, onto the screen and to the phone. Nobody buys or sells anything here.

        ``unnamed``: said instead on the ways through foreign servers where the person wants no names."""
        opts = self.market_watch.options()
        self.log("🔔 " + title + ": " + text.replace("\n", " · "))
        if opts["mw_desktop"]:
            self._emit("desktop_note", (title, text))
        if opts["mw_phone"]:
            if self._remote is not None:
                self._remote.feed.emit("notice", title=title, text=text)
            named = phone_push.options_from(self.settings)["push_names"]
            self.phone_push.send("price", title, text if named else unnamed or text)
        self.outlets.send("price", title, text, unnamed or None)        # Discord and the like have switches of their own

    def watch_test(self) -> None:
        """What an alarm looks like, on every way that is switched on."""
        self._watch_say(self.t("mw_title"), self.t("mw_msg_test"))
