"""Games that can no longer be bought (v3.4.7) – rules only, no window and no thread in here.

Steam's shop says for up to 200 games in one question whether there is a price, no price any more, or not even a page. A game in the
library stays playable when it leaves the shop, but nobody else can get it any longer. When that happened Steam does not say, so the
date is the day on which this program noticed; what was missing at the first look has only a "before that".

A game counts as gone after a second look some hours later says the same, because the shop has a bad day now and then. An answer that
says nothing about a game changes nothing.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import catalog, safe_store

FILE = "gone_games.json"
VERSION = 1
NEWS_KEPT = 300
KEEP = 90 * 86400.0                                 # so long a game stays known that is not in the library (or not asked about) any more
SOLD, SOON = "sold", "soon"                         # a price or free of charge; announced
UNSOLD, PAGE, REGION = LOST = ("unsold", "page", "region")      # the page is there without a price; no page; only not in this country
STATES = (SOLD, SOON, *LOST)
GONE, BACK = "gone", "back"
NET, LIMIT, CHANGED = "net", "limit", "changed"
NONE, BOTH = "none", "both"
TELL = (NONE, GONE, BOTH)
NEWEST, NAME, HOURS = ORDERS = ("newest", "name", "hours")
NO_PAGE = frozenset({9, 15, 42})                    # Steam's numbers for "not found", "not for you" and "no match"
GAMES = frozenset({0, 2, 6})                        # game, mod, software; the rest was never for sale by itself
CROWD = 10                                          # so many on sale before, and most of them gone at once: that is no news but a hiccup
# A page that is gone says nothing about what it was, so the name has to. "Test" alone would take the Test Drive games away.
_TOOLS = re.compile(r"server|sdk|benchmark|editor", re.I)
_TRIALS = re.compile(r"\b(play ?test|(public|closed|open|technical|beta|alpha|network|stress) test|test (server|branch|realm)|beta|demo|ptb|pts|dedicated server|sdk|benchmark|editor)\b", re.I)

SWITCHES = {"gone_on": True, "gone_elsewhere": True, "gone_wishes": False, "gone_apps": False, "gone_tools": False, "gone_demos": False, "gone_family": False, "gone_desktop": True, "gone_phone": True}
CHOICES = {"gone_tell": (TELL, NONE), "gone_order": (ORDERS, NEWEST)}
# key: (default, least, most)
LIMITS = {"gone_hours": (24, 6, 336), "gone_sure": (12, 0, 72), "gone_batch": (200, 20, 200)}
NUMBERS = {"gone_pause": (2.0, 0.5, 30.0)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``gone_*`` settings, checked. ``source`` = Settings or a map."""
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
                out[key] = max(low, min(high, int(number) if whole else round(number, 1))) if number == number else standard     # not NaN
            except (TypeError, ValueError, OverflowError):
                out[key] = standard
    skip = get("gone_skip", [])
    out["gone_skip"] = sorted({a for a in skip if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(skip, (list, tuple, set, frozenset)) else []
    return out


# -- what Steam says -----------------------------------------------------------------------------------
class ShopError(Exception):
    """``code``: net, limit, changed"""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Offer:
    """One game as the shop shows it. ``kind``: Steam's number of the type, -1 = it does not say."""
    state: str
    kind: int = -1
    name: str = ""


def _whole(value: Any, default: int = 0) -> int:
    try:
        return max(default, int(value))
    except (TypeError, ValueError, OverflowError):
        return default


def offer(item: Mapping[str, Any]) -> Optional[Offer]:
    """``None`` = Steam says nothing about it, which is not the same as "gone"."""
    success, name = _whole(item.get("success")), " ".join(str(item.get("name") or "").split())[:120]
    if success in NO_PAGE or success == 1 and item.get("visible") is False:
        return Offer(REGION if item.get("unvailable_for_country_restriction") is True else PAGE, -1, name)      # Steam's own spelling
    if success != 1:
        return None
    release, best = item.get("release"), item.get("best_purchase_option")
    # Steam leaves the type out when it is 0, a game, in some answers
    kind = _whole(item.get("type"), -1) if "type" in item else 0
    if item.get("is_free") is True or isinstance(best, Mapping) and best:
        return Offer(SOLD, kind, name)
    if isinstance(release, Mapping) and release.get("is_coming_soon") is True:
        return Offer(SOON, kind, name)
    return Offer(UNSOLD, kind, name)


def fetch(appids: Iterable[int], country: str, opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, Offer]:
    """What the shop of ``country`` has of these games, without a key. Raises :class:`ShopError`."""
    ids = list(appids)
    ask = {"ids": [{"appid": a} for a in ids], "context": {"language": "english", "country_code": country}, "data_request": {"include_release": True}}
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
            found = offer(row)
            known += appid in ids
            if appid in ids and found is not None:
                out[appid] = found
    if ids and not out and (not known or len(ids) >= CROWD):    # a few games the shop has no word about are no reason to give up
        raise ShopError(CHANGED)
    return out


# -- what is remembered --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Fact:
    """What is known about one game."""
    state: str = SOLD
    at: float = 0.0             # asked last, 0 = what is known counts, but the next answer is no news
    since: float = 0.0          # when it was seen to be gone, 0 = it was so at the first look
    seen: float = 0.0           # the first look that found it gone
    kind: int = -1              # Steam's type of it, also from the time when it still had a page
    name: str = ""
    maybe: str = ""             # gone, but only one look says so yet …
    maybe_at: float = 0.0       # … and that was this one


@dataclass(frozen=True)
class News:
    appid: int
    kind: str                   # gone or back
    at: float
    state: str                  # as what it is gone, sold when it is back
    name: str = ""


@dataclass
class Book:
    """The shop as one account sees it."""
    at: float = 0.0             # the last look that got to its end
    country: str = ""
    facts: dict[int, Fact] = field(default_factory=dict)
    news: list[News] = field(default_factory=list)
    wished: frozenset[int] = frozenset()

    def move(self, country: str) -> None:
        """Another country has another shop: everything is asked again, and what is different there is no news."""
        if country != self.country:
            self.country = country
            self.facts = {a: replace(f, at=0.0, maybe="", maybe_at=0.0) for a, f in self.facts.items()}

    def due(self, ids: Iterable[int], o: Mapping[str, Any], now: float, every: bool = False) -> list[int]:
        """Games to ask about: new ones, old answers and those that wait for the second look. The oldest first, so a stopped look goes on there."""
        out = []
        for appid in ids:
            f = self.facts.get(appid)
            if every or f is None or not f.at or not 0 <= now - f.at < o["gone_hours"] * 3600 or f.maybe and not 0 <= now - f.maybe_at < o["gone_sure"] * 3600:
                out.append((f.at if f is not None else 0.0, appid))
        return [appid for _at, appid in sorted(out)]

    def second(self, ids: Collection[int]) -> float:
        """Since when the oldest one of these waits for its second look, 0 = none does."""
        return min((f.maybe_at for a, f in self.facts.items() if f.maybe and a in ids), default=0.0)

    def learn(self, found: Mapping[int, Offer], now: float, sure: float) -> list[News]:
        """Returns what is new. ``sure``: seconds between the first and the second look."""
        fresh: list[News] = []
        for appid, x in found.items():
            f = self.facts.get(appid)
            lost, name = x.state in LOST, x.name or (f.name if f is not None else "")
            kind = x.kind if x.kind >= 0 else f.kind if f is not None else -1
            if f is None or not f.at:                           # the first answer: nobody knows since when
                old = f if f is not None and f.state in LOST and lost else None
                self.facts[appid] = Fact(x.state, now, old.since if old else 0.0, (old.seen if old else 0.0) or (now if lost else 0.0), kind, name)
                continue
            f = replace(f, at=now, kind=kind, name=name)
            if not lost:
                if f.state in LOST:
                    fresh.append(News(appid, BACK, now, x.state, name))
                self.facts[appid] = replace(f, state=x.state, since=0.0, seen=0.0, maybe="", maybe_at=0.0)
            elif f.state in LOST:
                self.facts[appid] = replace(f, state=x.state)
            else:
                first = f.maybe_at if f.maybe and f.maybe_at <= now else now
                if now - first >= sure:
                    self.facts[appid] = replace(f, state=x.state, since=first, seen=first, maybe="", maybe_at=0.0)
                    fresh.append(News(appid, GONE, first, x.state, name))
                else:
                    self.facts[appid] = replace(f, maybe=x.state, maybe_at=first)
        self.news = sorted([*fresh, *self.news], key=lambda n: -n.at)[:NEWS_KEPT]
        return fresh

    def tidy(self, ids: Collection[int], now: float) -> None:
        """Games that left the library (and the wishlist) go, but not at once: Steam now and then only names a part of the library,
        and an option can be switched back on. When a game vanished cannot be asked a second time."""
        self.facts = {a: f for a, f in self.facts.items() if a in ids or f.at > now - KEEP}
        self.news = [n for n in self.news if n.appid in self.facts]


def hiccup(book: Book, found: Mapping[int, Offer]) -> bool:
    """Most of what was on sale is gone at once: the shop has a bad day, not the whole trade."""
    before = [a for a in found if (f := book.facts.get(a)) is not None and f.at and f.state not in LOST and not f.maybe]
    return len(before) >= CROWD and sum(found[a].state in LOST for a in before) * 2 > len(before)


# -- what is shown -------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One game that can no longer be bought."""
    appid: int
    name: str
    state: str
    since: float                # 0 = nobody knows, only that it was …
    seen: float                 # … before this
    minutes: int = 0
    wish: bool = False          # not in the library, only wished for


@dataclass(frozen=True)
class Shelf:
    rows: tuple[Row, ...] = ()
    news: tuple[News, ...] = ()
    asked: int = 0              # games the shop has said something about
    waiting: int = 0            # missing, but the second look is still to come

    def count(self, state: str) -> int:
        return sum(r.state == state for r in self.rows)


def trial(kind: int, name: str) -> str:
    """What was never for sale by itself: "tools", or "demos" for demos and test versions. "" = a game, "apps" = a program."""
    if kind in (1, 12):
        return "demos"
    if kind == 6:
        return "apps"
    if kind >= 0:
        return "" if kind in GAMES else "tools"
    found = _TRIALS.search(name)
    return "" if found is None else "tools" if _TOOLS.search(found[0]) else "demos"


def shelf(book: Book, o: Mapping[str, Any], names: Mapping[int, str], minutes: Mapping[int, int], gone: Collection[int] = ()) -> Shelf:
    """``names`` and ``minutes``: the library, ``gone``: hidden games."""
    out, asked, waiting = [], 0, 0
    left = {*gone, *o["gone_skip"]}

    def fits(appid: int, f: Fact) -> bool:
        if appid in left or appid not in names and not (o["gone_wishes"] and appid in book.wished):
            return False
        kind = trial(f.kind, names.get(appid) or f.name)
        return not kind or o["gone_" + kind]

    for appid, f in book.facts.items():
        if not fits(appid, f):
            continue
        asked += 1
        waiting += bool(f.maybe)
        if f.state in LOST:
            out.append(Row(appid, names.get(appid) or f.name or f"App {appid}", f.state, f.since, f.seen, minutes.get(appid, 0), appid not in names))
    order: Callable[[Row], Any] = {NAME: lambda r: r.name.casefold(), HOURS: lambda r: (-r.minutes, r.name.casefold()),
                                   NEWEST: lambda r: (-r.since, r.name.casefold())}[o["gone_order"]]
    news = tuple(n for n in book.news if (f := book.facts.get(n.appid)) is not None and fits(n.appid, f))
    return Shelf(tuple(sorted(out, key=order)), news, asked, waiting)


# -- the file ------------------------------------------------------------------------------------------
def _fact(raw: Any) -> Optional[Fact]:
    if not isinstance(raw, list) or len(raw) < 8 or raw[0] not in STATES:
        return None
    maybe = raw[6] if raw[6] in LOST and raw[0] not in LOST else ""
    return Fact(raw[0], float(_whole(raw[1])), float(_whole(raw[2])), float(_whole(raw[3])), _whole(raw[4], -1), str(raw[5]), maybe, float(_whole(raw[7])) if maybe else 0.0)


def _news(raw: Any) -> Optional[News]:
    if not isinstance(raw, list) or len(raw) < 5 or not _whole(raw[0]) or raw[1] not in (GONE, BACK) or raw[3] not in STATES:
        return None
    return News(_whole(raw[0]), raw[1], float(_whole(raw[2])), raw[3], str(raw[4]))


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, Mapping) else None
    out: dict[str, Book] = {}
    for account, b in accounts.items() if isinstance(accounts, Mapping) else ():
        if not isinstance(b, Mapping):
            continue
        games, news, wished = (b.get(k) for k in ("games", "news", "wished"))
        facts = {int(a): _fact(f) for a, f in games.items() if str(a).isdecimal()} if isinstance(games, Mapping) else {}
        out[str(account)] = Book(float(_whole(b.get("at"))), str(b.get("country") or ""), {a: f for a, f in facts.items() if f is not None},
                                 [n for n in map(_news, news if isinstance(news, list) else ()) if n is not None][:NEWS_KEPT],
                                 frozenset(_whole(a) for a in wished if _whole(a)) if isinstance(wished, list) else frozenset())
    return out


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "accounts": {account: {
        "at": int(b.at), "country": b.country,
        "games": {str(a): [f.state, int(f.at), int(f.since), int(f.seen), f.kind, f.name, f.maybe, int(f.maybe_at)] for a, f in b.facts.items()},
        "news": [[n.appid, n.kind, int(n.at), n.state, n.name] for n in b.news], "wished": sorted(b.wished)} for account, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books))


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: of every game the side that asked last, with the date of the one that noticed first."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if second.at > first.at or second.at == first.at and newer:
            first, second = second, first
        book = Book(first.at, first.country, dict(first.facts), [], first.wished)
        if second.country == first.country:         # another country has another shop
            for appid, f in second.facts.items():
                mine = first.facts.get(appid)
                late, early = (f, mine) if mine is None or f.at > mine.at else (mine, f)
                if early is not None and late.state in LOST and early.state in LOST:
                    dates = [x.since for x in (late, early) if x.since]
                    late = replace(late, since=min(dates, default=0.0), seen=min(x.seen for x in (late, early)))
                book.facts[appid] = late
            book.news = list({(n.appid, n.kind, n.at): n for n in (*second.news, *first.news)}.values())
        else:
            book.news = list(first.news)
        book.news = sorted(book.news, key=lambda n: -n.at)[:NEWS_KEPT]
        out[account] = book
    return books_to(out)
