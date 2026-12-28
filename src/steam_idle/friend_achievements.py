"""Achievements compared with the own Steam friends (v3.2.6): the rules and what is read, no window.

Who the friends are and which games they play comes from :mod:`friend_hours`; this module adds how many achievements
everybody has. Steam counts them for up to 100 games in one question, and only games that were played are asked, so
even a big library costs a handful of questions per person. Later on only games with new playtime are asked again.
Which achievements somebody has is asked for one game at a time, when that game is opened, and is not kept on disk.

Everything comes from Steam's official Web API and only what Steam shows to everybody. It is kept on this computer: no
names or numbers go to the log or the AI interface, and to a paired phone only over the encrypted line and only when
``remote_friend_achievements`` allows it.
"""
from __future__ import annotations

import threading
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, friend_hours as fh, market as mk
from .card_swap import API as USER_API, FriendsClosed, valid_id
from .library import parse_achievement_progress
from .unlock_pacing import parse_friend_times

STATS_API = USER_API.replace("ISteamUser/", "ISteamUserStats/")
DOC_FILE = "friend_achievements.json"       # a document in steam_cache.db
LOOKS, LOOKING = 12, 3                      # games opened from a phone: answers kept · questions at the same time
BATCH = 100                                 # games Steam counts in one question
NEW, OK, PRIVATE, ERROR = fh.NEW, fh.OK, fh.PRIVATE, fh.ERROR
UNLOCKED, PERFECT, AVERAGE = "unlocked", "perfect", "average"
MEASURES = (UNLOCKED, PERFECT, AVERAGE)
VIEWS = fh.VIEWS
ALL, THEIRS, MINE, BOTH, NOBODY = "all", "theirs", "mine", "both", "nobody"
SHOWS = (ALL, THEIRS, MINE)                 # games: all | the friend has more | I have more
PICKS = (ALL, THEIRS, MINE, BOTH, NOBODY)   # achievements of one game: who has them

DEFAULTS: dict[str, Any] = {
    "fa_by": UNLOCKED,          # the places count: unlocked | perfect (games at 100 %) | average (completion of started games)
    "fa_view": fh.FRIENDS,      # what opens first: friends | together | games
    "fa_show": ALL,             # one friend: all games | theirs (the friend has more) | mine (I have more)
    "fa_open": True,            # opening the page reads what is too old
    "fa_started": False,        # games: only those both have at least one achievement in
    "fa_min_total": 0,          # games: only from so many achievements
    "fa_unplayed": False,       # also ask about games without playtime
    "fa_secret": False,         # show the text of hidden achievements
    "fa_single": 50,            # should Steam refuse to count many games at once: so many one by one, per person
    "fa_most": 0,               # people read in one go, 0 = all
    "fa_pause": 1,              # seconds between two questions
    "fa_hours": 72,             # what was read counts this long
}
LIMITS = {"fa_min_total": (0, 5000), "fa_single": (0, 500), "fa_most": (0, 2000), "fa_pause": (0, 60), "fa_hours": (1, 720)}
CHOICES = {"fa_by": MEASURES, "fa_view": VIEWS, "fa_show": SHOWS}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``fa_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is True if not default else value is not False
        elif key in LIMITS:
            low, high = LIMITS[key]
            out[key] = int(max(low, min(high, mk.to_number(value, default))))
        else:
            out[key] = value if value in CHOICES[key] else default
    return out


# -- Steam -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Achievement:
    name: str                   # the name inside the game
    title: str
    text: str = ""
    hidden: bool = False
    percent: float = 0.0        # of all owners


def parse_list(payload: Any) -> list[Achievement]:
    """The achievements of one game from ``GetGameAchievements``."""
    box = payload.get("response") if isinstance(payload, Mapping) else None
    rows = box.get("achievements") if isinstance(box, Mapping) else None
    out = []
    for a in rows if isinstance(rows, list) else ():
        if isinstance(a, Mapping) and a.get("internal_name"):
            name = str(a["internal_name"])
            out.append(Achievement(name, str(a.get("localized_name") or name), str(a.get("localized_desc") or ""),
                                   a.get("hidden") is True, float(mk.to_number(a.get("player_percent_unlocked"), 0.0))))
    return out


class Client(fh.Client):
    """Counts for many games at once, and one game in full."""

    def counts(self, steam_id: str, appids: Iterable[int]) -> dict[int, tuple[int, int]]:
        """``{appid: (unlocked, all)}`` for at most :data:`BATCH` games."""
        data = self._get("GetTopAchievementsForGames/v1/", fh.SERVICE, steamid=steam_id, max_achievements="10000",
                         **{f"appids[{n}]": str(a) for n, a in enumerate(appids)})
        return parse_achievement_progress(data) if isinstance(data, dict) else {}

    def achievements(self, appid: int, language: str) -> list[Achievement]:
        return parse_list(self._get("GetGameAchievements/v1/", fh.SERVICE, appid=str(appid), language=language))

    def unlocked(self, steam_id: str, appid: int) -> Optional[dict[str, int]]:
        """``{name: when}``, 0 = Steam does not know when; ``None`` = Steam does not show them."""
        try:
            data = self._get("GetPlayerAchievements/v1/", STATS_API, steamid=steam_id, appid=str(appid))
        except FriendsClosed:
            return None
        except mk.MarketError as exc:
            if exc.detail == "HTTP 400":        # Steam's answer for a game without achievements
                return {}
            raise
        return parse_friend_times(data) if isinstance(data, dict) else {}


# -- what was read ---------------------------------------------------------------------------------
@dataclass(frozen=True)
class Sheet:
    """The achievements of one person: ``{appid: (unlocked, minutes played when asked)}``."""
    time: float = 0.0
    state: str = NEW
    games: Mapping[int, tuple[int, int]] = field(default_factory=dict)

    def count(self, appid: int) -> int:
        return self.games.get(appid, (0, 0))[0]


class Book:
    """What was read for one account, in the cache database. ``totals``: achievements per game, the same for everybody."""

    def __init__(self, path: Path, steam_id: str) -> None:
        self.path, self.steam_id = path, str(steam_id)
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {})
        if not isinstance(raw, dict) or raw.get("steam_id") != self.steam_id:
            raw = {}
        self.totals: dict[int, int] = {}
        for appid, n in _items(raw.get("totals")):
            if appid.isdigit() and isinstance(n, int):
                self.totals[int(appid)] = max(0, n)
        self.sheets: dict[str, Sheet] = {}
        for i, p in _items(raw.get("people")):
            if valid_id(i) and isinstance(p, dict) and p.get("state") in (OK, PRIVATE, ERROR):
                games = {int(a): (int(g[0]), int(g[1])) for a, g in _items(p.get("games")) if a.isdigit()
                         and isinstance(g, list) and len(g) == 2 and all(isinstance(n, int) for n in g)}
                self.sheets[i] = Sheet(float(mk.to_number(p.get("time"), 0.0)), p["state"], games)

    def look_again(self) -> bool:
        """The cache overview emptied it: what was in memory does not come back."""
        if self._seen == cache_store.generation(self.path):
            return False
        self._read()
        return True

    def save(self) -> None:
        cache_store.save(self.path, {
            "steam_id": self.steam_id, "totals": {str(a): n for a, n in self.totals.items()},
            "people": {i: {"time": s.time, "state": s.state, "games": {str(a): list(g) for a, g in s.games.items()}}
                       for i, s in self.sheets.items()}})

    def sheet(self, steam_id: str) -> Sheet:
        return self.sheets.get(steam_id) or Sheet()


def _items(box: Any) -> list[tuple[str, Any]]:
    return [(str(k), v) for k, v in box.items()] if isinstance(box, dict) else []


# -- comparing -------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One person in the list; ``place`` 0 = nothing to count."""
    id: str
    name: str
    state: str
    me: bool = False
    place: int = 0
    unlocked: int = 0
    perfect: int = 0
    average: float = 0.0        # %
    started: int = 0
    shared: int = 0             # games with achievements we both own
    ahead: float = 0            # more than I have, by the chosen measure

    @property
    def counted(self) -> bool:
        return self.state == OK


def ranking(me: fh.Friend, friends: Iterable[fh.Friend], book: Book, shelves: Mapping[str, fh.Shelf], skip: Iterable[int],
            opts: Mapping[str, Any], private: bool = True) -> list[Row]:
    """Everybody, best first; people without numbers at the end. Equal numbers share a place."""
    left_out, by, totals = set(skip), opts["fa_by"], dict(book.totals)

    def owned(steam_id: str) -> set[int]:
        shelf = shelves.get(steam_id)
        return {a for a in shelf.games if totals.get(a) and a not in left_out} if shelf is not None else set()
    mine = owned(me.id)

    def row(f: fh.Friend) -> Row:
        sheet = book.sheet(f.id)
        parts = [(min(n, totals[a]), totals[a]) for a, (n, _m) in sheet.games.items() if n and totals.get(a) and a not in left_out]
        return Row(f.id, f.title, sheet.state, f.id == me.id, 0, sum(n for n, _all in parts), sum(n == every for n, every in parts),
                   round(100 * sum(n / every for n, every in parts) / len(parts), 1) if parts else 0.0, len(parts),
                   0 if f.id == me.id else len(mine & owned(f.id)))
    rows = ([row(me)] if book.sheet(me.id).state == OK else []) + [row(f) for f in friends]
    counted = sorted((r for r in rows if r.counted), key=lambda r: (-getattr(r, by), not r.me, r.name.casefold(), r.id))
    base = next((getattr(r, by) for r in counted if r.me), None)
    out: list[Row] = []
    for n, r in enumerate(counted, 1):
        same = bool(out) and getattr(out[-1], by) == getattr(r, by)
        out.append(replace(r, place=out[-1].place if same else n, ahead=round(getattr(r, by) - base, 1) if base is not None else 0))
    if private:
        order = (NEW, ERROR, PRIVATE)
        out += sorted((r for r in rows if not r.counted), key=lambda r: (order.index(r.state), r.name.casefold(), r.id))
    return out


@dataclass(frozen=True)
class Together:
    """One game two people own."""
    appid: int
    name: str
    total: int
    mine: int
    theirs: int

    @property
    def ahead(self) -> int:
        """Achievements the friend has more."""
        return self.theirs - self.mine


def _wanted(total: int, a: int, b: int, opts: Mapping[str, Any]) -> bool:
    return total > 0 and total >= opts["fa_min_total"] and (not opts["fa_started"] or bool(a and b))


def together(mine: Iterable[int], theirs: Iterable[int], me: Sheet, friend: Sheet, totals: Mapping[int, int],
             names: Mapping[int, str], skip: Iterable[int], opts: Mapping[str, Any]) -> list[Together]:
    """The games both own; ``mine`` and ``theirs`` are their AppIDs. The biggest lead of the friend first."""
    out = []
    for appid in set(mine) & set(theirs) - set(skip):
        total = totals.get(appid, 0)
        a, b = min(me.count(appid), total), min(friend.count(appid), total)
        if _wanted(total, a, b, opts) and (a or b):
            out.append(Together(appid, names.get(appid, f"App {appid}"), total, a, b))
    return sorted(out, key=lambda g: (-g.ahead, -max(g.mine, g.theirs), g.name.casefold(), g.appid))


def pick(rows: Iterable[Together], show: str) -> list[Together]:
    return [g for g in rows if show == ALL or (g.ahead > 0 if show == THEIRS else g.ahead < 0)]


@dataclass(frozen=True)
class GameRow:
    """One of my games among everybody who owns it."""
    appid: int
    name: str
    total: int
    mine: int
    place: int
    owners: int                 # with me
    best: str                   # name of the friend with the most, "" = nobody has any
    best_count: int
    best_id: str = ""


def by_game(mine: Iterable[int], friends: Iterable[fh.Friend], book: Book, shelves: Mapping[str, fh.Shelf],
            names: Mapping[int, str], skip: Iterable[int], opts: Mapping[str, Any]) -> list[GameRow]:
    """My games with achievements that at least one friend owns too, most unlocked first."""
    left_out, own, me = set(skip), set(mine), book.sheet(book.steam_id)
    found: dict[int, list[tuple[int, str, str]]] = {}
    for f in friends:
        sheet, shelf = book.sheet(f.id), shelves.get(f.id)
        if sheet.state == OK and shelf is not None:
            for appid in shelf.games:
                if appid in own and appid not in left_out and book.totals.get(appid):
                    found.setdefault(appid, []).append((sheet.count(appid), f.title, f.id))
    out = []
    for appid, others in found.items():
        total = book.totals[appid]
        count, name, who = min(others, key=lambda o: (-o[0], o[1].casefold(), o[2]))
        a, b = min(me.count(appid), total), min(count, total)
        if _wanted(total, a, b, opts) and (a or b):
            out.append(GameRow(appid, names.get(appid, f"App {appid}"), total, a, 1 + sum(min(n, total) > a for n, _t, _i in others),
                               len(others) + 1, name if b else "", b, who if b else ""))
    return sorted(out, key=lambda g: (-max(g.mine, g.best_count), g.name.casefold(), g.appid))


# -- one game, one achievement after the other -----------------------------------------------------
@dataclass(frozen=True)
class Line:
    """``None`` = not unlocked, 0 = unlocked, but Steam does not know when."""
    what: Achievement
    mine: Optional[int]
    theirs: Optional[int]

    @property
    def group(self) -> str:
        if self.mine is None:
            return NOBODY if self.theirs is None else THEIRS
        return MINE if self.theirs is None else BOTH


def lines(what: Iterable[Achievement], mine: Mapping[str, int], theirs: Mapping[str, int]) -> list[Line]:
    """First what only the friend has, the most common one on top: that is the easiest to catch up on."""
    order = (THEIRS, NOBODY, BOTH, MINE)
    return sorted((Line(a, mine.get(a.name), theirs.get(a.name)) for a in what),
                  key=lambda r: (order.index(r.group), -r.what.percent, r.what.title.casefold()))


@dataclass(frozen=True)
class Game:
    """Answer for one game. ``mine`` and ``theirs`` are ``None`` when Steam does not show them."""
    appid: int
    what: tuple[Achievement, ...] = ()
    mine: Optional[Mapping[str, int]] = None
    theirs: Optional[Mapping[str, int]] = None
    error: str = ""             # key | limit | offline | unknown


# -- reading ---------------------------------------------------------------------------------------
class Desk(fh.Reader):
    """Reads the achievements of one account and its friends, one question after the other."""
    thread_name = "friend-achievements"

    def __init__(self, path: Path, hours: fh.Desk, settings: Callable[[], Any], client: Callable[[str], Any] = Client,
                 local: Callable[[str, int], Optional[dict[str, int]]] = lambda _id, _appid: None) -> None:
        """``local``: my own unlocked ones from the files on this computer, for a profile that is closed."""
        super().__init__()
        self.hours, self.book = hours, Book(path, hours.me)
        self._settings, self._client, self._local, self._clock = settings, client, local, hours._clock
        self._rules = mk.Cleaned(options_from, DEFAULTS)
        self._kept: dict[Any, Any] = {}         # games that were opened, until the program ends or "read again"
        self._asked = False
        self._looks: dict[tuple[int, str, str], Optional[Game]] = {}    # None = on its way
        self._looks_lock = threading.Lock()

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self._settings())

    @property
    def me(self) -> str:
        return self.hours.me

    @property
    def skip(self) -> set[int]:
        return mk.app_ids(self.hours.options["fc_skip_games"])

    def friends(self) -> list[fh.Friend]:
        return self.hours.friends()

    def known(self, steam_id: str) -> bool:
        sheet = self.book.sheet(steam_id)
        return sheet.state not in (NEW, ERROR) and 0 <= self._clock() - sheet.time < self.options["fa_hours"] * 3600

    @property
    def fresh(self) -> bool:
        self.book.look_again()
        return bool(self.hours.book.friends_time) and all(self.known(i) for i in (self.me, *(f.id for f in self.friends())))

    def _key(self) -> str:
        return str(getattr(self._settings(), "api_key", "") or "").strip()

    def stop(self) -> None:
        super().stop()
        self.hours.stop()

    def _work(self, everything: bool, only: tuple[str, ...]) -> None:
        book = self.book
        if not self._key():
            self.error = "key"
            return
        if not self._read_hours(everything, only):
            return
        opts = self.options
        book.look_again()
        friends = self.friends()
        if not only:
            left = {self.me, *self.hours.book.friends}
            book.sheets = {i: s for i, s in book.sheets.items() if i in left}
        people = [fh.Friend(self.me), *sorted(friends, key=lambda f: book.sheet(f.id).time)]
        wanted = [f for f in people if (f.id in only if only else everything or not self.known(f.id))]
        if opts["fa_most"] and not only:
            wanted = wanted[:opts["fa_most"] + (wanted[:1] == people[:1])]
        self.total, self._asked = len(wanted), False
        self._kept = {}
        with self._looks_lock:
            self._looks = {k: None for k, v in self._looks.items() if v is None}
        client = self._client(self._key())
        try:
            for f in wanted:
                if self._halt.is_set() or not self._read_person(client, f.id, everything or bool(only), opts):
                    return
                self.done += 1
                if self.done % fh.SAVE_EVERY == 0:
                    book.save()
                self.changed()
        finally:
            book.save()

    def _read_hours(self, everything: bool, only: tuple[str, ...]) -> bool:
        """Whom to ask about which game. The same reading may already run for the other page."""
        hours = self.hours
        while hours.running and not self._halt.is_set():
            hours.join(0.2)
        if self._halt.is_set():
            return False
        if everything or only or not hours.fresh:
            hours.start(everything, only)
            while hours.running:
                hours.join(0.5)                 # stop() also ends that reading
                self.changed()
        if hours.error:
            self.error = hours.error
        return not (hours.error or self._halt.is_set())

    def _wait(self, seconds: float) -> bool:
        """The pause before a question; False = stop."""
        go = not (self._halt.wait(seconds) if self._asked else self._halt.is_set())
        self._asked = True
        return go

    def _read_person(self, client: Any, steam_id: str, all_games: bool, opts: Mapping[str, Any]) -> bool:
        """False = stopped in the middle; then nothing of this person is kept."""
        book, shelf, old = self.book, self.hours.book.shelf(steam_id), self.book.sheet(steam_id)
        is_me = steam_id == self.me
        if shelf.state == fh.PRIVATE:
            book.sheets[steam_id] = Sheet(self._clock(), PRIVATE)
            return True
        if shelf.state in (fh.NEW, fh.ERROR):   # nothing is known about the games of this person
            book.sheets[steam_id] = replace(old, time=self._clock(), state=ERROR)
            return True
        # my own list also says which games have achievements at all; hidden hours are no hint what was played
        every = is_me or opts["fa_unplayed"] or shelf.state == fh.NO_HOURS
        games = {a: p.minutes for a, p in shelf.games.items() if (every or p.minutes) and (is_me or book.totals.get(a) != 0)}
        kept = {a: g for a, g in old.games.items() if a in shelf.games}
        blind = shelf.state == fh.NO_HOURS      # no minutes that could tell what was played since
        ask = [a for a, m in games.items() if is_me or all_games or blind or old.state != OK or a not in kept or kept[a][1] != m]
        ask.sort(key=lambda a: (-games[a], a))
        try:
            for start in range(0, len(ask), BATCH):
                if not self._wait(opts["fa_pause"]):
                    return False
                part = ask[start:start + BATCH]
                found = client.counts(steam_id, part)
                if not found and any(book.totals.get(a) for a in part):
                    raise mk.MarketError("unknown", "empty answer")     # never take that for "no achievements"
                for appid in part:              # a game Steam leaves out has no achievements
                    unlocked, total = found.get(appid, (0, 0))
                    if total or is_me or appid not in book.totals:
                        book.totals[appid] = total
                    kept[appid] = (unlocked if all_games else max(unlocked, kept.get(appid, (0, 0))[0]), games[appid])
            state = OK if is_me or any(n for n, _m in kept.values()) else self._look_closer(client, steam_id, ask, kept, opts)
            if not state:
                return False
        except FriendsClosed:
            if is_me:                           # the key itself is refused
                raise
            state, kept = PRIVATE, {}
        except mk.MarketError as exc:
            if is_me or exc.code in ("limit", "offline"):
                raise
            state, kept = ERROR, dict(old.games)
        book.sheets[steam_id] = Sheet(self._clock(), state, kept)
        return True

    def _look_closer(self, client: Any, steam_id: str, ask: list[int], kept: dict[int, tuple[int, int]],
                     opts: Mapping[str, Any]) -> str:
        """Not one achievement in any game: really none, or not shown? The most played games one by one tell.

        The first answer decides in nearly every case. Only when Steam knows achievements there that it did not count
        before, the next games are asked as well. "" = stopped."""
        some = [a for a in ask if self.book.totals.get(a)][:opts["fa_single"]]
        for n, appid in enumerate(some):
            if not self._wait(opts["fa_pause"]):
                return ""
            times = client.unlocked(steam_id, appid)
            if times is None:
                return PRIVATE
            kept[appid] = (len(times), kept[appid][1])
            if not times and not n:
                break
        return OK

    # -- one game ----------------------------------------------------------------------------------
    def look(self, appid: int, steam_id: str, language: str, again: bool = False) -> Game:
        """The achievements of one game for me and one friend. Asks Steam, so never call it from the window's thread."""
        key = self._key()
        if not key:
            return Game(appid, error="key")
        client = self._client(key)

        def ask(what: tuple, fn: Callable[[], Any]) -> Any:
            kept = self._kept               # a reading may put an empty one in its place meanwhile
            if again or what not in kept:
                kept[what] = fn()
            return kept[what]
        try:
            rows = tuple(ask(("list", appid, language), lambda: client.achievements(appid, language)))
            if not rows:
                return Game(appid)
            mine = ask((self.me, appid), lambda: client.unlocked(self.me, appid))
            if mine is None:
                mine = self._local(self.me, appid)
            return Game(appid, rows, mine, ask((steam_id, appid), lambda: client.unlocked(steam_id, appid)))
        except FriendsClosed:
            return Game(appid, error="unknown")
        except mk.MarketError as exc:
            return Game(appid, error=exc.code if exc.code in ("limit", "offline") else "unknown")

    def peek(self, appid: int, steam_id: str, language: str, again: bool = False) -> Optional[Game]:
        """:meth:`look` for a phone, which does not wait: ``None`` = Steam is being asked, come back in a moment."""
        what = (appid, steam_id, language)
        with self._looks_lock:
            if what in self._looks and (self._looks[what] is None or not again):
                return self._looks[what]
            if list(self._looks.values()).count(None) >= LOOKING:
                return None
            for old in [k for k, v in self._looks.items() if v is not None][:max(0, len(self._looks) - LOOKS + 1)]:
                del self._looks[old]
            self._looks.pop(what, None)
            self._looks[what] = None

        def ask() -> None:
            answer = Game(appid, error="unknown")
            try:
                answer = self.look(appid, steam_id, language, again)
            finally:
                with self._looks_lock:
                    self._looks[what] = answer
        threading.Thread(target=ask, name="friend-achievements-game", daemon=True).start()
        return None


class Seat:
    """The one desk of the program; another account gets a new one. Any thread."""

    def __init__(self, settings: Callable[[], Any], hours: Callable[[], Optional[fh.Desk]], path: Callable[[], Path],
                 local: Callable[[str, int], Optional[dict[str, int]]]) -> None:
        self._settings, self._hours, self._path, self._local = settings, hours, path, local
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
                self.desk = Desk(self._path(), hours, self._settings, local=self._local)
            return self.desk

    def stop(self) -> None:
        desk = self.desk
        if desk is not None and desk.running:
            desk.stop()

    @property
    def running(self) -> bool:
        desk = self.desk
        return desk is not None and desk.running
