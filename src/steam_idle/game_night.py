"""A game night (v3.6.7): which games can a whole group of friends play together? The rules and the reading, no window.

The shelves of the friends come from :mod:`friend_hours`, which reads only what Steam shows to everybody. A friend
whose games Steam does not show is named as unknown and never counted as "does not have it". What a game can do
(online, on one sofa, in a LAN …) and what it costs says Steam's shop, without a key and without names: the shop is
asked about AppIDs only, never about people.

Steam does not say how many people fit into a game. The page says so instead of guessing.

Analogy: everybody puts a shelf on the table. What stands on every shelf is ready; where one copy is enough
(Remote Play Together) one shelf will do; and where only one shelf has a gap, the shop may help out.
"""
from __future__ import annotations

import random
import threading
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

from . import addons, catalog as cat, collection_rules as cr, friend_hours as fh, market as mk
from .card_swap import valid_id
from .i18n import steam_language

ANY = "any"
# store categories: 1 multi-player, 9 co-op, 24 shared/split screen, 27 cross-platform, 36 online PvP, 37 shared PvP,
# 38 online co-op, 39 shared co-op, 44 Remote Play Together, 47 LAN PvP, 48 LAN co-op, 49 PvP
KIND_CATS: dict[str, frozenset[int]] = {
    ANY: frozenset((1, 9, 24, 27, 36, 37, 38, 39, 47, 48, 49)), "online": frozenset((36, 38)), "coop": frozenset((9, 38, 39, 48)),
    "versus": frozenset((36, 37, 47, 49)), "couch": frozenset((24, 37, 39)), "lan": frozenset((47, 48))}
KINDS = tuple(KIND_CATS)
ONE_COPY = 44
ALL, SHARE, BUY = "all", "share", "buy"
STATES = (ALL, SHARE, BUY)
SHOWS = (ANY, *STATES)
SORTS = ("played", "fresh", "liked", "name", "price")
PLAYED = (ANY, "new", "known")          # new = nobody has played it, known = everybody has
COUNTED = (fh.OK, fh.NO_HOURS)          # Steam shows the games of these people
MOST_PEOPLE, MOST_GROUPS, NAME_LENGTH = 20, 30, 40
PRICE_BATCH = 100
COPY_LINES = 15
AGAIN_SECONDS = 60.0
SKIPPED_LAST = 10                       # games drawn last that do not come again right away

DEFAULTS: dict[str, Any] = {
    "ng_people": [],            # SteamIDs that were ticked last
    "ng_groups": [],            # [{"name": …, "ids": […]}]
    "ng_kind": ANY,             # what the game must be able to do
    "ng_show": ANY,             # any | all | share | buy
    "ng_sort": "played",
    "ng_played": ANY,
    "ng_missing": 1,            # "buy": at most so many of the group lack it, 0 = never suggest buying
    "ng_price": 0,              # … and it costs each of them at most this much, 0 = never mind
    "ng_reviews": 0,            # at least so many percent positive
    "ng_share": True,           # one copy is enough with Remote Play Together
    "ng_free": True,            # free games that somebody does not have yet
    "ng_most": 2000,            # so many games are looked up in the shop, those most of the group own first
    "ng_open": True,            # changing the group reads what is missing by itself
    "ng_names": True,           # the copied text says who lacks a game
    "ng_skip": "",              # AppIDs that never come
    "ng_hours": 24,             # what the shop said counts this long
}
LIMITS = {"ng_missing": (0, 10), "ng_price": (0, 500), "ng_reviews": (0, 100), "ng_most": (100, 20000), "ng_hours": (1, 168)}
CHOICES = {"ng_kind": KINDS, "ng_show": SHOWS, "ng_sort": SORTS, "ng_played": PLAYED}


def clean_people(value: Any) -> list[str]:
    """Valid SteamIDs in the order they came, each one once."""
    rows = value if isinstance(value, (list, tuple)) else ()
    return list(dict.fromkeys(str(i) for i in rows if valid_id(str(i))))[:MOST_PEOPLE]


def clean_name(value: Any) -> str:
    return " ".join(str(value or "").split())[:NAME_LENGTH].strip()


def clean_groups(value: Any) -> list[dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for row in value if isinstance(value, (list, tuple)) else ():
        if isinstance(row, Mapping) and (name := clean_name(row.get("name"))) and (ids := clean_people(row.get("ids"))):
            out.setdefault(name.casefold(), {"name": name, "ids": ids})
    return list(out.values())[:MOST_GROUPS]


def with_group(groups: Any, name: str, ids: Iterable[str]) -> list[dict[str, Any]]:
    """The groups with this one, in place of an older one of the same name. A new one stands first, so that a full list
    loses its oldest and not the one just saved."""
    name, ids = clean_name(name), clean_people(list(ids))
    if not name or not ids:
        return clean_groups(groups)
    return clean_groups([{"name": name, "ids": ids}, *without_group(groups, name)])


def without_group(groups: Any, name: str) -> list[dict[str, Any]]:
    return [g for g in clean_groups(groups) if g["name"].casefold() != clean_name(name).casefold()]


def options_from(source: Any) -> dict[str, Any]:
    """Every ``ng_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is not False
        elif key in LIMITS:
            low, high = LIMITS[key]
            out[key] = int(max(low, min(high, mk.to_number(value, default))))
        elif key in CHOICES:
            out[key] = value if value in CHOICES[key] else default
        else:
            out[key] = value
    out["ng_skip"] = ", ".join(str(n) for n in sorted(mk.app_ids(out["ng_skip"])))
    out["ng_people"], out["ng_groups"] = clean_people(out["ng_people"]), clean_groups(out["ng_groups"])
    return out


# -- the group -------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Person:
    id: str
    name: str
    shelf: fh.Shelf = field(default_factory=fh.Shelf)
    me: bool = False

    @property
    def counted(self) -> bool:
        """Steam shows the games. Otherwise nobody can say what is missing."""
        return self.shelf.state in COUNTED


@dataclass(frozen=True)
class Pick:
    """One game for the evening."""
    appid: int
    name: str
    state: str                      # all | share | buy
    owners: int
    missing: tuple[Person, ...]     # who does not have it
    free: bool = False
    minutes: int = 0                # of the whole group
    mine: int = 0
    best: str = ""                  # who has played it most, "" = nobody
    best_minutes: int = 0
    never: int = 0                  # of those whose hours can be seen: how many have never played it
    unsure: bool = False            # somebody hides the hours
    reviews: int = -1               # percent, -1 = none
    price: int = -1                 # cents for one copy, -1 = not known
    full: int = -1
    cut: int = 0
    currency: str = ""
    kinds: tuple[str, ...] = ()


def candidates(people: Sequence[Person], opts: Mapping[str, Any]) -> tuple[list[int], int]:
    """(games worth asking the shop about, how many ``ng_most`` left out). Those most of the group own come first."""
    skip, owners, minutes = mk.app_ids(opts["ng_skip"]), {}, {}             # type: ignore[var-annotated]
    for p in people:
        for appid, played in (p.shelf.games.items() if p.counted else ()):
            if appid not in skip:
                owners[appid] = owners.get(appid, 0) + 1
                minutes[appid] = minutes.get(appid, 0) + played.minutes
    order = sorted(owners, key=lambda a: (-owners[a], -minutes[a], a))
    return order[:opts["ng_most"]], max(0, len(order) - opts["ng_most"])


def _pick(appid: int, app: Any, offer: Optional[addons.Offer], people: Sequence[Person], names: Mapping[int, str],
          opts: Mapping[str, Any]) -> Optional[Pick]:
    cats = frozenset(app.cats)
    if app.kind_name != "game" or not cats & KIND_CATS[ANY]:
        return None
    owners = [p for p in people if appid in p.shelf.games]
    missing = tuple(p for p in people if appid not in p.shelf.games)
    soon = app.coming_soon is True or offer is not None and offer.state == addons.SOON
    free = (app.free or offer is not None and offer.state == addons.FREE) and not soon
    paid = offer is not None and offer.state == addons.PAID
    if not missing or free:
        if missing and not opts["ng_free"]:
            return None
        state = ALL
    elif opts["ng_share"] and ONE_COPY in cats:
        state = SHARE
    elif len(missing) <= opts["ng_missing"] and not soon and (offer is None or paid):
        state = BUY
    else:
        return None
    hours = [(p.shelf.games[appid].minutes if appid in p.shelf.games else 0, p) for p in people if p.shelf.state == fh.OK]
    best = max(hours, key=lambda h: h[0], default=(0, None))
    return Pick(appid, names.get(appid) or app.name or f"App {appid}", state, len(owners), missing, free,
                sum(m for m, _p in hours), next((m for m, p in hours if p.me), 0),
                best[1].name if best[0] and best[1] is not None else "", best[0],
                sum(not m for m, _p in hours), any(p.shelf.state == fh.NO_HOURS and appid in p.shelf.games for p in people),
                app.rv_pct if app.rv_count else -1, offer.price if paid and offer is not None else 0 if free else -1,
                offer.full if paid and offer is not None else -1, offer.cut if paid and offer is not None else 0,
                offer.currency if offer is not None else "",
                tuple(k for k in KINDS[1:] if cats & KIND_CATS[k]) + (("share",) if ONE_COPY in cats else ()))


def fits(p: Pick, opts: Mapping[str, Any]) -> bool:
    """Everything but the state: this is what the numbers above the list count."""
    if opts["ng_kind"] != ANY and opts["ng_kind"] not in p.kinds or p.reviews < opts["ng_reviews"] and opts["ng_reviews"]:
        return False
    if p.state == BUY and opts["ng_price"] and p.price > opts["ng_price"] * 100:
        return False
    if opts["ng_played"] == "new":
        return not p.minutes and not p.unsure           # hidden hours may well be many
    return opts["ng_played"] != "known" or not p.never and not p.unsure


_ORDERS: dict[str, Callable[[Pick], Any]] = {
    "played": lambda p: (-p.minutes,), "fresh": lambda p: (p.unsure, p.minutes, -p.reviews), "liked": lambda p: (-p.reviews,),
    "name": lambda p: (p.name.casefold(),), "price": lambda p: (p.price < 0 and p.state == BUY, p.price * len(p.missing) if p.state == BUY else 0)}


def picks(people: Sequence[Person], apps: Mapping[int, Any], offers: Mapping[int, addons.Offer], names: Mapping[int, str],
          opts: Mapping[str, Any]) -> list[Pick]:
    """Every game that fits, best first. People whose games Steam does not show are left out of the count."""
    group = [p for p in people if p.counted]
    if len(group) < 2:
        return []
    found = [_pick(a, apps[a], offers.get(a), group, names, opts) for a in candidates(group, opts)[0] if a in apps]
    order = _ORDERS[opts["ng_sort"]]
    return sorted((p for p in found if p is not None and fits(p, opts)),
                  key=lambda p: (*order(p), STATES.index(p.state), p.name.casefold(), p.appid))


def counts(rows: Iterable[Pick]) -> dict[str, int]:
    out = dict.fromkeys(STATES, 0)
    for r in rows:
        out[r.state] += 1
    return out


def shown(rows: Iterable[Pick], show: str) -> list[Pick]:
    return [r for r in rows if show in (ANY, r.state)]


def found(rows: Iterable[Pick], text: str) -> list[Pick]:
    """The ones with every word of ``text`` in the name, or with that AppID."""
    words = text.casefold().split()
    return [r for r in rows if all(w in r.name.casefold() for w in words) or words == [str(r.appid)]]


def draw(rows: Sequence[Pick], last: Iterable[int] = (), rng: Callable[[int], int] = random.randrange) -> Optional[Pick]:
    """One of them by chance; what came last comes again only when nothing else is left."""
    seen = set(last)
    left = [r for r in rows if r.appid not in seen] or list(rows)
    return left[rng(len(left))] if left else None


def invitation(t: Any, people: Sequence[Person], rows: Sequence[Pick], names: bool, money: Callable[[int, str], str]) -> str:
    """The list as text for a chat."""
    def called(who: Iterable[Person]) -> str:
        return ", ".join(t("ng_me") if p.me else p.name for p in who)
    lines = [t("ng_copy_head", people=called(p for p in people if not p.me))]
    for r in rows[:COPY_LINES]:
        note = ""
        if r.state == SHARE:
            note = t("ng_state_share")
        elif r.missing and names:
            note = t("ng_lacks", names=called(r.missing))
        elif r.missing:
            note = t("ng_lacks_n", n=len(r.missing))
        if r.missing and r.state != SHARE:
            note += f" ({t('ng_free_game')})" if r.free else f" ({money(r.price, r.currency)})" if r.price > 0 else ""
        lines.append(f"• {r.name}" + (f": {note}" if note else ""))
    if len(rows) > COPY_LINES:
        lines.append(t("trophy_more", n=len(rows) - COPY_LINES))
    return "\n".join(lines)


# -- reading ---------------------------------------------------------------------------------------
PEOPLE, STORE, PRICES = "people", "store", "prices"


class Desk(fh.Reader):
    """What is needed for one group: their shelves, then the shop. The facts live in memory only."""
    thread_name = "game-night"

    def __init__(self, hours: fh.Desk, settings: Callable[[], Any], known: Callable[[list[int]], Mapping[int, Any]] = lambda _ids: {},
                 country: Callable[[], str] = lambda: "US", load: Callable[..., dict] = cr.load_store,
                 ask: Callable[..., dict] = addons.ask_offers, clock: Callable[[], float] = time.time) -> None:
        super().__init__()
        self.hours, self._settings, self._known, self._country = hours, settings, known, country
        self._load, self._ask, self._clock = load, ask, clock
        self._rules = mk.Cleaned(options_from, DEFAULTS)
        self.step = PEOPLE
        self.asked: tuple[str, ...] = ()        # the group of the last reading
        self._asked_at = -1e9
        self.last: list[int] = []               # drawn last
        self._lock = threading.Lock()
        self._apps: dict[int, tuple[float, Any]] = {}
        self._offers: dict[int, tuple[float, Optional[addons.Offer]]] = {}
        self._priced = ""                       # country of the prices

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self._settings())

    def people(self, ids: Iterable[str], me: str) -> list[Person]:
        """``me`` first, then the friends of the group by name. Whoever is no friend (any more) is left out."""
        self.hours.book.look_again()
        wanted, book = set(ids), self.hours.book
        return [Person(self.hours.me, me, book.shelf(self.hours.me), True),
                *(Person(f.id, f.title, book.shelf(f.id)) for f in self.hours.friends() if f.id in wanted)]

    def _young(self, when: float, opts: Mapping[str, Any]) -> bool:
        return 0 <= self._clock() - when < opts["ng_hours"] * 3600

    def facts(self) -> tuple[dict[int, Any], dict[int, addons.Offer]]:
        with self._lock:
            return {a: app for a, (_t, app) in self._apps.items()}, {a: o for a, (_t, o) in self._offers.items()}

    def rows(self, people: Sequence[Person], opts: Optional[Mapping[str, Any]] = None) -> list[Pick]:
        apps, offers = self.facts()
        return picks(people, apps, offers, dict(self.hours.book.names), opts or self.options)

    def _todo(self, people: Sequence[Person], opts: Mapping[str, Any]) -> list[int]:
        with self._lock:
            return [a for a in candidates(people, opts)[0] if a not in self._apps or not self._young(self._apps[a][0], opts)]

    def _unpriced(self, people: Sequence[Person], opts: Mapping[str, Any], everything: bool = False) -> list[int]:
        """Games with a gap; every filter may still change, so none of them counts here."""
        wide = {**opts, "ng_kind": ANY, "ng_played": ANY, "ng_reviews": 0, "ng_price": 0}
        rows = picks(people, self.facts()[0], {}, dict(self.hours.book.names), wide) if everything else self.rows(people, wide)
        with self._lock:
            return [r.appid for r in rows if r.missing and not r.free
                    and (everything or r.appid not in self._offers or not self._young(self._offers[r.appid][0], opts))]

    def fresh(self, ids: Iterable[str]) -> bool:
        """Nothing is missing for this group."""
        opts, group = self.options, self.people(ids, "")
        if not self.hours.young(self.hours.book.friends_time) or any(not self.hours.known(p.id) for p in group):
            return False
        return len(group) < 2 or not self._todo(group, opts) and self._priced in ("", self._country()) and not self._unpriced(group, opts)

    def want(self, ids: Iterable[str]) -> bool:
        """Reads what this group lacks. The same group is not asked about again right after a failure, and never after "Stop"."""
        group = tuple(ids)
        if self.running or self.asked == group and (self._halt.is_set() or 0 <= self._clock() - self._asked_at < AGAIN_SECONDS) or self.fresh(group):
            return False
        return self.start(False, group)

    def _work(self, everything: bool, only: tuple[str, ...]) -> None:
        self.asked, self._asked_at, self.step = only, self._clock(), PEOPLE
        if not self._read_people(everything, only) or self._halt.is_set():
            return
        opts, group = self.options, self.people(only, "")
        if sum(p.counted for p in group) < 2:
            return
        self._read_store(group, opts, everything)
        if not self._halt.is_set():
            self._read_prices(group, opts, everything)

    def _read_people(self, everything: bool, only: tuple[str, ...]) -> bool:
        """The hours have a thread of their own: the comparison with friends may be reading right now."""
        hours = self.hours
        while hours.running:
            if self._halt.wait(0.2):
                return False
        ids = (hours.me, *only)
        wanted = ids if everything else tuple(i for i in ids if not hours.known(i))
        whom = everything or not hours.young(hours.book.friends_time)       # who has become a friend since?
        if wanted or whom:
            self.total = len(wanted)
            hours.start(everything, wanted or (hours.me,), whom)
            while hours.running:
                self.done = hours.done
                self.changed()
                if self._halt.wait(0.2):
                    hours.stop()
                    return False
            if hours.error:
                self.error = hours.error
        return hours.book.shelf(hours.me).state in COUNTED

    def _read_store(self, group: Sequence[Person], opts: Mapping[str, Any], everything: bool) -> None:
        ids = candidates(group, opts)[0] if everything else self._todo(group, opts)
        self.step, self.done, self.total = STORE, 0, len(ids)
        self.changed()
        if not ids:
            return

        def moved(done: int, total: int) -> None:
            self.done, self.total = done, total
            self.changed()
        found = self._load(ids, self._known(ids), sleep=lambda s: self._halt.wait(s), should_stop=self._halt.is_set, on_progress=moved)
        now = self._clock()
        with self._lock:
            self._apps.update({a: (now, app) for a, app in found.items()})
        if len(found) < len(ids) and not self._halt.is_set():
            self.error = "offline"

    def _read_prices(self, group: Sequence[Person], opts: Mapping[str, Any], everything: bool) -> None:
        country = self._country()
        if country != self._priced:
            with self._lock:
                self._offers.clear()
            self._priced = country
        ids = self._unpriced(group, opts, everything)       # what is known stays until Steam has answered
        self.step, self.done, self.total = PRICES, 0, len(ids)
        self.changed()
        language = steam_language(getattr(self._settings(), "language", ""))
        for at in range(0, len(ids), PRICE_BATCH):
            if at and self._halt.wait(cat.DETAILS_DELAY_SECONDS) or self._halt.is_set():
                return
            try:
                found = self._ask(ids[at:at + PRICE_BATCH], country, language)
            except addons.ShopError as exc:
                self.error = "limit" if exc.code == addons.LIMIT else "offline"
                return
            now = self._clock()
            with self._lock:            # no word about a game is an answer too, or it would be asked about again and again
                self._offers.update({a: (now, found.get(a)) for a in ids[at:at + PRICE_BATCH]})
            self.done = min(at + PRICE_BATCH, len(ids))
            self.changed()

    def drawn(self, rows: Sequence[Pick]) -> Optional[Pick]:
        pick = draw(rows, self.last)
        if pick is not None:
            self.last = [pick.appid, *(a for a in self.last if a != pick.appid)][:SKIPPED_LAST]
        return pick


class Seat:
    """The one desk of the program; another account gets a new one. Any thread."""

    def __init__(self, settings: Callable[[], Any], hours: Callable[[], Optional[fh.Desk]],
                 known: Callable[[list[int]], Mapping[int, Any]], country: Callable[[], str]) -> None:
        self._settings, self._hours, self._known, self._country = settings, hours, known, country
        self._lock = threading.Lock()
        self.desk: Optional[Desk] = None

    def get(self) -> Optional[Desk]:
        """``None`` = no account is known."""
        hours = self._hours()
        with self._lock:
            if self.desk is not None and self.desk.hours is not hours:
                self.desk.stop()
                self.desk = None
            if self.desk is None and hours is not None:
                self.desk = Desk(hours, self._settings, self._known, self._country)
            return self.desk

    def stop(self) -> None:
        desk = self.desk
        if desk is not None and desk.running:
            desk.stop()

    @property
    def running(self) -> bool:
        desk = self.desk
        return desk is not None and desk.running

