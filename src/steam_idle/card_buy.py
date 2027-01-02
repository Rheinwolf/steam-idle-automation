"""Missing trading cards as one parcel (v3.2.7): how many of which card are needed, what they cost, and Steam's own page for them.

A badge has five levels (a foil badge one), every level uses up one card of each kind. For a set at level L with the target
level T a card is needed ``(T - L) - owned`` times: five of a card that is missing, four of one that is there once.

The app only reads. It opens Steam's page for buying several items at once with the right numbers filled in; the person looks at
it and presses the button there. Nothing here can buy, and nothing confirms anything.

One name that does not exist breaks that page for all the others. So a card only gets on it under a name that Steam used itself
(its own link on the badge page) or that has an order book.

``Desk`` does the reading on a thread of its own and is shared by the window and the phones. What nobody clicked is read bit by
bit by its :class:`card_round.Round` (v3.9.8). Checked with ``tests/test_card_buy.py``.
"""
from __future__ import annotations

import html
import re
import threading
import time
import urllib.parse
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import cache_store, card_farming as cf, card_round, community_login, hidden_games, market as mk
from .card_round import Stopped
from .debug_log import dlog_warn

DOC_FILE = "card_buy.json"              # a document in steam_cache.db
TOP_LEVEL = {False: 5, True: 1}         # by foil
LEVELS_KEPT = 12                        # price steps of the offers; nobody needs more than five of a card
PAGE_ROWS = 200
PAGE_URL = f"{mk.HOST}/market/multibuy?appid={mk.STEAM_APP}"
FEWEST, CHEAP, PLAYED, NAME = ORDERS = ("fewest", "cheap", "played", "name")
SET, LEVEL = GOALS = ("set", "level")     # every set once more, or all levels up to ``buy_level``
SET_XP = 100                              # what one level of any card badge gives
DAY = 86400.0
TRIES = 3

DEFAULTS: dict[str, Any] = {
    "buy_goal": SET,            # v4.0.1: set = only what the next badge of a set lacks, level = everything up to buy_level
    "buy_level": 5,             # cards up to this badge level; a foil badge only has one
    "buy_foil": False,          # foil badges, too
    "buy_min_have": 1,          # only sets with so many different cards, 0 = also sets that were never started
    "buy_min_share": 0,         # … and so many percent of the set
    "buy_min_hours": 0.0,       # only games with so many hours
    "buy_max_sets": 10,         # so many sets in one go, 0 = all
    "buy_order": FEWEST,        # which sets come first
    "buy_max_card": 0.0,        # leaves out sets with a card that is dearer, 0 = never mind
    "buy_max_set": 0.0,         # … sets that cost more altogether
    "buy_budget": 0.0,          # the parcel does not cost more
    "buy_skip_drops": False,    # leaves out games that still drop cards for nothing
    "buy_skip_games": "",       # AppIDs
    "buy_again_days": 1,        # a set that was opened at Steam is not suggested again for so long, 0 = at once
    "buy_per_page": 15,         # different cards on one page of Steam
    "buy_open": True,           # opening the list reads what is too old
    "buy_pause": 3,             # seconds between two questions
    "buy_hours": 6,             # what was read counts this long
    "buy_all": True,            # v3.9.8: reads the prices of every set of the list bit by bit, also while nobody looks
    "buy_all_pause": 8,         # … with so many seconds between two questions; Steam never minded eight
    "buy_all_days": 7,          # … and again after so many days
}
RANGES = {"buy_level": (1, 5), "buy_min_have": (0, 20), "buy_min_share": (0, 100), "buy_min_hours": (0.0, 100000.0), "buy_max_sets": (0, 500),
          "buy_max_card": (0.0, 1000.0), "buy_max_set": (0.0, 10000.0), "buy_budget": (0.0, 100000.0), "buy_again_days": (0, 60),
          "buy_per_page": (1, 100), "buy_pause": (1, 60), "buy_hours": (1, 720),
          "buy_all_pause": (3, 120), "buy_all_days": (1, 90)}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``buy_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
        elif key in RANGES:
            low, high = RANGES[key]
            out[key] = max(low, min(high, mk.to_number(value, default)))
        else:
            out[key] = value
    if out["buy_order"] not in ORDERS:
        out["buy_order"] = DEFAULTS["buy_order"]
    if out["buy_goal"] not in GOALS:
        out["buy_goal"] = DEFAULTS["buy_goal"]
    out["buy_skip_games"] = ", ".join(str(n) for n in sorted(mk.app_ids(out["buy_skip_games"])))
    return out


# -- what Steam answers ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Offers:
    """What is for sale of one card: price and pieces, the cheapest first."""
    levels: tuple[tuple[int, int], ...] = ()
    currency: int = 0
    time: float = 0.0

    @property
    def pieces(self) -> int:
        return sum(n for _price, n in self.levels)

    def cost(self, count: int) -> Optional[int]:
        """So many pieces, taken from the cheapest up. If there are too few, the rest counts like the dearest one."""
        if not self.levels:
            return None
        total, left = 0, count
        for price, there in self.levels:
            take = min(left, there)
            total, left = total + take * price, left - take
        return total + left * self.levels[-1][0]


def parse_offers(data: Any, now: float) -> Optional[Offers]:
    """The selling side of an order book. ``None``: the market does not know this name."""
    book = data.get("data") if isinstance(data, dict) and data.get("success") in (1, True) else None
    if not isinstance(book, dict):
        return None
    flat = [mk.to_number(n, 0) for n in book.get("rgCompactSellOrders") or []]
    levels = sorted((p, n) for p, n in zip(flat[::2], flat[1::2]) if p > 0 and n > 0)
    lowest = mk.to_number(book.get("amtMinSellOrder"), 0)
    if lowest > 0 and not levels:
        levels = [(lowest, 1)]
    return Offers(tuple(levels[:LEVELS_KEPT]), mk.to_number(book.get("eCurrency"), 0), now)


_LEVEL_RE = re.compile(r"Level\s+(\d+)\s*,", re.I)
_LINK_RE = re.compile(r'/market/multibuy\?([^"\'\s<>]+)')


def steam_names(page: str) -> tuple[str, ...]:
    """The market names in Steam's own link "Buy remaining cards on Market"; they are certain."""
    out: dict[str, None] = {}
    for query in _LINK_RE.findall(page or ""):
        for key, value in urllib.parse.parse_qsl(html.unescape(query)):
            if key == "items[]" and value:
                out[value] = None
    return tuple(out)


@dataclass(frozen=True)
class Card:
    name: str
    owned: int = 0
    hash_name: str = ""         # as the market calls it, "" = not known yet
    gone: bool = False          # the market has none under any name


def with_names(cards: Iterable[cf.SetCard], names: Iterable[str], appid: int, foil: bool, old: Iterable[Card] = ()) -> tuple[Card, ...]:
    """The cards of a set with the market names that are certain."""
    left, known = list(names), {c.name: c.hash_name for c in old if c.hash_name}
    out = []
    for c in cards:
        found = next((n for n in mk.card_hash_names(appid, c.name, foil) if n in left), "")
        if found:
            left.remove(found)
        out.append(Card(c.name, c.owned, found or known.get(c.name, "")))
    # Steam wrote one of them in another way than usual: if only one card is left for it, that is the one
    rest = [i for i, c in enumerate(out) if not c.owned and not c.hash_name]
    if len(left) == 1 == len(rest):
        out[rest[0]] = replace(out[rest[0]], hash_name=left[0])
    return tuple(out)


# -- what was read -----------------------------------------------------------------------------------
@dataclass(frozen=True)
class CardSet:
    cards: tuple[Card, ...] = ()
    level: int = 0              # of the badge when it was read
    time: float = 0.0


class Book:
    """Badges, sets and offers of one account, in the cache database."""

    def __init__(self, path: Path, steam_id: str) -> None:
        self.path, self.steam_id = path, str(steam_id)
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {})
        if not isinstance(raw, dict) or raw.get("steam_id") != self.steam_id:       # somebody else's cards
            raw = {}

        def part(name: str) -> dict:
            return raw[name] if isinstance(raw.get(name), dict) else {}
        self.badges_time = float(mk.to_number(raw.get("badges_time"), 0.0))
        self.badges: dict[str, mk.Badge] = {}
        self.names = {int(k): str(v) for k, v in part("names").items() if str(k).isdigit()}
        self.sets: dict[str, CardSet] = {}
        self.offers: dict[str, Offers] = {}
        self.opened = {str(k): float(mk.to_number(v, 0.0)) for k, v in part("opened").items()}
        for row in part("badges").values():
            try:
                badge = mk.Badge(**row)
            except TypeError:
                continue
            self.badges[badge.key] = badge
        if not self.badges:         # v3.7.5: "none at all" was mostly a page that could not be read, so Steam is asked again
            self.badges_time = 0.0
        for key, row in part("sets").items():
            try:
                self.sets[key] = CardSet(tuple(Card(str(n), int(have), str(h), bool(gone)) for n, have, h, gone in row["cards"]),
                                         int(row["level"]), float(row["time"]))
            except (TypeError, ValueError, KeyError):
                continue
        for name, row in part("offers").items():
            try:
                self.offers[name] = Offers(tuple((int(p), int(n)) for p, n in row["levels"]), int(row["currency"]), float(row["time"]))
            except (TypeError, ValueError, KeyError):
                continue

    def look_again(self) -> None:
        """The cache overview emptied it: what was in memory does not come back."""
        if self._seen != cache_store.generation(self.path):
            self._read()

    def save(self) -> None:
        cache_store.save(self.path, {
            "steam_id": self.steam_id, "badges_time": self.badges_time, "opened": dict(self.opened),
            "names": {str(k): v for k, v in dict(self.names).items()},
            "badges": {k: dict(b.__dict__) for k, b in dict(self.badges).items()},
            "sets": {k: {"level": s.level, "time": s.time, "cards": [[c.name, c.owned, c.hash_name, c.gone] for c in s.cards]}
                     for k, s in dict(self.sets).items()},
            "offers": {n: {"levels": [list(x) for x in o.levels], "currency": o.currency, "time": o.time} for n, o in dict(self.offers).items()}})


# -- what is needed ----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Need:
    card: Card
    count: int                  # pieces to buy, 0 = enough of them
    offers: Optional[Offers] = None     # None = not asked for yet

    @property
    def cost(self) -> Optional[int]:
        return 0 if not self.count else None if self.offers is None else self.offers.cost(self.count)

    @property
    def on_sale(self) -> bool:
        return bool(self.count and self.card.hash_name and self.offers is not None and self.offers.levels)


@dataclass(frozen=True)
class Row:
    """One set of the list."""
    badge: mk.Badge
    target: int
    hours: Optional[float] = None       # None = not in the library
    needs: tuple[Need, ...] = ()
    opened: float = 0.0
    read: bool = False                  # its cards are known

    @property
    def key(self) -> str:
        return self.badge.key

    @property
    def appid(self) -> int:
        return self.badge.appid

    @property
    def pieces(self) -> Optional[int]:
        return sum(n.count for n in self.needs) if self.read else None

    @property
    def ready(self) -> bool:
        """Every card was asked for."""
        return self.read and all(not n.count or n.card.gone or n.offers is not None for n in self.needs)

    @property
    def cost(self) -> Optional[int]:
        """What is on sale of it; ``None`` until all prices are known."""
        return sum(n.cost or 0 for n in self.needs) if self.ready else None

    @property
    def dearest(self) -> int:
        return max((n.offers.levels[0][0] for n in self.needs if n.on_sale and n.offers is not None), default=0)

    @property
    def nowhere(self) -> int:
        """Different cards that nobody sells right now."""
        return sum(bool(n.count) and not n.on_sale for n in self.needs) if self.ready else 0

    @property
    def xp(self) -> int:
        """What the badges up to the target give."""
        return SET_XP * max(0, self.target - self.badge.level)

    @property
    def basket(self) -> tuple[Need, ...]:
        return tuple(n for n in self.needs if n.on_sale)


def totals(rows: Iterable[Row]) -> tuple[int, Optional[int], Optional[int]]:
    """Sets, pieces on sale and what they cost; ``None`` while something of it is not known."""
    all_rows = list(rows)
    if not all(r.ready for r in all_rows):
        return len(all_rows), None, None
    return len(all_rows), sum(n.count for r in all_rows for n in r.basket), sum(r.cost or 0 for r in all_rows)


def needed(owned: int, level: int, target: int) -> int:
    return max(0, target - level - owned)


def left_out(badge: mk.Badge, hours: Optional[float], opts: Mapping[str, Any], gone: Collection[int] = ()) -> str:
    """Why a set is not in the list, "" = it is."""
    if badge.level >= min(opts["buy_level"], TOP_LEVEL[badge.foil]):
        return "level"
    if badge.foil and not opts["buy_foil"]:
        return "foil"
    if badge.appid in gone:
        return "hidden"
    if badge.appid in mk.app_ids(opts["buy_skip_games"]):
        return "skipped"
    # Steam does not count the cards of a complete set, it only shows the button
    if not badge.ready and (badge.have < opts["buy_min_have"] or badge.have * 100 < badge.total * opts["buy_min_share"]):
        return "cards"
    if (hours or 0.0) < opts["buy_min_hours"]:
        return "hours"
    return "drops" if badge.drops and opts["buy_skip_drops"] else ""


def too_dear(row: Row, opts: Mapping[str, Any]) -> bool:
    """Only known once the prices are there."""
    if row.cost is None:
        return False
    return bool(opts["buy_max_card"] and row.dearest > round(opts["buy_max_card"] * 100)
                or opts["buy_max_set"] and row.cost > round(opts["buy_max_set"] * 100))


def in_order(rows: Iterable[Row], order: str) -> list[Row]:
    first: dict[str, Callable[[Row], Any]] = {
        FEWEST: lambda r: (0 if r.badge.ready else r.badge.missing, r.cost is None, r.cost or 0),
        CHEAP: lambda r: (r.cost is None, r.cost or 0, r.badge.missing), PLAYED: lambda r: -(r.hours or 0.0), NAME: lambda _r: 0}
    return sorted(rows, key=lambda r: (first[order](r), r.badge.name.casefold(), r.badge.foil))


def suggested(rows: Iterable[Row], opts: Mapping[str, Any], now: float) -> list[Row]:
    """The sets one click takes: in the chosen order, up to the number and the budget."""
    out: list[Row] = []
    left = round(opts["buy_budget"] * 100)
    for r in rows:
        if opts["buy_max_sets"] and len(out) >= opts["buy_max_sets"]:
            break
        if r.opened and 0 <= now - r.opened < opts["buy_again_days"] * DAY or r.ready and not r.basket:
            continue
        if opts["buy_budget"] and r.cost is not None:
            if r.cost > left:
                continue
            left -= r.cost
        out.append(r)
    return out


# -- Steam's page ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Page:
    """One page of Steam: the person buys what is on it with one click there."""
    items: tuple[tuple[str, int], ...]
    keys: tuple[str, ...]       # the sets it belongs to
    cost: int = 0

    @property
    def pieces(self) -> int:
        return sum(n for _name, n in self.items)

    @property
    def url(self) -> str:
        return PAGE_URL + "".join(f"&items%5B%5D={urllib.parse.quote(name, safe='')}&qty%5B%5D={count}" for name, count in self.items)


def pages(rows: Iterable[Row], per_page: int) -> list[Page]:
    """The cards of these sets on as few pages as possible. A set is only cut when it does not fit on one page."""
    out: list[tuple[list[Need], list[str]]] = []
    for row in rows:
        todo = list(row.basket)
        if todo and out and len(out[-1][0]) + len(todo) <= per_page:
            out[-1][0].extend(todo)
            out[-1][1].append(row.key)
            continue
        for start in range(0, len(todo), per_page):
            out.append((todo[start:start + per_page], [row.key]))
    return [Page(tuple((n.card.hash_name, n.count) for n in needs), tuple(keys), sum(n.cost or 0 for n in needs)) for needs, keys in out]


# -- reading -----------------------------------------------------------------------------------------
class Client(mk.MarketClient):
    """Only questions; what the market client can change is not used here."""

    def set_page(self, badge: mk.Badge) -> tuple[list[cf.SetCard], tuple[str, ...], int]:
        """The cards, the market names Steam gives itself and the level the badge has now."""
        query = {"l": "english", **({"border": 1} if badge.foil else {})}
        page, url = self._send(f"/profiles/{self.steamid}/gamecards/{badge.appid}/", query)
        if cf.looks_logged_out(page, url):
            raise mk.MarketError("login")
        level = _LEVEL_RE.search(page)
        return cf.parse_card_set(page), steam_names(page), int(level[1]) if level else badge.level

    def offers(self, hash_name: str) -> Optional[Offers]:
        return parse_offers(self._ask("/market/orderbook", "Load", mk.STEAM_APP, hash_name), time.time())


def client_for(settings: Any) -> Optional[Client]:
    """The web login the app already has, ``None`` without one."""
    session = cf.CommunitySession(settings.free_sessionid, settings.free_steam_login_secure)
    steamid = cf.steamid_from_login_secure(settings.free_steam_login_secure)
    return Client(session, steamid) if session.is_configured and steamid is not None else None


LOAD, PRICES = "load", "prices"


class Desk:
    """The list of one account and the thread that reads it. Every method may be called from any thread."""

    def __init__(self, path: Path, client: Any, settings: Callable[[], Any], live: Callable[[], Iterable[Any]] = tuple,
                 clock: Callable[[], float] = time.time) -> None:
        self.client, self._settings, self._live, self._clock = client, settings, live, clock
        self.me = str(client.steamid)
        self.book = Book(path, self.me)
        self._rules = mk.Cleaned(options_from, DEFAULTS)
        self.changed: Callable[[], Any] = lambda: None
        self.job = ""               # load | prices while it runs
        self.done = self.total = 0
        self.wait = 0               # minutes Steam wants to be left alone
        self.error = ""             # login | limit | offline | refused | unknown
        self._halt = threading.Event()
        self._lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None
        self.round = card_round.Round(self)

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self._settings())

    @property
    def running(self) -> bool:
        return bool(self.job)

    def young(self, when: float) -> bool:
        return 0 <= self._clock() - when < self.options["buy_hours"] * 3600

    @property
    def fresh(self) -> bool:
        self.book.look_again()
        return self.young(self.book.badges_time)

    # -- the list
    def every(self, goal: str = "") -> list[Row]:
        """All badges with what is needed for them, without looking at the filters. ``goal``: one of GOALS, "" = as the options say."""
        self.book.look_again()
        opts = self.options
        goal, hours = goal or opts["buy_goal"], {g.appid: g.playtime_minutes / 60 for g in self._live()}
        return [Row(badge, self._target(badge, goal), hours.get(badge.appid), (), self.book.opened.get(badge.key, 0.0), True)
                if goal == SET and badge.ready              # Steam says itself that nothing is missing
                else self._make_row(badge, self._target(badge, goal), hours.get(badge.appid)) for badge in list(self.book.badges.values())]

    def _target(self, badge: mk.Badge, goal: str) -> int:
        top = min(self.options["buy_level"], TOP_LEVEL[badge.foil])
        return min(top, badge.level + 1) if goal == SET else top

    def _make_row(self, badge: mk.Badge, level: int, hours: Optional[float]) -> Row:
        book, target = self.book, min(level, TOP_LEVEL[badge.foil])
        found = book.sets.get(badge.key)
        # a set of another level was read before the badge was made
        read = found is not None and found.level == badge.level
        cards = found.cards if found is not None and read else ()
        needs = tuple(Need(c, n, book.offers.get(c.hash_name) if n and c.hash_name else None)
                      for c in cards for n in (needed(c.owned, badge.level, target),))
        return Row(badge, target, hours, needs, book.opened.get(badge.key, 0.0), read)

    def row(self, key: str, level: int) -> Optional[Row]:
        """v3.6.4: one badge up to a level of its own, whatever the filters say. The browser asks for it."""
        self.book.look_again()
        badge = self.book.badges.get(key)
        return None if badge is None else self._make_row(badge, level, None)

    def rows(self, place: str = hidden_games.TOOLS, goal: str = "", order: str = "") -> list[Row]:
        """The list as the options want it, or a phone that looks at it in another way."""
        opts, gone = self.options, hidden_games.gone(self._settings(), place)
        return in_order((r for r in self.every(goal) if not left_out(r.badge, r.hours, opts, gone) and not too_dear(r, opts)
                         and r.pieces != 0), order or opts["buy_order"])

    def gain(self, rows: Iterable[Row], place: str = hidden_games.TOOLS, goal: str = "") -> dict[str, int]:
        """v4.0.1: what all sets of the list bring together, which ones are complete already, and the cards that still drop for nothing."""
        opts, gone = self.options, hidden_games.gone(self._settings(), place)
        listed, every = list(rows), self.every(goal)
        keys = {r.key for r in listed}
        made = [r for r in every if not left_out(r.badge, r.hours, opts, gone) and (r.badge.ready or r.needs and r.pieces == 0)]
        more = [r for r in made if r.key not in keys]
        drops = [r.badge for r in every if r.badge.drops and not r.badge.foil and r.badge.appid not in gone]
        full = [b for b in drops if not b.ready and b.total and b.level < TOP_LEVEL[False] and b.missing <= b.drops]
        return {"sets": len(listed) + len(more), "xp": sum(r.xp for r in listed) + sum(SET_XP if r.pieces else r.xp for r in more),
                "cost": sum(r.cost or 0 for r in listed), "open": sum(not r.ready for r in listed), "short": sum(r.nowhere > 0 for r in listed),
                "made": len(made), "made_xp": SET_XP * len(made),
                "cards": sum(b.drops for b in drops), "games": len(drops), "full": len(full), "full_xp": SET_XP * len(full)}

    def wanted(self) -> list[Row]:
        """Every set the round reads: the list of the window or of the phones, and also what was too dear the last time.
        Always up to ``buy_level``, so that both goals have their prices."""
        opts, s = self.options, self._settings()
        gone = hidden_games.gone(s, hidden_games.TOOLS) & hidden_games.gone(s, hidden_games.PHONE)
        return in_order((r for r in self.every(LEVEL) if not left_out(r.badge, r.hours, opts, gone) and r.pieces != 0), opts["buy_order"])

    def suggested(self, place: str = hidden_games.TOOLS, goal: str = "", order: str = "") -> list[Row]:
        return suggested(self.rows(place, goal, order), self.options, self._clock())

    def chosen(self, keys: Iterable[str], place: str = hidden_games.TOOLS, goal: str = "", order: str = "") -> list[Row]:
        wanted = set(keys)
        return [r for r in self.rows(place, goal, order) if r.key in wanted]

    def current(self, row: Row) -> bool:
        """Its numbers are young enough to buy by them."""
        found = self.book.sets.get(row.key)
        return row.ready and found is not None and self.young(found.time) and all(
            n.offers is None or self.young(n.offers.time) for n in row.needs)

    def age_from(self, row: Row) -> float:
        """When its oldest number was read, 0 = there is none. A set that was opened at Steam counts as not read at all."""
        found = self.book.sets.get(row.key)
        return min([n.offers.time for n in row.needs if n.offers is not None] + [found.time if found is not None else 0.0])

    def priced_at(self, row: Row) -> float:
        """The day next to its price, 0 = there is no price."""
        times = [n.offers.time for n in row.needs if n.offers is not None]
        return min(times) if times and row.ready else 0.0

    @property
    def currency(self) -> int:
        last = max(list(self.book.offers.values()), key=lambda o: o.time, default=None)
        return last.currency if last is not None and last.currency in mk.CURRENCIES else mk.options_from(self._settings())["market_currency"]

    def money(self, cents: Optional[int], comma: bool = False) -> str:
        return "–" if cents is None else mk.money_text(cents, self.currency, comma)

    def pages(self, rows: Iterable[Row]) -> list[Page]:
        return pages(rows, self.options["buy_per_page"])

    def note_opened(self, keys: Iterable[str]) -> None:
        """Steam's page was opened. What was read of these sets is probably no longer true, so it is read again before the next time."""
        for key in keys:
            if key in self.book.badges:
                self.book.opened[key] = self._clock()
                if key in self.book.sets:
                    self.book.sets[key] = replace(self.book.sets[key], time=0.0)
        self._save()
        self.changed()

    # -- the thread
    def load(self) -> bool:
        """Read the badges."""
        return self._begin(LOAD, lambda: self._load(self._patient, lambda: self._pause(self.options["buy_pause"])))

    def ask_prices(self, keys: Iterable[str], level: int = 0, goal: str = "") -> bool:
        """Read these sets and what their missing cards cost, up to this badge level (0 = as the goal and the options say)."""
        wanted = list(dict.fromkeys(keys))
        return bool(wanted) and self._begin(PRICES, lambda: self._ask_sets(wanted, level, goal or self.options["buy_goal"]))

    def stop(self) -> None:
        self._halt.set()
        self.round.halt()

    def rest(self) -> None:
        """The person's own stop: the round does not go on behind their back either."""
        self.stop()
        self.round.rest()

    def join(self, seconds: float = 30.0) -> None:
        thread = self._thread
        if thread is not None:
            thread.join(seconds)

    def _begin(self, job: str, work: Callable[[], None]) -> bool:
        with self._lock:
            if self.job:
                return False
            self.job, self.done, self.total, self.wait, self.error = job, 0, 0, 0, ""
            self._halt.clear()
        self.round.halt()                       # whoever clicked goes first

        def body() -> None:
            try:
                self.round.join()
                self.book.look_again()
                work()
            except Stopped:
                pass
            except mk.MarketError as exc:
                self.error = exc.code if exc.code in ("login", "limit", "offline", "refused", "changed") else "unknown"
                dlog_warn("card_buy", f"{job}: {exc.code}")
                if exc.code == "limit":
                    self.round.limited()
            except Exception as exc:  # noqa: BLE001 - a broken answer must not leave the page waiting for ever
                self.error = "unknown"
                dlog_warn("card_buy", f"{job}: {exc.__class__.__name__}")
            finally:
                self.job, self.wait = "", 0
                self.changed()

        self._thread = threading.Thread(target=body, name="card-buy", daemon=True)
        self._thread.start()
        self.changed()
        return True

    def _pause(self, seconds: float) -> None:
        if self._halt.wait(seconds) or self._halt.is_set():
            raise Stopped

    def _patient(self, ask: Callable[[], Any]) -> Any:
        """One question; again after a long wait when Steam says "too many requests"."""
        for attempt in range(1, TRIES + 1):
            self._pause(self.options["buy_pause"] if self._asked else 0)
            self._asked = True
            try:
                return ask()
            except mk.MarketError as exc:
                if exc.code == "login":         # Steam ended this login: the next try fetches a new one
                    community_login.drop()
                if exc.code != "limit" or attempt == TRIES:
                    raise
            self.wait = mk.options_from(self._settings())["market_backoff_minutes"] * attempt
            self.changed()
            self._pause(self.wait * 60)
            self.wait = 0
        raise AssertionError

    _asked = False

    def _save(self) -> None:
        try:
            self.book.save()
        except OSError as exc:                  # a full disk must not hide what Steam said
            dlog_warn("card_buy", f"not kept: {exc.__class__.__name__}")

    def _load(self, ask: Callable[[Callable[[], Any]], Any], pause: Callable[[], None]) -> None:
        self._asked = False
        found = ask(lambda: self.client.badges(pause=pause))
        book = self.book
        for b in found:
            old = book.badges.get(b.key)
            if old is not None and (old.have, old.level) != (b.have, b.level) and b.key in book.sets:
                book.sets[b.key] = replace(book.sets[b.key], time=0.0)      # there are other cards now
        book.badges = {b.key: b for b in found}
        book.badges_time = self._clock()
        book.names = dict(getattr(self.client, "badge_names", {}))
        book.sets = {k: s for k, s in book.sets.items() if k in book.badges}
        self._save()

    def _ask_sets(self, keys: list[str], level_wanted: int = 0, goal: str = LEVEL) -> None:
        self._asked = False
        if not self.fresh:
            self.job = LOAD
            self._load(self._patient, lambda: self._pause(self.options["buy_pause"]))
            self.job = PRICES
        book = self.book
        keys = [k for k in keys if k in book.badges]
        self.total = len(keys)
        self.changed()
        for key in keys:
            self._read_set(key, level_wanted, self.young, self._patient, self._save, goal)
            self.done += 1
            self.changed()

    def _read_set(self, key: str, level_wanted: int, young: Callable[[float], bool], ask: Callable[[Callable[[], Any]], Any],
                  keep: Callable[[], None], goal: str = LEVEL) -> None:
        """One set and the offers of its missing cards; what is ``young`` is not asked for again."""
        book = self.book
        badge, found = book.badges[key], book.sets.get(key)
        if found is None or not young(found.time) or found.level != badge.level:
            cards, names, level = ask(lambda: self.client.set_page(badge))
            if level != badge.level:            # made since the badges were read
                badge = book.badges[key] = replace(badge, level=level)
            found = CardSet(with_names(cards, names, badge.appid, badge.foil, found.cards if found is not None else ()),
                            badge.level, self._clock())
        target = min(level_wanted, TOP_LEVEL[badge.foil]) if level_wanted else self._target(badge, goal)
        cards_now = list(found.cards)
        try:
            for i, card in enumerate(cards_now):
                if needed(card.owned, badge.level, target):
                    cards_now[i] = self._ask_card(badge, card, young, ask)
        finally:                                # also half a set is worth keeping
            book.sets[key] = replace(found, cards=tuple(cards_now))
            keep()

    def _ask_card(self, badge: mk.Badge, card: Card, young: Callable[[float], bool], ask: Callable[[Callable[[], Any]], Any]) -> Card:
        """What it costs. Its name on the market is found out on the way."""
        old = self.book.offers.get(card.hash_name) if card.hash_name else None
        if old is not None and young(old.time):
            return card
        for name in dict.fromkeys(n for n in (card.hash_name, *mk.card_hash_names(badge.appid, card.name, badge.foil)) if n):
            offers = ask(lambda n=name: self.client.offers(n))      # type: ignore[misc]
            if offers is not None:
                self.book.offers[name] = replace(offers, time=self._clock())
                return replace(card, hash_name=name, gone=False)
        return replace(card, hash_name="", gone=True)

    # -- the phones
    def answer(self, ask: Mapping[str, str]) -> dict[str, Any]:
        """``GET /api/v1/buy``: the list, or with ``key`` the cards of one set. ``goal`` and ``order`` change only what this phone sees."""
        if ask.get("open") == "1" and self.options["buy_open"] and not self.running and not self.fresh:
            self.load()
        opts, (goal, order) = self.options, _view(ask)
        rows = self.rows(hidden_games.PHONE, goal, order)
        take = {r.key for r in suggested(rows, opts, self._clock())}
        out: dict[str, Any] = {
            "ok": True, "login": True, "job": self.job, "done": self.done, "total": self.total, "wait": self.wait, "error": self.error,
            "at": int(self.book.badges_time), "now": int(self._clock()), "currency": mk.CURRENCIES[self.currency],
            "level": opts["buy_level"], "goal": goal or opts["buy_goal"], "order": order or opts["buy_order"], "sets": len(rows), "library": any(True for _g in self._live()),
            "suggest": self._sum(r for r in rows if r.key in take), "round": self.round.info(rows)}
        if ask.get("key"):
            row = next((r for r in rows if r.key == ask["key"]), None)
            return {**out, "set": None if row is None else self._row(row, take), "cards": [] if row is None else [
                {"name": n.card.name, "owned": n.card.owned, "need": n.count, "cost": n.cost if n.on_sale else None,
                 "gone": bool(n.count) and row.ready and not n.on_sale} for n in row.needs]}
        out["gain"] = self.gain(rows, hidden_games.PHONE, goal)
        words = ask.get("q", "").strip().casefold()
        rows = [r for r in rows if words in r.badge.name.casefold()]
        offset, limit = max(0, mk.to_number(ask.get("offset"), 0)), min(PAGE_ROWS, max(1, mk.to_number(ask.get("limit"), 50)))
        return {**out, "rows": len(rows), "offset": offset, "items": [self._row(r, take) for r in rows[offset:offset + limit]]}

    @staticmethod
    def _sum(rows: Iterable[Row]) -> dict[str, Any]:
        n, pieces, cost = totals(rows)
        return {"sets": n, "pieces": pieces, "cost": cost}

    def _row(self, r: Row, take: Collection[str]) -> dict[str, Any]:
        b = r.badge
        return {"key": r.key, "appid": b.appid, "name": b.name, "foil": b.foil, "level": b.level, "target": r.target, "have": b.have, "total": b.total,
                "drops": b.drops, "hours": None if r.hours is None else round(r.hours, 1), "need": r.pieces, "cost": r.cost, "nowhere": r.nowhere,
                "xp": r.xp,
                "current": self.current(r), "opened": int(r.opened), "take": r.key in take,
                "at": int(self.priced_at(r)), "failed": not r.ready and r.key in self.round.failed}

    def change(self, body: Mapping[str, Any]) -> dict[str, Any]:
        """``POST /api/v1/buy``: ``load``, ``prices``, ``stop``, ``round`` (read on in the background), ``cart`` (the addresses of
        Steam's pages) and ``opened``.

        Nothing of it buys: the phone opens the address, and the person presses the button at Steam."""
        what = body.get("do")
        keys = body.get("keys")
        if keys is not None and (not isinstance(keys, list) or not all(isinstance(k, str) and re.fullmatch(r"\d{1,10}f?", k, re.A) for k in keys)):
            return {"ok": False, "error": "keys"}
        if what == "stop":
            self.rest()
            return {"ok": True}
        if what in ("round", "load", "prices"):
            self.round.resume()
            if what == "round":
                return {"ok": True}
        if what == "load":
            self.load()                         # already reading: the phone sees how far it is
            return {"ok": True}
        if what not in ("prices", "cart", "opened"):
            return {"ok": False, "error": "unknown action"}
        view = goal, _order = _view(body)
        rows = self.suggested(hidden_games.PHONE, *view) if keys is None else self.chosen(keys, hidden_games.PHONE, *view)
        if what == "prices":
            return {"ok": bool(rows) and self.ask_prices((r.key for r in rows), goal=goal), **({} if rows else {"error": "nothing"})}
        if what == "opened":
            self.note_opened(r.key for r in rows)
            return {"ok": True}
        old = [r.key for r in rows if not self.current(r)]
        if old:                                 # never by old numbers: that would buy too many
            return {"ok": True, "ready": False, "missing": old, "pages": []}
        found = self.pages(rows)
        return {"ok": True, "ready": True, "missing": [], "currency": mk.CURRENCIES[self.currency], "pages": [
            {"url": p.url, "pieces": p.pieces, "cards": len(p.items), "cost": p.cost, "keys": list(p.keys)} for p in found]}


def _view(source: Mapping[str, Any]) -> tuple[str, str]:
    """Goal and order a phone asks for, "" = as the options say."""
    goal, order = source.get("goal"), source.get("order")
    return goal if goal in GOALS else "", order if order in ORDERS else ""


NO_LOGIN: dict[str, Any] = {"ok": True, "login": False, "job": "", "done": 0, "total": 0, "wait": 0, "error": "login", "at": 0, "now": 0,
                            "currency": "EUR", "level": 5, "goal": SET, "order": FEWEST, "sets": 0, "library": False,
                            "suggest": {"sets": 0, "pieces": 0, "cost": 0}, "gain": dict.fromkeys(
                                ("sets", "xp", "cost", "open", "short", "made", "made_xp", "cards", "games", "full", "full_xp"), 0), "rows": 0, "offset": 0, "items": [],
                            "round": {"state": card_round.OFF, "why": "", "done": 0, "total": 0, "failed": 0, "left": 0, "until": 0}}


class Seat:
    """One desk for the window and the phones; another account gets a new one. Any thread."""

    def __init__(self, settings: Callable[[], Any], live: Callable[[], Iterable[Any]], path: Callable[[], Path],
                 client: Callable[[Any], Optional[Any]] = client_for) -> None:
        self._settings, self._live, self._path, self._client = settings, live, path, client
        self._lock = threading.Lock()
        self._login = ("", "")
        self.desk: Optional[Desk] = None
        self.level: Any = None                  # the LevelDesk of the program, if it has one
        self.changed: Callable[[], Any] = lambda: None
        self._closed = False
        self._opening: Optional[threading.Thread] = None

    def get(self) -> Optional[Desk]:
        """``None`` = nobody is signed in at Steam's website."""
        s = self._settings()
        login = (s.free_sessionid, s.free_steam_login_secure)
        with self._lock:
            if self.desk is not None and login != self._login:
                client = self._client(s)
                if client is not None and str(client.steamid) == self.desk.me:      # only the cookies are new
                    self.desk.client = client
                    self.desk.round.look_again()
                else:
                    self.desk.stop()
                    self.desk = None
            if self.desk is None and (client := self._client(s)) is not None:
                self.desk = Desk(self._path(), client, self._settings, self._live)
                self.desk.changed = lambda: self.changed()
            self._login = login
            return self.desk

    def answer(self, ask: Mapping[str, str]) -> dict[str, Any]:
        """``ask["xp"]``: this phone may see the Steam level (the server says so, not the phone)."""
        desk, level = self.get(), self.level if ask.get("xp") else None
        if desk is None:
            return dict(NO_LOGIN)
        if level is not None and ask.get("open") == "1" and not ask.get("key"):
            level.soon()
        out = desk.answer(ask)
        steam = level.with_more(hidden_games.PHONE, out["gain"]["xp"]) if level is not None and "gain" in out else None
        return out if steam is None else {**out, "steam": steam}

    def change(self, body: Mapping[str, Any]) -> dict[str, Any]:
        desk = self.get()
        return {"ok": False, "error": "login"} if desk is None else desk.change(body)

    def stop(self) -> None:
        if (desk := self.desk) is not None:
            desk.stop()

    @property
    def running(self) -> bool:
        return (desk := self.desk) is not None and desk.running

    # -- the round in the background
    def tick(self, block: str = "") -> None:
        """From the engine, about once a second. ``block``: why nothing may be read right now."""
        if self._closed:
            return
        s, desk = self._settings(), self.desk
        if desk is not None and (s.free_sessionid, s.free_steam_login_secure) == self._login:
            desk.round.tick(block)
        elif not block and s.free_steam_login_secure and s.buy_all and (self._opening is None or not self._opening.is_alive()):
            self._opening = threading.Thread(target=self.get, name="card-seat", daemon=True)        # it reads the cache: not on the engine's thread
            self._opening.start()

    def stop_round(self) -> None:
        if (desk := self.desk) is not None:
            desk.round.halt()

    def options_changed(self) -> None:
        if (desk := self.desk) is not None:
            desk.round.look_again()

    def close(self) -> None:
        """The program ends: what was read gets to the disk."""
        self._closed = True
        if (desk := self.desk) is not None:
            desk.stop()
            desk.round.close()

    @property
    def reading(self) -> bool:
        """The round asks Steam right now."""
        return (desk := self.desk) is not None and desk.round.running

    @property
    def resting(self) -> bool:
        """Steam has asked the round for a break."""
        return (desk := self.desk) is not None and desk.round.resting
