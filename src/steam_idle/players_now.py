"""How many people are playing the games of the library right now (v3.5.2) – rules only, no window and no thread in here.

Steam says for one game per question how many people have it running at this moment. It keeps no history that could be asked for, so
"usual" is the middle of the program's own daily best numbers, and the highest number is the highest one this program has seen. Whether
nobody plays a game any more or Steam does not count it are two different answers, and they stay two different things.

A game that wakes up or falls asleep counts after a second look some hours later says the same: at four in the morning every game is quiet.
"""
from __future__ import annotations

import http.client
import json
import statistics
import urllib.error
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import safe_store
from .catalog import USER_AGENT

FILE = "players_now.json"
VERSION = 1
URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={}"
NOT_COUNTED = 42                                    # Steam's number for "no match"
DAY = 86400.0
KEEP = 90 * DAY                                     # so long a game stays known that is not in the library any more
NEWS_KEPT = 300
ENOUGH = 3                                          # days before today, below that nobody can say what is usual
CROWD, ALIVE, TINY, ALONE, EMPTY, UNKNOWN = STATES = ("crowd", "alive", "tiny", "alone", "empty", "unknown")
WAKE, FALL = MOODS = ("wake", "fall")
NET, LIMIT, CHANGED = "net", "limit", "changed"
NONE, BOTH = "none", "both"
TELL = (NONE, WAKE, FALL, BOTH)
MOST, LEAST, CHANGE, NAME, HOURS = ORDERS = ("most", "least", "change", "name", "hours")

SWITCHES = {"players_on": True, "players_played": False, "players_apps": False, "players_tools": False, "players_demos": False, "players_family": True, "players_desktop": True, "players_phone": True}
CHOICES = {"players_tell": (TELL, NONE), "players_order": (ORDERS, MOST)}
# key: (default, least, most)
LIMITS = {"players_hours": (24, 3, 336), "players_batch": (200, 20, 2000), "players_tiny": (20, 2, 1000), "players_big": (10_000, 100, 1_000_000), "players_rise": (200, 20, 5000),
          "players_fall": (70, 20, 95), "players_least": (50, 1, 100_000), "players_days": (14, 3, 60), "players_sure": (3, 0, 72), "players_keep": (60, 7, 365)}
NUMBERS = {"players_pause": (1.5, 0.5, 30.0)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``players_*`` settings, checked. ``source`` = Settings or a map."""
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
    skip = get("players_skip", [])
    out["players_skip"] = sorted({a for a in skip if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(skip, (list, tuple, set, frozenset)) else []
    return out


# -- what Steam says -----------------------------------------------------------------------------------
class PlayersError(Exception):
    """``code``: net, limit, changed"""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def fetch(appid: int, opener: Callable[..., Any] = urllib.request.urlopen) -> Optional[int]:
    """How many people play it now, without a key. ``None`` = Steam does not count this one. Raises :class:`PlayersError`."""
    request = urllib.request.Request(URL.format(int(appid)), headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener(request, timeout=30) as answer:
            raw = answer.read()
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise PlayersError(LIMIT) from None
        if exc.code != 404:
            raise PlayersError(NET) from None
        try:
            raw = exc.read()            # "not counted" comes as a 404 with a proper answer inside
        except (OSError, http.client.HTTPException):
            raise PlayersError(NET) from None
    except (OSError, http.client.HTTPException):
        raise PlayersError(NET) from None
    try:
        body = json.loads(raw.decode("utf-8", errors="replace"))["response"]
        if body["result"] == NOT_COUNTED:
            return None
        n = body["player_count"]
    except (ValueError, KeyError, TypeError):
        raise PlayersError(CHANGED) from None
    if body["result"] != 1 or not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise PlayersError(CHANGED)
    return n


# -- what is remembered --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Fact:
    """What is known about one game."""
    n: int = -1                 # players at the last look, -1 = Steam does not count it
    at: float = 0.0
    peak: int = 0               # the most this program has seen …
    peak_at: float = 0.0        # … and when
    mine: bool = False          # this PC was running it at that moment
    mood: str = ""              # wake or fall, "" = as usual …
    mood_at: float = 0.0        # … since that look …
    base: int = 0               # … measured against this usual number
    told: bool = False          # a second look has said the same
    days: tuple[tuple[int, int], ...] = ()      # (day, best number of that day), the oldest first


@dataclass(frozen=True)
class News:
    appid: int
    kind: str                   # wake or fall
    at: float
    n: int
    usual: int


def usual(days: Iterable[tuple[int, int]], today: int, window: int) -> Optional[int]:
    """The middle of the last ``window`` days before today. ``None`` = too few of them to say so."""
    past = [n for day, n in days if today - window <= day < today]
    return round(statistics.median(past)) if len(past) >= ENOUGH else None


def window(o: Mapping[str, Any]) -> int:
    """How many days count for what is usual. Whoever looks once a week has three numbers only after three weeks (v3.5.4)."""
    return max(o["players_days"], -(-o["players_hours"] // 24) * (ENOUGH + 1))


def mood(n: int, base: Optional[int], o: Mapping[str, Any]) -> str:
    """Far from what is usual, both in percent and in heads: from one player to four is no rush."""
    if base is None or n < 0 or abs(n - base) < o["players_least"]:
        return ""
    if n > base and n >= base * (1 + o["players_rise"] / 100):
        return WAKE
    return FALL if n < base and n <= base * (1 - o["players_fall"] / 100) else ""


@dataclass
class Book:
    """The numbers are the same for every account, so there is one book for all."""
    at: float = 0.0             # the last look that got to its end
    facts: dict[int, Fact] = field(default_factory=dict)
    news: list[News] = field(default_factory=list)

    def due(self, games: Mapping[int, Any], o: Mapping[str, Any], now: float, age: Optional[float] = None, mute: Collection[int] = ()) -> list[int]:
        """Games to ask about: new ones, old answers and those that wait for the second look. The oldest first, so a stopped look goes on
        there; among the new ones those that are really played. ``age``: ask again after so many seconds, whatever the option says.
        ``mute``: Steam had no answer about them last time, so they wait at the end of the line and hold up nobody (v3.5.4)."""
        out = []
        for appid, g in games.items():
            f = self.facts.get(appid)
            wait = o["players_hours"] * 3600 if age is None else age
            if f is None or not 0 <= now - f.at < wait or f.mood and not f.told and not 0 <= now - f.mood_at < o["players_sure"] * 3600:
                out.append((appid in mute, f.at if f is not None else 0.0, -getattr(g, "recent_minutes", 0), -getattr(g, "playtime_minutes", 0), appid))
        return [row[-1] for row in sorted(out)]

    def learn(self, appid: int, n: Optional[int], now: float, o: Mapping[str, Any], mine: bool = False) -> Optional[News]:
        """Returns what is new about this game."""
        f, today = self.facts.get(appid) or Fact(), int(now // DAY)
        if n is None:
            self.facts[appid] = replace(f, n=-1, at=now, mine=mine, mood="", mood_at=0.0, base=0, told=False)
            return None
        days = {day: best for day, best in f.days if today - max(o["players_keep"], window(o) + 1) < day <= today}
        normal = usual(days.items(), today, window(o))
        now_mood, base = mood(n, normal, o), normal or 0
        days[today] = max(n, days.get(today, 0))
        # the clock may have been set back: a mood from the future starts anew
        same = bool(now_mood) and now_mood == f.mood and f.mood_at <= now
        since = f.mood_at if same else now if now_mood else 0.0
        told = bool(now_mood) and (same and f.told or now - since >= o["players_sure"] * 3600)
        peak, peak_at = (n, now) if n > f.peak or not f.peak_at else (f.peak, f.peak_at)
        self.facts[appid] = Fact(n, now, peak, peak_at, mine, now_mood, since, base if now_mood else 0, told, tuple(sorted(days.items())))
        if not told or same and f.told:
            return None
        fresh = News(appid, now_mood, now, n, base)
        self.news = [fresh, *self.news][:NEWS_KEPT]
        return fresh

    def tidy(self, ids: Collection[int], now: float) -> None:
        """Games that left the library go, but not at once: Steam now and then only names a part of the library."""
        self.facts = {a: f for a, f in self.facts.items() if a in ids or f.at > now - KEEP}
        self.news = [n for n in self.news if n.appid in self.facts]


# -- what is shown -------------------------------------------------------------------------------------
def state(f: Fact, o: Mapping[str, Any]) -> str:
    if f.n < 0:
        return UNKNOWN
    if f.n <= 1:
        return ALONE if f.n and f.mine else TINY if f.n else EMPTY
    return CROWD if f.n >= max(o["players_big"], o["players_tiny"]) else TINY if f.n < o["players_tiny"] else ALIVE


@dataclass(frozen=True)
class Row:
    """One game."""
    appid: int
    name: str
    state: str
    n: int                      # -1 = not counted
    usual: Optional[int]        # None = not known yet
    peak: int
    peak_at: float
    at: float
    mood: str = ""              # only when a second look has said the same
    minutes: int = 0

    @property
    def change(self) -> Optional[int]:
        """Percent above or below the usual number. ``None`` also when usually nobody plays it: there is no percentage of nothing."""
        return round((self.n - self.usual) * 100 / self.usual) if self.usual and self.n >= 0 else None


@dataclass(frozen=True)
class Shelf:
    rows: tuple[Row, ...] = ()
    news: tuple[News, ...] = ()
    players: int = 0            # in all games together
    waiting: int = 0            # far from usual, but the second look is still to come

    def count(self, key: str) -> int:
        return sum(key in (r.state, r.mood) for r in self.rows)


def shelf(book: Book, o: Mapping[str, Any], names: Mapping[int, str], minutes: Mapping[int, int], now: float, gone: Collection[int] = ()) -> Shelf:
    """``names`` and ``minutes``: the library, ``gone``: hidden games."""
    left, today, out, waiting = {*gone, *o["players_skip"]}, int(now // DAY), [], 0
    for appid, name in names.items():
        f = book.facts.get(appid)
        if f is None or appid in left:
            continue
        waiting += bool(f.mood) and not f.told
        out.append(Row(appid, name or f"App {appid}", state(f, o), f.n, usual(f.days, today, window(o)), f.peak, f.peak_at, f.at,
                       f.mood if f.told else "", minutes.get(appid, 0)))
    title: Callable[[Row], Any] = lambda r: r.name.casefold()  # noqa: E731
    order: Callable[[Row], Any] = {
        MOST: lambda r: (-r.n, title(r)), LEAST: lambda r: (r.n < 0, r.n, title(r)), NAME: title, HOURS: lambda r: (-r.minutes, title(r)),
        # from nobody to somebody is the biggest change there is
        CHANGE: lambda r: (0, -r.n, title(r)) if r.usual == 0 and r.n > 0 else (2, 0, title(r)) if r.change is None else (1, -abs(r.change), title(r))}[o["players_order"]]
    return Shelf(tuple(sorted(out, key=order)), tuple(n for n in book.news if n.appid in names and n.appid not in left), sum(max(0, r.n) for r in out), waiting)


# -- the file ------------------------------------------------------------------------------------------
def _whole(value: Any, least: int = 0) -> int:
    try:
        return max(least, int(value))
    except (TypeError, ValueError, OverflowError):
        return least


def _fact(raw: Any) -> Optional[Fact]:
    if not isinstance(raw, list) or len(raw) < 10 or not _whole(raw[1]):
        return None
    line = raw[9] if isinstance(raw[9], list) else []
    days = {_whole(day): _whole(n) for day, n in zip(line[::2], line[1::2])}
    kind = raw[5] if raw[5] in MOODS else ""
    return Fact(_whole(raw[0], -1), float(_whole(raw[1])), _whole(raw[2]), float(_whole(raw[3])), bool(raw[4]), kind, float(_whole(raw[6])) if kind else 0.0,
                _whole(raw[7]) if kind else 0, bool(kind and raw[8]), tuple(sorted(days.items())))


def _news(raw: Any) -> Optional[News]:
    if not isinstance(raw, list) or len(raw) < 5 or not _whole(raw[0]) or raw[1] not in MOODS:
        return None
    return News(_whole(raw[0]), raw[1], float(_whole(raw[2])), _whole(raw[3]), _whole(raw[4]))


def book_from(raw: Any) -> Book:
    if not isinstance(raw, Mapping):
        return Book()
    games, news = raw.get("games"), raw.get("news")
    facts = {int(a): _fact(f) for a, f in games.items() if str(a).isdecimal()} if isinstance(games, Mapping) else {}
    return Book(float(_whole(raw.get("at"))), {a: f for a, f in facts.items() if f is not None and a > 0},
                [n for n in map(_news, news if isinstance(news, list) else ()) if n is not None][:NEWS_KEPT])


def book_to(book: Book) -> dict[str, Any]:
    return {"version": VERSION, "at": int(book.at),
            "games": {str(a): [f.n, int(f.at), f.peak, int(f.peak_at), int(f.mine), f.mood, int(f.mood_at), f.base, int(f.told), [x for day in f.days for x in day]] for a, f in book.facts.items()},
            "news": [[n.appid, n.kind, int(n.at), n.n, n.usual] for n in book.news]}


def load(path: Path) -> Book:
    return book_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, book: Book) -> None:
    safe_store.atomic_write_json(path, book_to(book))


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: of every game the last answer, the highest number and the days of both."""
    a, b = book_from(theirs), book_from(ours)
    book = Book(max(a.at, b.at), dict(a.facts))
    for appid, f in b.facts.items():
        mine = a.facts.get(appid)
        if mine is None:
            book.facts[appid] = f
            continue
        late, early = (f, mine) if f.at > mine.at or f.at == mine.at and newer else (mine, f)
        days = dict(early.days)
        for day, n in late.days:
            days[day] = max(n, days.get(day, 0))
        top = max((late, early), key=lambda x: x.peak)
        book.facts[appid] = replace(late, peak=top.peak, peak_at=top.peak_at, days=tuple(sorted(days.items())))
    book.news = sorted({(n.appid, n.kind, n.at): n for n in (*b.news, *a.news)}.values(), key=lambda n: -n.at)[:NEWS_KEPT]
    return book_to(book)
