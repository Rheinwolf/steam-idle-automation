"""A wish price for every game of the Steam wishlist (v3.3.3) – no window in here.

``wishlist`` asks Steam for the list and today's prices. This module knows what the person wants to hear about:

* a wish of its own for a game: a price it may cost at most, a discount, or its lowest price. One of them is enough,
  also without a sale, and the general rules no longer count for that game;
* the general rules for all other games: discount, sale price and, on request, the lowest price.

The lowest price is the one Steam ever asked (``ever``, from IsThereAnyDeal, with the user's own free key), or else the
lowest one this program has met itself (``seen``). The second one only counts for a message after ``SEEN_DAYS``.
The program only tells. It never buys anything and puts nothing into a cart.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import price_lookup, price_target as pt, safe_store, wishlist
from .wishlist import WishItem

FILE = "wish_prices.json"
VERSION = 1
SEEN_DAYS = 30                          # so long the program must have watched before "the lowest price I have seen" is news
LOW_AGAIN = 7 * 86400.0                 # IsThereAnyDeal is asked about a game once a week, a new low is noticed without it
ONE_SALE = 15 * 86400.0                 # a lowest price older than this is from another sale
MAX_CENTS = 1_000_000
WISH, CUT, NEW, LOW, RULE = REASONS = ("wish", "cut", "new", "low", "rule")      # why a game is reported
LOW_OFF, LOW_MATCH, LOW_NEW = LOWS = ("off", "match", "new")
SCOPES = ("all", "own")
CHOICES = {"wp_low": (LOWS, LOW_OFF), "wp_scope": (SCOPES, "all")}
SWITCHES = {"wp_desktop": True, "wp_phone": True}
LIMITS = {"wp_ends": (0, 0, 168)}       # default, least, most


def options_from(source: Any) -> dict[str, Any]:
    """All ``wp_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    return out


# -- what the person wishes ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Wish:
    """0 and False = this part does not count."""
    most: int = 0               # cents
    currency: str = ""          # of ``most``
    cut: int = 0                # percent
    low: bool = False
    mute: bool = False          # never say anything about this game

    @property
    def own(self) -> bool:
        return bool(self.most or self.cut or self.low)

    @property
    def empty(self) -> bool:
        return not (self.own or self.mute)

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {k: v for k, v in (("most", self.most), ("cut", self.cut), ("low", self.low), ("mute", self.mute)) if v}
        return {**out, "currency": self.currency} if self.most else out


def wish_from(raw: Any) -> Wish:
    """Out of the file or from a phone, checked."""
    if not isinstance(raw, Mapping):
        return Wish()
    most = min(_whole(raw.get("most")), MAX_CENTS)
    return Wish(most, str(raw.get("currency") or "")[:3] if most else "", min(_whole(raw.get("cut")), 100), raw.get("low") is True, raw.get("mute") is True)


def _whole(value: Any) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e12 else 0


# -- what is known about its price ---------------------------------------------------------------------
@dataclass
class Known:
    price: pt.StorePrice
    asked: float = 0.0          # when IsThereAnyDeal was asked about this game
    fresh: bool = False         # today's price is lower than everything before this sale


@dataclass
class Book:
    """What belongs to one account."""
    country: str = ""           # the store the prices are from
    wishes: dict[int, Wish] = field(default_factory=dict)
    known: dict[int, Known] = field(default_factory=dict)
    told: dict[int, int] = field(default_factory=dict)          # appid: the price it was reported with
    ends: dict[int, int] = field(default_factory=dict)          # appid: the end of the sale that was announced

    def learn(self, items: Iterable[WishItem], country: str, now: float, other: Optional[Mapping[int, pt.StorePrice]] = None) -> None:
        """Today's prices. ``other``: what the price cache of the program knows already, for games that are new here."""
        if country != self.country:
            if self.country:                    # what was reported was a price in the other money
                self.told = {}
            self.country, self.known = country, {}
        items = list(items)
        for item in items:
            if item.final_cents is None and not item.is_free:
                continue                        # not for sale, or Steam gave no answer: what is known stays
            old = self.known.get(item.appid)
            before = old.price if old is not None else (other or {}).get(item.appid)
            price = pt.StorePrice(item.final_cents, item.original_cents, item.is_free, currency=currency_of(item, country), fetched=now)
            low = price_lookup.answer(before, now) if before is not None and before.currency == price.currency else None
            pt.note_seen(price, before)
            fresh = False
            wish = self.wishes.get(item.appid)
            if wish is not None and wish.most and not wish.currency and item.final_text:
                self.wishes[item.appid] = replace(wish, currency=price.currency)      # wished before any price was known
            if price.final is not None and item.on_sale and low is not None and low["lowest"] is not None:
                least = round(low["lowest"] * 100)
                fresh = price.final < least or old is not None and old.fresh and price.final == least
            self.known[item.appid] = Known(price, old.asked if old is not None else 0.0, fresh)
        wished = {i.appid for i in items}
        self.known = {a: k for a, k in self.known.items() if a in wished}

    def ask_low(self, now: float) -> list[int]:
        """Whose lowest price IsThereAnyDeal should be asked for."""
        return sorted(a for a, k in self.known.items() if k.price.final and not k.price.free and not 0 <= now - k.asked < LOW_AGAIN)

    def lows(self, asked: Iterable[int], found: Mapping[int, pt.Low], now: float) -> None:
        for appid in asked:
            k = self.known.get(appid)
            if k is not None:
                k.asked = now
                low = found.get(appid)
                if low is not None and pt.note_low(k.price, low) and k.price.final is not None and (
                        low.cents < k.price.final or low.cents == k.price.final and 0 < low.at < now - ONE_SALE):
                    k.fresh = False             # it has been as cheap before, only this program did not see it


def currency_of(item: WishItem, country: str) -> str:
    return pt.currency_of(item.final_text, country)


# -- one line of the list ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    item: WishItem
    currency: str = ""
    lowest: int = 0             # cents, 0 = nobody knows
    kind: str = ""              # ever, seen
    at: float = 0.0             # the day of the lowest price, 0 = unknown
    since: float = 0.0          # kind "seen": since when the program has been watching
    wish: Wish = Wish()
    why: str = ""               # one of ``REASONS``: the wish or a rule fits today

    @property
    def appid(self) -> int:
        return self.item.appid


def row_of(item: WishItem, known: Optional[Known], wish: Wish, country: str, s: Any, now: float) -> Row:
    row = Row(item, currency_of(item, country), wish=wish)
    low = price_lookup.answer(known.price, now) if known is not None else None
    if low is not None and low["lowest"] is not None:
        row = replace(row, lowest=round(low["lowest"] * 100), kind=low["lowest_kind"], at=float(low["lowest_at"]), since=float(low["since"]))
    return replace(row, why=reason(row, known is not None and known.fresh, s, now))


def reason(row: Row, fresh: bool, s: Any, now: float) -> str:
    """Why this game is worth a message today, "" = it is not."""
    item, wish = row.item, row.wish
    if wish.mute or item.final_cents is None or item.is_free and not item.on_sale:
        return ""
    # a game that is given away has never been cheaper, whatever is known about it
    at_low = bool(item.on_sale and not item.final_cents or item.on_sale and row.lowest and item.final_cents <= row.lowest
                  and (row.kind == "ever" or now - row.since >= SEEN_DAYS * 86400))
    if wish.own:
        if wish.most and wish.currency == row.currency and item.final_cents <= wish.most:
            return WISH
        if wish.cut and item.discount_pct >= wish.cut:
            return CUT
        return (NEW if fresh else LOW) if wish.low and at_low else ""
    o = options_from(s)
    if o["wp_scope"] == "own":
        return ""
    if at_low and (o["wp_low"] == LOW_MATCH or o["wp_low"] == LOW_NEW and (fresh or not item.final_cents)):
        return NEW if fresh else LOW
    return RULE if wishlist.is_deal(item, s.wishlist_min_discount, s.wishlist_max_price) else ""


def rows_of(items: Iterable[WishItem], book: Book, s: Any, now: float) -> list[Row]:
    return [row_of(i, book.known.get(i.appid), book.wishes.get(i.appid, Wish()), book.country, s, now) for i in items]


# -- news ----------------------------------------------------------------------------------------------
def new_deals(rows: Iterable[Row], told: Mapping[int, int]) -> list[Row]:
    """What fits today and was not reported at this price or a lower one."""
    return [r for r in rows if r.why and (r.appid not in told or (r.item.final_cents or 0) < told[r.appid])]


def still_told(rows: Iterable[Row], told: Mapping[int, int]) -> dict[int, int]:
    """Without the games that no longer fit, so their next sale is news again. A game Steam gave no answer for stays."""
    keep = {r.appid for r in rows if r.why or r.item.final_cents is None and not r.item.is_free}
    return {a: cents for a, cents in told.items() if a in keep}


def ending(rows: Iterable[Row], ends: Mapping[int, int], hours: int, now: float) -> list[Row]:
    """Offers that fit and are over soon, each of them once."""
    return [r for r in rows if hours > 0 and r.why and 0 < r.item.discount_end - now <= hours * 3600 and ends.get(r.appid) != r.item.discount_end]


# -- the file ------------------------------------------------------------------------------------------
def _pairs(raw: Any) -> dict[int, Any]:
    return {int(k): v for k, v in raw.items() if str(k).isdigit() and int(k) > 0} if isinstance(raw, Mapping) else {}


def _known(raw: Any) -> Optional[Known]:
    price = pt.price_from(raw)
    return Known(price, float(_whole(raw.get("asked"))), raw.get("fresh") is True) if price is not None else None


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, Mapping) else None
    out: dict[str, Book] = {}
    for account, b in accounts.items() if isinstance(accounts, Mapping) else ():
        if not isinstance(b, Mapping):
            continue
        wishes = {a: w for a, x in _pairs(b.get("wishes")).items() if not (w := wish_from(x)).empty}
        known = {a: k for a, x in _pairs(b.get("known")).items() if (k := _known(x)) is not None}
        out[str(account)] = Book(wishlist.normalize_country(b.get("country")), wishes, known,
                                 {a: _whole(v) for a, v in _pairs(b.get("told")).items()}, {a: _whole(v) for a, v in _pairs(b.get("ends")).items()})
    return out


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    def one(b: Book) -> dict[str, Any]:
        return {"country": b.country, "wishes": {str(a): w.to_dict() for a, w in sorted(b.wishes.items())},
                "known": {str(a): {**pt.entry_of(k.price), **({"asked": round(k.asked)} if k.asked else {}), **({"fresh": True} if k.fresh else {})}
                          for a, k in sorted(b.known.items())},
                "told": {str(a): v for a, v in sorted(b.told.items())}, "ends": {str(a): v for a, v in sorted(b.ends.items())}}

    return {"version": VERSION, "accounts": {account: one(b) for account, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books), indent=1)


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one. ``newer``: ``theirs`` is the newer file and wins where both say something."""
    a, b = books_from(theirs), books_from(ours)
    if not newer:
        a, b = b, a
    out = dict(b)
    for account, book in a.items():
        old = b.get(account) or Book()
        out[account] = Book(book.country or old.country, {**old.wishes, **book.wishes},
                            {**(old.known if old.country == book.country else {}), **book.known}, {**old.told, **book.told}, {**old.ends, **book.ends})
    return books_to(out)


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp else ""
