"""The dice "What do I play today?" (v2.8.0): one or a few games of the own library, drawn by chance.

Which games may come up is decided with the conditions of the collection rules
(:mod:`collection_rules`): the simple choices of the page become such conditions, own ones can be added.

This program makes games look played that nobody ever saw. So with ``dice_real`` the time it idled
(:mod:`play_history`) is taken off the playtime first, and a "last played" that falls into an idle run
does not count. Only recorded runs can be taken off; idling with other tools looks like playing.

A game whose facts are missing (no store page, no known playthrough time) does not fit a condition
about them, unless ``dice_unknown`` says otherwise. No window code, and nothing here goes online.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, replace
from typing import Any, Iterable, Mapping, Optional

from . import collection_rules as cr
from .library import KIND_FAMILY, KIND_FREE, NO_GAMES, Game, wanted_kind
from .play_history import History, idled, idled_minutes

ANY = "any"
NEW, STARTED, FORGOTTEN = "new", "started", "forgotten"
STATES = (ANY, NEW, STARTED, FORGOTTEN)
# who plays -> Steam's store features (one of them is enough)
PLAYERS: dict[str, tuple[int, ...]] = {ANY: (), "solo": (2,), "coop": (9, 38, 39, 48), "couch": (24, 37, 39), "multi": (1, 36, 49, 47, 27)}
INSTALLED = (ANY, "yes", "no")
WEIGHTS = ("equal", NEW, "reviews", "short", FORGOTTEN)

# key -> (default, lowest, highest)
LIMITS: dict[str, tuple[float, float, float]] = {
    "dice_time": (0, 0, 500),               # playthrough takes at most … hours, 0 = never mind
    "dice_time_from": (0, 0, 500),          # ... and at least
    "dice_reviews": (0, 0, 100),            # at least … percent positive, 0 = never mind
    "dice_count": (1, 1, 6),
    "dice_new_hours": (1, 0, 100),          # up to this playtime a game counts as never really played
    "dice_rest_days": (180, 1, 3650),       # "forgotten": not touched for so long
    "dice_repeat": (20, 0, 500),            # the last … suggestions do not come up again
}
SWITCHES = {"dice_real": True, "dice_free": True, "dice_family": True, "dice_apps": False, "dice_tools": False, "dice_demos": False, "dice_other": False, "dice_unknown": False, "dice_animate": True}
CHOICES = {"dice_state": STATES, "dice_players": tuple(PLAYERS), "dice_installed": INSTALLED, "dice_weight": WEIGHTS, "dice_match": ("all", "any")}
KEEP = 500                      # that many suggestions are remembered
IDLE_EDGE = 900.0               # Steam notes the end of an idle run a little before or after we do
FORTNIGHT = 14 * 86400
PLAYED_LATELY = 30              # minutes of own play in two weeks: this game was not forgotten


# -- options -------------------------------------------------------------------------------------
def _ids(value: Any) -> list[int]:
    """Different AppIDs in their order."""
    out: dict[int, None] = {}
    for item in value if isinstance(value, (list, tuple)) else ():
        if str(item).isdigit() and int(item) > 0:
            out[int(item)] = None
    return list(out)


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, (default, low, high) in LIMITS.items():
        number = cr._number(get(key, default))
        out[key] = int(default if number is None else max(low, min(high, number)))
    for key, on in SWITCHES.items():
        value = get(key, on)
        out[key] = value if isinstance(value, bool) else on
    for key, allowed in CHOICES.items():
        value = get(key, allowed[0])
        out[key] = value if value in allowed else allowed[0]
    out["dice_genres"] = [g for g in _ids(get("dice_genres", [])) if g in cr.GENRES]
    conds = get("dice_conds", [])
    out["dice_conds"] = [c for c in map(cr.normalize_cond, conds[:cr.MAX_CONDS] if isinstance(conds, list) else ()) if c]
    out["dice_never"] = _ids(get("dice_never", []))
    out["dice_last"] = _ids(get("dice_last", []))[:KEEP]
    return out


# -- what was really played ----------------------------------------------------------------------
def _overlap(spans: Iterable[tuple[float, float]], start: float, end: float) -> float:
    return sum(max(0.0, min(b, end) - max(a, start)) for a, b in spans)


def own_play(games: Iterable[Game], played: Mapping[int, int], history: History, now: float) -> tuple[list[Game], dict[int, int]]:
    """The games and their "last played" without the time this program idled."""
    out, last = [], dict(played)
    for g in games:
        spans = idled(history, g.appid)
        if spans:
            recent = _overlap(spans, now - FORTNIGHT, now) / 60
            g = replace(g, playtime_minutes=g.playtime_minutes - idled_minutes(g.playtime_minutes, spans),
                        recent_minutes=max(0, round(g.recent_minutes - recent)))
            when = last.get(g.appid)
            if when is not None and any(a - IDLE_EDGE <= when <= b + IDLE_EDGE for a, b in spans):
                del last[g.appid]
        out.append(g)
    return out, last


# -- which games may come up ----------------------------------------------------------------------
def _rule(conds: list[dict], match: str = "all", **more: Any) -> dict:
    rule = cr.normalize_rule({"name": "dice", "conds": conds, "match": match, **more})
    assert rule is not None
    return rule


def rules(opts: Mapping[str, Any]) -> list[dict]:
    """The choices of the page and the own conditions as two rules; a game has to fit both."""
    conds: list[dict] = []
    if opts["dice_time"]:
        conds.append({"f": "beat", "op": "<=", "v": opts["dice_time"]})
    if opts["dice_time_from"]:
        conds.append({"f": "beat", "op": ">=", "v": opts["dice_time_from"]})
    if opts["dice_genres"]:
        conds.append({"f": "genre", "op": "is", "v": opts["dice_genres"]})
    if PLAYERS[opts["dice_players"]]:
        conds.append({"f": "cat", "op": "is", "v": list(PLAYERS[opts["dice_players"]])})
    if opts["dice_installed"] != ANY:
        conds.append({"f": "installed", "op": opts["dice_installed"], "v": None})
    if opts["dice_reviews"]:
        conds.append({"f": "reviews", "op": ">=", "v": opts["dice_reviews"]})
    # the preference for short games needs their playthrough times as well, see cr.open_facts
    order = {"limit": 1, "by": "beat_short"} if opts["dice_weight"] == "short" else {}
    return [_rule(conds), _rule(opts["dice_conds"], opts["dice_match"], **order)]


def _unknown(cond: dict, g: Game, facts: cr.Facts) -> bool:
    """Nobody can say whether the condition holds."""
    name = cond["f"]
    if name == "proton":
        return facts.proton.get(g.appid) is None
    if name in cr.STORE_FIELDS and facts.known(g.appid) is None:
        return True
    return cr.FIELDS[name] == cr.NUMBER and cond["op"] != "<|" and cr._number_of(name, g, facts.known(g.appid), facts) is None


def fits(rule: dict, g: Game, facts: cr.Facts, lenient: bool) -> bool:
    check = any if rule["match"] == "any" else all
    return not rule["conds"] or check(cr.matches(c, g, facts) or lenient and _unknown(c, g, facts) for c in rule["conds"])


def _state(opts: Mapping[str, Any], g: Game, facts: cr.Facts) -> bool:
    state, limit = opts["dice_state"], opts["dice_new_hours"] * 60
    if state == NEW:
        return g.playtime_minutes <= limit
    if state == ANY:
        return True
    if g.playtime_minutes <= limit:
        return False
    if state == STARTED:
        return True
    when = facts.played.get(g.appid)
    return g.recent_minutes < PLAYED_LATELY and (when is None or facts.now - when >= opts["dice_rest_days"] * 86400)


def _kind(opts: Mapping[str, Any], g: Game, facts: cr.Facts) -> bool:
    if g.kind == KIND_FREE and not opts["dice_free"] or g.kind == KIND_FAMILY and not opts["dice_family"]:
        return False
    if not wanted_kind(g.kind, opts, "dice"):
        return False
    app = facts.known(g.appid)
    name = "game" if app is None or g.kind in NO_GAMES else app.kind_name
    if name in ("game", "no_store"):
        return True
    key = {"software": "dice_apps", "tool": "dice_tools", "demo": "dice_demos"}.get(name, "dice_other")
    return opts[key]


def base(games: Iterable[Game], opts: Mapping[str, Any], facts: cr.Facts) -> list[Game]:
    """Everything that needs no facts from the internet: these games are worth asking for."""
    never = set(opts["dice_never"])
    return [g for g in {g.appid: g for g in games}.values()
            if g.appid not in never and _kind(opts, g, facts) and _state(opts, g, facts)]


def pool(games: Iterable[Game], opts: Mapping[str, Any], facts: cr.Facts) -> list[Game]:
    """Every game that fits; what was suggested lately is still in it."""
    wanted, lenient = rules(opts), opts["dice_unknown"]
    return [g for g in base(games, opts, facts) if all(fits(r, g, facts, lenient) for r in wanted)]


# -- the throw -----------------------------------------------------------------------------------
def weight(kind: str, g: Game, facts: cr.Facts) -> float:
    """How often a game comes up compared with the others, always above zero."""
    if kind == NEW:
        return 1 / (1 + g.playtime_hours)
    if kind == "reviews":
        app = facts.known(g.appid)
        return max(0.05, app.rv_pct / 100) ** 4 if app is not None and app.rv_pct >= 0 else 0.1
    if kind == "short":
        hours = facts.beat.get(g.appid)
        return 1 / (1 + hours / 5) if hours else 0.1
    if kind == FORGOTTEN:
        when = facts.played.get(g.appid)
        return 12.0 if when is None else 0.1 + min(12.0, max(0.0, facts.now - when) / (30 * 86400))
    return 1.0


def roll(fitting: Iterable[Game], opts: Mapping[str, Any], facts: cr.Facts, rng: Optional[random.Random] = None) -> list[Game]:
    """The drawn games. Recent suggestions are left out as long as others are there; then the oldest come back."""
    rng = rng or random.SystemRandom()
    recent = {a: i for i, a in enumerate(opts["dice_last"][:opts["dice_repeat"]])}
    fitting = list(fitting)
    fresh = [g for g in fitting if g.appid not in recent]
    count = opts["dice_count"]
    # weighted without putting back: the largest of u^(1/w)
    drawn = sorted(fresh, key=lambda g: rng.random() ** (1 / weight(opts["dice_weight"], g, facts)), reverse=True)[:count]
    if len(drawn) < count:
        again = sorted((g for g in fitting if g.appid in recent), key=lambda g: recent[g.appid], reverse=True)
        drawn += again[:count - len(drawn)]
    return drawn


def remember(last: Iterable[int], drawn: Iterable[Game]) -> list[int]:
    """The new ``dice_last``: latest first, every game once."""
    return _ids([*(g.appid for g in drawn), *last])[:KEEP]


@dataclass(frozen=True)
class Card:
    """What the page tells about a drawn game; ``None`` = not known."""
    appid: int
    name: str
    hours: float
    beat: Optional[float]
    reviews: Optional[int]
    genres: tuple[int, ...]
    installed: bool
    played: Optional[int]


def card(g: Game, facts: cr.Facts) -> Card:
    app = facts.known(g.appid)
    return Card(g.appid, g.name, g.playtime_hours, facts.beat.get(g.appid) or None,
                app.rv_pct if app is not None and app.rv_pct >= 0 else None,
                tuple(t for t in app.tags if t in cr.GENRES) if app is not None else (),
                g.appid in facts.installed, facts.played.get(g.appid))
