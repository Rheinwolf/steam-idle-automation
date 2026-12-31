"""Trading cards, inventory and Community Market (v1.6.1) – rules and requests, no window.

Reading comes first: the own inventory, market prices, gem values and badge progress. Selling is
switched off until the person turns it on, and even then nothing leaves the inventory without a
:class:`Plan` that was shown and confirmed. The rules that keep a sale from going wrong:

* a lowest price per item, and items above ``market_review_above`` never join a sale of several,
* foils stay, and so do ``market_keep_copies`` of every item (a card is needed for the badge),
* a daily number of items and a daily amount,
* one request after the other with pauses; "too many requests" means waiting for minutes,
* a sale whose answer got lost is **never** repeated: the queue stops instead.

Since v1.8.9 also the buy orders (the highest one, and selling straight to it), changing the price of
an own listing without taking it back, opening booster packs and making them from gems. Steam rebuilt
the market in November 2026: listings and buy orders come from its new data address (``_ask``), a
sale still goes the old way.

Steam asks for every listing in its own mobile app. That stays with Steam: this module neither
confirms listings nor knows anything about authenticators. Everything stays on this computer.

Amounts are whole numbers in hundredths of the wallet currency (Steam does the same, also for
currencies without cents). It is checked with ``tests/fixtures/shared/market.json``.
"""

from __future__ import annotations

import copy
import html
import json
import operator
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from functools import lru_cache
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, safe_store, sale_pace
from .card_farming import (BADGES_URL, MAX_PAGES, _APPID_RE, _ROW_SPLIT_RE, PageChanged, SetCard, _title, badge_names, check_badges_page, looks_logged_out,  # noqa: F401
                           page_count, parse_card_set)
from .freepackages import USER_AGENT

HOST = "https://steamcommunity.com"
STEAM_APP, STEAM_CONTEXT = 753, 6           # Steam's own items: cards, boosters, backgrounds, gems
SACK_OF_GEMS = "753-Sack of Gems"
GEMS_PER_SACK = 1000
PRICES_FILE = "market_prices.json"          # a document in steam_cache.db
LOG_FILE = "market_log.json"                # what was listed, for the daily limits
LOG_KEEP = 2000
LISTING_PAGE = 50
_COOLDOWN = 84                              # Steam's number for "changed too often"

CARD, FOIL, BOOSTER, BACKGROUND, EMOTICON, GEMS, OTHER = (
    "card", "foil", "booster", "background", "emoticon", "gems", "other")
KINDS = (CARD, FOIL, BOOSTER, BACKGROUND, EMOTICON, GEMS, OTHER)
_CLASSES = {"item_class_2": CARD, "item_class_3": BACKGROUND, "item_class_4": EMOTICON, "item_class_5": BOOSTER,
            "item_class_7": GEMS}

STRATEGIES = ("lowest", "undercut", "median", "higher")
# Steam's currency numbers -> code (what a wallet can have)
CURRENCIES = {1: "USD", 2: "GBP", 3: "EUR", 4: "CHF", 5: "RUB", 6: "PLN", 7: "BRL", 8: "JPY", 9: "NOK", 10: "IDR",
              11: "MYR", 12: "PHP", 13: "SGD", 14: "THB", 15: "VND", 16: "KRW", 18: "UAH", 19: "MXN", 20: "CAD",
              21: "AUD", 22: "NZD", 23: "CNY", 24: "INR", 25: "CLP", 26: "PEN", 27: "COP", 28: "ZAR", 29: "HKD",
              30: "TWD", 31: "SAR", 32: "AED", 34: "ARS", 35: "ILS", 37: "KZT", 38: "KWD", 39: "QAR", 40: "CRC",
              41: "UYU"}

DEFAULTS: dict[str, Any] = {
    "market_sell_enabled": False,       # without this nothing can be listed
    "market_strategy": "lowest",        # lowest | undercut | median | higher (of lowest and median)
    "market_undercut": 1,               # undercut: hundredths below the cheapest offer
    "market_adjust_percent": 0,         # added to every price, -50..200
    "market_min_price": 0.05,           # the buyer never pays less than this
    "market_review_above": 2.0,         # dearer items are only listed one at a time, 0 = no limit
    "market_keep_copies": 1,            # of every item stay in the inventory
    "market_keep_foil": True,
    "market_kinds": "card",             # what "suggest" picks: list of KINDS
    "market_exclude": "",               # AppIDs whose items are never sold
    "market_daily_items": 50,           # 0 = no limit
    "market_daily_value": 0.0,          # 0 = no limit
    "market_price_pause": 4.0,          # seconds between two price requests
    "market_sell_pause": 10.0,          # seconds between two listings
    # v3.2.5: the rest of the pace (sale_pace.py)
    "market_sell_block": 0,             # a longer break after this many pieces, 0 = never
    "market_sell_rest": 5,              # minutes of that break
    "market_sell_waiting": 0,           # wait while this many listings are unconfirmed, 0 = do not look
    "market_sell_order": "list",        # list | dear | cheap | game
    "market_backoff_minutes": 5,        # wait after "too many requests"
    "market_price_hours": 12,           # a price counts this long
    "market_currency": 3,               # only used while the wallet is unknown
    "market_destroy_enabled": False,    # gems, badges and boosters: cannot be undone
    # v1.8.9: buy orders
    "market_orders_with_prices": False,  # "get prices" also asks for the highest buy order
    "market_order_min_percent": 70,     # sell to a buy order only from this share of the cheapest offer, 0 = always
    "market_order_levels": 1,           # how many price steps of buy orders are used, from the highest down
    # v1.8.9: new prices for own listings
    "market_reprice_raise": True,       # a price may also go up
    "market_reprice_max_drop": 50,      # never lower a price by more than this (percent)
    "market_reprice_min_change": 1,     # smaller changes (hundredths) are left alone
    "market_reprice_min_days": 0,       # only listings that are at least this old
    # v1.8.9: booster packs
    "market_booster_keep": 0,           # of every booster pack stay closed
    "market_booster_gems_keep": 0,      # gems that stay
    "market_booster_untradable": False,  # also use gems that make an untradable pack
    "market_booster_max": 10,           # packs made in one go, 0 = no limit
    # v1.9.1 missing cards at the exchange bot (trade_stock.py); only shown, nothing is offered
    "market_trade_bot": True,           # show the column and the buttons
    "market_trade_auto": False,         # ask for the list together with the badges
    "market_trade_details": True,       # opening a set also reads the bot's page of that game
    "market_trade_hours": 6,            # list and pages count this long
    "market_trade_filter": "all",       # badge list: all | some (cards there) | complete (all of them)
    "market_trade_max_missing": 0,      # with a filter: at most this many missing cards, 0 = any
    "market_trade_max_credits": 0,      # with a filter: at most this many credits per card, 0 = any
}
TRADE_FILTERS = ("all", "some", "complete")
_RANGES = {"market_undercut": (0, 1000), "market_adjust_percent": (-50, 200), "market_min_price": (0.03, 10000.0),
           "market_review_above": (0.0, 100000.0), "market_keep_copies": (0, 100), "market_daily_items": (0, 1000),
           "market_daily_value": (0.0, 1000000.0), "market_price_pause": (2.0, 60.0), "market_sell_pause": (2.0, 3600.0),
           "market_sell_block": (0, 1000), "market_sell_rest": (0, 1440), "market_sell_waiting": (0, 1000),
           "market_backoff_minutes": (1, 120), "market_price_hours": (1, 720), "market_order_min_percent": (0, 100),
           "market_order_levels": (1, 20), "market_reprice_max_drop": (1, 100), "market_reprice_min_change": (1, 10000),
           "market_reprice_min_days": (0, 365), "market_booster_keep": (0, 1000),
           "market_booster_gems_keep": (0, 10000000), "market_booster_max": (0, 1000),
           "market_trade_hours": (1, 168), "market_trade_max_missing": (0, 100), "market_trade_max_credits": (0, 1000)}


def to_number(value: Any, default: Any) -> Any:
    try:
        number = float(str(value).replace(",", "."))
        if number != number or number in (float("inf"), float("-inf")):
            return default
        return number if isinstance(default, float) else int(number)
    except (TypeError, ValueError):
        return default


def app_ids(text: Any) -> set[int]:
    return {int(n) for n in re.findall(r"\d+", str(text or ""))}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``market_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is True if not default else value is not False
        elif key in _RANGES:
            low, high = _RANGES[key]
            out[key] = max(low, min(high, to_number(value, default)))
        else:
            out[key] = value
    if out["market_strategy"] not in STRATEGIES:
        out["market_strategy"] = DEFAULTS["market_strategy"]
    if out["market_trade_filter"] not in TRADE_FILTERS:
        out["market_trade_filter"] = DEFAULTS["market_trade_filter"]
    if out["market_sell_order"] not in sale_pace.ORDERS:
        out["market_sell_order"] = DEFAULTS["market_sell_order"]
    wanted = set(re.findall(r"[a-z]+", str(out["market_kinds"] or "")))
    out["market_kinds"] = ",".join(k for k in KINDS if k in wanted)
    out["market_exclude"] = ", ".join(str(n) for n in sorted(app_ids(out["market_exclude"])))
    out["market_currency"] = to_number(out["market_currency"], 3)
    if out["market_currency"] not in CURRENCIES:
        out["market_currency"] = DEFAULTS["market_currency"]
    return out


class Cleaned:
    """:func:`options_from` for lists that need the rules once per line (v2.4.2): cleaned again only when a value changed.

    The answer is shared, so nobody may change it.
    """

    def __init__(self, make: Callable[[Any], dict[str, Any]], defaults: Mapping[str, Any]) -> None:
        self._make, self._defaults = make, defaults
        self._all_at_once = operator.attrgetter(*defaults)
        self._last: tuple[tuple, dict[str, Any]] = ((), {})

    def __call__(self, source: Any) -> dict[str, Any]:
        try:
            raw = self._all_at_once(source)
        except AttributeError:              # a map, or settings that lack some of them
            get = source.get if hasattr(source, "get") else lambda k, d: getattr(source, k, d)
            raw = tuple(get(key, default) for key, default in self._defaults.items())
        seen, made = self._last             # one step: the window and the worker thread both ask
        if raw != seen or not made:
            # copies, so that a list changed in place counts as a change, too
            made = self._make(source)
            self._last = (tuple(copy.deepcopy(v) if isinstance(v, (list, dict)) else v for v in raw), made)
        return made


# -- money ---------------------------------------------------------------------------------------
def parse_money(text: Any) -> Optional[int]:
    """``"0,59€"`` -> 59, ``"$1,234.56"`` -> 123456, ``"¥ 12"`` -> 1200, ``"1,--€"`` -> 100."""
    raw = re.sub(r"[^\d.,-]", "", html.unescape(str(text or "")))
    raw = raw.replace("--", "00").strip(".,-")
    if not re.search(r"\d", raw):
        return None
    match = re.search(r"[.,](\d{1,2})$", raw)
    cents = int(match.group(1).ljust(2, "0")) if match else 0
    whole = re.sub(r"\D", "", raw[:match.start()] if match else raw)
    return int(whole or "0") * 100 + cents


def money_text(cents: int, currency: int, comma: bool = False) -> str:
    text = f"{cents / 100:.2f}"
    return f"{text.replace('.', ',') if comma else text} {CURRENCIES.get(currency, '')}".strip()


@dataclass(frozen=True)
class Wallet:
    currency: int = 3
    steam_fee: float = 0.05
    game_fee: float = 0.10
    fee_minimum: int = 1
    increment: int = 1
    known: bool = False         # read from Steam; without it nothing can be sold


def parse_wallet(page: str) -> Wallet:
    """The wallet facts Steam puts into its own pages, as plain JSON or inside a quoted script."""
    def fact(name: str, default: Any) -> Any:
        found = re.search(r'\\?"wallet_' + name + r'\\?"\s*:\s*(?:\\?")?([\d.]+)', page or "")
        return to_number(found[1], default) if found else default

    currency = fact("currency", 0)
    if currency not in CURRENCIES:
        return Wallet()
    return Wallet(currency, fact("fee_percent", 0.05), fact("publisher_fee_percent_default", 0.10),
                  max(1, fact("fee_minimum", 1)), max(1, fact("currency_increment", 1)), True)


def buyer_pays(net: int, wallet: Wallet, game_fee: Optional[float] = None) -> int:
    """What the buyer pays when the seller asks for ``net``."""
    def fee(rate: float) -> int:
        # rounding noise: 0.10 * 30 must not become 2
        return max(wallet.fee_minimum, int(net * rate + 1e-6)) if rate > 0 else 0
    return net + fee(wallet.steam_fee) + fee(wallet.game_fee if game_fee is None else game_fee)


@lru_cache(maxsize=20_000)      # asked for every line of the inventory, and most lines share a few prices
def seller_gets(price: int, wallet: Wallet, game_fee: Optional[float] = None) -> int:
    """The most the seller can ask for so that the buyer pays at most ``price`` (0 = impossible)."""
    low, high = 0, max(0, price)
    while low < high:
        middle = (low + high + 1) // 2
        if buyer_pays(middle, wallet, game_fee) <= price:
            low = middle
        else:
            high = middle - 1
    return low - low % wallet.increment


# -- inventory -----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Item:
    """Equal things of the inventory in one line."""
    hash_name: str
    name: str
    game: str = ""
    game_appid: int = 0
    kind: str = OTHER
    marketable: bool = False
    tradable: bool = False
    assets: tuple[str, ...] = ()        # asset ids, one per piece (a stack counts once)
    count: int = 0
    game_fee: Optional[float] = None
    gem_type: tuple[int, int, int] = (0, 0, 0)      # app, item type, border: for the gem value
    note: str = ""                      # e.g. "Tradable After: …" from Steam
    app: int = STEAM_APP                # whose inventory it lies in; Steam's own items by default
    context: int = STEAM_CONTEXT
    type: str = ""                      # Steam's own word for it, e.g. "Base Grade Container"

    @property
    def market_key(self) -> str:
        """Its name on the market, unique over all games (see :func:`split_key`)."""
        return market_key(self.app, self.hash_name)

    @property
    def key(self) -> str:
        return f"{self.market_key}|{int(self.marketable)}{int(self.tradable)}"

    @property
    def is_foil(self) -> bool:
        return self.kind == FOIL

    @property
    def stacked(self) -> bool:
        return self.count > len(self.assets)


def market_key(app: int, hash_name: str) -> str:
    """Steam's own items keep their plain name, those of a game get its number in front: ``730:Glove Case``."""
    return hash_name if app == STEAM_APP or not hash_name else f"{app}:{hash_name}"


def split_key(key: str) -> tuple[int, str]:
    """The game and the plain market name of a :func:`market_key`."""
    found = re.match(r"(\d+):(.+)", key, re.S)
    return (int(found[1]), found[2]) if found else (STEAM_APP, key)


_GOO_RE = re.compile(r"GetGooValue\(\s*'[^']*'\s*,\s*'[^']*'\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)")


def _describe(d: Mapping[str, Any], app_id: int = STEAM_APP, context: int = STEAM_CONTEXT, owner: str = "") -> Item:
    tags = {str(t.get("category")): t for t in d.get("tags") or [] if isinstance(t, dict)}
    kind = _CLASSES.get(str(tags.get("item_class", {}).get("internal_name", "")), OTHER)
    if kind == CARD and str(tags.get("cardborder", {}).get("internal_name", "")) == "cardborder_1":
        kind = FOIL
    game = tags.get("Game", {})
    hash_name = str(d.get("market_hash_name") or d.get("market_name") or d.get("name") or "")
    app = re.search(r"\d+", str(game.get("internal_name", ""))) or re.match(r"\d+(?=-)", hash_name)
    goo = next((m for a in d.get("owner_actions") or [] if isinstance(a, dict)
                if (m := _GOO_RE.search(str(a.get("link", ""))))), None)
    note = next((re.sub(r"<[^>]+>|\[/?\w+[^\]]*\]", "", str(o.get("value", ""))).strip()
                 for o in d.get("owner_descriptions") or [] if isinstance(o, dict)
                 and "after" in str(o.get("value", "")).lower()), "")
    fee = d.get("market_fee")
    more = {"app": app_id, "context": context, "type": str(d.get("type") or "")}
    if app_id != STEAM_APP:         # the item belongs to the game whose inventory this is
        return Item(hash_name, str(d.get("name") or hash_name), owner or f"App {app_id}", app_id, OTHER,
                    str(d.get("marketable", 0)) in ("1", "True"), str(d.get("tradable", 0)) in ("1", "True"),
                    game_fee=None if fee is None else to_number(fee, 0.10), note=note, **more)
    return Item(hash_name, str(d.get("name") or hash_name),
                str(game.get("localized_tag_name") or game.get("name") or d.get("type") or ""),
                int(app.group()) if app else 0, kind, str(d.get("marketable", 0)) in ("1", "True"),
                str(d.get("tradable", 0)) in ("1", "True"), game_fee=None if fee is None else to_number(fee, 0.10),
                gem_type=(int(goo[1]), int(goo[2]), int(goo[3])) if goo else (0, 0, 0), note=note, **more)


def parse_inventory(pages: Iterable[Mapping[str, Any]], app: int = STEAM_APP, context: int = STEAM_CONTEXT,
                    owner: str = "") -> list[Item]:
    """Steam's inventory answers as lines, sorted by game and name."""
    about: dict[tuple[str, str], Item] = {}
    found: dict[str, tuple[Item, list[str], int]] = {}
    for page in pages:
        for d in page.get("descriptions") or []:
            about[str(d.get("classid")), str(d.get("instanceid", "0"))] = _describe(d, app, context, owner)
        for a in page.get("assets") or []:
            item = about.get((str(a.get("classid")), str(a.get("instanceid", "0"))))
            if item is None or not str(a.get("assetid", "")).isdigit():
                continue
            _, assets, count = found.get(item.key, (item, [], 0))
            assets.append(str(a["assetid"]))
            found[item.key] = (item, assets, count + max(1, to_number(a.get("amount"), 1)))
    items = [replace(item, assets=tuple(dict.fromkeys(assets)), count=count) for item, assets, count in found.values()]
    return sorted(items, key=lambda i: (i.game.lower(), i.name.lower(), i.key))


# -- prices --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Price:
    lowest: Optional[int] = None
    median: Optional[int] = None
    volume: int = 0
    time: float = 0.0

    @property
    def known(self) -> bool:
        return self.lowest is not None or self.median is not None


def parse_price(data: Any, now: float) -> Price:
    if not isinstance(data, dict) or not data.get("success"):
        return Price(time=now)
    return Price(parse_money(data.get("lowest_price")), parse_money(data.get("median_price")),
                 int(re.sub(r"\D", "", str(data.get("volume", ""))) or 0), now)


@dataclass(frozen=True)
class Orders:
    """Buy orders of one item: ``levels`` are price and pieces wanted, the highest price first."""
    levels: tuple[tuple[int, int], ...] = ()
    count: int = 0              # pieces wanted altogether
    lowest: Optional[int] = None        # cheapest offer at the same moment
    time: float = 0.0

    @property
    def highest(self) -> Optional[int]:
        return self.levels[0][0] if self.levels else None


ORDER_LEVELS_KEPT = 20


def parse_orders(data: Any, currency: int, now: float) -> Orders:
    """The order book of one item. Steam answers in the wallet's currency; any other is an error."""
    book = data.get("data") if isinstance(data, dict) and data.get("success") in (1, True) else None
    if not isinstance(book, dict):
        return Orders(time=now)         # nobody ever traded it
    if to_number(book.get("eCurrency"), 0) != currency:
        raise MarketError("currency", CURRENCIES.get(to_number(book.get("eCurrency"), 0), ""))
    flat = [to_number(n, 0) for n in book.get("rgCompactBuyOrders") or []]
    levels = sorted(((p, n) for p, n in zip(flat[::2], flat[1::2]) if p > 0 and n > 0), reverse=True)
    top = to_number(book.get("amtMaxBuyOrder"), 0)
    if top > 0 and not levels:
        levels = [(top, 1)]
    return Orders(tuple(levels[:ORDER_LEVELS_KEPT]), to_number(book.get("cBuyOrders"), 0),
                  to_number(book.get("amtMinSellOrder"), 0) or None, now)


class PriceBook:
    """Prices and buy orders already asked for, in the cache database next to the other caches."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {}) or {}
        self.entries: dict[str, dict] = {k: v for k, v in (raw.get("prices") or {}).items() if isinstance(v, dict)}

    def _look_again(self) -> None:
        """The cache overview refreshed or deleted the prices: what was in memory does not come back."""
        if self._seen != cache_store.generation(self.path):
            self._read()

    def get(self, hash_name: str, currency: int, hours: float, now: Optional[float] = None) -> Optional[Price]:
        self._look_again()
        e = self.entries.get(f"{currency}|{hash_name}")
        now = time.time() if now is None else now
        if e is None or "time" not in e or not 0 <= now - float(e["time"]) < hours * 3600:
            return None
        return Price(e.get("lowest"), e.get("median"), int(e.get("volume", 0)), float(e["time"]))

    def put(self, hash_name: str, currency: int, price: Price) -> None:
        with self._lock:
            self.entries.setdefault(f"{currency}|{hash_name}", {}).update(
                {"lowest": price.lowest, "median": price.median, "volume": price.volume, "time": price.time})

    def orders(self, hash_name: str, currency: int, hours: float, now: Optional[float] = None) -> Optional[Orders]:
        self._look_again()
        e = self.entries.get(f"{currency}|{hash_name}")
        now = time.time() if now is None else now
        if e is None or "orders_time" not in e or not 0 <= now - float(e["orders_time"]) < hours * 3600:
            return None
        return Orders(tuple((int(p), int(n)) for p, n in e.get("orders") or []), int(e.get("orders_count", 0)),
                      e.get("orders_lowest"), float(e["orders_time"]))

    def put_orders(self, hash_name: str, currency: int, orders: Orders) -> None:
        with self._lock:
            self.entries.setdefault(f"{currency}|{hash_name}", {}).update(
                {"orders": [list(x) for x in orders.levels], "orders_count": orders.count,
                 "orders_lowest": orders.lowest, "orders_time": orders.time})

    def save(self) -> None:
        with self._lock:
            cache_store.save(self.path, {"prices": dict(self.entries)})


def asking_price(price: Optional[Price], opts: Mapping[str, Any]) -> Optional[int]:
    """What the buyer should pay by the chosen rule; ``None`` without a market price."""
    if price is None or not price.known:
        return None
    lowest = price.lowest if price.lowest is not None else price.median
    median = price.median if price.median is not None else price.lowest
    assert lowest is not None and median is not None
    base = {"lowest": lowest, "undercut": lowest - opts["market_undercut"], "median": median,
            "higher": max(lowest, median)}[opts["market_strategy"]]
    return (base * (100 + opts["market_adjust_percent"]) + 50) // 100


# -- the plan ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Line:
    item: Item
    assets: tuple[str, ...]
    price: int                      # the buyer pays
    net: int                        # the seller gets, per piece

    @property
    def total(self) -> int:
        return self.net * len(self.assets)


# why an item is not in the plan
SKIP_NOT_MARKETABLE, SKIP_FOIL, SKIP_EXCLUDED, SKIP_KEPT, SKIP_NO_PRICE, SKIP_TOO_CHEAP, SKIP_REVIEW, SKIP_LIMIT, \
    SKIP_STACK = ("not_marketable", "foil", "excluded", "kept", "no_price", "too_cheap", "review", "limit", "stack")
SKIP_NO_ORDER, SKIP_ORDER_LOW = "no_order", "order_low"


@dataclass
class Plan:
    lines: list[Line] = field(default_factory=list)
    skipped: list[tuple[Item, str]] = field(default_factory=list)
    currency: int = 3
    to_orders: bool = False         # priced for the buy orders, not by the price rule

    @property
    def pieces(self) -> int:
        return sum(len(x.assets) for x in self.lines)

    @property
    def net(self) -> int:
        return sum(x.total for x in self.lines)

    @property
    def gross(self) -> int:
        return sum(x.price * len(x.assets) for x in self.lines)


def suggested(items: Iterable[Item], opts: Mapping[str, Any]) -> list[Item]:
    """What the "suggest" button marks: the chosen kinds with more pieces than stay here."""
    kinds, never = set(opts["market_kinds"].split(",")), app_ids(opts["market_exclude"])
    return [i for i in items if i.marketable and i.kind in kinds and i.game_appid not in never
            and i.count > opts["market_keep_copies"] and not (i.is_foil and opts["market_keep_foil"])]


def _order_steps(orders: Optional[Orders], price: Optional[Price], opts: Mapping[str, Any],
                 ) -> tuple[list[tuple[int, int]], str]:
    """Prices with the pieces wanted there, or why there is none."""
    if orders is None or not orders.levels:
        return [], SKIP_NO_ORDER
    offer = orders.lowest or (price.lowest if price is not None else None) or 0
    steps = [(p, n) for p, n in orders.levels[:opts["market_order_levels"]]
             if p * 100 >= offer * opts["market_order_min_percent"]]
    return steps, "" if steps else SKIP_ORDER_LOW


def make_plan(items: Iterable[Item], prices: Mapping[str, Price], wallet: Wallet, opts: Mapping[str, Any],
              sold_items: int = 0, sold_value: int = 0, orders: Optional[Mapping[str, Orders]] = None) -> Plan:
    """What would be listed at which price. Nothing is sent.

    With ``orders`` every piece gets the price of the buy order it would meet: it sells at once, and if
    that order is gone by then it stays on the market at this price. It is never sold for less.
    """
    chosen, plan = list(items), Plan(currency=wallet.currency, to_orders=orders is not None)
    never = app_ids(opts["market_exclude"])
    floor, review = round(opts["market_min_price"] * 100), round(opts["market_review_above"] * 100)
    room = opts["market_daily_items"] - sold_items if opts["market_daily_items"] else 10 ** 9
    budget = round(opts["market_daily_value"] * 100) - sold_value if opts["market_daily_value"] else 10 ** 12
    keep: dict[str, int] = {}       # pieces of one kind can be spread over two lines (one still locked)
    for item in chosen:
        spare = min(item.count, len(item.assets)) - max(0, opts["market_keep_copies"] - keep.get(item.market_key, 0))
        if orders is None:
            price = asking_price(prices.get(item.market_key), opts)
            steps, missing = ([(price, 10 ** 9)], "") if price is not None else ([], SKIP_NO_PRICE)
        else:
            steps, missing = _order_steps(orders.get(item.market_key), prices.get(item.market_key), opts)
        priced = []         # what the buyer pays, what the seller gets, pieces wanted
        for price, wanted in steps:
            net = seller_gets(price, wallet, item.game_fee)
            pays = buyer_pays(net, wallet, item.game_fee) if net > 0 else 0
            if net > 0 and pays >= floor:
                priced.append((pays, net, wanted))
        dear = bool(review and priced and priced[0][0] > review)
        why = (SKIP_NOT_MARKETABLE if not item.marketable else
               SKIP_STACK if item.stacked else
               SKIP_EXCLUDED if item.game_appid in never else
               SKIP_FOIL if item.is_foil and opts["market_keep_foil"] else
               SKIP_KEPT if spare <= 0 else
               missing if missing else
               SKIP_TOO_CHEAP if not priced else
               SKIP_REVIEW if dear and len(chosen) > 1 else "")
        taken, most = 0, 1 if dear else spare
        for pays, net, wanted in [] if why else priced:
            pieces = min(most - taken, wanted, room, max(0, budget) // net)
            if pieces <= 0:
                break
            plan.lines.append(Line(item, item.assets[taken:taken + pieces], pays, net))
            taken += pieces
            room -= pieces
            budget -= pieces * net
        if not taken:
            plan.skipped.append((item, why or SKIP_LIMIT))
            continue
        keep[item.market_key] = keep.get(item.market_key, 0) + item.count - taken
    return plan


class SalesLog:
    """What was listed (both programs write it), for the daily limits and as a memory."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def entries(self) -> list[dict]:
        data = safe_store.read_json(self.path, default={}, expect=dict) or {}
        return [e for e in data.get("sales") or [] if isinstance(e, dict)]

    def add(self, steamid: int, line: Line, currency: int, now: Optional[float] = None) -> None:
        with safe_store.FileLock(self.path):
            sales = self.entries()
            sales.append({"time": round(time.time() if now is None else now), "account": str(steamid),
                          "name": line.item.name, "hash_name": line.item.market_key, "price": line.price,
                          "net": line.net, "currency": currency})
            safe_store.atomic_write_json(self.path, {"sales": sales[-LOG_KEEP:]})

    def today(self, steamid: int, now: Optional[float] = None) -> tuple[int, int]:
        """Pieces and amount of this account since midnight."""
        day = datetime.fromtimestamp(time.time() if now is None else now).date()
        mine = [e for e in self.entries() if str(e.get("account")) == str(steamid)
                and datetime.fromtimestamp(to_number(e.get("time"), 0)).date() == day]
        return len(mine), sum(to_number(e.get("net"), 0) for e in mine)


# -- badges --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Badge:
    appid: int
    name: str
    foil: bool = False
    level: int = 0
    have: int = 0           # different cards of the set
    total: int = 0
    ready: bool = False     # Steam offers to craft it now
    drops: int = 0

    @property
    def key(self) -> str:
        return f"{self.appid}{'f' if self.foil else ''}"

    @property
    def missing(self) -> int:
        return max(0, self.total - self.have)


_SET_RE = re.compile(r"(\d+)\s+of\s+(\d+)\s+cards?\s+collected", re.I)
_LEVEL_RE = re.compile(r"Level\s+(\d+)\s*,", re.I)
_LEFT_RE = re.compile(r"(\d+)\s+card drops?\s+remaining", re.I)


def parse_badge_sets(page: str) -> list[Badge]:
    out: dict[str, Badge] = {}
    for chunk in _ROW_SPLIT_RE.split(page or "")[1:]:
        app = _APPID_RE.search(chunk)
        if not app:
            continue
        cards, ready = _SET_RE.search(chunk), "badge_craft_button" in chunk
        if not cards and not ready:
            continue
        name, level, left = _title(chunk), _LEVEL_RE.search(chunk), _LEFT_RE.search(chunk)
        badge = Badge(int(app[1]), name or f"App {app[1]}", "border=1" in (app[2] or ""), int(level[1]) if level else 0,
                      int(cards[1]) if cards else 0, int(cards[2]) if cards else 0, ready, int(left[1]) if left else 0)
        out.setdefault(badge.key, badge)
    return list(out.values())


def card_hash_names(appid: int, name: str, foil: bool = False) -> tuple[str, ...]:
    """Market names a card can have: Steam adds "(Trading Card)" when the name is taken twice."""
    clean = name.replace("/", "-")
    return (f"{appid}-{clean} (Foil)", f"{appid}-{clean} (Foil Trading Card)") if foil else (
        f"{appid}-{clean}", f"{appid}-{clean} (Trading Card)")


# -- own listings --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Listing:
    listing_id: str
    name: str
    game: str
    price: int
    net: int
    created: float = 0.0
    waiting: bool = False       # not confirmed in the Steam app yet
    hash_name: str = ""
    held: bool = False          # Steam keeps it back for some days
    currency: int = 0           # Steam's number for it, 0 = unknown
    game_part: int = 0          # the game's share of the price

    @property
    def active(self) -> bool:
        return not self.waiting and not self.held


LISTING_PARTS = ("pendingconfirmation", "active", "onhold")
_CURRENCY_BASE = 2000           # listings number their currency 2003 instead of 3


def parse_listings(data: Any, part: str = "active") -> list[Listing]:
    """One page of the own listings. ``price`` there is what the seller gets, the fees come on top."""
    out: list[Listing] = []
    for entry in (data.get("rgItems") if isinstance(data, dict) else None) or []:
        row = entry.get("listing") if isinstance(entry, dict) else None
        if not isinstance(row, dict) or not str(row.get("listingid", "")).isdigit():
            continue
        about = entry.get("description") if isinstance(entry.get("description"), dict) else {}
        net, steam, game = (to_number(row.get(k + "_per_unit", row.get(k)), 0)
                            for k in ("price", "steam_fee", "publisher_fee"))
        net = to_number(row.get("original_price_per_unit"), 0) or net
        currency = to_number(row.get("currencyid"), 0)
        out.append(Listing(str(row["listingid"]), str(about.get("name") or about.get("market_name") or "?"),
                           str(about.get("type") or ""), net + steam + game, net,
                           float(to_number(row.get("time_created"), 0)), part == "pendingconfirmation",
                           market_key(to_number(about.get("appid"), STEAM_APP),
                                       str(about.get("market_hash_name") or "")),
                           part == "onhold",
                           currency - _CURRENCY_BASE if currency > _CURRENCY_BASE else currency, game))
    return out


SKIP_WAITING, SKIP_SAME, SKIP_CHEAPEST, SKIP_DROP, SKIP_RAISE, SKIP_YOUNG, SKIP_CURRENCY = (
    "waiting", "same", "cheapest", "drop", "raise", "young", "currency")


@dataclass(frozen=True)
class NewPrice:
    listing: Listing
    price: int
    net: int


@dataclass
class PricePlan:
    lines: list[NewPrice] = field(default_factory=list)
    skipped: list[tuple[Listing, str]] = field(default_factory=list)
    currency: int = 3


def listing_fee(listing: Listing, wallet: Wallet) -> Optional[float]:
    """The game's share as a rate; ``None`` = the usual one."""
    if buyer_pays(listing.net, wallet) == listing.price or listing.net <= 0:
        return None
    return listing.game_part / listing.net


def make_price_plan(listings: Iterable[Listing], every: Iterable[Listing], prices: Mapping[str, Price],
                    wallet: Wallet, opts: Mapping[str, Any], now: Optional[float] = None) -> PricePlan:
    """New prices for own listings by the price rule. ``every`` = all own ones: nobody undercuts themselves."""
    plan, now = PricePlan(currency=wallet.currency), time.time() if now is None else now
    floor = round(opts["market_min_price"] * 100)
    mine: dict[str, int] = {}
    for x in every:
        if x.active and x.hash_name:
            mine[x.hash_name] = min(x.price, mine.get(x.hash_name, x.price))
    for x in listings:
        price = prices.get(x.hash_name)
        wanted = asking_price(price, opts)
        own = mine.get(x.hash_name)
        if wanted is not None and price is not None and own is not None and price.lowest is not None \
                and wanted < own <= price.lowest:
            wanted = own            # the cheapest offer is already an own one
        fee = listing_fee(x, wallet)
        net = seller_gets(wanted, wallet, fee) if wanted else 0
        pays = buyer_pays(net, wallet, fee) if net > 0 else 0
        change = pays - x.price
        why = (SKIP_WAITING if not x.active else
               SKIP_CURRENCY if x.currency != wallet.currency else
               SKIP_YOUNG if now - x.created < opts["market_reprice_min_days"] * 86400 else
               SKIP_NO_PRICE if wanted is None else
               SKIP_CHEAPEST if wanted == own == x.price else
               SKIP_TOO_CHEAP if net <= 0 or pays < floor else
               SKIP_SAME if net == x.net or abs(change) < opts["market_reprice_min_change"] else
               SKIP_RAISE if change > 0 and not opts["market_reprice_raise"] else
               SKIP_DROP if -change * 100 > x.price * opts["market_reprice_max_drop"] else "")
        if why:
            plan.skipped.append((x, why))
        else:
            plan.lines.append(NewPrice(x, pays, net))
    return plan


# -- booster packs -------------------------------------------------------------------------------
@dataclass(frozen=True)
class Booster:
    """A game whose booster pack can be made from gems."""
    appid: int
    name: str
    series: int = 1
    gems: int = 0
    ready: bool = True
    when: str = ""              # Steam's own words when it is possible again

    @property
    def hash_name(self) -> str:
        return f"{self.appid}-{self.name.replace('/', '-')} Booster Pack"


@dataclass(frozen=True)
class GemPurse:
    total: int = 0
    tradable: int = 0
    untradable: int = 0


SKIP_LATER, SKIP_GEMS, SKIP_MANY = "later", "gems", "many"


def _array_end(text: str, start: int) -> int:
    """Where the JSON array that begins at ``start`` ends (0 = never)."""
    depth, quoted, i = 0, False, start
    while i < len(text):
        c = text[i]
        if quoted:
            if c == "\\":
                i += 1
            elif c == '"':
                quoted = False
        elif c == '"':
            quoted = True
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if not depth:
                return i + 1
        i += 1
    return 0


def parse_booster_page(page: str) -> Optional[tuple[list[Booster], GemPurse]]:
    """Steam's booster creator: the games with their price, and the own gems. ``None`` = not that page."""
    call = (page or "").find("CBoosterCreatorPage.Init(")
    start = page.find("[", call) if call >= 0 else -1
    end = _array_end(page, start) if start >= 0 else 0
    if not end:
        return None
    try:
        rows = json.loads(page[start:end])
    except ValueError:
        return None
    games = [Booster(to_number(r["appid"], 0), str(r.get("name") or r["appid"]), to_number(r.get("series"), 1),
                     to_number(r.get("price"), 0), not r.get("unavailable"), str(r.get("available_at_time") or ""))
             for r in rows if isinstance(r, dict) and to_number(r.get("appid"), 0) > 0]
    gems = [to_number(n, 0) for n in re.findall(r"parseFloat\(\s*\"?([\d.]+)", page[end:end + 600])[:3]]
    return sorted(games, key=lambda b: b.name.lower()), GemPurse(*gems)


def plan_boosters(chosen: Iterable[Booster], purse: GemPurse, opts: Mapping[str, Any],
                  ) -> tuple[list[Booster], list[tuple[Booster, str]]]:
    """Which packs the gems are enough for, and why the others are left out."""
    left = (purse.total if opts["market_booster_untradable"] else purse.tradable) - opts["market_booster_gems_keep"]
    most = opts["market_booster_max"] or 10 ** 9
    take: list[Booster] = []
    skipped: list[tuple[Booster, str]] = []
    for b in chosen:
        why = (SKIP_LATER if not b.ready else SKIP_MANY if len(take) >= most else
               SKIP_GEMS if b.gems <= 0 or b.gems > left else "")
        if why:
            skipped.append((b, why))
        else:
            take.append(b)
            left -= b.gems
    return take, skipped


# -- requests ------------------------------------------------------------------------------------
class MarketError(Exception):
    """``code``: login | limit | refused | unknown | changed | private | offline | currency | cooldown;
    ``detail`` is Steam's own text."""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code, self.detail = code, detail


@dataclass(frozen=True)
class Sold:
    confirm: str = ""       # "mobile", "email" or "": where Steam wants a confirmation


class MarketClient:
    """One request at a time to steamcommunity.com with the login the app already has."""

    def __init__(self, session: Any, steamid: int, opener: Optional[Callable[..., Any]] = None) -> None:
        self.session, self.steamid = session, int(steamid)
        self._open = opener or session.open
        self.badge_names: dict[int, str] = {}       # of all badges the last reading came across, also finished ones

    def _send(self, path: str, query: Optional[Mapping[str, Any]] = None, form: Optional[Mapping[str, Any]] = None,
              referer: str = "", body: Optional[Mapping[str, Any]] = None, extra: Optional[Mapping[str, str]] = None,
              ) -> tuple[str, str]:
        url = HOST + path + ("?" + urllib.parse.urlencode(query) if query else "")
        headers = {"User-Agent": USER_AGENT, "Accept-Language": "en", **(extra or {})}
        data = None
        if body is not None:
            data = json.dumps(body, separators=(",", ":")).encode()
            headers.update({"Origin": HOST, "Referer": referer, "Content-Type": "application/json; charset=utf-8"})
        elif form is not None:
            data = urllib.parse.urlencode({**form, "sessionid": self.session.current_sessionid()}).encode()
            headers.update({"Origin": HOST, "Referer": referer or f"{HOST}/profiles/{self.steamid}/inventory/",
                            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"})
        try:
            with self._open(urllib.request.Request(url, data=data, headers=headers), timeout=30) as resp:
                return resp.read().decode("utf-8", errors="replace"), str(getattr(resp, "geturl", lambda: "")())
        except urllib.error.HTTPError as exc:
            text = exc.read().decode("utf-8", errors="replace") if exc.fp else ""
            if exc.code == 429:
                raise MarketError("limit") from exc
            if exc.code == 401:
                raise MarketError("login") from exc
            message = _message(text)
            if exc.code < 500 or message:
                raise MarketError("refused", message or f"HTTP {exc.code}") from exc
            raise MarketError("unknown", f"HTTP {exc.code}") from exc
        except OSError as exc:      # also URLError and timeouts: did Steam get it? Nobody knows.
            raise MarketError("offline", str(getattr(exc, "reason", exc))) from exc

    def _json(self, *args: Any, **kw: Any) -> Any:
        text, url = self._send(*args, **kw)
        if "/login" in url:
            raise MarketError("login")
        try:
            return json.loads(text)
        except ValueError as exc:
            raise MarketError("login" if looks_logged_out(text, url) else "unknown") from exc

    # reading
    def wallet(self) -> Wallet:
        """Currency and fees. The inventory page has them; the market page is only the second try."""
        found = Wallet()
        for path in (f"/profiles/{self.steamid}/inventory/", "/market/"):
            page, url = self._send(path, {"l": "english"})
            if looks_logged_out(page, url):
                raise MarketError("login")
            found = parse_wallet(page)
            if found.known:
                break
        return found

    def inventory(self, app: int = STEAM_APP, context: int = STEAM_CONTEXT, pause: Callable[[], None] = lambda: None,
                  limit: int = 50, owner: str = "") -> list[Item]:
        pages, start = [], ""
        for number in range(limit):
            if number:
                pause()
            query: dict[str, Any] = {"l": "english", "count": 2000}
            if start:
                query["start_assetid"] = start
            page = self._json(f"/inventory/{self.steamid}/{app}/{context}", query)
            if not isinstance(page, dict) or not page.get("success"):
                raise MarketError("private" if page is None else "refused", _message(json.dumps(page)))
            pages.append(page)
            start = str(page.get("last_assetid") or "")
            if not page.get("more_items") or not start:
                break
        return parse_inventory(pages, app, context, owner)

    def price(self, key: str, currency: int) -> Price:
        app, hash_name = split_key(key)
        try:
            data = self._json("/market/priceoverview/",
                              {"appid": app, "currency": currency, "market_hash_name": hash_name})
        except MarketError as exc:
            if exc.code == "limit" or exc.code in ("offline", "login"):
                raise
            data = None         # Steam answers 500 for things nobody has ever offered
        return parse_price(data, time.time())

    def gem_value(self, item: Item) -> int:
        app, kind, border = item.gem_type
        if not app:
            return 0
        data = self._json("/auction/ajaxgetgoovalueforitemtype/",
                          {"appid": app, "item_type": kind, "border_color": border})
        return to_number(data.get("goo_value"), 0) if isinstance(data, dict) and data.get("success") in (1, True) else 0

    def badges(self, pause: Callable[[], None] = lambda: None) -> list[Badge]:
        out: dict[str, Badge] = {}
        page_no, pages = 1, 1
        while page_no <= min(pages, MAX_PAGES):
            if page_no > 1:
                pause()
            page, url = self._send(BADGES_URL.format(steamid=self.steamid)[len(HOST):], {"l": "english", "p": page_no})
            if looks_logged_out(page, url):
                raise MarketError("login")
            pages = page_count(page) if page_no == 1 else pages
            try:
                check_badges_page(page)
            except PageChanged:
                raise MarketError("changed") from None
            self.badge_names.update(badge_names(page))
            for badge in parse_badge_sets(page):
                out.setdefault(badge.key, badge)
            page_no += 1
        return sorted(out.values(), key=lambda b: (not b.ready, b.missing, b.name.lower(), b.foil))

    def card_set(self, badge: Badge) -> list[SetCard]:
        query = {"l": "english", **({"border": 1} if badge.foil else {})}
        page, url = self._send(f"/profiles/{self.steamid}/gamecards/{badge.appid}/", query)
        if looks_logged_out(page, url):
            raise MarketError("login")
        return parse_card_set(page)

    def history(self, key: str) -> Any:
        """Every day since the item exists (see :mod:`price_history`); ``None`` for what was never sold."""
        return self._ask("/market/actions", "QueryPriceHistory", *split_key(key))

    # Steam's data address of the new market: a method name and its arguments
    def _ask(self, path: str, method: str, *args: Any, change: bool = False) -> Any:
        kind = {"x-valve-request-type": "mutationAction" if change else "queryAction"}
        if change:
            answer = self._json(path, body={"m": method, "mp": list(args)}, extra=kind, referer=f"{HOST}/market/")
        else:
            answer = self._json(path, {"q": method, "qp": json.dumps(list(args), separators=(",", ":"))}, extra=kind)
        if not isinstance(answer, dict) or "data" not in answer:
            raise MarketError("unknown")
        return answer["data"]

    def orders(self, key: str, currency: int) -> Orders:
        """The buy orders of one item, highest first."""
        return parse_orders(self._ask("/market/orderbook", "Load", *split_key(key)), currency, time.time())

    def listings(self, pause: Callable[[], None] = lambda: None, limit: int = 50) -> list[Listing]:
        out: dict[str, Listing] = {}
        asked = False
        for part in LISTING_PARTS:
            start = 0
            for _number in range(limit):
                if asked:
                    pause()
                asked = True
                data = self._ask("/market/actions", "QueryMyListings", start, LISTING_PAGE,
                                 {"category": part, "bGetAllData": True})
                if not isinstance(data, dict) or to_number(data.get("eResult"), 0) != 1:
                    raise MarketError("refused", _result_text(data))
                for row in parse_listings(data, part):
                    out.setdefault(row.listing_id, row)
                got = len(data.get("rgItems") or [])
                start += got
                if not got or start >= to_number(data.get("cTotal"), 0):
                    break
        return list(out.values())

    def first_listings(self) -> tuple[int, list[Listing]]:
        """How many things are on offer, and the newest of them (v3.3.7). One question."""
        data = self._ask("/market/actions", "QueryMyListings", 0, 10, {"category": "active", "bGetAllData": True})
        if not isinstance(data, dict) or to_number(data.get("eResult"), 0) != 1:
            raise MarketError("refused", _result_text(data))
        return to_number(data.get("cTotal"), 0), parse_listings(data, "active")

    def unconfirmed(self) -> int:
        """How many own listings still wait for the confirmation in the Steam app (v3.2.5). One question."""
        part = LISTING_PARTS[0]
        data = self._ask("/market/actions", "QueryMyListings", 0, LISTING_PAGE, {"category": part, "bGetAllData": True})
        if not isinstance(data, dict) or to_number(data.get("eResult"), 0) != 1:
            raise MarketError("refused", _result_text(data))
        return max(to_number(data.get("cTotal"), 0), len(parse_listings(data, part)))

    def booster_games(self) -> tuple[list[Booster], GemPurse]:
        page, url = self._send("/tradingcards/boostercreator/", {"l": "english"})
        if looks_logged_out(page, url):
            raise MarketError("login")
        found = parse_booster_page(page)
        if found is None:
            raise MarketError("unknown")
        return found

    # changing – only ever called by :class:`market_desk.MarketDesk` after a confirmation
    def sell(self, asset: str, net: int, app: int = STEAM_APP, context: int = STEAM_CONTEXT) -> Sold:
        data = self._json("/market/sellitem/", form={"appid": app, "contextid": context, "assetid": asset, "amount": 1,
                                                     "price": int(net)})
        if not isinstance(data, dict) or not data.get("success"):
            raise MarketError("refused", _message(json.dumps(data)))
        return Sold("mobile" if data.get("needs_mobile_confirmation") else
                    "email" if data.get("needs_email_confirmation") else "")

    def cancel(self, listing_id: str) -> None:
        answer = self._ask("/market/actions", "CancelSellListing", str(int(listing_id)), change=True)
        code = to_number(answer.get("eResult"), 0) if isinstance(answer, dict) else to_number(answer, 0)
        if code != 1:
            raise MarketError("refused", _result_text(answer))

    def reprice(self, listing: Listing, net: int) -> Sold:
        """Change the price of an own listing. It stays on the market the whole time."""
        answer = self._ask("/market/actions", "UpdateSellListingPrice", listing.listing_id, int(net),
                           _CURRENCY_BASE + listing.currency, change=True)
        if not isinstance(answer, dict):
            raise MarketError("unknown")
        whole, update = to_number(answer.get("eResult"), 0), to_number(answer.get("eUpdateResult"), 0)
        if _COOLDOWN in (whole, update):
            raise MarketError("cooldown", f"{max(1, -(-to_number(answer.get('csecCooldown'), 60) // 60))} min")
        if whole != 1 or update != 1:
            raise MarketError("refused", _result_text(answer))
        if not answer.get("bRequiresConfirmation"):
            return Sold()
        return Sold("mobile" if to_number(answer.get("eConfirmationMethod"), 0) == 2 else "email")

    def open_booster(self, item: Item, asset: str) -> list[str]:
        """Opens one pack for good; the names of the cards that were inside."""
        data = self._json(f"/profiles/{self.steamid}/ajaxunpackbooster/",
                          form={"appid": item.game_appid, "communityitemid": asset})
        cards = data.get("rgItems") if isinstance(data, dict) else None
        if not isinstance(cards, list) or not cards:
            raise MarketError("refused", _message(json.dumps(data)))
        return [str(c.get("name") or "?") + (" ★" if c.get("foil") else "") for c in cards if isinstance(c, dict)]

    def create_booster(self, booster: Booster, purse: GemPurse) -> GemPurse:
        """Spends gems on one pack; the gems that are left. ``purse`` decides which gems Steam may take."""
        # 1 = tradable gems only, 2 = no difference (there are no others), 3 = the others too
        kind = 2 if not purse.untradable else 1 if purse.tradable >= booster.gems else 3
        data = self._json("/tradingcards/ajaxcreatebooster/", form={
            "appid": booster.appid, "series": booster.series, "tradability_preference": kind},
            referer=f"{HOST}/tradingcards/boostercreator/")
        made = data.get("purchase_result") if isinstance(data, dict) else None
        if not isinstance(made, dict) or made.get("success", 1) not in (1, True):
            raise MarketError("refused", _message(json.dumps(data)))
        return GemPurse(to_number(data.get("goo_amount"), max(0, purse.total - booster.gems)),
                        to_number(data.get("tradable_goo_amount"), max(0, purse.tradable - booster.gems)),
                        to_number(data.get("untradable_goo_amount"), purse.untradable))

    def to_gems(self, item: Item, asset: str, expected: int) -> int:
        """Destroys one item. Steam refuses when it would give anything else than ``expected``."""
        data = self._json(f"/profiles/{self.steamid}/ajaxgrindintogoo/", form={
            "appid": item.gem_type[0], "assetid": asset, "contextid": STEAM_CONTEXT, "goo_value_expected": expected})
        if not isinstance(data, dict) or data.get("success") not in (1, True):
            raise MarketError("refused", _message(json.dumps(data)))
        return to_number(str(data.get("goo_value_received", expected)).strip(), expected)

    def craft(self, badge: Badge) -> None:
        """Uses up one set of cards for one badge level."""
        data = self._json(f"/profiles/{self.steamid}/ajaxcraftbadge/", form={
            "appid": badge.appid, "series": 1, "border_color": int(badge.foil), "levels": 1},
            referer=f"{HOST}/profiles/{self.steamid}/gamecards/{badge.appid}/")
        if not isinstance(data, dict) or data.get("success") not in (1, True):
            raise MarketError("refused", _message(json.dumps(data)))


class OpenMarket(MarketClient):
    """What Steam tells everybody about the market. No login is ever sent, so no account can be held back for it.

    Do not ask for compressed answers here: Steam refuses such questions at once with "too many requests" (24 Dec 2026)."""

    def __init__(self, opener: Optional[Callable[..., Any]] = None) -> None:
        super().__init__(None, 0, opener or urllib.request.urlopen)


def _result_text(answer: Any) -> str:
    """Steam's own words or at least its number for what went wrong."""
    said = _message(json.dumps(answer))
    if said or not isinstance(answer, dict):
        return said or f"Steam: {answer}"
    codes = [to_number(answer.get(k), 0) for k in ("eUpdateResult", "eResult")]
    return f"Steam: {next((c for c in codes if c not in (0, 1)), codes[-1])}"


def _message(text: str) -> str:
    """Steam's own explanation inside an answer, without markup."""
    try:
        data = json.loads(text)
    except ValueError:
        return ""
    found = (data.get("message") or data.get("Error") or data.get("error") or "") if isinstance(data, dict) else ""
    return html.unescape(re.sub(r"<[^>]+>", " ", str(found))).strip()[:300]


def market_url(key: str) -> str:
    app, item_hash = split_key(key)
    return f"{HOST}/market/listings/{app}/{urllib.parse.quote(item_hash, safe='')}"
