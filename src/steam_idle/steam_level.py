"""The Steam level and the cheapest way to the next one (v3.3.5) – sums only, no window and no thread in here.

Steam's own rules (https://steamcommunity.com/tradingcards/faq/): a level of a card badge gives 100 XP, a level costs 100 XP up to
level 10, 200 up to level 20 and so on. Five more friends fit on the list with every level, a showcase comes every ten levels,
and booster packs drop 20 % more often for every ten levels.

Which cards are missing and what they cost is known by :mod:`card_buy`. Every badge level gives the same XP, and the next level
of a set never costs less than the one before. So taking the cheapest step again and again is the cheapest way there is.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Collection, Iterable, Mapping, Optional

from . import card_buy as cb, safe_store
from .market import Badge

URL = "https://api.steampowered.com/IPlayerService/GetBadges/v1/"
FILE = "steam_level.json"
VERSION = 1
BADGE_XP = 100
TOP = 5000                  # the highest goal that can be typed
DAYS_KEPT = 400
PACE_DAYS = 30              # the XP of so many days make the pace
PACE_LEAST = 7              # … once there are so many
NEXT, TEN, OWN = GOALS = ("next", "ten", "own")
DROPS, FOIL, LEVEL, SKIPPED, DEAR, SALE = OUT = ("drops", "foil", "level", "skipped", "dear", "sale")      # why a badge is not in the list
UP, AT_GOAL, NONE = TELL = ("up", "goal", "none")
KEY, NET, PRIVATE = "key", "net", "private"

SWITCHES = {"lv_on": False, "lv_foil": False, "lv_skip_drops": True, "lv_desktop": True, "lv_phone": True}
CHOICES = {"lv_goal": (GOALS, NEXT), "lv_tell": (TELL, UP)}
# key: (default, least, most)
LIMITS = {"lv_own": (100, 1, TOP), "lv_hours": (12, 1, 168), "lv_badge": (5, 1, 5), "lv_sets": (10, 1, 200)}
MONEY = {"lv_step": (0.0, 0.0, 1000.0), "lv_budget": (0.0, 0.0, 100_000.0)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``lv_*`` settings, checked. ``source`` = Settings or a map."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    for limits, whole in ((LIMITS, True), (MONEY, False)):
        for key, (default, low, high) in limits.items():        # type: ignore[attr-defined]
            try:
                number = float(get(key, default))
                out[key] = max(low, min(high, int(number) if whole else round(number, 2))) if number == number else default      # not NaN
            except (TypeError, ValueError, OverflowError):
                out[key] = default
    return out


# -- XP and levels -------------------------------------------------------------------------------------
def xp_for(level: int) -> int:
    """All XP that this level needs, from the very beginning."""
    tens, rest = divmod(max(0, level), 10)
    return BADGE_XP * (10 * tens * (tens + 1) // 2 + rest * (tens + 1))


def level_at(xp: int) -> int:
    low, high = 0, 1
    while xp_for(high) <= xp:
        low, high = high, high * 2
    while high - low > 1:
        middle = (low + high) // 2
        low, high = (middle, high) if xp_for(middle) <= xp else (low, middle)
    return low


def goal_from(level: int, o: Mapping[str, Any], wanted: int = 0) -> int:
    """The level to go for. ``wanted``: what somebody asks for right now, instead of the option."""
    if wanted > 0:
        return min(TOP, wanted)
    if o["lv_goal"] == OWN:
        return int(o["lv_own"])
    return (level // 10 + 1) * 10 if o["lv_goal"] == TEN else level + 1


def friends_at(level: int) -> int:
    """So many more friends than at level 0."""
    return 5 * level


def showcases_at(level: int) -> int:
    return level // 10


def booster_at(level: int) -> int:
    """Booster packs drop so many percent more often."""
    return 20 * (level // 10)


# -- what Steam says -----------------------------------------------------------------------------------
class LevelError(Exception):
    """``code``: key, net, private"""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Standing:
    """The level of one account."""
    level: int = 0
    xp: int = 0
    badges: int = 0
    cards_xp: int = 0           # from normal game badges
    foil_xp: int = 0
    rare: int = 0               # AppID of the badge that the fewest people have, 0 = none
    rare_people: int = 0        # … and how many have it
    rare_level: int = 0

    @property
    def other_xp(self) -> int:
        """Years at Steam, number of games, events …"""
        return max(0, self.xp - self.cards_xp - self.foil_xp)


def _whole(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def parse_badges(payload: Any, hidden: Collection[int] = ()) -> Standing:
    """The answer of ``GetBadges``. A profile that is not public gives an empty one."""
    answer = payload.get("response") if isinstance(payload, Mapping) else None
    if not isinstance(answer, Mapping) or "player_xp" not in answer:
        raise LevelError(PRIVATE)
    rows = [b for b in answer.get("badges") or [] if isinstance(b, Mapping)]
    games = [b for b in rows if _whole(b.get("appid"))]
    foil = [b for b in games if _whole(b.get("border_color"))]
    rare = min((b for b in games if _whole(b.get("scarcity")) and _whole(b["appid"]) not in hidden), key=lambda b: _whole(b["scarcity"]), default={})
    xp, all_xp, foil_xp = _whole(answer["player_xp"]), sum(_whole(b.get("xp")) for b in games), sum(_whole(b.get("xp")) for b in foil)
    return Standing(_whole(answer.get("player_level")) or level_at(xp), xp, len(rows), all_xp - foil_xp, foil_xp,
                    _whole(rare.get("appid")), _whole(rare.get("scarcity")), _whole(rare.get("level")))


def fetch(api_key: str, steam_id: str, hidden: Collection[int] = (), timeout: float = 30.0, opener: Any = urllib.request.urlopen) -> Standing:
    query = urllib.parse.urlencode({"key": api_key.strip(), "steamid": steam_id, "format": "json"})
    request = urllib.request.Request(f"{URL}?{query}", headers={"User-Agent": "steam-idle-automation"})
    try:
        with opener(request, timeout=timeout) as answer:
            payload = json.loads(answer.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise LevelError(KEY if exc.code in (401, 403) else NET) from None      # ``from None``: the address carries the key
    except (OSError, ValueError):
        raise LevelError(NET) from None
    return parse_badges(payload, hidden)


# -- the file ------------------------------------------------------------------------------------------
@dataclass
class Book:
    """What is remembered of one account."""
    at: float = 0.0
    now: Standing = field(default_factory=Standing)
    days: dict[str, int] = field(default_factory=dict)      # day: XP at its end
    told: int = 0               # the last level that was reported, 0 = none yet
    goal: int = 0               # … and the last goal

    def learn(self, standing: Standing, at: float) -> None:
        self.at, self.now = at, standing
        self.days[day(at)] = standing.xp
        self.days = dict(sorted(self.days.items())[-DAYS_KEPT:])

    def gained(self, now: float, days: int = PACE_DAYS) -> tuple[int, int]:
        """XP of the last ``days`` days, and how many days are really known."""
        first = day(now - days * 86400)
        known = [d for d in self.days if d >= first]
        if not known:
            return 0, 0
        start = min(known)
        span = round((_noon(day(now)) - _noon(start)) / 86400)
        return max(0, self.now.xp - self.days[start]), span

    def reached_on(self, goal: int, now: float) -> str:
        """The day of a goal at the pace of the last weeks, "" = nobody can tell."""
        xp, span = self.gained(now)
        left = xp_for(goal) - self.now.xp
        if xp <= 0 or span < PACE_LEAST or left <= 0:
            return ""
        wait = left * span / xp
        return day(now + wait * 86400) if wait < 36_500 else ""


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp))


def _noon(text: str) -> float:
    return time.mktime((*map(int, text.split("-")), 12, 0, 0, 0, 0, -1))        # type: ignore[arg-type]


def _is_day(text: Any) -> bool:
    try:
        time.strptime(text, "%Y-%m-%d")
        return len(text) == 10
    except (TypeError, ValueError):
        return False


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, Mapping) else None
    out: dict[str, Book] = {}
    for account, b in accounts.items() if isinstance(accounts, Mapping) else ():
        if not isinstance(b, Mapping):
            continue
        now, days = b.get("now"), b.get("days")
        standing = Standing(**{k: _whole(now.get(k)) for k in Standing.__dataclass_fields__}) if isinstance(now, Mapping) else Standing()
        out[str(account)] = Book(float(_whole(b.get("at"))), standing, {d: _whole(x) for d, x in sorted(days.items()) if _is_day(d)} if isinstance(days, Mapping) else {},
                                 _whole(b.get("told")), _whole(b.get("goal")))
    return out


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "accounts": {a: {"at": int(b.at), "now": dict(b.now.__dict__), "days": b.days, "told": b.told, "goal": b.goal} for a, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books), indent=1)


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: every day of both, and the newer look of each account."""
    a, b = books_from(theirs), books_from(ours)
    if not newer:
        a, b = b, a
    out = dict(b)
    for account, book in a.items():
        old = b.get(account)
        if old is not None:
            last = book if book.at >= old.at else old
            book = replace(last, days=dict(sorted({**old.days, **book.days}.items())[-DAYS_KEPT:]), told=max(old.told, book.told))
        out[account] = book
    return books_to(out)


# -- the cheapest way ----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Step:
    """One more level of one badge."""
    badge: Badge
    number: int                 # 1 = the next level of this badge
    cost: int = 0               # cents, 0 = all cards are there
    pieces: int = 0


@dataclass(frozen=True)
class Line:
    """All steps of one badge, as the list shows them."""
    badge: Badge
    count: int
    cost: int
    pieces: int
    current: bool = True        # its prices are young enough to buy by them
    opened: float = 0.0

    @property
    def key(self) -> str:
        return self.badge.key


@dataclass(frozen=True)
class Plan:
    level: int = 0
    goal: int = 0
    need_xp: int = 0
    need: int = 0               # badge levels up to the goal
    lines: tuple[Line, ...] = ()
    steps: int = 0
    free: int = 0               # steps that cost nothing
    cost: int = 0
    pieces: int = 0
    reaches: int = 0            # the level after all of these steps
    unpriced: tuple[str, ...] = ()      # sets whose prices nobody has asked for, the most promising first
    held: bool = False          # the budget ended it
    opened: tuple[str, ...] = ()        # Steam's page was opened for these and nobody has read them again: what was bought is not known
    out: Mapping[str, int] = field(default_factory=dict)        # one of OUT: how many badges are left out for it. Hidden games are not counted

    @property
    def why(self) -> tuple[tuple[str, int], ...]:
        """What to say when the list is shorter than the way: reasons and how many badges each of them holds back."""
        return () if self.short <= 0 or self.held else tuple((k, self.out[k]) for k in OUT if self.out.get(k))

    @property
    def short(self) -> int:
        """Badge levels for which there is no way yet."""
        return self.need - self.steps


def steps_of(badge: Badge, found: Optional[cb.CardSet], offers: Mapping[str, cb.Offers], top: int) -> tuple[list[Step], bool]:
    """The possible next levels of a badge, and whether everything about them is known."""
    left = top - badge.level
    if found is None or found.level != badge.level or not found.cards or not found.time:
        # not read yet or something has changed since. If Steam offers to craft it, that is one level for nothing
        return ([Step(badge, 1)] if badge.ready and left > 0 else []), left <= int(badge.ready)
    out: list[Step] = []
    before = pieces_before = 0
    for number in range(1, left + 1):
        cost = pieces = 0
        for card in found.cards:
            count = max(0, number - card.owned)
            if not count:
                continue
            if card.gone:
                return out, True
            offer = offers.get(card.hash_name) if card.hash_name else None
            if offer is None:
                return out, False
            if offer.pieces < count:        # not so many for sale
                return out, True
            cost, pieces = cost + (offer.cost(count) or 0), pieces + count
        out.append(Step(badge, number, cost - before, pieces - pieces_before))
        before, pieces_before = cost, pieces
    return out, True


def make_plan(standing: Standing, goal: int, desk: Optional[cb.Desk], o: Mapping[str, Any], gone: Collection[int] = (), skip: Collection[int] = ()) -> Plan:
    """The cheapest badge levels up to the goal. ``gone``: hidden games, ``skip``: games the person does not want cards for."""
    need_xp = max(0, xp_for(goal) - standing.xp)
    need = -(-need_xp // BADGE_XP)
    possible: list[Step] = []
    open_sets: list[Badge] = []
    out: dict[str, int] = {}
    book = desk.book if desk is not None else None
    if book is not None:
        book.look_again()
        for badge in list(book.badges.values()):
            top = min(o["lv_badge"], cb.TOP_LEVEL[badge.foil])
            if badge.appid in gone:
                continue
            if badge.level >= top:
                if badge.level < cb.TOP_LEVEL[badge.foil]:      # only the person's own limit ends it here
                    out[LEVEL] = out.get(LEVEL, 0) + 1
                continue
            found, known = steps_of(badge, book.sets.get(badge.key), book.offers, top)
            why = SKIPPED if badge.appid in skip else FOIL if badge.foil and not o["lv_foil"] else DROPS if badge.drops and o["lv_skip_drops"] else ""
            pays = not why
            own = [s for s in found if not s.cost or pays and (not o["lv_step"] or s.cost <= round(o["lv_step"] * 100))]
            possible += own
            if not own and (why or known):
                why = why or (DEAR if found else SALE)
                out[why] = out.get(why, 0) + 1
            if not known and pays:
                open_sets.append(badge)
    possible.sort(key=lambda s: (s.cost, s.badge.name.casefold(), s.badge.key, s.number))
    limit, spent, taken, held = round(o["lv_budget"] * 100), 0, [], False
    for step in possible[:need]:
        if limit and spent + step.cost > limit:
            held = True
            break
        spent += step.cost
        taken.append(step)
    groups: dict[str, list[Step]] = {}
    for step in taken:
        groups.setdefault(step.badge.key, []).append(step)
    lines = tuple(Line(own[0].badge, len(own), sum(s.cost for s in own), sum(s.pieces for s in own), not any(s.cost for s in own) or _current(desk, own),
                       book.opened.get(key, 0.0) if book is not None else 0.0) for key, own in groups.items())
    waiting = tuple(b.key for b in open_sets if book is not None and b.key in book.opened and b.key in book.sets and not book.sets[b.key].time)
    open_sets.sort(key=lambda b: (b.key not in waiting, b.missing, b.total, b.name.casefold(), b.key))
    return Plan(standing.level, goal, need_xp, need, lines, len(taken), sum(not s.cost for s in taken), spent, sum(s.pieces for s in taken),
                max(standing.level, level_at(standing.xp + BADGE_XP * len(taken))), tuple(b.key for b in open_sets), held, waiting, out)


def _row(desk: cb.Desk, badge: Badge, count: int) -> Optional[cb.Row]:
    """This set with the cards for ``count`` more levels, as :mod:`card_buy` puts it on Steam's page."""
    found = desk.book.sets.get(badge.key)
    if found is None or found.level != badge.level:
        return None
    needs = tuple(cb.Need(c, n, desk.book.offers.get(c.hash_name) if n and c.hash_name else None) for c in found.cards for n in (max(0, count - c.owned),))
    return cb.Row(badge, badge.level + count, None, needs, read=True)


def _current(desk: Optional[cb.Desk], steps: list[Step]) -> bool:
    row = _row(desk, steps[0].badge, len(steps)) if desk is not None else None
    return row is not None and desk is not None and desk.current(row)


def basket(desk: cb.Desk, lines: Iterable[Line]) -> list[cb.Row]:
    """What has to be bought for these lines."""
    rows = [_row(desk, line.badge, line.count) for line in lines if line.cost]
    return [r for r in rows if r is not None]
