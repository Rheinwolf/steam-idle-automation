"""The catch-up calculator (v3.0.8): when do I pass somebody in the playtime ranking of one game?

Three cases stand next to each other, because nobody knows what the other player will do:

* **still** – they never touch the game again,
* **same** – they go on as they did so far,
* **nonstop** – they run it around the clock. One game counts 24 hours a day at most, so whoever does that
  cannot be caught. The calculator says so instead of showing a date.

Rankings of single games are only on the website of Steam Ladder; its programming interface is not known to
offer them, and the website is not read by this program. So the hours are typed in, or they come from Steam
itself for a public profile (``GetOwnedGames`` with the person's own key).

How fast somebody is, the best source first: typed in by hand, measured between two readings, Steam's own
"last two weeks" of a public profile. Without any of these "same" stays open instead of being guessed.

``chase_rivals`` in config.json: ``{"<appid>": [{"name", "id", "day", "weeks", "log": [[unix, hours], …]}]}``.
No window code; only :func:`ask_steam` goes online.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Optional

from .library import API_URL, STEAMID64_BASE

VANITY_URL = "https://api.steampowered.com/ISteamUser/ResolveVanityURL/v1/"
STILL, SAME, NONSTOP = "still", "same", "nonstop"
CASES = (STILL, SAME, NONSTOP)
PACES = ("nonstop", "weeks", "own")
SORTS = ("hours", "soon")
DAY_HOURS = 24.0            # more than this a day no single game can gain
MOST_HOURS = 1_000_000.0    # nobody has 114 years; it is a typing error
MOST_RIVALS = 200           # per game
KEEP_READINGS = 60
APART_SECONDS = 20 * 3600.0         # two readings have to be this far apart to tell a speed
WINDOW_SECONDS = 30 * 86400.0       # an older reading says little about today
LONG_SECONDS = 7 * 86400.0          # from here on a measurement beats Steam's "last two weeks"

DEFAULTS: dict[str, Any] = {
    "chase_pace": "nonstop",        # my own hours a day: around the clock, as in the last two weeks, or typed in
    "chase_pace_hours": 12,
    "chase_lead": 1,                # so many hours ahead counts as passed
    "chase_still": True,
    "chase_same": True,
    "chase_nonstop": True,
    "chase_sort": "hours",
    "chase_refresh_hours": 12,      # public profiles are read again after so long, 0 = only with the button
    "chase_game": 0,                # the game looked at last
}
CHOICES = {"chase_pace": PACES, "chase_sort": SORTS}
LIMITS = {"chase_pace_hours": (1, 24), "chase_lead": (0, 10_000), "chase_refresh_hours": (0, 720), "chase_game": (0, 2 ** 32)}


# -- options and what is saved ---------------------------------------------------------------------
def _number(value: Any, most: float = MOST_HOURS) -> Optional[float]:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= most:
        return None                 # NaN fails the comparison as well
    return float(value)


def _rival(raw: Any) -> Optional[dict]:
    """One saved player with valid values, or ``None``."""
    if not isinstance(raw, Mapping):
        return None
    log = []
    for item in raw.get("log") if isinstance(raw.get("log"), list) else ():
        if isinstance(item, (list, tuple)) and len(item) == 2:
            at, hours = _number(item[0], 1e11), _number(item[1])
            if at is not None and hours is not None:
                log.append([int(at), round(hours, 2)])
    if not log:
        return None
    steam_id = str(raw.get("id") or "")
    return {"name": str(raw.get("name") or "").strip()[:80], "id": steam_id if is_steam_id(steam_id) else "",
            "day": _number(raw.get("day"), DAY_HOURS), "weeks": _number(raw.get("weeks"), DAY_HOURS),
            "log": sorted(log)[-KEEP_READINGS:]}


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
        elif key in CHOICES:
            out[key] = value if value in CHOICES[key] else default
        else:
            low, high = LIMITS[key]
            ok = isinstance(value, (int, float)) and not isinstance(value, bool) and value == value
            out[key] = int(max(low, min(high, value))) if ok else default
    saved, rivals = get("chase_rivals", {}), {}
    for appid, rows in saved.items() if isinstance(saved, Mapping) else ():
        good = [r for r in map(_rival, rows if isinstance(rows, list) else ()) if r][:MOST_RIVALS]
        if str(appid).isdigit() and good:
            rivals[str(int(appid))] = good
    out["chase_rivals"] = rivals
    return out


# -- what somebody types ---------------------------------------------------------------------------
def is_steam_id(text: str) -> bool:
    return bool(re.fullmatch(r"7656119[0-9]{10}", text)) and int(text) > STEAMID64_BASE


def hours_of(text: str) -> Optional[float]:
    """``17.268``, ``17,268 h``, ``17 268,5`` or ``17k``. Three digits after a dot or comma are thousands."""
    text = re.sub(r"[\s\u00a0\u202f']", "", text.lower()).removesuffix("h")
    m = re.fullmatch(r"([0-9]{1,3}(?:[.,][0-9]{3})+|[0-9]{1,7})(?:[.,]([0-9]{1,2}))?(k?)", text)
    if m is None:
        return None
    hours = float(re.sub(r"[.,]", "", m[1]) + "." + (m[2] or "0")) * (1000 if m[3] else 1)
    return hours if 0 < hours <= MOST_HOURS else None


def profile_of(text: str) -> str:
    """SteamID64 or custom name out of a link to a profile (Steam or Steam Ladder), else ""."""
    text = text.strip()
    if is_steam_id(text):
        return text
    m = re.search(r"(?:steamcommunity\.com|steamladder\.com)/(?:[a-z-]{2,5}/)?(profiles?|id)/([\w-]{2,64})", text, re.I | re.A)
    if m is None:
        return ""
    return m[2] if m[1].lower() == "id" or is_steam_id(m[2]) else ""


@dataclass(frozen=True)
class Entry:
    name: str = ""
    hours: Optional[float] = None
    profile: str = ""


def parse(text: str) -> tuple[list[Entry], list[str]]:
    """Several players in one text, separated by ; or lines: hours, ``name = hours`` or a link to a profile.
    Returns them and the parts nobody can make sense of."""
    good, bad = [], []
    for part in filter(None, (p.strip() for p in re.split(r"[;\n]", text))):
        name, sep, value = part.partition("=")
        if not sep or profile_of(name):         # a link may have a "=" of its own: …/id/somebody?l=german
            name, value = "", part
        hours, profile = hours_of(value), profile_of(value)
        if hours is None and not profile:
            bad.append(part)
        else:
            good.append(Entry(name.strip()[:80], hours, profile))
    return good, bad


# -- readings ----------------------------------------------------------------------------------------
def add_reading(log: list, at: float, hours: float) -> list:
    """The readings with a new one. Of several within a day only the last one stays, so that a speed is
    never measured over a few minutes."""
    log = [list(x) for x in log if x[0] < at]
    if len(log) >= 2 and log[-1][0] - log[-2][0] < APART_SECONDS:
        log.pop()
    return [*log, [int(at), round(hours, 2)]][-KEEP_READINGS:]


def noted(rivals: list[dict], new: dict, now: float) -> list[dict]:
    """``rivals`` with ``new`` (name, id, hours, weeks): the same profile or name gets another reading."""
    out = [dict(r) for r in rivals]
    for r in out:
        same = r["id"] == new["id"] if new.get("id") else bool(new.get("name")) and r["name"].casefold() == new["name"].casefold()
        if same:
            r["log"] = add_reading(r["log"], now, new["hours"])
            r["name"], r["weeks"] = new.get("name") or r["name"], new.get("weeks", r["weeks"])
            return out
        if not new.get("id") and not new.get("name") and not r["name"] and not r["id"] and r["log"][-1][1] == round(new["hours"], 2):
            return out              # exactly this number stands there already
    out.append({"name": new.get("name", ""), "id": new.get("id", ""), "day": None, "weeks": new.get("weeks"),
                "log": add_reading([], now, new["hours"])})
    return out[:MOST_RIVALS]


def measured(log: list) -> tuple[Optional[float], float]:
    """(hours a day between the readings of the last month, how many seconds lie between them)."""
    if len(log) < 2:
        return None, 0.0
    last_at, last = log[-1]
    first_at, first = next(x for x in log if last_at - x[0] <= WINDOW_SECONDS)
    span = float(last_at - first_at)
    if span < APART_SECONDS:
        return None, 0.0
    return max(0.0, min(DAY_HOURS, (last - first) * 86400 / span)), span


def speed_of(rival: Mapping) -> tuple[Optional[float], str]:
    """(hours a day, where that comes from: own, measured, weeks or "")."""
    if rival["day"] is not None:
        return rival["day"], "own"
    speed, span = measured(rival["log"])
    if rival["weeks"] is not None and span < LONG_SECONDS:
        return rival["weeks"], "weeks"
    return speed, "measured" if speed is not None else ""


def own_pace(opts: Mapping, recent_minutes: float) -> float:
    """My hours a day in this game."""
    if opts["chase_pace"] == "own":
        return float(opts["chase_pace_hours"])
    return min(DAY_HOURS, recent_minutes / 60 / 14) if opts["chase_pace"] == "weeks" else DAY_HOURS


# -- the calculation ---------------------------------------------------------------------------------
PASSED, REACHED, KEEPS, GROWS, UNKNOWN = "passed", "reached", "keeps", "grows", "unknown"


@dataclass(frozen=True)
class Outcome:
    """``reached`` in ``days``; ``keeps``: never, the gap stays; ``grows``: never, it even gets bigger."""
    kind: str
    days: Optional[float] = None


def catch(mine: float, pace: float, theirs: float, speed: Optional[float], lead: float = 0.0) -> Outcome:
    if speed is None:
        return Outcome(UNKNOWN)
    missing = theirs + lead - mine
    if missing <= 0:
        return Outcome(PASSED, 0.0)
    closing = pace - speed
    if abs(closing) < 1e-6:
        return Outcome(KEEPS)
    return Outcome(REACHED, missing / closing) if closing > 0 else Outcome(GROWS)


@dataclass(frozen=True)
class Line:
    index: int                      # in the saved list
    name: str
    steam_id: str
    hours: float                    # as read
    at: int                         # when
    gap: float                      # to me, negative = behind me
    speed: Optional[float]
    source: str
    outcomes: Mapping[str, Outcome]


def lines(rivals: list[dict], mine: float, pace: float, opts: Mapping, now: float) -> list[Line]:
    """Every player with the three cases. Somebody who goes on playing has gained hours since the reading, too."""
    out = []
    for i, r in enumerate(rivals):
        at, hours = r["log"][-1]
        speed, source = speed_of(r)
        days = max(0.0, now - at) / 86400
        cases = {}
        for case, rate in ((STILL, 0.0), (SAME, speed), (NONSTOP, DAY_HOURS)):
            cases[case] = catch(mine, pace, hours + (rate or 0.0) * days, rate, opts["chase_lead"])
        out.append(Line(i, r["name"], r["id"], hours, at, hours - mine, speed, source, cases))
    if opts["chase_sort"] == "soon":
        def soon(x: Line) -> tuple:
            o = x.outcomes[STILL if x.speed is None else SAME]
            return o.days is None, o.days or 0.0, x.hours
        return sorted(out, key=soon)
    return sorted(out, key=lambda x: (-x.hours, x.name.casefold()))


# -- Steam ---------------------------------------------------------------------------------------------
class NoAnswer(Exception):
    """``code``: key, name (no such profile), hidden, game (does not have it) or offline."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _get(url: str, params: Mapping[str, Any], timeout: float = 20.0) -> dict:
    request = urllib.request.Request(f"{url}?{urllib.parse.urlencode(params)}", headers={"User-Agent": "steam-idle-automation"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:
            payload = json.loads(answer.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise NoAnswer("key" if exc.code in (401, 403) else "offline") from exc
    except (OSError, ValueError) as exc:
        raise NoAnswer("offline") from exc
    response = payload.get("response") if isinstance(payload, dict) else None
    return response if isinstance(response, dict) else {}


def ask_steam(key: str, profile: str, appid: int, get: Callable[[str, Mapping], dict] = _get) -> dict:
    """Hours and "last two weeks" of a public profile in one game: ``{"id", "hours", "weeks"}``. Blocks."""
    if not key.strip():
        raise NoAnswer("key")
    if not is_steam_id(profile):
        found = str(get(VANITY_URL, {"key": key.strip(), "vanityurl": profile}).get("steamid") or "")
        if not is_steam_id(found):
            raise NoAnswer("name")
        profile = found
    answer = get(API_URL, {"key": key.strip(), "steamid": profile, "include_played_free_games": 1, "skip_unvetted_apps": 0,
                           "appids_filter[0]": appid, "format": "json"})
    if "game_count" not in answer and "games" not in answer:
        raise NoAnswer("hidden")
    games = answer.get("games")
    game = next((g for g in games if isinstance(g, dict) and g.get("appid") == appid), None) if isinstance(games, list) else None
    if game is None:
        raise NoAnswer("game")
    hours = _number((game.get("playtime_forever") or 0) / 60)
    if not hours:                   # a hidden playtime comes as zero
        raise NoAnswer("hidden")
    return {"id": profile, "hours": hours, "weeks": min(DAY_HOURS, (game.get("playtime_2weeks") or 0) / 60 / 14)}


def due(rivals: list[dict], opts: Mapping, now: Optional[float] = None) -> list[dict]:
    """The profiles whose hours are old enough to be read again."""
    now, every = time.time() if now is None else now, opts["chase_refresh_hours"] * 3600
    return [r for r in rivals if r["id"] and every and now - r["log"][-1][0] >= every]
