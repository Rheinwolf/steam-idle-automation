"""Playtime compared with the own Steam friends (v3.1.2): the rules and what is read, no window.

Everything comes from Steam's official Web API with the key the app already has, and only what Steam shows to
everybody: a closed profile is listed as private, never guessed at. Nothing is sent anywhere else. What was read
lies in the cache database on this computer; the AI interface and the log get no names, the paired phones only what
``remote_friends`` allows (v3.2.1).

The own hours are read with the same question as those of the friends, so that all are measured with the same
rule. What the running games have added since then comes on top (:func:`with_live`).

:class:`Desk` reads on a thread of its own, one person after the other.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, market as mk
from .card_swap import FriendClient, FriendsClosed, valid_id

SERVICE = "https://api.steampowered.com/IPlayerService/"
DOC_FILE = "friend_hours.json"          # a document in steam_cache.db
OPEN_PROFILE = 3                        # communityvisibilitystate of a public profile
NEW, OK, PRIVATE, NO_HOURS, ERROR = "new", "ok", "private", "no_hours", "error"
READ = (OK, PRIVATE, NO_HOURS, ERROR)
TOTAL, RECENT = "total", "recent"
MEASURES = (TOTAL, RECENT)
FRIENDS, TOGETHER, GAMES = "friends", "together", "games"
VIEWS = (FRIENDS, TOGETHER, GAMES)
SAVE_EVERY = 20                         # people

DEFAULTS: dict[str, Any] = {
    "fc_by": TOTAL,             # the places count: total = all hours | recent = the last two weeks
    "fc_view": FRIENDS,         # what opens first: friends | together | games
    "fc_open": True,            # opening the page reads what is too old
    "fc_free": True,            # free games that were played count too
    "fc_private": True,         # also list people whose hours Steam does not show
    "fc_played": False,         # games: only those both have really played
    "fc_min_hours": 0,          # games: at least one of the two has so many hours
    "fc_skip_games": "",        # AppIDs that never count
    "fc_most": 0,               # people read in one go, 0 = all
    "fc_pause": 1,              # seconds between two people
    "fc_hours": 24,             # their hours count this long
    "fc_hidden": [],            # SteamIDs that are never asked
}
LIMITS = {"fc_min_hours": (0, 10000), "fc_most": (0, 2000), "fc_pause": (0, 60), "fc_hours": (1, 720)}
CHOICES = {"fc_by": MEASURES, "fc_view": VIEWS}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``fc_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is True if not default else value is not False
        elif key in LIMITS:
            low, high = LIMITS[key]
            out[key] = int(max(low, min(high, mk.to_number(value, default))))
        elif key in CHOICES:
            out[key] = value if value in CHOICES[key] else default
        else:
            out[key] = value
    out["fc_skip_games"] = ", ".join(str(n) for n in sorted(mk.app_ids(out["fc_skip_games"])))
    hidden = out["fc_hidden"] if isinstance(out["fc_hidden"], (list, tuple)) else []
    out["fc_hidden"] = sorted({str(i) for i in hidden if valid_id(str(i))})
    return out


# -- Steam -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Friend:
    id: str
    name: str = ""
    open: bool = True

    @property
    def title(self) -> str:
        return self.name or self.id


@dataclass(frozen=True)
class Played:
    minutes: int = 0
    recent: int = 0             # in the last two weeks


class Client(FriendClient):
    """Friend list, names and hours."""

    def everyone(self, steam_id: str) -> list[Friend]:
        out = {i: Friend(i, open=False) for i in self.friend_ids(steam_id)}
        for p in self.players(out):
            i = str(p.get("steamid"))
            if i in out:
                out[i] = Friend(i, str(p.get("personaname") or ""), p.get("communityvisibilitystate") == OPEN_PROFILE)
        return list(out.values())

    def games(self, steam_id: str, free: bool, names: bool = False) -> Optional[tuple[dict[int, Played], dict[int, str]]]:
        """(hours, names if wanted); ``None`` = Steam does not show the games."""
        data = self._get("GetOwnedGames/v1/", SERVICE, steamid=steam_id, include_played_free_games=str(int(free)),
                         include_appinfo=str(int(names)), skip_unvetted_apps="0")
        box = data.get("response") if isinstance(data, dict) else None
        rows = box.get("games") if isinstance(box, dict) else None
        if not isinstance(rows, list):
            return ({}, {}) if isinstance(box, dict) and box.get("game_count") == 0 else None
        hours, titles = {}, {}
        for g in rows:
            try:
                appid = int(g["appid"])
                hours[appid] = Played(max(0, int(g.get("playtime_forever") or 0)), max(0, int(g.get("playtime_2weeks") or 0)))
                if names:
                    titles[appid] = str(g.get("name") or f"App {appid}")
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
        return hours, titles


# -- what was read ---------------------------------------------------------------------------------
@dataclass(frozen=True)
class Shelf:
    """The games of one person as Steam had them at ``time``."""
    time: float = 0.0
    state: str = NEW
    games: Mapping[int, Played] = field(default_factory=dict)


def shelf_of(games: Optional[Mapping[int, Played]], now: float) -> Shelf:
    """Steam has a switch that hides only the hours: then all games are there, each with 0 minutes."""
    if games is None:
        return Shelf(now, PRIVATE)
    return Shelf(now, NO_HOURS if games and not any(p.minutes for p in games.values()) else OK, dict(games))


def _shelf_from(raw: Any) -> Optional[Shelf]:
    if not isinstance(raw, dict) or raw.get("state") not in READ:
        return None
    games = {}
    for appid, row in (raw["games"].items() if isinstance(raw.get("games"), dict) else ()):
        try:
            games[int(appid)] = Played(int(row[0]), int(row[1]))
        except (TypeError, ValueError, IndexError, KeyError):
            continue
    return Shelf(float(mk.to_number(raw.get("time"), 0.0)), raw["state"], games)


class Book:
    """The friends of one account and their hours, in the cache database."""

    def __init__(self, path: Path, steam_id: str) -> None:
        self.path, self.steam_id = path, str(steam_id)
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {})
        if not isinstance(raw, dict) or raw.get("steam_id") != self.steam_id:       # somebody else's friends
            raw = {}

        def part(name: str) -> dict:
            return raw[name] if isinstance(raw.get(name), dict) else {}
        self.free = raw.get("free") is not False
        self.friends_time = float(mk.to_number(raw.get("friends_time"), 0.0))
        self.friends = {i: Friend(i, str(f[0]), bool(f[1])) for i, f in part("friends").items()
                        if valid_id(i) and isinstance(f, list) and len(f) == 2}
        self.names = {int(a): str(n) for a, n in part("names").items() if a.isdigit()}
        self.shelves = {i: s for i, p in part("people").items() if valid_id(i) and (s := _shelf_from(p)) is not None}

    def look_again(self) -> bool:
        """The cache overview emptied it: what was in memory does not come back."""
        if self._seen == cache_store.generation(self.path):
            return False
        self._read()
        return True

    def save(self) -> None:
        cache_store.save(self.path, {
            "steam_id": self.steam_id, "free": self.free, "friends_time": self.friends_time,
            "friends": {i: [f.name, f.open] for i, f in self.friends.items()},
            "names": {str(a): n for a, n in self.names.items()},
            "people": {i: {"time": s.time, "state": s.state, "games": {str(a): [p.minutes, p.recent] for a, p in s.games.items()}}
                       for i, s in self.shelves.items()}})

    def shelf(self, steam_id: str) -> Shelf:
        return self.shelves.get(steam_id) or Shelf()


# -- comparing -------------------------------------------------------------------------------------
def with_live(mine: Mapping[int, Played], live: Iterable[Any]) -> dict[int, Played]:
    """The own hours with what running games have added since Steam was asked. Never a game Steam did not count."""
    out = dict(mine)
    for g in live:
        old = out.get(g.appid)
        more = g.playtime_minutes - old.minutes if old is not None else 0
        if more > 0:
            out[g.appid] = Played(old.minutes + more, old.recent + more)
    return out


def _value(p: Played, by: str) -> int:
    return p.recent if by == RECENT else p.minutes


@dataclass(frozen=True)
class Row:
    """One person in the list; ``place`` 0 = Steam shows no hours."""
    id: str
    name: str
    state: str
    time: float = 0.0
    me: bool = False
    place: int = 0
    minutes: int = 0
    recent: int = 0
    games: int = 0
    shared: int = 0
    ahead: int = 0              # minutes more than I have, by the chosen measure

    @property
    def counted(self) -> bool:
        return self.state == OK


def ranking(me: Friend, mine: Shelf, friends: Iterable[Friend], shelves: Mapping[str, Shelf],
            opts: Mapping[str, Any]) -> list[Row]:
    """Everybody, best first; people without hours at the end. Equal hours share a place."""
    skip, by, own = mk.app_ids(opts["fc_skip_games"]), opts["fc_by"], set(mine.games)

    def row(f: Friend, shelf: Shelf, is_me: bool) -> Row:
        games = {a: p for a, p in shelf.games.items() if a not in skip}
        return Row(f.id, f.title, shelf.state, shelf.time, is_me, 0, sum(p.minutes for p in games.values()),
                   sum(p.recent for p in games.values()), len(games), 0 if is_me else len(own.intersection(games)))

    def value(r: Row) -> int:
        return r.recent if by == RECENT else r.minutes
    rows = [row(me, mine, True)] if mine.state == OK else []
    rows += [row(f, shelves.get(f.id) or Shelf(), False) for f in friends]
    counted = sorted((r for r in rows if r.counted), key=lambda r: (-value(r), not r.me, r.name.casefold(), r.id))
    base = next((value(r) for r in counted if r.me), None)
    out: list[Row] = []
    for n, r in enumerate(counted, 1):
        same = bool(out) and value(out[-1]) == value(r)
        out.append(replace(r, place=out[-1].place if same else n, ahead=value(r) - base if base is not None else 0))
    if opts["fc_private"]:
        order = (NEW, ERROR, NO_HOURS, PRIVATE)
        out += sorted((r for r in rows if not r.counted), key=lambda r: (order.index(r.state), r.name.casefold(), r.id))
    return out


def around(rows: Iterable[Row]) -> tuple[Optional[Row], Optional[Row], Optional[Row]]:
    """(who is next above me, I, who is next below me)"""
    counted = [r for r in rows if r.counted]
    at = next((i for i, r in enumerate(counted) if r.me), None)
    if at is None:
        return None, None, None
    above = [r for r in counted[:at] if r.ahead > 0]
    return above[-1] if above else None, counted[at], counted[at + 1] if at + 1 < len(counted) else None


@dataclass(frozen=True)
class Together:
    """One game two people own."""
    appid: int
    name: str
    mine: int
    theirs: int

    @property
    def ahead(self) -> int:
        """Minutes I have more."""
        return self.mine - self.theirs


def together(mine: Mapping[int, Played], theirs: Mapping[int, Played], names: Mapping[int, str],
             opts: Mapping[str, Any]) -> list[Together]:
    skip, by, least = mk.app_ids(opts["fc_skip_games"]), opts["fc_by"], opts["fc_min_hours"] * 60
    out = []
    for appid in mine.keys() & theirs.keys() - skip:
        a, b = _value(mine[appid], by), _value(theirs[appid], by)
        if max(a, b) >= least and (not opts["fc_played"] or a and b):
            out.append(Together(appid, names.get(appid, f"App {appid}"), a, b))
    return sorted(out, key=lambda g: (-max(g.mine, g.theirs), g.name.casefold(), g.appid))


@dataclass(frozen=True)
class GameRow:
    """One of my games among everybody who owns it."""
    appid: int
    name: str
    mine: int
    place: int
    owners: int                 # with me
    best: str                   # name of the friend with the most hours, "" = nobody played it
    best_minutes: int


def by_game(mine: Mapping[int, Played], friends: Iterable[Friend], shelves: Mapping[str, Shelf],
            names: Mapping[int, str], opts: Mapping[str, Any]) -> list[GameRow]:
    """My games that at least one friend owns too, the most played first."""
    skip, by, least = mk.app_ids(opts["fc_skip_games"]), opts["fc_by"], opts["fc_min_hours"] * 60
    found: dict[int, list[tuple[int, str]]] = {}
    for f in friends:
        shelf = shelves.get(f.id)
        if shelf is not None and shelf.state == OK:
            for appid, p in shelf.games.items():
                if appid in mine and appid not in skip:
                    found.setdefault(appid, []).append((_value(p, by), f.title))
    out = []
    for appid, others in found.items():
        own = _value(mine[appid], by)
        best, name = min(others, key=lambda o: (-o[0], o[1].casefold()))
        if max(own, best) < least or opts["fc_played"] and not (own and best):
            continue
        out.append(GameRow(appid, names.get(appid, f"App {appid}"), own, 1 + sum(n > own for n, _name in others),
                           len(others) + 1, name if best else "", best))
    return sorted(out, key=lambda g: (-max(g.mine, g.best_minutes), g.name.casefold(), g.appid))


# -- reading ---------------------------------------------------------------------------------------
class Reader:
    """A reading thread that can be stopped. ``changed`` is called from it. The rest says :meth:`_work`."""
    thread_name = "friends"

    def __init__(self) -> None:
        self.changed: Callable[[], Any] = lambda: None
        self.done = self.total = 0
        self.error = ""                 # key | closed | limit | offline | unknown
        self._halt = threading.Event()
        self._thread: Optional[threading.Thread] = None

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self, everything: bool = False, only: Iterable[str] = ()) -> bool:
        """``everything``: also what is still fresh; ``only``: just these people."""
        if self.running:
            return False
        self._halt.clear()
        self.done = self.total = 0
        self.error = ""
        self._thread = threading.Thread(target=self._run, args=(everything, tuple(only)), name=self.thread_name, daemon=True)
        self._thread.start()
        return True

    def stop(self) -> None:
        self._halt.set()

    def join(self, seconds: float = 30.0) -> None:
        thread = self._thread           # the thread itself clears it at its end
        if thread is not None:
            thread.join(seconds)

    def _run(self, everything: bool, only: tuple[str, ...]) -> None:
        try:
            self._work(everything, only)
        except FriendsClosed:
            self.error = "closed"
        except mk.MarketError as exc:
            self.error = exc.code if exc.code in ("limit", "offline") else "unknown"
        except Exception:  # noqa: BLE001 - a broken answer must not leave the page waiting for ever
            self.error = "unknown"
        finally:
            self._thread = None
            self.changed()

    def _work(self, everything: bool, only: tuple[str, ...]) -> None:
        raise NotImplementedError


class Desk(Reader):
    """Reads the friends of one account."""
    thread_name = "friend-hours"

    def __init__(self, path: Path, steam_id: str, settings: Callable[[], Any], live: Callable[[], Iterable[Any]] = tuple,
                 client: Callable[[str], Any] = Client, clock: Callable[[], float] = time.time) -> None:
        super().__init__()
        self.book = Book(path, steam_id)
        self._settings, self._live, self._client, self._clock = settings, live, client, clock
        self._rules = mk.Cleaned(options_from, DEFAULTS)
        self._list_too = False

    def start(self, everything: bool = False, only: Iterable[str] = (), friends: bool = False) -> bool:
        """``friends``: ask who the friends are as well, although only some of them are read."""
        if self.running:
            return False
        self._list_too = friends
        return super().start(everything, only)

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self._settings())

    @property
    def me(self) -> str:
        return self.book.steam_id

    def friends(self) -> list[Friend]:
        away = {*self.options["fc_hidden"], self.me}
        return sorted((f for f in list(self.book.friends.values()) if f.id not in away),
                      key=lambda f: (f.title.casefold(), f.id))

    def mine(self) -> Shelf:
        shelf = self.book.shelf(self.me)
        return replace(shelf, games=with_live(shelf.games, self._live()))

    def young(self, when: float) -> bool:
        return 0 <= self._clock() - when < self.options["fc_hours"] * 3600

    def known(self, steam_id: str) -> bool:
        """Read, and not too long ago."""
        shelf = self.book.shelf(steam_id)
        return shelf.state not in (NEW, ERROR) and self.young(shelf.time)

    @property
    def fresh(self) -> bool:
        """Nothing here is too old."""
        self.book.look_again()
        return self.book.free == self.options["fc_free"] and self.young(self.book.friends_time) and all(
            self.known(i) for i in (self.me, *(f.id for f in self.friends())))

    def _work(self, everything: bool, only: tuple[str, ...]) -> None:
        book, opts = self.book, self.options
        book.look_again()
        key = str(getattr(self._settings(), "api_key", "") or "").strip()
        if not key:
            self.error = "key"
            return
        client = self._client(key)
        if book.free != opts["fc_free"]:        # two ways of counting must not stand side by side
            book.free, book.shelves = opts["fc_free"], {}
        if not book.friends_time or self._list_too or not only and (everything or not self.young(book.friends_time)):
            book.friends = {f.id: f for f in client.everyone(self.me)}
            book.shelves = {i: s for i, s in book.shelves.items() if i in book.friends or i == self.me}
            book.friends_time = self._clock()
            book.save()
            self.changed()
        people = [Friend(self.me), *sorted(self.friends(), key=lambda f: book.shelf(f.id).time)]
        wanted = [f for f in people if (f.id in only if only else everything or not self.known(f.id))]
        if opts["fc_most"] and not only:
            wanted = wanted[:opts["fc_most"] + (wanted[:1] == people[:1])]
        self.total = len(wanted)
        asked = False
        try:
            for f in wanted:
                if self._halt.is_set() or asked and self._halt.wait(opts["fc_pause"]):
                    return
                asked = self._read_person(client, f, opts, bool(only))
                self.done += 1
                if self.done % SAVE_EVERY == 0:
                    book.save()
                self.changed()
        finally:
            if self.done:
                book.save()

    def _read_person(self, client: Any, f: Friend, opts: Mapping[str, Any], by_hand: bool) -> bool:
        """Was Steam asked? A profile that is closed as a whole needs no question."""
        book, is_me = self.book, f.id == self.me
        if not (f.open or by_hand):
            book.shelves[f.id] = Shelf(self._clock(), PRIVATE)
            return False
        try:
            answer = client.games(f.id, opts["fc_free"], is_me)
        except FriendsClosed:
            if is_me:                   # the key itself is refused, the others would fail as well
                raise
            answer = None
        except mk.MarketError as exc:
            if is_me or exc.code in ("limit", "offline"):
                raise
            book.shelves[f.id] = replace(book.shelf(f.id), time=self._clock(), state=ERROR)
            return True
        shelf = shelf_of(answer[0] if answer else None, self._clock())
        if is_me and answer:            # my own hours are never hidden from my own key
            book.names, shelf = answer[1], replace(shelf, state=OK)
        book.shelves[f.id] = shelf
        return True


class Seat:
    """One desk for the window and the phones (v3.2.1); another account gets a new one. Any thread."""

    def __init__(self, settings: Callable[[], Any], live: Callable[[], Iterable[Any]], path: Callable[[], Path]) -> None:
        self._settings, self._live, self._path = settings, live, path
        self._lock = threading.Lock()
        self.desk: Optional[Desk] = None

    def get(self) -> Optional[Desk]:
        """``None`` = no account is known."""
        steam_id = str(getattr(self._settings(), "steam_id", "") or "").strip()
        with self._lock:
            if self.desk is not None and self.desk.me != steam_id:
                self.desk.stop()
                self.desk = None
            if self.desk is None and steam_id:
                self.desk = Desk(self._path(), steam_id, self._settings, self._live)
            return self.desk

    def stop(self) -> None:
        desk = self.desk
        if desk is not None:
            desk.stop()

    @property
    def running(self) -> bool:
        desk = self.desk
        return desk is not None and desk.running
