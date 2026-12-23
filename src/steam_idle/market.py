"""Trading cards, inventory and Community Market (v4.0.4) – rules and requests, no window.

Reading comes first: the own inventory, market prices, gem values and badge progress. Selling is
switched off until the person turns it on, and even then nothing leaves the inventory without a
:class:`Plan` that was shown and confirmed. The rules that keep a sale from going wrong:

* a lowest price per item, and items above ``market_review_above`` never join a sale of several,
* foils stay, and so do ``market_keep_copies`` of every item (a card is needed for the badge),
* a daily number of items and a daily amount,
* one request after the other with pauses; "too many requests" means waiting for minutes,
* a sale whose answer got lost is **never** repeated: the queue stops instead.

Steam asks for every listing in its own mobile app. That stays with Steam: this module neither
confirms listings nor knows anything about authenticators. Everything stays on this computer.

Amounts are whole numbers in hundredths of the wallet currency (Steam does the same, also for
currencies without cents). ``flutter_preview/lib/core/market.dart`` follows the same rules; both are
checked with ``tests/fixtures/shared/market.json``.
"""

from __future__ import annotations

import html
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, safe_store
from .card_farming import (BADGES_URL, MAX_PAGES, _APPID_RE, _ROW_SPLIT_RE, _TITLE_RE, looks_logged_out, page_count)
from .freepackages import USER_AGENT

HOST = "https://steamcommunity.com"
STEAM_APP, STEAM_CONTEXT = 753, 6           # Steam's own items: cards, boosters, backgrounds, gems
SACK_OF_GEMS = "753-Sack of Gems"
GEMS_PER_SACK = 1000
PRICES_FILE = "market_prices.json"          # a document in steam_cache.db
LOG_FILE = "market_log.json"                # what was listed, for the daily limits
LOG_KEEP = 2000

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
    "market_sell_pause": 5.0,           # seconds between two listings
    "market_backoff_minutes": 5,        # wait after "too many requests"
    "market_price_hours": 12,           # a price counts this long
    "market_currency": 3,               # only used while the wallet is unknown
    "market_destroy_enabled": False,    # gems and badges: cannot be undone
}
_RANGES = {"market_undercut": (0, 1000), "market_adjust_percent": (-50, 200), "market_min_price": (0.03, 10000.0),
           "market_review_above": (0.0, 100000.0), "market_keep_copies": (0, 100), "market_daily_items": (0, 1000),
           "market_daily_value": (0.0, 1000000.0), "market_price_pause": (2.0, 60.0), "market_sell_pause": (2.0, 120.0),
           "market_backoff_minutes": (1, 120), "market_price_hours": (1, 720)}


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
    wanted = set(re.findall(r"[a-z]+", str(out["market_kinds"] or "")))
    out["market_kinds"] = ",".join(k for k in KINDS if k in wanted)
    out["market_exclude"] = ", ".join(str(n) for n in sorted(app_ids(out["market_exclude"])))
    out["market_currency"] = to_number(out["market_currency"], 3)
    if out["market_currency"] not in CURRENCIES:
        out["market_currency"] = DEFAULTS["market_currency"]
    return out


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


class PriceBook:
    """Prices already asked for, in the cache database next to the other caches."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        raw = cache_store.load(path, {}) or {}
        self.entries: dict[str, dict] = {k: v for k, v in (raw.get("prices") or {}).items() if isinstance(v, dict)}

    def get(self, hash_name: str, currency: int, hours: float, now: Optional[float] = None) -> Optional[Price]:
        e = self.entries.get(f"{currency}|{hash_name}")
        now = time.time() if now is None else now
        if e is None or not 0 <= now - float(e.get("time", 0)) < hours * 3600:
            return None
        return Price(e.get("lowest"), e.get("median"), int(e.get("volume", 0)), float(e["time"]))

    def put(self, hash_name: str, currency: int, price: Price) -> None:
        with self._lock:
            self.entries[f"{currency}|{hash_name}"] = {"lowest": price.lowest, "median": price.median,
                                                       "volume": price.volume, "time": price.time}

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


@dataclass
class Plan:
    lines: list[Line] = field(default_factory=list)
    skipped: list[tuple[Item, str]] = field(default_factory=list)
    currency: int = 3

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


def make_plan(items: Iterable[Item], prices: Mapping[str, Price], wallet: Wallet, opts: Mapping[str, Any],
              sold_items: int = 0, sold_value: int = 0) -> Plan:
    """What would be listed at which price. Nothing is sent."""
    chosen, plan = list(items), Plan(currency=wallet.currency)
    never = app_ids(opts["market_exclude"])
    floor, review = round(opts["market_min_price"] * 100), round(opts["market_review_above"] * 100)
    room = opts["market_daily_items"] - sold_items if opts["market_daily_items"] else 10 ** 9
    budget = round(opts["market_daily_value"] * 100) - sold_value if opts["market_daily_value"] else 10 ** 12
    keep: dict[str, int] = {}       # pieces of one kind can be spread over two lines (one still locked)
    for item in chosen:
        spare = min(item.count, len(item.assets)) - max(0, opts["market_keep_copies"] - keep.get(item.market_key, 0))
        price = asking_price(prices.get(item.market_key), opts)
        net = seller_gets(price, wallet, item.game_fee) if price else 0
        pays = buyer_pays(net, wallet, item.game_fee) if net else 0
        why = (SKIP_NOT_MARKETABLE if not item.marketable else
               SKIP_STACK if item.stacked else
               SKIP_EXCLUDED if item.game_appid in never else
               SKIP_FOIL if item.is_foil and opts["market_keep_foil"] else
               SKIP_KEPT if spare <= 0 else
               SKIP_NO_PRICE if price is None else
               SKIP_TOO_CHEAP if net <= 0 or pays < floor else
               SKIP_REVIEW if review and pays > review and len(chosen) > 1 else "")
        if not why:
            pieces = min(1 if review and pays > review else spare, room, max(0, budget) // net)
            why = "" if pieces > 0 else SKIP_LIMIT
        if why:
            plan.skipped.append((item, why))
            continue
        keep[item.market_key] = keep.get(item.market_key, 0) + item.count - pieces
        room -= pieces
        budget -= pieces * net
        plan.lines.append(Line(item, item.assets[:pieces], pays, net))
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
        title, level, left = _TITLE_RE.search(chunk), _LEVEL_RE.search(chunk), _LEFT_RE.search(chunk)
        name = html.unescape(re.sub(r"<[^>]+>", "", title.group(1))).strip() if title else ""
        badge = Badge(int(app[1]), name or f"App {app[1]}", "border=1" in (app[2] or ""), int(level[1]) if level else 0,
                      int(cards[1]) if cards else 0, int(cards[2]) if cards else 0, ready, int(left[1]) if left else 0)
        out.setdefault(badge.key, badge)
    return list(out.values())


@dataclass(frozen=True)
class SetCard:
    name: str
    owned: int


_CARD_SPLIT_RE = re.compile(r'<div class="badge_card_set_card\b')
_CARD_TEXT_RE = re.compile(
    r'class="badge_card_set_text(?!_)[^"]*"[^>]*>\s*(?:<div class="badge_card_set_text_qty"[^>]*>\s*\((\d+)\)\s*</div>)?'
    r'\s*(.*?)\s*</div>', re.S)


def parse_card_set(page: str) -> list[SetCard]:
    """The cards of one badge with how many of each are owned."""
    out: list[SetCard] = []
    for chunk in _CARD_SPLIT_RE.split(page or "")[1:]:
        text = _CARD_TEXT_RE.search(chunk)      # the first text is the name, the second "1 of 8, Series 1"
        name = html.unescape(re.sub(r"<[^>]+>", "", text[2])).strip() if text else ""
        if text and name and not any(c.name == name for c in out):
            out.append(SetCard(name, int(text[1]) if text[1] else 0 if "unowned" in chunk[:80] else 1))
    return out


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


def parse_listings(data: Any) -> list[Listing]:
    out: list[Listing] = []
    for part in ("listings_to_confirm", "listings", "listings_on_hold"):
        for row in (data.get(part) if isinstance(data, dict) else None) or []:
            if not isinstance(row, dict) or not str(row.get("listingid", "")).isdigit():
                continue
            asset = row.get("asset") if isinstance(row.get("asset"), dict) else {}
            net = to_number(row.get("price"), 0)
            out.append(Listing(str(row["listingid"]), str(asset.get("name") or asset.get("market_name") or "?"),
                               str(asset.get("type") or ""), net + to_number(row.get("fee"), 0), net,
                               float(to_number(row.get("time_created"), 0)), part == "listings_to_confirm",
                               market_key(to_number(asset.get("appid"), STEAM_APP),
                                          str(asset.get("market_hash_name") or ""))))
    return out


# -- requests ------------------------------------------------------------------------------------
class MarketError(Exception):
    """``code``: login | limit | refused | unknown | private | offline; ``detail`` is Steam's own text."""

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

    def _send(self, path: str, query: Optional[Mapping[str, Any]] = None, form: Optional[Mapping[str, Any]] = None,
              referer: str = "") -> tuple[str, str]:
        url = HOST + path + ("?" + urllib.parse.urlencode(query) if query else "")
        headers = {"User-Agent": USER_AGENT, "Accept-Language": "en"}
        body = None
        if form is not None:
            body = urllib.parse.urlencode({**form, "sessionid": self.session.current_sessionid()}).encode()
            headers.update({"Origin": HOST, "Referer": referer or f"{HOST}/profiles/{self.steamid}/inventory/",
                            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"})
        try:
            with self._open(urllib.request.Request(url, data=body, headers=headers), timeout=30) as resp:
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

    def listings(self, pause: Callable[[], None] = lambda: None, limit: int = 50) -> list[Listing]:
        out: dict[str, Listing] = {}
        for number in range(limit):
            if number:
                pause()
            data = self._json("/market/mylistings/", {"norender": 1, "start": number * 100, "count": 100})
            if not isinstance(data, dict) or not data.get("success"):
                raise MarketError("refused", _message(json.dumps(data)))
            for row in parse_listings(data):
                out.setdefault(row.listing_id, row)
            if (number + 1) * 100 >= to_number(data.get("total_count"), 0):
                break
        return list(out.values())

    # changing – only ever called by :class:`market_desk.MarketDesk` after a confirmation
    def sell(self, asset: str, net: int, app: int = STEAM_APP, context: int = STEAM_CONTEXT) -> Sold:
        data = self._json("/market/sellitem/", form={"appid": app, "contextid": context, "assetid": asset, "amount": 1,
                                                     "price": int(net)})
        if not isinstance(data, dict) or not data.get("success"):
            raise MarketError("refused", _message(json.dumps(data)))
        return Sold("mobile" if data.get("needs_mobile_confirmation") else
                    "email" if data.get("needs_email_confirmation") else "")

    def cancel(self, listing_id: str) -> None:
        self._send(f"/market/removelisting/{int(listing_id)}", form={}, referer=f"{HOST}/market/")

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
