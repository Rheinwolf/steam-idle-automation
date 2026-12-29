"""The DLCs of the own games (v3.4.9) – rules only, no window and no thread in here.

Steam names the DLCs of up to 200 games in one answer, and what up to 200 of them cost in another. Neither needs a key or a login. Which
of them belong to the account is on this PC already: Steam keeps a list of the licences, and the web login, if there is one, adds its own.
Nothing is ever bought in here; a DLC only leads to its store page.

Two answers are kept apart all the way through: "not on the account" and "nobody knows". Without a list of licences every DLC would look
missing, so the lists say that instead of pretending.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import catalog, price_target, safe_store
from .free_dlc import fetch_lists
from .gone_games import CHANGED, LIMIT, NET, NO_PAGE, ShopError, _whole

FILE = "addons.json"
VERSION = 1
NEWS_KEPT = 300
KEEP = 90 * 86400.0                                 # so long a game stays known that is not in the library any more
PAID, FREE, SOON, OFF = STATES = ("paid", "free", "soon", "off")        # a price; free of charge; announced; cannot be bought (any more)
ARRIVED, OUT = "new", "out"                                             # a DLC nobody had heard of; an announced one can be had now
NONE, SALE, NEW, BOTH = TELL = ("none", "sale", "new", "both")
CUT, PRICE, NAME, GAME, NEWEST = ORDERS = ("cut", "price", "name", "game", "newest")
NEAR, COST, HOURS = "near", "cost", "hours"
GAME_ORDERS = (NEAR, COST, NAME, HOURS)
SOUNDTRACK = 11                     # Steam's number of the type
OWNED_DAYS, OFF_DAYS = 30, 7        # what is on the account, or not for sale, is asked about more rarely
OLD_MOST = 500                      # a list was never longer than that before v3.5.1
CROWD = 10                          # so many games with DLCs before, and none has any now: that is a hiccup

SWITCHES = {"addon_on": True, "addon_music": True, "addon_soon": False, "addon_off": False, "addon_family": False, "addon_desktop": True, "addon_phone": True}
CHOICES = {"addon_tell": (TELL, NONE), "addon_order": (ORDERS, CUT), "addon_games_order": (GAME_ORDERS, NEAR)}
# key: (default, least, most)
LIMITS = {"addon_hours": (24, 6, 336), "addon_days": (7, 1, 90), "addon_cut": (50, 1, 100), "addon_played": (0, 0, 10_000), "addon_batch": (200, 20, 200)}
NUMBERS = {"addon_max": (0.0, 0.0, 1000.0), "addon_pause": (2.0, 0.5, 30.0)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``addon_*`` settings, checked. ``source`` = Settings or a map."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (allowed, choice) in CHOICES.items():
        value = get(key, choice)
        out[key] = value if isinstance(value, str) and value in allowed else choice
    for limits, whole in ((LIMITS, True), (NUMBERS, False)):
        for key, (standard, low, high) in limits.items():       # type: ignore[attr-defined]
            try:
                number = float(get(key, standard))
                out[key] = max(low, min(high, int(number) if whole else round(number, 2))) if number == number else standard     # not NaN
            except (TypeError, ValueError, OverflowError):
                out[key] = standard
    skip = get("addon_skip", [])
    out["addon_skip"] = sorted({a for a in skip if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(skip, (list, tuple, set, frozenset)) else []
    return out


# -- what Steam says -----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Offer:
    """One DLC as the shop shows it, prices in cents."""
    state: str
    kind: int = -1              # Steam's number of the type, -1 = it does not say
    name: str = ""
    price: int = 0
    full: int = 0               # without the discount
    cut: int = 0                # percent
    ends: float = 0.0           # when the discount ends, 0 = Steam does not say
    released: float = 0.0
    currency: str = ""


def _name(raw: Any) -> str:
    return " ".join(str(raw or "").split())[:160]


def offer(item: Mapping[str, Any], country: str = "") -> Optional[Offer]:
    """``None`` = Steam says nothing about it, which is not the same as "cannot be bought"."""
    success, name = _whole(item.get("success")), _name(item.get("name"))
    if success in NO_PAGE or success == 1 and item.get("visible") is False:
        return Offer(OFF, -1, name)
    if success != 1:
        return None
    release = item.get("release") if isinstance(item.get("release"), Mapping) else {}
    best = item.get("best_purchase_option") if isinstance(item.get("best_purchase_option"), Mapping) else {}
    kind, released = _whole(item.get("type"), -1) if "type" in item else -1, float(_whole(release.get("steam_release_date")))
    if release.get("is_coming_soon") is True:               # also when it can be ordered in advance: nobody can play it yet
        return Offer(SOON, kind, name, released=released)
    if "final_price_in_cents" in best:
        price = _whole(best["final_price_in_cents"])
        full = max(price, _whole(best.get("original_price_in_cents")))
        cut = min(100, _whole(best.get("discount_pct"))) if full > price else 0
        if price or cut:
            sales = best.get("active_discounts")
            ends = [_whole(s.get("discount_end_date")) for s in sales if isinstance(s, Mapping)] if isinstance(sales, list) and cut else []
            text = str(best.get("formatted_final_price") or "")
            return Offer(PAID, kind, name, price, full, cut, float(min((e for e in ends if e), default=0)), released, price_target.currency_of(text, country) if text else "")
        return Offer(FREE, kind, name, released=released)
    return Offer(FREE if item.get("is_free") is True else OFF, kind, name, released=released)


def ask_lists(appids: Iterable[int], country: str, opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, list[int]]:
    """Game -> its DLCs. Raises :class:`ShopError`."""
    try:
        return fetch_lists(list(appids), country, opener=opener)
    except urllib.error.HTTPError as exc:
        raise ShopError(LIMIT if exc.code == 429 else NET) from None
    except OSError:
        raise ShopError(NET) from None
    except (ValueError, TypeError):
        raise ShopError(CHANGED) from None


def ask_offers(appids: Iterable[int], country: str, language: str = "english", opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, Offer]:
    """What these DLCs cost in ``country``. Raises :class:`ShopError`."""
    ids = list(appids)
    ask = {"ids": [{"appid": a} for a in ids], "context": {"language": language, "country_code": country}, "data_request": {"include_release": True}}
    url = catalog.STORE_ITEMS_URL + "?" + urllib.parse.urlencode({"input_json": json.dumps(ask, separators=(",", ":"))})
    try:
        data = catalog._get_json(url, opener, timeout=60)
    except catalog.CatalogError as exc:
        raise ShopError(LIMIT if "429" in str(exc) else NET) from None
    rows = (data.get("response") or {}).get("store_items") if isinstance(data, Mapping) and isinstance(data.get("response"), Mapping) else None
    out: dict[int, Offer] = {}
    known = 0
    for row in rows if isinstance(rows, list) else ():
        if isinstance(row, Mapping):
            appid = _whole(row.get("appid")) or _whole(row.get("id"))
            found = offer(row, country)
            known += appid in ids
            if appid in ids and found is not None:
                out[appid] = found
    if ids and not out and (not known or len(ids) >= CROWD):    # a few DLCs the shop has no word about are no reason to give up
        raise ShopError(CHANGED)
    return out


# -- what is remembered --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Fact(Offer):
    """What is known about one DLC."""
    state: str = OFF
    at: float = 0.0             # asked last, 0 = never in this country
    told: int = -1              # the price in cents that counts as told, -1 = none


@dataclass(frozen=True)
class News:
    appid: int
    base: int
    kind: str                   # new or out
    at: float


@dataclass
class Book:
    """The DLCs as one account sees them."""
    at: float = 0.0             # the last look that got to its end
    country: str = ""
    currency: str = ""
    lists: dict[int, tuple[float, tuple[int, ...]]] = field(default_factory=dict)       # game: asked when, its DLCs
    facts: dict[int, Fact] = field(default_factory=dict)
    news: list[News] = field(default_factory=list)
    owned: Optional[frozenset[int]] = None      # DLCs on the account, None = nobody knows

    def move(self, country: str) -> None:
        """Another country has other prices: everything is asked again, and what is cheap there is no news either."""
        if country != self.country:
            self.country, self.currency, self.at = country, "", 0.0
            self.facts = {a: replace(f, at=0.0, told=-1) for a, f in self.facts.items()}

    def know(self, owned: Optional[Collection[int]]) -> None:
        """What belongs to the account. Only DLCs are kept; an unknown answer never wipes a known one."""
        if owned is not None:
            self.owned = frozenset(a for _at, dlcs in self.lists.values() for a in dlcs if a in owned)

    def lists_due(self, games: Iterable[int], days: float, now: float, every: bool = False) -> list[int]:
        out = [((self.lists[g][0] if g in self.lists else 0.0), g) for g in games
               if every or g not in self.lists or not 0 <= now - self.lists[g][0] < days * 86_400]
        return [g for _at, g in sorted(out)]

    def learn_lists(self, asked: Iterable[int], found: Mapping[int, Iterable[int]], now: float) -> list[News]:
        """A game Steam does not name has none. A list only grows: whether a DLC can still be bought is up to the question about its price."""
        fresh = []
        for game in asked:
            known, got = self.lists.get(game), list(dict.fromkeys(a for a in found.get(game, ()) if a != game))
            old = known[1] if known is not None else ()
            if known is not None and len(old) != OLD_MOST:      # the first list of a game is no news, nor is what was cut off before v3.5.1
                fresh += [News(a, game, ARRIVED, now) for a in got if a not in old]
            self.lists[game] = (now, tuple(dict.fromkeys([*old, *got])))
        self._add(fresh)
        return fresh

    def _add(self, fresh: list[News]) -> None:
        self.news = sorted([*fresh, *self.news], key=lambda n: -n.at)[:NEWS_KEPT]

    def due(self, games: Collection[int], hours: float, now: float, every: bool = False) -> list[int]:
        """DLCs to ask about, the oldest answer first, so a stopped look goes on there."""
        out: dict[int, float] = {}
        for game in games:
            for a in self.lists.get(game, (0.0, ()))[1]:
                f, mine = self.facts.get(a), self.owned is not None and a in self.owned
                if f is None or not f.at:
                    out[a] = 0.0
                    continue
                keep = OWNED_DAYS * 86_400 if mine else OFF_DAYS * 86_400 if f.state == OFF else hours * 3600
                over = not mine and f.cut and f.at < f.ends <= now      # the sale it was asked in is over
                if every and not mine or over or not 0 <= now - f.at < keep:
                    out[a] = f.at
        return sorted(out, key=lambda a: (out[a], a))

    def base(self, dlc: int) -> int:
        return next((g for g, (_at, dlcs) in self.lists.items() if dlc in dlcs), 0)

    def learn(self, found: Mapping[int, Offer], now: float) -> list[News]:
        """New prices. Returns the announced ones that can be had now."""
        fresh = []
        for appid, x in found.items():
            f = self.facts.get(appid)
            self.currency = x.currency or self.currency
            if f is not None and f.at and f.state == SOON and x.state in (PAID, FREE) and (base := self.base(appid)):
                fresh.append(News(appid, base, OUT, now))
            over = f is not None and 0 < f.ends <= now
            told = f.told if f is not None and x.cut and not over else -1           # the next sale may be told again
            self.facts[appid] = Fact(x.state, x.kind if x.kind >= 0 else f.kind if f else -1, x.name or (f.name if f else ""), x.price, x.full, x.cut, x.ends,
                                     x.released or (f.released if f else 0.0), x.currency, now, told)
        self._add(fresh)
        return fresh

    def tidy(self, games: Collection[int], now: float) -> None:
        """Games that left the library go, and their DLCs with them, but not at once: Steam now and then only names a part of the library,
        and which offers were told already must not be forgotten."""
        self.lists = {g: x for g, x in self.lists.items() if g in games or x[0] > now - KEEP}
        left = {a for _at, dlcs in self.lists.values() for a in dlcs}
        self.facts = {a: f for a, f in self.facts.items() if a in left}
        self.news = [n for n in self.news if n.appid in left and n.base in self.lists]


def hiccup(book: Book, asked: Collection[int], found: Mapping[int, Iterable[int]]) -> bool:
    """Not one of many games has a DLC any more: the shop has a bad day."""
    return sum(bool(book.lists.get(g, (0.0, ()))[1]) for g in asked) >= CROWD and not any(found.get(g) for g in asked)


# -- what is shown -------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One DLC that is not on the account."""
    appid: int
    name: str
    base: int
    game: str
    state: str
    price: int = 0
    full: int = 0
    cut: int = 0
    ends: float = 0.0
    released: float = 0.0
    music: bool = False


@dataclass(frozen=True)
class GameRow:
    """One game and how much of it is on the account."""
    appid: int
    name: str
    have: int                   # DLCs on the account …
    all: int                    # … of so many that count
    left: int                   # missing ones that can be had
    cost: int                   # what those cost today, in cents
    full: int                   # … and without the discounts
    minutes: int = 0

    @property
    def percent(self) -> int:
        """Rounded down, so 100 means all of them."""
        return 100 * self.have // self.all if self.all else 100


@dataclass(frozen=True)
class Shelf:
    rows: tuple[Row, ...] = ()
    games: tuple[GameRow, ...] = ()
    news: tuple[tuple[News, Row], ...] = ()
    known: bool = True          # it is known what is on the account
    asked: int = 0              # games with an answer
    currency: str = ""

    @property
    def sale(self) -> tuple[Row, ...]:
        return tuple(r for r in self.rows if r.cut)

    @property
    def free(self) -> tuple[Row, ...]:
        return tuple(r for r in self.rows if r.state != SOON and r.state != OFF and not r.price)

    @property
    def cost(self) -> int:
        return sum(r.price for r in self._priced())

    @property
    def full(self) -> int:
        return sum(r.full for r in self._priced())

    def _priced(self) -> Iterable[Row]:
        """A DLC two games share is paid once."""
        return {r.appid: r for r in self.rows if r.state == PAID}.values()


def bare(name: str, game: str) -> str:
    """The name without the one of its game in front: that stands next to it already."""
    rest = name[len(game):] if game and name.casefold().startswith(game.casefold()) else ""
    short = re.sub(r"^[\s:–—\-|]+", "", rest) if not rest[:1].isalnum() else ""             # "Rust" is not in front of "Rustic Pack"
    return short if len(short) > 2 else name


def shelf(book: Book, o: Mapping[str, Any], names: Mapping[int, str], minutes: Mapping[int, int], now: float, gone: Collection[int] = ()) -> Shelf:
    """``names`` and ``minutes``: the library, ``gone``: hidden games."""
    left_out = {*gone, *o["addon_skip"]}
    owned = book.owned or frozenset()
    rows: list[Row] = []
    games: list[GameRow] = []
    seen: dict[tuple[int, int], Row] = {}
    asked = 0
    for base, (_at, dlcs) in book.lists.items():
        if base not in names or base in left_out or minutes.get(base, 0) < o["addon_played"] * 60:
            continue
        asked += 1
        have = every = 0
        mine = []
        for a in dlcs:
            f = book.facts.get(a)
            if a in left_out or f is None or not f.at or f.kind == SOUNDTRACK and not o["addon_music"]:
                continue
            if a in owned:
                have, every = have + 1, every + 1
                continue
            if f.state == SOON and not o["addon_soon"] or f.state == OFF and not o["addon_off"]:
                continue
            over = f.cut > 0 and 0 < f.ends <= now              # the sale is over, and nobody has asked since
            row = Row(a, bare(f.name, names[base]) or f"App {a}", base, names[base], f.state, f.full if over else f.price, f.full, 0 if over else f.cut,
                      0.0 if over else f.ends, f.released, f.kind == SOUNDTRACK)
            seen[a, base] = row
            mine.append(row)
        rows += mine
        can = [r for r in mine if r.state in (PAID, FREE)]
        every += len(can)
        if every:
            games.append(GameRow(base, names[base], have, every, len(can), sum(r.price for r in can), sum(r.full for r in can), minutes.get(base, 0)))
    title: Callable[[Any], Any] = lambda r: (r.name.casefold(), r.appid)
    late: Callable[[Row], int] = lambda r: (PAID, FREE, SOON, OFF).index(r.state) // 2         # what cannot be had comes last
    order: Callable[[Row], Any] = {CUT: lambda r: (late(r), -r.cut, r.price, title(r)), PRICE: lambda r: (late(r), r.price, title(r)), NAME: title,
                                   GAME: lambda r: (r.game.casefold(), title(r)), NEWEST: lambda r: (-r.released, title(r))}[o["addon_order"]]
    # what is complete comes last, but in the order of the names
    ahead: Callable[[GameRow], Any] = {NEAR: lambda g: (not g.left, g.left, g.cost), COST: lambda g: (not g.left, g.cost), NAME: lambda g: (), HOURS: lambda g: (not g.left, -g.minutes)}[o["addon_games_order"]]
    news: dict[tuple[int, int], tuple[News, Row]] = {}
    for n in book.news:                                         # the newest first: "out now" replaces "announced"
        if (n.appid, n.base) in seen:
            news.setdefault((n.appid, n.base), (n, seen[n.appid, n.base]))
    return Shelf(tuple(sorted(rows, key=order)), tuple(sorted(games, key=lambda g: (ahead(g), title(g)))), tuple(news.values()), book.owned is not None, asked, book.currency)


def deals(book: Book, rows: Iterable[Row], o: Mapping[str, Any]) -> list[Row]:
    """Offers that fit and were not told yet. All of them count as told afterwards, also while the messages are off, so
    turning them on does not bring everything at once."""
    out = {}
    for r in rows:
        f = book.facts.get(r.appid)
        if f is None or not r.cut or r.cut < o["addon_cut"] or o["addon_max"] and r.price > round(o["addon_max"] * 100) or 0 <= f.told <= r.price:
            continue
        out[r.appid] = r
        book.facts[r.appid] = replace(f, told=r.price)
    return sorted(out.values(), key=lambda r: (-r.cut, r.price, r.name.casefold()))


# -- the file ------------------------------------------------------------------------------------------
def _fact(raw: Any) -> Optional[Fact]:
    if not isinstance(raw, list) or len(raw) < 11 or raw[0] not in STATES:
        return None
    return Fact(raw[0], _whole(raw[1], -1), str(raw[2]), _whole(raw[3]), _whole(raw[4]), min(100, _whole(raw[5])), float(_whole(raw[6])), float(_whole(raw[7])), str(raw[8]),
                float(_whole(raw[9])), _whole(raw[10], -1))


def _news(raw: Any) -> Optional[News]:
    if not isinstance(raw, list) or len(raw) < 4 or not _whole(raw[0]) or not _whole(raw[1]) or raw[2] not in (ARRIVED, OUT):
        return None
    return News(_whole(raw[0]), _whole(raw[1]), raw[2], float(_whole(raw[3])))


def _list(raw: Any) -> Optional[tuple[float, tuple[int, ...]]]:
    if not isinstance(raw, list) or not raw:
        return None
    return float(_whole(raw[0])), tuple(a for a in raw[1:] if isinstance(a, int) and not isinstance(a, bool) and a > 0)


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, Mapping) else None
    out: dict[str, Book] = {}
    for account, b in accounts.items() if isinstance(accounts, Mapping) else ():
        if not isinstance(b, Mapping):
            continue

        def table(key: str, make: Callable[[Any], Any], b: Mapping[str, Any] = b) -> dict[int, Any]:
            got = b.get(key)
            found = {int(a): make(x) for a, x in got.items() if str(a).isdecimal()} if isinstance(got, Mapping) else {}
            return {a: x for a, x in found.items() if x is not None}

        news, owned = b.get("news"), b.get("owned")
        out[str(account)] = Book(float(_whole(b.get("at"))), str(b.get("country") or ""), str(b.get("currency") or ""), table("games", _list), table("dlcs", _fact),
                                 [n for n in map(_news, news if isinstance(news, list) else ()) if n is not None][:NEWS_KEPT],
                                 frozenset(_whole(a) for a in owned if _whole(a)) if isinstance(owned, list) else None)
    return out


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "accounts": {account: {
        "at": int(b.at), "country": b.country, "currency": b.currency,
        "games": {str(g): [int(at), *dlcs] for g, (at, dlcs) in b.lists.items()},
        "dlcs": {str(a): [f.state, f.kind, f.name, f.price, f.full, f.cut, int(f.ends), int(f.released), f.currency, int(f.at), f.told] for a, f in b.facts.items()},
        "news": [[n.appid, n.base, n.kind, int(n.at)] for n in b.news], "owned": None if b.owned is None else sorted(b.owned)} for account, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books), indent=None)


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: of every game and every DLC the side that asked last."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if second.at > first.at or second.at == first.at and newer:
            first, second = second, first
        book = Book(first.at, first.country, first.currency, dict(first.lists), dict(first.facts), list(first.news), first.owned if first.owned is not None else second.owned)
        for game, (at, dlcs) in second.lists.items():
            mine = first.lists.get(game, (0.0, ()))
            book.lists[game] = (max(at, mine[0]), tuple(dict.fromkeys([*mine[1], *dlcs])))
        for appid, f in second.facts.items():
            if second.country == first.country and (appid not in first.facts or f.at > first.facts[appid].at):          # other prices elsewhere
                book.facts[appid] = f
        # what both noticed counts once, on the day of the first
        news: dict[tuple[int, int, str], News] = {}
        for n in sorted([*first.news, *second.news], key=lambda n: -n.at):
            news[n.appid, n.base, n.kind] = n
        book.news = sorted(news.values(), key=lambda n: -n.at)[:NEWS_KEPT]
        out[account] = book
    return books_to(out)
