"""Rank hunter (v1.9.5): total playtime, the real pace, and when the next goal is reached.

* **Total** – the playtime of every game added up, from the library that is loaded anyway.
  Nobody else is asked for it. Borrowed family games are left out: Steam does not list them for
  this account, so a ladder does not count them either.
* **Pace** – hours per day. Measured from samples of the total, pauses and nights included. Until
  there are enough samples, Steam's own "last two weeks" is used, and without that the most the
  chosen number of games could do.
* **Goals** – round numbers and named ones ("Friend = 40k") from one line of text, or a goal every
  so many hours. Named ones count either way.
* **Countdown** – what is missing divided by the pace, so it stands still while nothing runs.
* **Views** (v2.4.9) – everything above for the whole library or only for the games that cost money.
* **Title** – an own rank by total hours, which needs nobody's ladder.
* **Limit** – with a target playtime every game stops one day. The sum of what is left says how
  far the present library can get, and which target would be needed for more.
* **Steam Ladder** – optional and off: own rank, the next places (:mod:`rank_places`) and the players above, with the person's own
  key. Its conditions (read on :data:`LADDER_KEY_PAGE`, 2026-12-23): a link to steamladder.com on every page
  that shows the data (:data:`LADDER_SITE`), the key belongs to one account and is never passed on, at most
  1,000 requests an hour (a look takes two or three, see :data:`PAUSE_SECONDS`).

No window code in here. It is checked against ``tests/fixtures/shared/rank_hunter.json``.
"""
from __future__ import annotations

import contextlib
import json
import math
import re
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Container, Iterable, Mapping, Optional, Sequence

from . import demo_check, rank_digits, rank_places, safe_store

FILE = "rank_hunter.json"
LADDER_URL = "https://steamladder.com/api/v1"
LADDER_SITE = "https://steamladder.com/"
LADDER_KEY_PAGE = "https://steamladder.com/user/settings/api"

PACES = ("auto", "measured", "two_weeks", "plan")
AREAS = ("country", "region", "world")
GOAL_MODES = ("list", "step")
CLOCKS = ("seconds", "minutes", "days")
DAYS = ("total", "split", "off")
STRIPES = ("rows", "columns", "both", "off")
VIEWS = ("all", "paid", "known")       # known: without the games Steam "is learning about"
# From how many hours each title counts.
TITLES = (0, 1_000, 5_000, 10_000, 25_000, 50_000, 100_000, 250_000, 500_000, 1_000_000)
DEFAULTS: dict = {
    "rank_card": True,
    "rank_view": "all",             # what headline, countdown and goals are about
    "rank_table": True,             # all views below each other
    "rank_paid_unsold": False,      # games Steam sells no more have no price: count them as paid?
    "rank_goal_mode": "list",
    "rank_goals": "10000; 20000; 50000; 100000; 250000; 500000; 1000000",
    "rank_step_hours": 2000,
    "rank_step_rows": 5,
    "rank_far_goal": 100_000,       # a second countdown beside the one of the next goal, 0 = none
    "rank_clock": "seconds",
    "rank_titles": True,
    "rank_decimals": 3,             # of the big total, here and in the phone app
    "rank_split": True,             # from the fourth decimal on: h, min, s, ms ... (rank_digits)
    "rank_live_rate": 10,           # so often a second the split total counts on
    "rank_days": "total",           # the big total once more in days, below it
    "rank_pace": "auto",
    "rank_window_days": 7,
    "rank_min_hours": 12,           # so long a measurement has to be before "auto" trusts it
    "rank_history_days": 0,        # 0 = keep everything (the yearly review reads it, too)
    "rank_count_free": True,
    "rank_count_apps": True,
    "rank_count_tools": True,       # v4.0.6, until then counted with the programs
    "rank_count_family": False,
    "rank_ladder": False,
    "rank_ladder_area": "country",
    "rank_ladder_minutes": 10,      # 0 = only with the button
    "rank_ladder_rows": 5,
    "rank_ladder_patron": False,    # Steam Ladder reads the profile of a patron every hour by itself: never ask it to (v4.0.7)
    "rank_ladder_refresh": True,    # let Steam Ladder read the profile again before a look
    "rank_ladder_refresh_hours": 4, # at fixed times of the day, counted from midnight; the button does it as soon as they allow it
    "rank_stripes": "rows",         # how the list of places and goals is shaded
    "rank_cards_first": True,       # the number cards of the statistics page above the rank hunter
    "rank_places": True,            # the next places, also below the named players
    "rank_place_step": 0,           # 1 = every single place, 0 = automatic
    "rank_place_rows": 5,
    "rank_place_since": "day",      # what the own place is compared with
}
CHOICES = {"rank_pace": PACES, "rank_ladder_area": AREAS, "rank_goal_mode": GOAL_MODES, "rank_clock": CLOCKS,
           "rank_view": VIEWS, "rank_days": DAYS, "rank_stripes": STRIPES, "rank_place_since": tuple(rank_places.SINCE)}
LIMITS = {"rank_far_goal": (0, 100_000_000), "rank_decimals": (0, rank_digits.MOST), "rank_live_rate": (1, 30), "rank_step_hours": (10, 1_000_000), "rank_step_rows": (1, 50), "rank_window_days": (1, 90),
          "rank_min_hours": (1, 168), "rank_history_days": (0, 3650),
          "rank_ladder_minutes": (0, 43_200), "rank_ladder_refresh_hours": (4, 24), "rank_ladder_rows": (1, 100),
          "rank_place_step": (0, 1_000_000), "rank_place_rows": (1, 200)}

MOST_PER_HOUR = 33.0        # Steam counts 32 games at once; more is not playtime but a changed library
SLACK_HOURS = 2.0           # Steam reports in lumps
SAMPLE_SECONDS = 3600.0
SAMPLES = {"all": "samples", "paid": "samples_paid", "known": "samples_known"}      # the yearly review reads the first one
FINE_DAYS = 8               # older samples are thinned out to one a day
SPEED_DAYS = 20 / 24        # two answers of the ladder have to be this far apart to tell a speed
RETRY_SECONDS = 3600.0
OFFLINE_SECONDS = 600.0     # the same when only the network was in the way
PAUSE_SECONDS = 20.0        # between two looks with the button
REREAD_SECONDS = 4 * 3600.0 # Steam Ladder reads a profile again every 4 hours at most
MOST_REQUESTS = 1000        # their limit an hour
MOST_BYTES = 32_000_000     # of one answer; a patron may get 1,000 players in one list
LAST_REQUESTS = 50          # so many of them are left alone
REFUSED_SECONDS = 60.0      # it did not want to read the profile: tried again every minute


def normalize_options(values: Mapping) -> dict:
    """Every option with a valid value; broken ones fall back to the default."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in CHOICES:
            out[key] = raw if raw in CHOICES[key] else default
        elif isinstance(default, str):
            out[key] = raw.strip() if isinstance(raw, str) else default
        else:
            try:
                number = default if isinstance(raw, bool) else int(float(raw))
            except (TypeError, ValueError, OverflowError):
                number = default
            low, high = LIMITS[key]
            out[key] = max(low, min(number, high))
    return out


def may_refresh(opts: Mapping) -> bool:
    """Whether this program ever asks Steam Ladder to read the profile again."""
    return opts["rank_ladder_refresh"] and not opts["rank_ladder_patron"]


def options_from(settings: object) -> dict:
    if isinstance(settings, Mapping):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


# -- goals -------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Goal:
    hours: float
    name: str = ""          # "" = just a number
    place: int = 0          # > 0: this player's place on the ladder
    speed: float = 0.0      # hours a day this player gains


@dataclass(frozen=True)
class Step:
    goal: Goal
    missing: float
    days: Optional[float]   # None = never at this pace
    beyond: bool = False    # the games run out before


def parse_goals(text: str) -> list[Goal]:
    """``"50k; Friend = 1.234.567"``: separated by ; or lines. Dots, commas and blanks group digits."""
    found: dict[tuple[str, float], Goal] = {}
    for part in re.split(r"[;\n]", str(text or "")):
        name, sep, number = part.rpartition("=")
        digits = re.sub(r"[\s.,'\u00a0\u202f]|h$", "", number.strip().lower())
        short = re.fullmatch(r"([0-9]{1,9})(k?)", digits)
        hours = int(short[1]) * (1000 if short[2] else 1) if short else 0
        if 0 < hours < 10 ** 9:
            goal = Goal(float(hours), name.strip() if sep else "")
            found[(goal.name, goal.hours)] = goal
    return sorted(found.values(), key=lambda g: (g.hours, g.name.lower()))


def goals_for(total: float, opts: Mapping) -> list[Goal]:
    """The goals of the settings. In steps: the one just behind and the next ones ahead."""
    goals = parse_goals(opts["rank_goals"])
    if opts["rank_goal_mode"] != "step":
        return goals
    step = opts["rank_step_hours"]
    first = int(max(0.0, total) // step)
    ahead = [Goal(float(step * n)) for n in range(max(1, first), first + opts["rank_step_rows"] + 1)]
    return sorted([*ahead, *(g for g in goals if g.name)], key=lambda g: (g.hours, g.name.lower()))


def title_of(total: float) -> int:
    """Index into :data:`TITLES`."""
    return max(i for i, hours in enumerate(TITLES) if max(0.0, total) >= hours)


def clock_parts(seconds: float) -> tuple[int, int, int, int]:
    """(days, hours, minutes, seconds), never shorter than it really is."""
    left = max(0, math.ceil(seconds))
    return left // 86400, left // 3600 % 24, left // 60 % 60, left % 60


def goals_ok(text: str) -> bool:
    parts = [p for p in re.split(r"[;\n]", text) if p.strip()]
    return all(parse_goals(p) for p in parts)


def steps(total: float, per_day: float, goals: Iterable[Goal], limit: Optional[float] = None) -> list[Step]:
    """What is still ahead, nearest first."""
    out = []
    for goal in goals:
        missing = goal.hours - total
        if missing <= 0:
            continue
        gain = per_day - goal.speed
        out.append(Step(goal, missing, missing / gain if gain > 0 else None,
                        limit is not None and goal.hours > limit))
    return sorted(out, key=lambda s: (s.goal.hours, s.goal.name.lower()))


def last_reached(total: float, goals: Iterable[Goal]) -> float:
    return max((g.hours for g in goals if g.hours <= total), default=0.0)


# -- the library -------------------------------------------------------------------------------

def counts(kind: str, opts: Mapping) -> bool:
    return bool({"free": opts["rank_count_free"], "app": opts["rank_count_apps"], "tool": opts["rank_count_tools"], "demo": demo_check.allowed(),
                 "family": opts["rank_count_family"]}.get(kind, True))


def needed_target(hours: Sequence[float], missing: float) -> float:
    """The target playtime with which these games together bring ``missing`` more hours."""
    if missing <= 0 or not hours:
        return 0.0
    level, left = sorted(hours), missing
    for i, low in enumerate(level, 1):
        step = (level[i] - low) * i if i < len(level) else math.inf
        if left <= step:
            return low + left / i
        left -= step
    return 0.0


# -- pace --------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Pace:
    per_day: float = 0.0
    source: str = "plan"            # measured, two_weeks or plan
    span_hours: float = 0.0         # how long was measured


def measure(samples: Sequence[tuple[float, float]], now: float, days: float) -> tuple[float, float]:
    """(hours gained, hours measured) in the last ``days`` days.

    A step bigger than Steam can count (a newly read library, another filter) and a smaller total
    (a game left the account) are no playtime: the time counts, the step does not.
    """
    kept = [(t, h) for t, h in sorted(samples) if now - days * 86400 <= t <= now]
    gained = 0.0
    for (t0, h0), (t1, h1) in zip(kept, kept[1:]):
        gain = h1 - h0
        if 0 < gain <= (t1 - t0) / 3600 * MOST_PER_HOUR + SLACK_HOURS:
            gained += gain
    return gained, (kept[-1][0] - kept[0][0]) / 3600 if kept else 0.0


def pace(samples: Sequence[tuple[float, float]], recent_hours: float, slots: int, opts: Mapping, now: float) -> Pace:
    """``recent_hours``: what Steam says was played in the last two weeks."""
    want = opts["rank_pace"]
    gained, span = measure(samples, now, opts["rank_window_days"])
    if want == "measured" or want == "auto" and span >= opts["rank_min_hours"]:
        return Pace(gained / span * 24 if span > 0 else 0.0, "measured", span)
    if want == "two_weeks" or want == "auto" and recent_hours > 0:
        return Pace(recent_hours / 14, "two_weeks", 14 * 24)
    return Pace(slots * 24.0, "plan", 0.0)


def add_sample(samples: Sequence[tuple[float, float]], now: float, total: float,
               keep_days: float) -> Optional[list[tuple[float, float]]]:
    """The samples with this one; ``None`` when the last one is too fresh."""
    kept = sorted(s for s in samples if s[0] <= now)
    if kept and now - kept[-1][0] < SAMPLE_SECONDS:
        return None
    out: list[tuple[float, float]] = []
    for t, h in kept:
        if 0 < keep_days * 86400 < now - t:
            continue
        if now - t > FINE_DAYS * 86400 and out and int(out[-1][0] // 86400) == int(t // 86400):
            continue
        out.append((t, h))
    return [*out, (float(int(now)), round(total, 2))]


# -- Steam Ladder ------------------------------------------------------------------------------

@dataclass(frozen=True)
class Player:
    steam_id: str
    name: str
    hours: float


@dataclass(frozen=True)
class Ladder:
    at: float = 0.0
    hours: float = 0.0                      # own playtime as the ladder knows it
    world: int = 0
    region: int = 0
    country: int = 0
    code: str = ""
    area: str = "country"
    players: tuple[Player, ...] = ()        # the best 100 or however many the answer names, best first
    before_at: float = 0.0                  # an older answer: tells how fast the others are
    before: Mapping[str, float] = field(default_factory=dict)
    since_at: float = 0.0                   # takes the place of ``before`` as soon as it is old enough itself
    since: Mapping[str, float] = field(default_factory=dict)
    others: Mapping[str, "Ladder"] = field(default_factory=dict)    # the same moment with the best 100 of the other areas (v3.0.0)

    def of(self, area: str) -> "Ladder":
        """This look with the best 100 of another area; nobody is named there as long as that was not asked."""
        return self if area == self.area else self.others.get(area) or replace(self, area=area, players=(), before_at=0.0, before={}, since_at=0.0, since={}, others={})

    @property
    def look(self) -> rank_places.Look:
        return rank_places.Look(int(self.at), round(self.hours, 2), self.world, self.region, self.country)

    def goals(self, own_id: str, total: float, rows: int) -> list[Goal]:
        """The ``rows`` players right above, nearest first."""
        days = (self.at - self.before_at) / 86400 if self.before_at else 0.0
        out = []
        for i, p in enumerate(self.players, 1):
            if p.steam_id == own_id or p.hours <= total:
                continue
            known = days > 0 and p.steam_id in self.before
            speed = max(0.0, p.hours - self.before[p.steam_id]) / days if known else 0.0
            out.append(Goal(p.hours, p.name, i, speed))
        return sorted(out, key=lambda g: (g.hours, -g.place))[:rows]


class LadderError(Exception):
    """``code``: key, unknown, throttled or network."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _whole(value: Any) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0 else 0


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


REGIONS = {     # as in the addresses of Steam Ladder, with their countries for a profile that does not name its region
    "europe": "ad al at ax ba be bg by ch cz de dk ee es fi fo fr gb gg gi gr hr hu ie im is it je li lt lu lv mc md me mk mt nl no pl pt ro rs ru se si sj sk sm ua va xk",
    "asia": "ae af am az bd bh bn bt cc cn cx cy ge hk id il in io iq ir jo jp kg kh kp kr kw kz la lb lk mm mn mo mv my np om ph pk ps qa sa sg sy th tj tl tm tr tw uz vn ye",
    "north_america": "ag ai aw bb bl bm bq bs bz ca cr cu cw dm do gd gl gp gt hn ht jm kn ky lc mf mq ms mx ni pa pm pr sv sx tc tt us vc vg vi",
    "south_america": "ar bo br cl co ec fk gf gy pe py sr uy ve",
    "africa": "ao bf bi bj bw cd cf cg ci cm cv dj dz eg eh er et ga gh gm gn gq gw ke km lr ls ly ma mg ml mr mu mw mz na ne ng re rw sc sd sh sl sn so ss st sz td tg tn tz ug yt za zm zw",
    "oceania": "as au ck fj fm gu ki mh mp nc nf nr nu nz pf pg pn pw sb tk to tv um vu wf ws",
    "antarctica": "aq bv gs hm tf",
}


def parse_ladder(profile: Any, ladder: Any, area: str, now: float, last: Optional[Ladder] = None) -> Ladder:
    profile = _dict(profile)
    rank, user = _dict(profile.get("ladder_rank")), _dict(profile.get("steam_user"))
    games = _dict(_dict(profile.get("steam_stats")).get("games"))
    players = []
    rows = _dict(ladder).get("ladder")
    for row in rows if isinstance(rows, list) else []:
        who = _dict(_dict(row).get("steam_user"))
        minutes = _whole(_dict(_dict(_dict(row).get("steam_stats")).get("games")).get("total_playtime_min"))
        if minutes:
            players.append(Player(str(who.get("steam_id") or ""), str(who.get("steam_name") or "?"), minutes / 60))
    players.sort(key=lambda p: -p.hours)
    before_at, before, since_at, since = 0.0, {}, 0.0, {}
    if last is not None and last.area == area and last.players:
        before_at, before, since_at, since = last.before_at, dict(last.before), last.since_at, dict(last.since)
        if not since_at:
            since_at, since = last.at, {p.steam_id: p.hours for p in last.players}
        if now - since_at >= SPEED_DAYS * 86400:        # many looks a day: the comparison moves on once a day
            before_at, before, since_at, since = since_at, since, now, {p.steam_id: p.hours for p in players}
    return Ladder(now, _whole(games.get("total_playtime_min")) / 60, _whole(rank.get("worldwide_playtime")),
                  _whole(_dict(rank.get("region")).get("region_playtime")),
                  _whole(_dict(rank.get("country")).get("country_playtime")),
                  str(user.get("steam_country_code") or "").upper()[:2], area, tuple(players), before_at, before, since_at, since)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """The key goes to Steam Ladder and nowhere else."""

    def redirect_request(self, *_args: Any) -> None:
        return None


def _get(path: str, key: str, method: str = "GET") -> Any:
    request = urllib.request.Request(LADDER_URL + path, method=method, data=b"" if method == "POST" else None, headers={
        "Authorization": f"Token {key}", "User-Agent": "steam-idle-automation", "Accept": "application/json"})
    try:
        with urllib.request.build_opener(_NoRedirect).open(request, timeout=20) as answer:
            return json.loads(answer.read(MOST_BYTES).decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise LadderError({401: "key", 403: "key", 404: "unknown", 429: "throttled"}.get(exc.code, "network")) from None
    except (OSError, ValueError):
        raise LadderError("network") from None


def refresh_profile(path: str, key: str) -> None:
    """Ask Steam Ladder to read this profile again."""
    _get(path, key, "POST")


def region_of(profile: Any, code: str) -> str:
    """The region of a player as it stands in the addresses of Steam Ladder, "" = nobody knows."""
    for value in _dict(_dict(_dict(profile).get("ladder_rank")).get("region")).values():
        name = re.sub(r"[ -]+", "_", value.strip().lower()) if isinstance(value, str) else ""
        if name in REGIONS:
            return name
    return next((name for name, codes in REGIONS.items() if code in codes.split()), "") if code else ""


def fetch_ladder(key: str, steam_id: str, area: str, last: Optional[Ladder] = None,
                 get: Callable[[str, str], Any] = _get, now: Optional[float] = None,
                 refresh: Optional[Callable[[str, str], Any]] = None, look: bool = True) -> Optional[Ladder]:
    """The own profile and the best 100 of the country, the region and the world; ``area`` is the one in front.
    ``refresh``: :func:`refresh_profile`, when it is time. ``look`` off: when that is refused, nothing else is asked (None)."""
    if not re.fullmatch(r"[!-~]{8,200}", key):
        raise LadderError("key")
    if not re.fullmatch(r"[0-9]{17}", steam_id):
        raise LadderError("unknown")
    if refresh is not None:
        try:
            refresh(f"/profile/{steam_id}/", key)
        except LadderError as exc:      # too early or not possible: the old hours are still worth a look
            if not look and exc.code == "network":      # any other answer may be about the key: the look finds out
                return None
    profile = get(f"/profile/{steam_id}/", key)
    code = str(_dict(_dict(profile).get("steam_user")).get("steam_country_code") or "").lower()
    where = {"country": f"{code}/" if re.fullmatch(r"[a-z]{2}", code) else "", "region": region_of(profile, code), "world": ""}
    where["region"] += "/" if where["region"] else ""
    first = area if where[area] else "world"
    at = time.time() if now is None else now
    main = parse_ladder(profile, get(f"/ladder/playtime/{where[first]}", key), first, at, last.of(first) if last else None)
    others = {}
    for name in AREAS:
        if name == first or name != "world" and not where[name]:
            continue
        before = last.of(name) if last else None
        try:
            others[name] = parse_ladder(profile, get(f"/ladder/playtime/{where[name]}", key), name, at, before)
        except LadderError as exc:
            if exc.code == "throttled":
                raise
            if before is not None and before.players:       # one list less must not cost the others
                others[name] = replace(before, others={})
    return replace(main, others=others)


# -- the file ----------------------------------------------------------------------------------

def fixed_time(after: float, hours: int) -> float:
    """The next full hour (local time) after that moment, every ``hours`` from midnight."""
    day = time.localtime(after)
    times = (time.mktime((day.tm_year, day.tm_mon, day.tm_mday + more, hour, 0, 0, 0, 0, -1))
             for more in range(2) for hour in range(0, 24, hours))
    return next(at for at in times if at > after)


class Keeper:
    """Samples and the last ladder answer, kept apart per Steam account."""

    def __init__(self, path: Callable[[], Path]) -> None:
        self._path = path
        self._lock = threading.Lock()
        self.busy = False
        self.error = ""
        self._retry_at = 0.0        # the next look on its own
        self._ask_at = 0.0          # the next look with the button
        self._asked: list[float] = []       # when a request went out
        self._refused = ""          # the key that was not accepted: a new one need not wait for the next look
        self._reread_at = 0.0       # after a refusal: the next time to ask for a new reading of the profile

    def _account(self, steam_id: str) -> tuple[dict, dict]:
        data = safe_store.read_json(self._path(), {}, expect=dict)
        data = data if isinstance(data, dict) else {}
        account = data.get(steam_id)
        if not isinstance(account, dict):
            account = data[steam_id] = {}
        return data, account

    @staticmethod
    def _samples(account: Mapping, view: str = "all") -> list[tuple[float, float]]:
        out = []
        for key, value in _dict(account.get(SAMPLES[view])).items():
            try:
                out.append((float(key), float(value)))
            except (TypeError, ValueError):
                continue
        return sorted(out)

    def samples(self, steam_id: str, view: str = "all") -> list[tuple[float, float]]:
        with self._lock:
            return self._samples(self._account(steam_id)[1], view)

    def note(self, steam_id: str, total: float, keep_days: float, now: Optional[float] = None,
             view: str = "all") -> bool:
        """Remember the total of a view, at most once an hour."""
        if not steam_id or total <= 0:
            return False
        with self._lock:
            data, account = self._account(steam_id)
            new = add_sample(self._samples(account, view), time.time() if now is None else now, total, keep_days)
            if new is None:
                return False
            account[SAMPLES[view]] = {str(int(t)): h for t, h in new}
            safe_store.atomic_write_json(self._path(), data)
            return True

    def ladder(self, steam_id: str) -> Optional[Ladder]:
        with self._lock:
            raw = _dict(self._account(steam_id)[1].get("ladder"))
        try:
            others = {str(area): self._list({**raw, **row, "area": area}) for area, row in _dict(raw.get("others")).items()}
            return replace(self._list(raw), others=others)
        except (KeyError, TypeError, ValueError, AttributeError):
            return None

    @staticmethod
    def _list(raw: Mapping) -> Ladder:
        return Ladder(float(raw["at"]), float(raw["hours"]), int(raw["world"]), int(raw["region"]),
                      int(raw["country"]), str(raw["code"]), str(raw["area"]),
                      tuple(Player(str(i), str(n), float(h)) for i, n, h in raw["players"]),
                      float(raw["before_at"]), {str(k): float(v) for k, v in raw["before"].items()},
                      float(raw.get("since_at") or 0), {str(k): float(v) for k, v in _dict(raw.get("since")).items()})

    @staticmethod
    def _row(ladder: Ladder) -> dict:
        """What belongs to one area only."""
        return {"at": int(ladder.at), "players": [[p.steam_id, p.name, p.hours] for p in ladder.players],
                "before_at": int(ladder.before_at), "before": dict(ladder.before),
                "since_at": int(ladder.since_at), "since": dict(ladder.since)}

    @staticmethod
    def _looks(account: Mapping) -> list[rank_places.Look]:
        out = []
        for key, row in _dict(account.get("places")).items():
            try:
                hours, world, region, country = row
                out.append(rank_places.Look(float(key), float(hours), int(world), int(region), int(country)))
            except (TypeError, ValueError):
                continue
        return sorted(out, key=lambda x: x.at)

    def looks(self, steam_id: str) -> list[rank_places.Look]:
        """The own place of every look so far."""
        with self._lock:
            return self._looks(self._account(steam_id)[1])

    def save_ladder(self, steam_id: str, ladder: Ladder) -> None:
        with self._lock:
            data, account = self._account(steam_id)
            looks = self._looks(account)
            old = _dict(account.get("ladder"))      # from before v2.9.2: the first look to compare with
            if not looks and old:
                with contextlib.suppress(KeyError, TypeError, ValueError):
                    looks = [rank_places.Look(float(old["at"]), float(old["hours"]), int(old["world"]), int(old["region"]), int(old["country"]))]
            if ladder.world or ladder.region or ladder.country:
                looks = rank_places.add_look(looks, ladder.look)
            if looks:
                account["places"] = {str(int(x.at)): [round(x.hours, 2), x.world, x.region, x.country] for x in looks}
            account["ladder"] = {
                **self._row(ladder), "hours": ladder.hours, "world": ladder.world, "region": ladder.region,
                "country": ladder.country, "code": ladder.code, "area": ladder.area,
                "others": {area: self._row(x) for area, x in ladder.others.items()}}
            account.setdefault("ladder_from", int(time.time()))     # the first reading on its own waits for a fixed time after this
            account["ladder_asked"] = [int(t) for t in self._recent(account)]
            safe_store.atomic_write_json(self._path(), data)

    def is_due(self, steam_id: str, opts: Mapping, key: str, now: Optional[float] = None) -> bool:
        now = time.time() if now is None else now
        if self.error == "key" and self._refused and key != self._refused:
            self._retry_at, self._refused = 0.0, ""
        if not opts["rank_ladder"] or not key or not steam_id or now < self._retry_at and self.error != "network":
            return False
        return self.look_due(steam_id, opts, now) or self.reads_again(steam_id, opts, now)

    def look_due(self, steam_id: str, opts: Mapping, now: Optional[float] = None) -> bool:
        """Whether the last answer is old enough, apart from a new reading of the profile."""
        now = time.time() if now is None else now
        if opts["rank_ladder_minutes"] <= 0 or now < self._retry_at:
            return False
        last = self.ladder(steam_id)
        return last is None or now - last.at >= opts["rank_ladder_minutes"] * 60

    def reads_again(self, steam_id: str, opts: Mapping, now: Optional[float] = None) -> bool:
        """Whether it is time to have the profile read again without a tap on the button."""
        now = time.time() if now is None else now
        return now >= self.next_reading(steam_id, opts, now)

    def next_reading(self, steam_id: str, opts: Mapping, now: Optional[float] = None) -> float:
        """When the profile is read again on its own: at the first fixed time after the last reading, and every minute from
        then on until it works. The first time waits for a fixed time as well. Infinite when it is switched off."""
        now = time.time() if now is None else now
        if not may_refresh(opts) or opts["rank_ladder_minutes"] <= 0:
            return math.inf
        with self._lock:
            account = self._account(steam_id)[1]
        known = [x for x in (account.get("ladder_read"), account.get("ladder_from")) if isinstance(x, (int, float)) and 0 < x <= now]
        return max(fixed_time(known[0] if known else now, opts["rank_ladder_refresh_hours"]), self._reread_at)

    def _recent(self, account: Mapping) -> list[float]:
        """The requests of the last hour, also those before a restart."""
        now, kept = time.time(), account.get("ladder_asked")
        old = [t for t in kept if isinstance(t, (int, float))] if isinstance(kept, list) else []
        first = math.floor(self._asked[0]) if self._asked else math.inf
        self._asked = [t for t in (*(t for t in old if t < first), *self._asked) if now - 3600 < t <= now + 1]
        return self._asked

    def requests(self, steam_id: str) -> int:
        """How many of :data:`MOST_REQUESTS` this program has used in the last hour. Other programs with the key are not in it."""
        with self._lock:
            return len(self._recent(self._account(steam_id)[1]))

    def can_ask(self) -> bool:
        return not self.busy and time.time() >= self._ask_at

    def wait(self) -> float:
        """Seconds until the button works again."""
        return max(0.0, self._ask_at - time.time())

    def fresh_at(self, steam_id: str) -> float:
        """When Steam Ladder can read the profile again (v3.0.0). 0 = nobody knows about an earlier reading, so now."""
        with self._lock:
            read = self._account(steam_id)[1].get("ladder_read")
        return read + REREAD_SECONDS if isinstance(read, (int, float)) and 0 < read <= time.time() else 0.0

    def _reread(self, steam_id: str, refresh: Callable[[str, str], Any]) -> Callable[[str, str], None]:
        """``refresh`` with a note of when it worked."""
        def work(path: str, key: str) -> None:
            self._reread_at = time.time() + REFUSED_SECONDS
            refresh(path, key)
            with self._lock:
                data, account = self._account(steam_id)
                account["ladder_read"] = int(time.time())
                safe_store.atomic_write_json(self._path(), data)

        return work

    def fetch(self, steam_id: str, area: str, key: str, get: Callable[[str, str], Any] = _get,
              refresh: Optional[Callable[[str, str], Any]] = None, look: bool = True) -> bool:
        """Ask on a thread. ``busy`` falls back when it is over, ``error`` says how it went. ``look``: see :func:`fetch_ladder`."""
        with self._lock:
            if not self.can_ask() or len(self._recent(self._account(steam_id)[1])) > MOST_REQUESTS - LAST_REQUESTS:
                return False
            self.busy, self._ask_at = True, time.time() + PAUSE_SECONDS

        def work() -> None:
            def counted(ask: Callable[[str, str], Any]) -> Callable[[str, str], Any]:
                def go(path: str, key: str) -> Any:
                    with self._lock:
                        self._asked.append(time.time())
                    return ask(path, key)
                return go

            try:
                again = self._reread(steam_id, counted(refresh)) if refresh is not None else None
                found = fetch_ladder(key, steam_id, area, self.ladder(steam_id), counted(get), refresh=again, look=look)
                if found is not None:
                    self.save_ladder(steam_id, found)
                    self.error = ""
            except LadderError as exc:
                self.error, self._retry_at = exc.code, time.time() + (OFFLINE_SECONDS if exc.code == "network" else RETRY_SECONDS)
                self._refused = key if exc.code == "key" else ""
                if exc.code == "throttled":
                    self._ask_at = self._retry_at
            except Exception:  # noqa: BLE001 - an odd answer or a full disk must not leave "busy" behind
                self.error, self._retry_at = "network", time.time() + RETRY_SECONDS
            finally:
                self.busy = False

        threading.Thread(target=work, name="steam-ladder", daemon=True).start()
        return True


# -- everything together -----------------------------------------------------------------------

@dataclass(frozen=True)
class Report:
    total: float
    pace: Pace
    steps: tuple[Step, ...]
    reached: float                          # the last goal behind, 0 = none yet
    limit: Optional[float] = None           # as far as the present games get
    target: float = 0.0                     # target playtime needed for the next goal beyond that
    ladder: Optional[Ladder] = None
    places: Optional[rank_places.Places] = None     # the own place, what was gained and the next ones
    areas: Mapping[str, rank_places.Places] = field(default_factory=dict)   # the same for the country, the region and the world

    def seconds_to(self, goal: Goal, total: float) -> Optional[float]:
        """The countdown with the total of this very second; ``None`` = never at this pace."""
        gain = self.pace.per_day - goal.speed
        return max(0.0, goal.hours - total) / gain * 86400 if gain > 0 else None

    @property
    def next(self) -> Optional[Step]:
        return next((s for s in self.steps if not s.goal.place), None)

    @property
    def rival(self) -> Optional[Step]:
        return next((s for s in self.steps if s.goal.place), None)


def areas_for(ladder: Optional[Ladder], looks: Sequence[rank_places.Look], per_day: float, opts: Mapping) -> dict[str, rank_places.Places]:
    """The next places of every area, to switch between them without a new question."""
    found = {area: places_for(ladder, looks, per_day, {**opts, "rank_ladder_area": area}) for area in AREAS if ladder and getattr(ladder, area)}
    return {area: p for area, p in found.items() if p is not None}


def places_for(ladder: Optional[Ladder], looks: Sequence[rank_places.Look], per_day: float, opts: Mapping) -> Optional[rank_places.Places]:
    if ladder is None or not opts["rank_ladder"]:
        return None
    area = opts["rank_ladder_area"] if getattr(ladder, opts["rank_ladder_area"]) else "world"
    best = [p.hours for p in ladder.of(area).players]
    return rank_places.places(looks, ladder.look, area, best, per_day, opts["rank_place_since"], opts["rank_place_step"],
                              opts["rank_place_rows"] if opts["rank_places"] else 0, opts["rank_window_days"])


def report(total: float, the_pace: Pace, opts: Mapping, limit: Optional[float] = None,
           open_hours: Sequence[float] = (), ladder: Optional[Ladder] = None, own_id: str = "",
           looks: Sequence[rank_places.Look] = ()) -> Report:
    """``open_hours``: playtime of every game that a higher target would bring back into the queue."""
    goals = goals_for(total, opts)
    above = ladder.of(opts["rank_ladder_area"] if ladder.others else ladder.area).goals(own_id, total, opts["rank_ladder_rows"]) if ladder is not None and opts["rank_ladder"] else []
    ahead = steps(total, the_pace.per_day, [*goals, *above], limit)
    first = next((s for s in ahead if s.beyond), None)
    return Report(total, the_pace, tuple(ahead), last_reached(total, goals), limit,
                  needed_target(open_hours, first.missing) if first else 0.0,
                  ladder if opts["rank_ladder"] else None, places_for(ladder, looks, the_pace.per_day, opts),
                  areas_for(ladder, looks, the_pace.per_day, opts))


def outlook(games: Iterable[Any], done: set[int], settings: Any, total: float,
            only: Optional[Container[int]] = None) -> tuple[Optional[float], list[float]]:
    """(how far the queue gets or None for endless, playtime of the games a target decides about).
    ``only``: the games this total is about, None = all."""
    from . import playlists
    from .scheduler import SKIP_PLAYTIME, buffer_hours, game_target, select_games
    settings = playlists.still(settings)
    opts = options_from(settings)
    chosen = select_games(games, done, settings)
    plan = playlists.plan(settings)
    left = 0.0

    def mine(g: Any) -> bool:
        return counts(g.kind, opts) and (only is None or g.appid in only)

    for g in chosen.todo:
        if only is not None and not mine(g):
            continue
        if plan is not None:        # v3.1.7: all blocks the game still goes through
            seconds = plan.seconds(g.appid, g.playtime_hours, 0.1)
            hours = 0.0 if seconds <= 0 else (seconds + sum(n for _b, n in plan.further(g.appid, g.playtime_hours, 0.1))) / 3600
        else:
            target = game_target(g.appid, settings)
            hours = target - g.playtime_hours + buffer_hours(settings) if target > 0 else float(settings.hours_per_game or 0)
        if hours <= 0:
            return None, []
        if mine(g):
            left += hours
    pool = [g.playtime_hours for g in [*chosen.todo, *chosen.skipped[SKIP_PLAYTIME]] if mine(g)]
    return total + left, pool if (settings.skip_above_hours > 0 if plan is None else not plan.endless) else []
