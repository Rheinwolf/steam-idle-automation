"""Swapping spare trading cards one for one with friends (v2.6.5): the rules and what is read, no window.

A swap is always card for card out of the same set (same game, both normal or both foil), so it is fair by
Steam's own measure. The app only reads: the friend list, and inventories that are open to everybody. It never
sends, accepts or confirms a trade offer. It opens Steam's own page for a new offer in the browser, and
everything after that is done by the person there.

``Finder`` keeps the cards of the others and runs on the thread of the inventory desk, so that only one thing at
a time talks to Steam. Checked with ``tests/test_card_swap.py``.
"""
from __future__ import annotations

import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, market as mk
from .library import STEAMID64_BASE

API = "https://api.steampowered.com/ISteamUser/"
DOC_FILE = "card_swaps.json"            # a document in steam_cache.db
SWAP_KINDS = (mk.CARD, mk.FOIL)
MISSING, EVEN, ANY = "missing", "even", "any"
NEEDS, FAIR = (MISSING, EVEN), (MISSING, EVEN, ANY)
TOP_LEVEL = {False: 5, True: 1}         # a badge at this level takes no more cards
NEW, OK, PRIVATE, ERROR = "new", "ok", "private", "error"
OPENED_MOST = 200

DEFAULTS: dict[str, Any] = {
    "swap_keep": 1,             # copies of every card I keep
    "swap_keep_theirs": 1,      # copies the other one keeps
    "swap_need": MISSING,       # I get: missing = a card I do not have | even = also one I have at least two fewer of
    "swap_fair": MISSING,       # what the other one gets: the same two, or any
    "swap_foil": True,          # foil for foil, too
    "swap_max": 20,             # swaps in one offer, 0 = no limit
    "swap_max_loss": 0.0,       # my card may be worth this much more, 0 = never mind
    "swap_skip_games": "",      # AppIDs
    "swap_skip_full": True,     # nothing for badges that are already at the highest level
    "swap_remember_days": 3,    # cards of an opened offer are not suggested to anybody else, 0 = off
    "swap_pause": 8,            # seconds between two inventories
    "swap_most": 50,            # people read in one go, 0 = all
    "swap_hours": 12,           # their cards count this long
    "swap_login": False,        # read with the own login, for inventories only friends may see
    "swap_fill": True,          # name the cards in the address, for the SteamDB browser extension
    "swap_only": False,         # list: only people with swaps
    "swap_people": [],          # added by hand: {"id", "name", "token"}
    "swap_hidden": [],          # SteamIDs that are never asked
}
RANGES = {"swap_keep": (1, 100), "swap_keep_theirs": (1, 100), "swap_max": (0, 200), "swap_max_loss": (0.0, 1000.0),
          "swap_remember_days": (0, 30), "swap_pause": (3, 120), "swap_most": (0, 2000), "swap_hours": (1, 720)}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``swap_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is True if not default else value is not False
        elif key in RANGES:
            low, high = RANGES[key]
            out[key] = max(low, min(high, mk.to_number(value, default)))
        else:
            out[key] = value
    for key, allowed in (("swap_need", NEEDS), ("swap_fair", FAIR)):
        if out[key] not in allowed:
            out[key] = DEFAULTS[key]
    out["swap_skip_games"] = ", ".join(str(n) for n in sorted(mk.app_ids(out["swap_skip_games"])))
    people = out["swap_people"] if isinstance(out["swap_people"], (list, tuple)) else []
    found = {p.id: p for raw in people if (p := Person.from_dict(raw)) is not None}
    out["swap_people"] = [found[i].to_dict() for i in sorted(found)]
    hidden = out["swap_hidden"] if isinstance(out["swap_hidden"], (list, tuple)) else []
    out["swap_hidden"] = sorted({str(i) for i in hidden if valid_id(str(i))})
    return out


# -- people ----------------------------------------------------------------------------------------
def valid_id(steam_id: str) -> bool:
    return bool(re.fullmatch(r"7656119\d{10}", steam_id)) and int(steam_id) > STEAMID64_BASE


@dataclass(frozen=True)
class Person:
    id: str
    name: str = ""
    token: str = ""             # of a trade link; friends do not need one
    by_hand: bool = False

    @staticmethod
    def from_dict(raw: Any) -> Optional["Person"]:
        if not isinstance(raw, Mapping) or not valid_id(str(raw.get("id"))):
            return None
        token = str(raw.get("token") or "")
        return Person(str(raw["id"]), str(raw.get("name") or "")[:100],
                      token if re.fullmatch(r"[\w-]{1,32}", token, re.A) else "", True)

    def to_dict(self) -> dict[str, str]:
        return {"id": self.id, "name": self.name, "token": self.token}

    @property
    def title(self) -> str:
        return self.name or self.id


def parse_link(text: str) -> Optional[Person]:
    """A trade link, a profile link with the number or the plain SteamID. Links with a chosen name do not say who it is."""
    text = text.strip()
    if valid_id(text):
        return Person(text, by_hand=True)
    try:
        url = urllib.parse.urlsplit(text if "://" in text else "https://" + text)
    except ValueError:
        return None
    if (url.hostname or "").lower() not in ("steamcommunity.com", "www.steamcommunity.com"):
        return None
    query = urllib.parse.parse_qs(url.query)
    partner = query.get("partner", [""])[0]
    if url.path.startswith("/tradeoffer/new") and re.fullmatch(r"\d{1,10}", partner, re.A):
        steam_id = str(STEAMID64_BASE + int(partner))
        return Person.from_dict({"id": steam_id, "token": query.get("token", [""])[0]})
    found = re.match(r"/profiles/(\d+)", url.path, re.A)
    return Person(found[1], by_hand=True) if found and valid_id(found[1]) else None


def profile_url(person: Person) -> str:
    return f"{mk.HOST}/profiles/{person.id}"


class FriendsClosed(Exception):
    """Steam does not name the friends: the list is private or the key does not count."""


class FriendClient:
    """The friend list and the names, with the Web API key the app already has."""

    def __init__(self, key: str, opener: Optional[Callable[..., Any]] = None) -> None:
        self._key, self._open = key.strip(), opener or urllib.request.urlopen

    def _get(self, method: str, service: str = API, **query: str) -> Any:
        url = service + method + "?" + urllib.parse.urlencode({"key": self._key, **query})
        try:
            with self._open(urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"}), timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:       # never the address: the key stands in it
            if exc.code in (401, 403):
                raise FriendsClosed from None
            raise mk.MarketError("limit" if exc.code == 429 else "unknown", "" if exc.code == 429 else f"HTTP {exc.code}") from None
        except OSError as exc:
            raise mk.MarketError("offline", str(getattr(exc, "reason", exc))) from None
        except ValueError:
            raise mk.MarketError("unknown") from None

    def players(self, ids: Iterable[str]) -> list[Mapping[str, Any]]:
        """What Steam shows of these profiles to everybody."""
        wanted = list(ids)
        return [p for start in range(0, len(wanted), 100) for p in _rows(
            self._get("GetPlayerSummaries/v2/", steamids=",".join(wanted[start:start + 100])), "response", "players")]

    def names(self, ids: Iterable[str]) -> dict[str, str]:
        return {str(p.get("steamid")): str(p.get("personaname") or "") for p in self.players(ids)}

    def friend_ids(self, steam_id: str) -> list[str]:
        data = self._get("GetFriendList/v1/", steamid=steam_id, relationship="friend")
        return [i for p in _rows(data, "friendslist", "friends") if valid_id(i := str(p.get("steamid")))]

    def friends(self, steam_id: str) -> list[Person]:
        ids = self.friend_ids(steam_id)
        names = self.names(ids)
        return [Person(i, names.get(i, "")) for i in ids]


def _rows(data: Any, outer: str, inner: str) -> list[Mapping[str, Any]]:
    box = data.get(outer) if isinstance(data, dict) else None
    rows = box.get(inner) if isinstance(box, dict) else None
    return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []


# -- cards -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Card:
    """All copies of one card in one inventory."""
    hash_name: str
    name: str
    game: str = ""
    appid: int = 0
    foil: bool = False
    count: int = 0
    assets: tuple[str, ...] = ()        # only those that can be traded now

    @property
    def set(self) -> tuple[int, bool]:
        return self.appid, self.foil

    def to_row(self) -> list:
        return [self.name, self.game, self.appid, int(self.foil), self.count, list(self.assets)]


def cards_of(items: Iterable[mk.Item]) -> dict[str, Card]:
    out: dict[str, Card] = {}
    for i in items:
        if i.app != mk.STEAM_APP or i.kind not in SWAP_KINDS or not i.game_appid or not i.hash_name:
            continue
        old = out.get(i.hash_name) or Card(i.hash_name, i.name, i.game, i.game_appid, i.kind == mk.FOIL)
        out[i.hash_name] = replace(old, count=old.count + i.count, assets=old.assets + (i.assets if i.tradable else ()))
    return out


def _card_from(hash_name: str, row: Any) -> Optional[Card]:
    try:
        name, game, appid, foil, count, assets = row
        return Card(hash_name, str(name), str(game), int(appid), bool(foil), int(count), tuple(str(a) for a in assets))
    except (TypeError, ValueError):
        return None


@dataclass(frozen=True)
class Pair:
    give: Card
    get: Card
    give_asset: str
    get_asset: str

    @property
    def key(self) -> tuple[str, str]:
        return self.give_asset, self.get_asset


def _gains(rule: str, gets: int, gives: int) -> bool:
    """Is a card of which there are ``gets`` copies worth one of which there are ``gives``?"""
    return rule == ANY or gets == 0 or rule == EVEN and gives - gets >= 2


def find(mine: Mapping[str, Card], theirs: Mapping[str, Card], opts: Mapping[str, Any], *,
         protected: Iterable[str] = (), taken: Iterable[str] = (), full: Iterable[tuple[int, bool]] = (),
         price: Callable[[str], Optional[int]] = lambda _key: None) -> list[Pair]:
    """The swaps that help by the chosen rules. No card is promised twice.

    ``protected``: market names that stay, ``taken``: asset ids of other open offers, ``full``: sets that take no
    more cards. Within a set the cards one of the two does not have at all come first.
    """
    guard, gone, done = set(protected), set(taken), set(full)
    skip, most = mk.app_ids(opts["swap_skip_games"]), opts["swap_max"]
    allowed_loss = round(opts["swap_max_loss"] * 100)
    both = {c.set for c in mine.values() if c.assets and c.count > opts["swap_keep"]} & {
        c.set for c in theirs.values() if c.assets and c.count > opts["swap_keep_theirs"]}
    sets: dict[tuple[int, bool], list[str]] = {
        s: [] for s in both if s not in done and s[0] not in skip and (opts["swap_foil"] or not s[1])}
    for cards in (mine, theirs):            # most sets of two people have nothing in common: leave them out early
        for name, card in cards.items():
            if card.set in sets and (cards is mine or name not in mine):
                sets[card.set].append(name)

    out: list[Pair] = []
    for names in sets.values():
        have = {n: mine[n].count if n in mine else 0 for n in names}
        other = {n: theirs[n].count if n in theirs else 0 for n in names}
        free = {n: [a for a in mine[n].assets if a not in gone] if n in mine and n not in guard else [] for n in names}
        open_ = {n: [a for a in theirs[n].assets if a not in gone] if n in theirs else [] for n in names}
        while True:
            best: Optional[tuple] = None
            for g in names:
                if not free[g] or have[g] <= opts["swap_keep"]:
                    continue
                for r in names:
                    if r == g or not open_[r] or other[r] <= opts["swap_keep_theirs"] \
                            or not _gains(opts["swap_need"], have[r], have[g]) \
                            or not _gains(opts["swap_fair"], other[g], other[r]):
                        continue
                    costs, brings = price(g), price(r)
                    if allowed_loss and costs is not None and brings is not None and costs - brings > allowed_loss:
                        continue
                    # what is missing first, then the biggest piles, then the better price
                    rank = (have[r] > 0, other[g] > 0, have[r] - have[g], other[g] - other[r],
                            (costs or 0) - (brings or 0) if costs is not None and brings is not None else 0, g, r)
                    if best is None or rank < best:
                        best = rank
            if best is None:
                break
            g, r = best[-2:]
            out.append(Pair(mine[g], theirs[r], free[g].pop(0), open_[r].pop(0)))
            have[g], have[r], other[g], other[r] = have[g] - 1, have[r] + 1, other[g] + 1, other[r] - 1
    out.sort(key=lambda p: (p.give.game.casefold(), p.give.foil, p.give.name.casefold(), p.get.name.casefold()))
    return out[:most] if most else out


def offer_url(person: Person, pairs: Iterable[Pair] = (), fill: bool = False) -> str:
    """Steam's page for a new offer. Steam itself ignores the cards in the address; the browser extension of
    SteamDB reads ``my_item`` and ``for_item`` and lays them into the offer. Sending stays with the person."""
    query = [("partner", str(int(person.id) - STEAMID64_BASE))]
    if person.token:
        query.append(("token", person.token))
    if fill:
        place = f"{mk.STEAM_APP}_{mk.STEAM_CONTEXT}_"
        rows = list(pairs)
        query += [("my_item", place + p.give_asset) for p in rows] + [("for_item", place + p.get_asset) for p in rows]
    return f"{mk.HOST}/tradeoffer/new/?" + urllib.parse.urlencode(query)


def lines(pairs: Iterable[Pair], foil: str = "Foil") -> tuple[str, str]:
    """What goes and what comes, one card per line, equal ones together."""
    def text(cards: Iterable[Card]) -> str:
        counted: dict[Card, int] = {}
        for c in cards:
            counted[c] = counted.get(c, 0) + 1
        return "\n".join(f"{n} × {c.name} ({c.game}{', ' + foil if c.foil else ''})" for c, n in counted.items())
    rows = list(pairs)
    return text(p.give for p in rows), text(p.get for p in rows)


# -- what was read ---------------------------------------------------------------------------------
@dataclass
class Shelf:
    """The cards of one person as Steam had them at ``time``."""
    time: float = 0.0
    state: str = NEW
    cards: dict[str, Card] = field(default_factory=dict)


class SwapBook:
    """Friends, their cards and the opened offers of one account, in the cache database."""

    def __init__(self, path: Path, steam_id: str) -> None:
        self.path, self.steam_id = path, str(steam_id)
        self._lock = threading.Lock()
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {})
        if not isinstance(raw, dict) or raw.get("steam_id") != self.steam_id:       # somebody else's friends
            raw = {}
        self.friends_time = float(mk.to_number(raw.get("friends_time"), 0.0))
        friends = raw.get("friends") if isinstance(raw.get("friends"), dict) else {}
        self.friends = {i: Person(i, str(n)) for i, n in friends.items() if valid_id(i)}
        self.shelves: dict[str, Shelf] = {}
        people = raw.get("people") if isinstance(raw.get("people"), dict) else {}
        for i, p in people.items():
            if valid_id(i) and isinstance(p, dict) and p.get("state") in (OK, PRIVATE, ERROR):
                rows = p.get("cards") if isinstance(p.get("cards"), dict) else {}
                cards = {h: c for h, row in rows.items() if (c := _card_from(h, row)) is not None}
                self.shelves[i] = Shelf(float(mk.to_number(p.get("time"), 0.0)), p["state"], cards)
        opened = raw.get("opened") if isinstance(raw.get("opened"), list) else []
        self.opened: list[dict] = [e for e in opened if isinstance(e, dict) and isinstance(e.get("assets"), list)]

    def look_again(self) -> bool:
        """The cache overview emptied it: what was in memory does not come back."""
        if self._seen == cache_store.generation(self.path):
            return False
        self._read()
        return True

    def save(self) -> None:
        with self._lock:
            cache_store.save(self.path, {
                "steam_id": self.steam_id, "friends_time": self.friends_time,
                "friends": {i: p.name for i, p in self.friends.items()},
                "people": {i: {"time": s.time, "state": s.state, "cards": {h: c.to_row() for h, c in s.cards.items()}}
                           for i, s in self.shelves.items()},
                "opened": self.opened})

    def shelf(self, steam_id: str) -> Shelf:
        return self.shelves.get(steam_id) or Shelf()

    def note_opened(self, person: Person, pairs: Iterable[Pair], now: Optional[float] = None) -> None:
        """The newest offer to somebody replaces the one before."""
        rows = list(pairs)
        self.opened = [e for e in self.opened if e.get("person") != person.id][-OPENED_MOST + 1:]
        self.opened.append({"person": person.id, "time": time.time() if now is None else now,
                            "assets": [a for p in rows for a in p.key]})
        self.save()

    def forget_opened(self, person: Person) -> None:
        self.opened = [e for e in self.opened if e.get("person") != person.id]
        self.save()

    def _recent(self, days: float, now: Optional[float]) -> list[dict]:
        now = time.time() if now is None else now
        return [e for e in self.opened if 0 <= now - mk.to_number(e.get("time"), 0.0) < days * 86400]

    def taken(self, person: Person, days: float, now: Optional[float] = None) -> set[str]:
        """The cards that lie in the offers to everybody else."""
        return {str(a) for e in self._recent(days, now) if e.get("person") != person.id for a in e["assets"]}

    def was_opened(self, person: Person, days: float, now: Optional[float] = None) -> bool:
        return any(e.get("person") == person.id for e in self._recent(days, now))


class PublicInventory(mk.MarketClient):
    """An inventory as everybody sees it. No login goes along."""

    def __init__(self, steam_id: str, opener: Optional[Callable[..., Any]] = None) -> None:
        super().__init__(None, int(steam_id), opener or urllib.request.urlopen)


@dataclass(frozen=True)
class Row:
    """One person in the list."""
    person: Person
    state: str
    time: float
    pairs: tuple[Pair, ...]
    opened: bool


class Finder:
    """What the page asks for. ``desk`` is the inventory desk: its thread, its pauses, its status line."""

    def __init__(self, desk: Any, *, path: Optional[Path] = None, friends: Optional[Callable[[str], Any]] = None,
                 inventory: Optional[Callable[[str, bool], Any]] = None) -> None:
        self.desk, self.t = desk, desk.t
        self.book = SwapBook(path or desk.book.path.with_name(DOC_FILE), str(desk.client.steamid))
        self._friends = friends or FriendClient
        self._inventory = inventory or self._client
        self._found: dict[str, tuple[tuple, tuple, list[Pair]]] = {}
        self._mine: tuple[Any, dict[str, Card]] = (None, {})
        self._priced = 0
        self._rules = mk.Cleaned(options_from, DEFAULTS)

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self.desk._options())

    def _client(self, steam_id: str, login: bool) -> mk.MarketClient:
        return mk.MarketClient(self.desk.client.session, int(steam_id)) if login else PublicInventory(steam_id)

    # -- the list of people ------------------------------------------------------------------------
    def people(self) -> list[Person]:
        """Friends and the people added by hand, without the hidden ones and oneself."""
        opts, found = self.options, dict(self.book.friends)
        for raw in opts["swap_people"]:
            p = Person.from_dict(raw)
            if p is not None:
                friend = found.get(p.id)
                found[p.id] = replace(p, name=p.name or (friend.name if friend else ""))
        away = {*opts["swap_hidden"], str(self.desk.client.steamid)}
        return sorted((p for p in found.values() if p.id not in away), key=lambda p: (p.title.casefold(), p.id))

    def young(self, person: Person, now: Optional[float] = None) -> bool:
        shelf, now = self.book.shelf(person.id), time.time() if now is None else now
        return shelf.state in (OK, PRIVATE) and 0 <= now - shelf.time < self.options["swap_hours"] * 3600

    def _read_friends(self) -> None:
        key = str(getattr(self.desk._options(), "api_key", "") or "")
        if not key.strip():
            raise RuntimeError(self.t("sw_no_key"))
        self.desk._say(self.t("sw_loading_friends"))
        client = self._friends(key)
        try:
            friends = self.desk._patient(lambda: client.friends(str(self.desk.client.steamid)))
        except FriendsClosed:
            raise RuntimeError(self.t("sw_friends_closed")) from None
        self.book.friends = {p.id: p for p in friends}
        self.book.friends_time = time.time()
        self.book.save()

    def load_friends(self) -> bool:
        def work() -> str:
            self._read_friends()
            return self.t("sw_friends_done", n=len(self.book.friends))
        return self.desk.run("swap_friends", work)

    # -- their cards -------------------------------------------------------------------------------
    def search(self, people: Optional[Iterable[Person]] = None) -> bool:
        """Reads who was not read lately; ``people`` = exactly these, however fresh."""
        chosen = None if people is None else list(people)

        def work() -> str:
            desk, opts = self.desk, self.options
            if not desk.items or not desk.young("items"):
                desk._say(self.t("mk_loading"))
                desk._read_items()
            if opts["swap_skip_full"] and not desk.young("badges"):
                self._read_badges()
            if chosen is None and not self.book.friends and str(getattr(desk._options(), "api_key", "") or "").strip():
                try:
                    self._read_friends()
                except RuntimeError:            # a closed list does not matter with people added by hand
                    if not self.people():
                        raise
            wanted = chosen if chosen is not None else sorted(
                (p for p in self.people() if not self.young(p)), key=lambda p: self.book.shelf(p.id).time)
            if chosen is None and opts["swap_most"]:
                wanted = wanted[:opts["swap_most"]]
            if chosen is None and not self.people():
                raise RuntimeError(self.t("sw_nobody"))
            desk.done, desk.total = 0, len(wanted)
            try:
                for number, person in enumerate(wanted):
                    if number:
                        desk.pause(opts["swap_pause"])
                    desk._say(self.t("sw_reading", name=person.title, n=number + 1, total=len(wanted)))
                    self._read_person(person, opts)
                    desk.done = number + 1
            finally:
                if desk.done:
                    self.book.save()
            return self.summary()
        return self.desk.run("swap", work)

    def _read_badges(self) -> None:
        """Only to leave finished badges out; the search goes on without them."""
        self.desk._say(self.t("mk_loading"))
        try:
            self.desk._read_badges()
        except mk.MarketError as exc:
            if exc.code in ("limit", "offline", "login"):
                raise

    def _read_person(self, person: Person, opts: Mapping[str, Any]) -> None:
        client = self._inventory(person.id, opts["swap_login"])
        try:
            items = self.desk._patient(lambda: client.inventory(pause=lambda: self.desk.pause(opts["swap_pause"])))
        except mk.MarketError as exc:
            if exc.code in ("limit", "offline"):        # the next one would fail as well
                raise
            closed = exc.code in ("private", "login") or exc.code == "refused" and exc.detail in ("", "HTTP 403")
            old = self.book.shelf(person.id)
            self.book.shelves[person.id] = Shelf(time.time(), PRIVATE) if closed else Shelf(time.time(), ERROR, old.cards)
            return
        self.book.shelves[person.id] = Shelf(time.time(), OK, cards_of(items))

    def summary(self) -> str:
        found = [len(self.pairs(p)) for p in self.people()]
        read = sum(self.book.shelf(p.id).state == OK for p in self.people())
        return self.t("sw_done", people=read, some=sum(n > 0 for n in found), swaps=sum(found))

    # -- the swaps ---------------------------------------------------------------------------------
    def price(self, hash_name: str) -> Optional[int]:
        """The cheapest offer on the market, however old: only for comparing two cards."""
        found = self.desk.book.get(hash_name, self.desk.currency, float("inf"))
        return found.lowest or found.median if found is not None else None

    def _full(self) -> set[tuple[int, bool]]:
        return {(b.appid, b.foil) for b in self.desk.badges if b.level >= TOP_LEVEL[b.foil]} \
            if self.options["swap_skip_full"] else set()

    def mine(self) -> dict[str, Card]:
        if self._mine[0] is not self.desk.items:
            self._mine = (self.desk.items, cards_of(self.desk.items))
        return self._mine[1]

    def pairs(self, person: Person) -> list[Pair]:
        if self.book.look_again():
            self._found.clear()
        shelf, opts, guard = self.book.shelf(person.id), self.options, self.desk.protected
        taken = self.book.taken(person, opts["swap_remember_days"])
        rules = {k: v for k, v in opts.items() if k not in ("swap_people", "swap_hidden")}
        # the lists themselves, not their ids: a new list may get the place of the old one
        made_of, sign = (shelf, self.desk.items, self.desk.badges), (guard, taken, rules, self._priced)
        known = self._found.get(person.id)
        if known is None or known[1] != sign or any(a is not b for a, b in zip(known[0], made_of)):
            known = (made_of, sign, find(self.mine(), shelf.cards, opts, protected=guard, taken=taken, full=self._full(),
                                         price=self.price) if shelf.cards else [])
            self._found[person.id] = known
        return known[2]

    def rows(self) -> list[Row]:
        """The list of people, those with the most swaps first. Compares whole inventories: not on the window's thread."""
        days, out = self.options["swap_remember_days"], []
        for person in self.people():
            shelf, pairs = self.book.shelf(person.id), tuple(self.pairs(person))
            if pairs or not self.options["swap_only"]:
                out.append(Row(person, shelf.state, shelf.time, pairs, self.book.was_opened(person, days)))
        return sorted(out, key=lambda r: -len(r.pairs))

    def difference(self, pair: Pair) -> Optional[int]:
        """What I get minus what I give, in hundredths; ``None`` while a price is unknown."""
        costs, brings = self.price(pair.give.hash_name), self.price(pair.get.hash_name)
        return None if costs is None or brings is None else brings - costs

    def load_prices(self, pairs: Iterable[Pair]) -> bool:
        names = [n for p in pairs for n in (p.give.hash_name, p.get.hash_name)]

        def work() -> str:
            try:
                self.desk._ask_prices(names)
            finally:
                self._priced += 1
            return self.summary()
        return self.desk.run("prices", work)

    def message(self, person: Person, pairs: Iterable[Pair]) -> str:
        """For the chat with the other one, who sees it from the other side."""
        rows = list(pairs)
        give, get = lines(rows, self.t("mk_kind_foil"))
        return "\n".join((self.t("sw_message", name=person.title), "", self.t("sw_message_get"), give, "",
                          self.t("sw_message_give"), get))

    def open(self, person: Person, pairs: Iterable[Pair], browse: Callable[[str], Any]) -> None:
        rows = list(pairs)
        browse(offer_url(person, rows, self.options["swap_fill"]))
        self.book.note_opened(person, rows)
