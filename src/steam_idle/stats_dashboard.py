"""Statistics dashboard: library numbers, achievements and account value.

Pure functions (no Tk, no network) so both the GUI and the tests can use them. Prices come from
``price_target`` (``prices_cache.json`` + ``own_prices.json``), the same files the price-per-hour
target uses.

Account value: the sum of one price per game. Free licenses and games without
a price do not count. Three values are shown side by side, like SteamDB's
account calculator: regular price, current price (sales included) and the
lowest price ever recorded (IsThereAnyDeal, only with a key). An own price set
by right click / CSV always replaces the store price.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass, field
from typing import Callable, Collection, Iterable, Mapping, Optional

from . import price_target, rank_hunter
from .library import KIND_FAMILY, KIND_FREE, Game

TOP_N = 10

# (key, lower bound in hours inclusive, upper bound exclusive); None = open end
BUCKETS: tuple[tuple[str, float, Optional[float]], ...] = (
    ("never", 0.0, 0.0),
    ("lt1", 0.0, 1.0),
    ("h1_5", 1.0, 5.0),
    ("h5_20", 5.0, 20.0),
    ("h20_100", 20.0, 100.0),
    ("h100", 100.0, None),
)


@dataclass
class GameValue:
    appid: int
    name: str
    hours: float
    price: float
    per_hour: Optional[float]  # None = never played


@dataclass
class Stats:
    total: int = 0
    by_kind: dict[str, int] = field(default_factory=dict)
    played: int = 0
    unplayed: int = 0
    total_hours: float = 0.0
    avg_hours: float = 0.0       # over played games
    median_hours: float = 0.0    # over played games
    buckets: list[tuple[str, int]] = field(default_factory=list)
    top_played: list[tuple[int, str, float]] = field(default_factory=list)
    # achievements
    ach_games: int = 0
    ach_unlocked: int = 0
    ach_total: int = 0
    ach_perfect: int = 0
    ach_started: int = 0
    ach_avg_percent: float = 0.0  # mean completion over games with achievements
    # account value (in the store currency)
    currency: str = "EUR"
    priced: int = 0
    value_regular: float = 0.0
    value_current: float = 0.0
    value_lowest: float = 0.0
    lowest_known: int = 0
    value_chosen: float = 0.0
    value_unplayed: float = 0.0
    per_hour: Optional[float] = None  # chosen value / hours of priced games
    at_goal: int = 0                  # price per hour already rounds to 0.00
    worst_value: list[GameValue] = field(default_factory=list)
    closest: list[GameValue] = field(default_factory=list)

    @property
    def saved(self) -> float:
        """What sales saved compared to regular prices (current vs. regular)."""
        return max(0.0, self.value_regular - self.value_current)


def bucket_key(hours: float) -> str:
    if hours <= 0:
        return "never"
    for key, low, high in BUCKETS[1:]:
        if hours >= low and (high is None or hours < high):
            return key
    return BUCKETS[-1][0]


def _cents(value: Optional[int]) -> float:
    return (value or 0) / 100.0


def compute(games: Iterable[Game], store: Mapping[int, price_target.StorePrice],
            own: Mapping[int, float], source: str = price_target.SOURCE_REGULAR,
            skip: Collection[int] = ()) -> Stats:
    """Every number the dashboard shows, from the library and the price cache. ``skip``: AppIDs the lists of games leave out."""
    games = list(games)
    s = Stats(total=len(games))
    counts = {key: 0 for key, _, _ in BUCKETS}
    played_hours: list[float] = []
    percents: list[float] = []
    values: list[GameValue] = []
    priced_hours = 0.0
    for g in games:
        s.by_kind[g.kind] = s.by_kind.get(g.kind, 0) + 1
        hours = g.playtime_minutes / 60.0
        counts[bucket_key(hours)] += 1
        if hours > 0:
            played_hours.append(hours)
            s.total_hours += hours
        total = g.achievements_total or 0
        if total > 0:
            s.ach_games += 1
            unlocked = min(g.achievements_unlocked, total)
            s.ach_unlocked += unlocked
            s.ach_total += total
            percents.append(unlocked / total * 100.0)
            if unlocked > 0:
                s.ach_started += 1
            if unlocked >= total:
                s.ach_perfect += 1
        # account value
        if g.kind in (KIND_FREE, KIND_FAMILY):
            continue
        sp = store.get(g.appid)
        if sp is not None and sp.currency:
            s.currency = sp.currency
        if sp is not None and not sp.free:
            s.value_regular += _cents(sp.regular or sp.final)
            s.value_current += _cents(sp.final if sp.final is not None else sp.regular)
            if sp.lowest is not None:
                s.lowest_known += 1
                s.value_lowest += _cents(sp.lowest)
            else:
                s.value_lowest += _cents(sp.regular or sp.final)
        price = price_target.choose_price(g.appid, sp, own, source)
        if not price:
            continue
        s.priced += 1
        s.value_chosen += price
        if hours <= 0:
            s.value_unplayed += price
            values.append(GameValue(g.appid, g.name, 0.0, price, None))
            continue
        priced_hours += hours
        per = price / hours
        if per < price_target.ROUNDING:
            s.at_goal += 1
        values.append(GameValue(g.appid, g.name, hours, price, per))
    s.played = len(played_hours)
    s.unplayed = s.total - s.played
    if played_hours:
        s.avg_hours = s.total_hours / len(played_hours)
        s.median_hours = float(statistics.median(played_hours))
    s.buckets = [(key, counts[key]) for key, _, _ in BUCKETS]
    s.top_played = [(g.appid, g.name, g.playtime_minutes / 60.0)
                    for g in sorted((g for g in games if g.appid not in skip), key=lambda x: (-x.playtime_minutes, x.name.lower()))[:TOP_N]
                    if g.playtime_minutes > 0]
    if percents:
        s.ach_avg_percent = sum(percents) / len(percents)
    if priced_hours > 0:
        played_value = s.value_chosen - s.value_unplayed
        s.per_hour = played_value / priced_hours
    played_values = [v for v in values if v.per_hour is not None and v.appid not in skip]
    s.worst_value = sorted(played_values, key=lambda v: (-(v.per_hour or 0), v.name.lower()))[:TOP_N]
    open_values = [v for v in played_values if (v.per_hour or 0) >= price_target.ROUNDING]
    s.closest = sorted(open_values, key=lambda v: (v.per_hour or 0, v.name.lower()))[:TOP_N]
    return s


def _number(text: str, german: bool) -> str:
    return text.replace(",", "_").replace(".", ",").replace("_", ".") if german else text


def money(value: float, currency: str = "EUR", german: bool = True) -> str:
    """``1234.5`` -> ``1.234,50 €`` (German) or ``1,234.50 €`` (English)."""
    text = _number(f"{value:,.2f}", german)
    return f"{text} €" if currency.upper() == "EUR" else f"{text} {currency}"


def plain_number(value: float, german: bool = True, digits: int = 2, trim: bool = False) -> str:
    """``1234.5`` -> ``1.234,50``; ``trim`` leaves out zeros at the end."""
    text = f"{value:,.{digits}f}"
    if trim and "." in text:
        text = text.rstrip("0").rstrip(".")
    return _number(text, german)


def decimals(settings: object) -> int:
    """Decimal places of the total playtime. Also for a config.json edited by hand."""
    return rank_hunter.options_from(settings)["rank_decimals"]


def hours_text(hours: float, german: bool = True, digits: Optional[int] = None) -> str:
    """``digits``: None = short, whole hours from 100 on."""
    if digits is None:
        digits = 0 if hours >= 100 else 1
    text = f"{hours:,.{digits}f}"
    return _number(text, german) + " h"


CARD_ROWS = (("st_games", "st_played", "st_hours", "st_avg"),
             ("st_value", "st_unplayed_value", "st_per_hour", "st_at_goal"),
             ("st_ach", "st_perfect", "st_started", "st_ach_avg"))


def hours_card(total: float, t: Callable[..., str], german: bool, digits: Optional[int] = None) -> tuple[str, str]:
    """The total playtime; the rank hunter keeps this card up to date while it is on the page."""
    return hours_text(total, german, digits), t("st_hours_sub", days=f"{total / 24:.0f}")


def card_texts(st: Stats, t: Callable[..., str], german: bool, digits: Optional[int] = None) -> dict[str, tuple[str, str]]:
    """Value and small print of every card."""
    def cash(v: float) -> str:
        return money(v, st.currency, german)

    def hrs(v: float) -> str:
        return hours_text(v, german)

    def pct(a: float, b: float) -> str:
        return f"{(a / b * 100):.0f} %" if b else "–"

    def whole(n: int) -> str:
        return f"{n:,}".replace(",", "." if german else ",")

    kinds = ", ".join(f"{t('st_kind_' + k)} {n}" for k, n in sorted(st.by_kind.items()) if n)
    return {
        "st_games": (str(st.total), kinds),
        "st_played": (f"{st.played}", t("st_played_sub", unplayed=st.unplayed, pct=pct(st.played, st.total))),
        "st_hours": hours_card(st.total_hours, t, german, digits),
        "st_avg": (hrs(st.avg_hours), t("st_avg_sub", median=hrs(st.median_hours))),
        "st_value": ((cash(st.value_chosen) if st.priced else "–"),
                     t("st_value_sub", regular=cash(st.value_regular), current=cash(st.value_current),
                       lowest=(cash(st.value_lowest) if st.lowest_known else "–"))),
        "st_unplayed_value": ((cash(st.value_unplayed) if st.priced else "–"), t("st_unplayed_value_sub")),
        "st_per_hour": ((cash(st.per_hour) + " / h") if st.per_hour is not None else "–",
                        t("st_per_hour_sub", priced=st.priced)),
        "st_at_goal": (str(st.at_goal), t("st_at_goal_sub")),
        "st_ach": (f"{whole(st.ach_unlocked)} / {whole(st.ach_total)}" if st.ach_total else "–",
                   pct(st.ach_unlocked, st.ach_total) if st.ach_total else t("st_ach_missing")),
        "st_perfect": (str(st.ach_perfect), t("st_perfect_sub", games=st.ach_games)),
        "st_started": (str(st.ach_started), t("st_started_sub")),
        "st_ach_avg": ((f"{st.ach_avg_percent:.1f} %".replace(".", "," if german else ".")) if st.ach_games else "–",
                       t("st_ach_avg_sub")),
    }
