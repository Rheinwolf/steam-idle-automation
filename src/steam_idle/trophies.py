"""The trophy cabinet (v3.4.3): the rarest achievements of the whole library – rules only, no window and no thread in here.

Steam says for up to 100 games in one question which achievements somebody has and how many players worldwide have each of them.
From that come the rarest ones, a sum of points and how they spread over the steps from "nearly everybody" to "nearly nobody".

The points are this program's own: an achievement that 100 % of the players have gives 1, 10 % give 10, 1 % gives 100 and 0.1 % or
less gives 1000. So one really rare one weighs as much as a thousand that come by themselves.

Unlocking with this program costs no skill. ``helped`` are the games it did that in; they can be left out, for the list and for the sums.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
import zlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import safe_store
from .library import TOP_ACHIEVEMENTS_URL

FILE = "trophies.json"
VERSION = 1
KEPT = 3000                 # so many of the rarest are remembered, and as many again of the games without help
KEPT_PER_GAME = 50          # … of one game, so a game with thousands of achievements does not fill the cabinet
NEWS_KEPT = 200
NAMED = 1 << 32             # from here on the number is made from the name: Steam did not send one
DAY = 86400.0
STEPS = (1.0, 5.0, 10.0, 25.0, 100.0)       # up to … % of the players
KEY, NET, LIMIT, CHANGED, PRIVATE = "key", "net", "limit", "changed", "private"
NONE, OWN, ALL = TELL = ("none", "own", "all")

SWITCHES = {"trophy_on": False, "trophy_own": False, "trophy_zero": True, "trophy_secret": True, "trophy_desktop": True, "trophy_phone": True}
CHOICES = {"trophy_tell": (TELL, NONE)}
# key: (default, least, most)
LIMITS = {"trophy_hours": (24, 1, 336), "trophy_days": (30, 1, 365), "trophy_most": (0, 0, 10_000), "trophy_per_game": (0, 0, KEPT_PER_GAME), "trophy_batch": (50, 5, 100)}
NUMBERS = {"trophy_rare": (5.0, 0.1, 50.0), "trophy_pause": (1.0, 0.5, 30.0)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``trophy_*`` settings, checked. ``source`` = Settings or a map."""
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
    skip = get("trophy_skip", [])
    out["trophy_skip"] = sorted({a for a in skip if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(skip, (list, tuple, set, frozenset)) else []
    return out


def points(percent: float) -> float:
    """1 for what everybody has, 1000 for what one in a thousand has."""
    return 100.0 / max(0.1, min(100.0, percent))


def step(percent: float) -> int:
    """Place in :data:`STEPS`, 0 = the rarest."""
    return next(i for i, most in enumerate(STEPS) if percent <= most or most == STEPS[-1])


# -- what Steam says -----------------------------------------------------------------------------------
class TrophyError(Exception):
    """``code``: key, net, limit, changed, private"""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Trophy:
    """One unlocked achievement."""
    appid: int
    stat: int                   # Steam's own number of it: a group of 32 …
    bit: int                    # … and the place in there
    name: str
    text: str
    hidden: bool
    percent: float

    @property
    def id(self) -> tuple[int, int, int]:
        return self.appid, self.stat, self.bit


@dataclass(frozen=True)
class Sheet:
    """One game as Steam answered. ``unlocked`` counts those without a percentage, too."""
    appid: int
    unlocked: int
    total: int
    trophies: tuple[Trophy, ...] = ()


def _whole(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def _percent(value: Any) -> Optional[float]:
    try:
        number = float(str(value).replace(",", "."))
        return number if 0.0 <= number <= 100.0 else None
    except ValueError:
        return None


def _trophy(appid: int, a: Mapping[str, Any]) -> Optional[Trophy]:
    percent, name = _percent(a.get("player_percent_unlocked")), str(a.get("name") or "").strip()
    if percent is None:
        return None
    stat, bit = _whole(a.get("statid")), _whole(a.get("bit"))
    if not a.get("statid") or bit > 31:         # not what Steam sends today; the name tells them apart as well
        stat, bit = zlib.crc32(name.encode("utf-8")) | NAMED, 0
    return Trophy(appid, stat, bit, name, str(a.get("desc") or "").strip(), bool(a.get("hidden")), percent)


def parse(payload: Any) -> dict[int, Sheet]:
    """The answer of ``GetTopAchievementsForGames``."""
    answer = payload.get("response") if isinstance(payload, Mapping) else None
    games = answer.get("games") if isinstance(answer, Mapping) else None
    out: dict[int, Sheet] = {}
    for g in games if isinstance(games, list) else ():
        appid = _whole(g.get("appid")) if isinstance(g, Mapping) else 0
        if appid:
            rows = [a for a in g.get("achievements") or () if isinstance(a, Mapping)] if isinstance(g.get("achievements") or [], list) else []
            found = {t.id: t for t in (_trophy(appid, a) for a in rows) if t is not None}
            total = _whole(g.get("total_achievements"))
            out[appid] = Sheet(appid, min(len(rows), total) if total else 0, total, tuple(found.values()) if total else ())
    return out


def fetch(api_key: str, steam_id: str, appids: Iterable[int], language: str = "english", timeout: float = 60.0, opener: Any = None) -> dict[int, Sheet]:
    """At most 100 games. A game Steam says nothing about is missing in the answer."""
    ask = {"key": api_key.strip(), "steamid": steam_id, "language": language, "max_achievements": 10000, "format": "json"}
    query = urllib.parse.urlencode({**ask, **{f"appids[{i}]": a for i, a in enumerate(appids)}})
    request = urllib.request.Request(f"{TOP_ACHIEVEMENTS_URL}?{query}", headers={"User-Agent": "steam-idle-automation"})
    try:
        with (opener or urllib.request.urlopen)(request, timeout=timeout) as answer:
            body = answer.read()
        if not body.strip():
            raise TrophyError(LIMIT)            # that is how Steam says "too many questions" at times
        payload = json.loads(body.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise TrophyError(KEY if exc.code in (401, 403) else LIMIT if exc.code == 429 else NET) from None    # ``from None``: the address carries the key
    except (OSError, ValueError):
        raise TrophyError(NET) from None
    found = parse(payload)
    if any(s.unlocked for s in found.values()) and not any(s.trophies for s in found.values()):
        raise TrophyError(CHANGED)              # Steam no longer says how rare they are
    return found


# -- what is remembered --------------------------------------------------------------------------------
@dataclass
class Game:
    """What is known about one game. The sums count every achievement, also those that are not in the list."""
    at: float = 0.0
    lib: int = 0                # how many the library knew of when Steam was asked
    unlocked: int = 0
    total: int = 0
    steps: tuple[int, ...] = (0,) * len(STEPS)
    zeros: int = 0              # … of the first step: Steam says 0.0 %
    points: float = 0.0         # with them
    rarest: float = -1.0        # above 0.0 %, -1 = none
    seen: dict[int, int] = field(default_factory=dict)      # {stat: bits}: which ones were there already

    @classmethod
    def of(cls, sheet: Sheet, at: float, lib: int) -> "Game":
        steps, seen = [0] * len(STEPS), {}      # type: ignore[var-annotated]
        for x in sheet.trophies:
            steps[step(x.percent)] += 1
            seen[x.stat] = seen.get(x.stat, 0) | 1 << x.bit
        return cls(at, lib, sheet.unlocked, sheet.total, tuple(steps), sum(x.percent == 0 for x in sheet.trophies),
                   round(sum(points(x.percent) for x in sheet.trophies), 1), min((x.percent for x in sheet.trophies if x.percent > 0), default=-1.0), seen)

    def knows(self, x: Trophy) -> bool:
        return bool(self.seen.get(x.stat, 0) >> x.bit & 1)

    def misses(self, x: Trophy) -> bool:
        """It was not there last time. One that only its name tells apart is only missed if the names were known in this language."""
        return not self.knows(x) and (x.stat < NAMED or not self.unlocked or any(stat >= NAMED for stat in self.seen))


@dataclass(frozen=True)
class News:
    """Came between two looks."""
    trophy: Trophy
    at: float


@dataclass
class Book:
    """The cabinet of one account."""
    at: float = 0.0             # the last look that got to its end
    language: str = ""
    games: dict[int, Game] = field(default_factory=dict)
    trophies: dict[tuple[int, int, int], Trophy] = field(default_factory=dict)
    news: list[News] = field(default_factory=list)

    def speak(self, language: str) -> None:
        """The names come in the language of the program. In another one all games are asked again, bit by bit."""
        if language != self.language:
            self.language = language
            for g in self.games.values():
                g.at = 0.0
                # without Steam's numbers the name tells them apart, and that is another one now
                g.seen = {stat: bits for stat, bits in g.seen.items() if stat < NAMED}

    def due(self, counts: Mapping[int, Optional[int]], days: int, now: float, every: Collection[int] = ()) -> list[int]:
        """Games to ask about: new ones, those with another number of achievements, and all of them again after ``days`` days, as the
        percentages change slowly. ``every``: these in any case. The oldest first, so a look that is stopped goes on there.
        A count of ``None``: the library does not know it, which is usual as long as the achievements mode has not run."""
        out = []
        for appid, unlocked in counts.items():
            known = self.games.get(appid)
            if known is None:
                if unlocked is None or unlocked > 0 or appid in every:
                    out.append((0.0, appid))
            elif unlocked is not None and known.lib != unlocked or appid in every or (unlocked is None or unlocked or known.unlocked) and not 0 <= now - known.at < days * DAY:
                out.append((known.at, appid))
        return [appid for _at, appid in sorted(out)]

    def note_empty(self, totals: Mapping[int, int], now: float) -> None:
        """Games the library knows to be without a single achievement yet. Nobody asks Steam about them, and their first one is news."""
        for appid, total in totals.items():
            if appid not in self.games:
                self.games[appid] = Game(now, total=total)

    def learn(self, found: Mapping[int, Sheet], counts: Mapping[int, Optional[int]], now: float, begun: Collection[int] = ()) -> list[Trophy]:
        """Returns what has come since the game was asked about last. ``begun``: played for the first time after the last look, so
        everything in there has come since then, too."""
        fresh: list[Trophy] = []
        taken: list[Sheet] = []
        for appid, sheet in found.items():
            before = self.games.get(appid)
            count = counts.get(appid)
            if before is not None and before.unlocked and not sheet.unlocked and (count or count is None and not sheet.total):
                continue                        # the library says otherwise: a hiccup, and later all of them would count as new
            if before is None:
                fresh += sheet.trophies if appid in begun else ()
            elif before.total:
                fresh += [x for x in sheet.trophies if before.misses(x)]
            self.games[appid] = Game.of(sheet, now, sheet.unlocked if count is None else count)
            taken.append(sheet)
        gone = {sheet.appid for sheet in taken}
        self.trophies = {i: x for i, x in self.trophies.items() if i[0] not in gone}
        for sheet in taken:
            rows = sorted(sheet.trophies, key=_rarity)
            # 0.0 % can be switched off, so it must not take the place of the others
            self.trophies.update((x.id, x) for x in (*rows[:KEPT_PER_GAME], *[x for x in rows if x.percent > 0][:KEPT_PER_GAME]))
        again = {x.id for x in fresh}               # locked and unlocked once more: only the last time counts
        self.news = [News(x, now) for x in sorted(fresh, key=_rarity)] + [n for n in self.news if n.trophy.id not in again]
        del self.news[NEWS_KEPT:]
        return fresh

    def tidy(self, owned: Optional[Collection[int]], helped: Collection[int]) -> None:
        """Only the rarest stay, those of the games without help beside them. ``owned``: games that left the library go."""
        if owned is not None:
            self.games = {a: g for a, g in self.games.items() if a in owned}
            self.trophies = {i: x for i, x in self.trophies.items() if i[0] in owned}
            self.news = [n for n in self.news if n.trophy.appid in owned]
        rows = sorted(self.trophies.values(), key=_rarity)
        # 0.0 % can be switched off, so it must not take the place of the others
        keep = {x.id for pick in _PICKS for x in [x for x in rows if pick(x, helped)][:KEPT]}
        self.trophies = {x.id: x for x in rows if x.id in keep}


_PICKS: tuple[Callable[[Trophy, Collection[int]], bool], ...] = (
    lambda _x, _helped: True, lambda x, _helped: x.percent > 0,
    lambda x, helped: x.appid not in helped, lambda x, helped: x.percent > 0 and x.appid not in helped)


def _rarity(x: Trophy) -> tuple[float, str, tuple[int, int, int]]:
    return x.percent, x.name.casefold(), x.id


# -- what is shown -------------------------------------------------------------------------------------
@dataclass(frozen=True)
class GameRow:
    appid: int
    unlocked: int
    total: int
    points: int
    rare: int                   # up to 5 %
    rarest: float               # -1 = unknown


@dataclass(frozen=True)
class Cabinet:
    """The answer for one place, with the options and the hidden games of it."""
    trophies: tuple[Trophy, ...] = ()       # the rarest on top
    games: tuple[GameRow, ...] = ()         # most points on top
    news: tuple[News, ...] = ()             # the newest on top
    unlocked: int = 0
    points: int = 0
    steps: tuple[int, ...] = (0,) * len(STEPS)
    perfect: int = 0            # games with all achievements
    left_out: int = 0           # games with achievements that the options leave out


def cabinet(book: Book, o: Mapping[str, Any], gone: Collection[int] = (), helped: Collection[int] = ()) -> Cabinet:
    skip, zero, most, each = set(o["trophy_skip"]), o["trophy_zero"], o["trophy_most"], o["trophy_per_game"]
    rows, steps, games, left_out, perfect = [], [0] * len(STEPS), set(), 0, 0
    for appid, g in book.games.items():
        if not g.unlocked or appid in gone:
            continue
        if appid in skip or most and g.total > most or o["trophy_own"] and appid in helped:
            left_out += 1
            continue
        games.add(appid)
        off = 0 if zero else g.zeros
        for i, n in enumerate(g.steps):
            steps[i] += n - (off if i == 0 else 0)
        perfect += g.total > 0 and g.unlocked >= g.total
        rows.append(GameRow(appid, g.unlocked - off, g.total, round(g.points - off * points(0.0)), sum(g.steps[:2]) - off, 0.0 if zero and g.zeros else g.rarest))
    shown: list[Trophy] = []
    count: dict[int, int] = {}
    for x in sorted(book.trophies.values(), key=_rarity):
        if x.appid in games and (zero or x.percent > 0) and (not each or count.get(x.appid, 0) < each):
            count[x.appid] = count.get(x.appid, 0) + 1
            shown.append(x)
    news = tuple(n for n in book.news if n.trophy.appid in games and (zero or n.trophy.percent > 0))
    return Cabinet(tuple(shown), tuple(sorted(rows, key=lambda r: (-r.points, r.appid))), news,
                   sum(r.unlocked for r in rows), sum(r.points for r in rows), tuple(steps), perfect, left_out)


def worth_telling(fresh: Iterable[Trophy], o: Mapping[str, Any], helped: Collection[int]) -> list[Trophy]:
    """The new ones a message is for, the rarest first."""
    if o["trophy_tell"] == NONE:
        return []
    skip = set(o["trophy_skip"])
    return sorted((x for x in fresh if x.percent <= o["trophy_rare"] and x.appid not in skip and (o["trophy_zero"] or x.percent > 0)
                   and (o["trophy_tell"] == ALL or x.appid not in helped)), key=_rarity)


# -- the file ------------------------------------------------------------------------------------------
def _to(x: Trophy) -> list[Any]:
    return [x.appid, x.stat, x.bit, x.percent, int(x.hidden), x.name, x.text]


def _from(raw: Any) -> Optional[Trophy]:
    if not isinstance(raw, list) or len(raw) < 7 or not _whole(raw[0]):
        return None
    percent, bit = _percent(raw[3]), _whole(raw[2])
    return Trophy(_whole(raw[0]), _whole(raw[1]), bit, str(raw[5]), str(raw[6]), bool(raw[4]), percent) if percent is not None and bit <= 31 else None


def _game(raw: Any) -> Optional[Game]:
    if not isinstance(raw, list) or len(raw) < 9 or not isinstance(raw[4], list) or len(raw[4]) != len(STEPS) or not isinstance(raw[8], Mapping):
        return None
    rarest = _percent(raw[7])
    try:
        total = float(raw[6])
    except (TypeError, ValueError):
        return None
    return Game(float(_whole(raw[0])), _whole(raw[1]), _whole(raw[2]), _whole(raw[3]), tuple(map(_whole, raw[4])), _whole(raw[5]), total if 0 <= total < 1e12 else 0.0,
                -1.0 if rarest is None else rarest, {int(s): _whole(bits) for s, bits in raw[8].items() if str(s).isdecimal()})


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, Mapping) else None
    out: dict[str, Book] = {}
    for account, b in accounts.items() if isinstance(accounts, Mapping) else ():
        if not isinstance(b, Mapping):
            continue
        games, rows, news = (b.get(k) for k in ("games", "trophies", "news"))
        known = {int(a): _game(g) for a, g in games.items() if str(a).isdecimal()} if isinstance(games, Mapping) else {}
        trophies = [x for x in map(_from, rows if isinstance(rows, list) else ()) if x is not None]
        came = [News(x, float(_whole(n[0]))) for n in news if isinstance(n, list) and len(n) == 2 and (x := _from(n[1])) is not None] if isinstance(news, list) else []
        out[str(account)] = Book(float(_whole(b.get("at"))), str(b.get("language") or ""), {a: g for a, g in known.items() if g is not None}, {x.id: x for x in trophies}, came[:NEWS_KEPT])
    return out


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "accounts": {account: {
        "at": int(b.at), "language": b.language,
        "games": {str(a): [int(g.at), g.lib, g.unlocked, g.total, list(g.steps), g.zeros, g.points, g.rarest, {str(s): bits for s, bits in g.seen.items()}] for a, g in b.games.items()},
        "trophies": [_to(x) for x in b.trophies.values()], "news": [[int(n.at), _to(n.trophy)] for n in b.news]} for account, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books))


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: of every game the side that asked last. The next look mends the rest."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if second.at > first.at or second.at == first.at and newer:
            first, second = second, first
        book = Book(first.at, first.language, dict(first.games), dict(first.trophies))
        if first.language != second.language:        # the names of the other side are in another language, so they are asked again
            second.speak(first.language)
        for appid, g in second.games.items():
            if appid not in first.games or g.at > first.games[appid].at:
                book.games[appid] = g
                book.trophies = {i: x for i, x in book.trophies.items() if i[0] != appid}
                book.trophies.update({i: x for i, x in second.trophies.items() if i[0] == appid})
        news = {n.trophy.id: n for n in (*second.news, *first.news)}
        book.news = sorted(news.values(), key=lambda n: (-n.at, n.trophy.percent))[:NEWS_KEPT]
        out[account] = book
    return books_to(out)
