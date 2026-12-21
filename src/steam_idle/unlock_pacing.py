"""Unlock achievements at the pace of a real playthrough (v3.9.7).

The older "natural" switch only sorts by worldwide unlock rate and waits a random pause.
This module also derives the *pauses*:

- ``global``: the rarer an achievement is compared with the one before, the longer the pause.
  All pauses together take the wanted time per game.
- ``friend``: order and pauses of a public Steam profile (its unlock times), optionally faster.

Every pause belongs to one achievement ("time since the one before it"), so a game that is
already half done takes about half the time, and a stopped run simply goes on later.

Pure functions without Steam or window code; used by the worker, the scheduler (estimates) and
the settings. Same rules as ``flutter_preview/lib/core/unlock_pacing.dart``; both are checked
against ``tests/fixtures/shared/unlock_pacing.json``.
"""

from __future__ import annotations

import json
import math
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable, Iterable, Optional

MODE_MANUAL, MODE_GLOBAL, MODE_FRIEND = "manual", "global", "friend"
MODES = (MODE_MANUAL, MODE_GLOBAL, MODE_FRIEND)
BASES = ("game", "achievement")          # time per game / average time per achievement
MISSING = ("global", "skip")             # achievements the friend does not have
FALLBACKS = ("global", "skip")           # friend's data cannot be read for this game

# Option defaults (= recommended values). Keys are the config.json names.
DEFAULTS = {
    "ach_pace_mode": MODE_MANUAL,
    "ach_pace_basis": "game",
    "ach_pace_hours": 10.0,               # basis "game": hours for ALL achievements of one game
    "ach_pace_minutes": 15.0,             # basis "achievement": average minutes per achievement
    "ach_pace_even_share": 25,            # % of the time spread evenly, the rest follows the rarity
    "ach_pace_jitter": 30,                # every pause varies by up to +- N %
    "ach_pace_min_gap_seconds": 20.0,
    "ach_pace_max_gap_minutes": 180.0,    # 0 = no limit
    "ach_pace_first_delay_minutes": 5.0,  # wait before the first unlock of a run
    "ach_pace_friend": "",                # SteamID64, profile link or custom name
    "ach_pace_friend_speed": 1.0,         # 2 = twice as fast as the friend
    "ach_pace_missing": "global",
    "ach_pace_fallback": "global",
}
_CHOICES = {"ach_pace_mode": MODES, "ach_pace_basis": BASES,
            "ach_pace_missing": MISSING, "ach_pace_fallback": FALLBACKS}
_LIMITS = {
    "ach_pace_hours": (0.1, 2000.0), "ach_pace_minutes": (0.1, 10_000.0), "ach_pace_even_share": (0, 100),
    "ach_pace_jitter": (0, 90), "ach_pace_min_gap_seconds": (1.0, 86_400.0),
    "ach_pace_max_gap_minutes": (0.0, 43_200.0), "ach_pace_first_delay_minutes": (0.0, 1440.0),
    "ach_pace_friend_speed": (0.1, 1000.0),
}
_PREFIX = "ach_pace_"

# The friend mode needs the Web API key in the worker. It travels in the environment of that one
# process, never on the command line (visible in the task manager) and never in a log line.
KEY_ENV = "SIA_PACING_KEY"

MIN_RATE = 0.1  # % – Steam rounds rarer ones to 0
API = "https://api.steampowered.com/"


# -- options -------------------------------------------------------------------------------

def normalize_options(values: dict) -> dict:
    """Every option with a valid value (unknown/broken ones fall back to the default)."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, str):
            text = str(raw if raw is not None else "").strip()
            out[key] = text if key not in _CHOICES or text in _CHOICES[key] else default
            continue
        try:
            number = float(raw)
            if not math.isfinite(number):
                raise ValueError
        except (TypeError, ValueError):
            number = float(default)
        lo, hi = _LIMITS[key]
        number = max(lo, min(number, hi))
        out[key] = int(number) if isinstance(default, int) else float(number)
    return out


def options_from(settings: object) -> dict:
    """The pacing options of a Settings object (or a dict)."""
    if isinstance(settings, dict):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


def is_active(options: dict) -> bool:
    return options.get("ach_pace_mode") in (MODE_GLOBAL, MODE_FRIEND)


def encode_options(options: dict) -> str:
    """``mode=global;hours=10;…`` for the worker's command line (no quotes, no spaces)."""
    opts = normalize_options(options)
    friend = parse_friend(opts["ach_pace_friend"])
    opts["ach_pace_friend"] = friend[1] if friend else ""
    return ";".join(f"{key[len(_PREFIX):]}={value:g}" if isinstance(value, (int, float))
                    else f"{key[len(_PREFIX):]}={value}" for key, value in opts.items())


def decode_options(text: str) -> dict:
    values = {}
    for part in (text or "").split(";"):
        key, sep, value = part.partition("=")
        if sep:
            values[_PREFIX + key.strip()] = value.strip()
    return normalize_options(values)


def parse_friend(text: str) -> Optional[tuple[str, str]]:
    """``("id", SteamID64)`` or ``("vanity", name)`` from an ID, a profile link or a custom name."""
    text = (text or "").strip()
    link = re.fullmatch(r"(?:https?://)?(?:www\.)?steamcommunity\.com/(profiles|id)/([^/?#\s]+).*", text, re.I)
    if link:
        text = link.group(2)
        if link.group(1).lower() == "profiles":
            return ("id", text) if re.fullmatch(r"7656119\d{10}", text) else None
    elif re.fullmatch(r"7656119\d{10}", text):
        return "id", text
    return ("vanity", text) if re.fullmatch(r"[A-Za-z0-9_-]{2,64}", text) else None


# -- timing --------------------------------------------------------------------------------

def rarity(rate: float) -> float:
    """0 for an achievement everybody has, growing without a jump the rarer it gets."""
    return -math.log(max(MIN_RATE, min(100.0, rate)) / 100.0)


def global_gaps(names: Iterable[str], rates: dict[str, float], options: dict) -> list[tuple[str, float]]:
    """All achievements, most common first, each with its pause in seconds since the one before."""
    names = list(names)
    if not names:
        return []
    indexed = sorted(enumerate(names),
                     key=lambda p: (p[1] not in rates, -rates.get(p[1], 0.0), p[0]))
    ordered = [name for _, name in indexed]
    if options["ach_pace_basis"] == "achievement":
        length = options["ach_pace_minutes"] * 60.0 * len(ordered)
    else:
        length = options["ach_pace_hours"] * 3600.0
    steps, last = [], 0.0
    for name in ordered:
        now = rarity(rates[name]) if name in rates else last
        steps.append(max(0.0, now - last))
        last = max(last, now)
    total = sum(steps)
    even = 1.0 if total <= 0 else options["ach_pace_even_share"] / 100.0
    return [(name, length * (even / len(ordered) + ((1.0 - even) * step / total if total > 0 else 0.0)))
            for name, step in zip(ordered, steps)]


def friend_gaps(names: Iterable[str], times: dict[str, int], options: dict) -> list[tuple[str, float]]:
    """The achievements the friend has, in the friend's order, with the friend's pauses."""
    own = sorted((times[n], i, n) for i, n in enumerate(names) if n in times)
    out, last = [], 0
    for stamp, _, name in own:
        out.append((name, (stamp - last) / options["ach_pace_friend_speed"] if last > 0 else 0.0))
        last = stamp
    return out


def build_plan(locked: Iterable[str], names: Iterable[str], rates: dict[str, float], options: dict,
               friend_times: Optional[dict[str, int]] = None,
               rng: Optional[Callable[[], float]] = None) -> list[tuple[str, float]]:
    """``[(name, seconds to wait before it), …]`` for the achievements that are still locked.

    ``names`` are all achievements that can be unlocked by the client, also the ones already
    unlocked: they keep their share of the time. ``friend_times`` is None when the friend's data
    could not be read (or in global mode).
    """
    if rng is None:
        import random
        rng = random.random
    names = list(names)
    todo = set(locked)
    if options["ach_pace_mode"] == MODE_FRIEND:
        if friend_times:
            gaps = friend_gaps(names, friend_times, options)
            if options["ach_pace_missing"] == "global":
                gaps += [g for g in global_gaps(names, rates, options) if g[0] not in friend_times]
        elif options["ach_pace_fallback"] == "skip":
            return []
        else:
            gaps = global_gaps(names, rates, options)
    else:
        gaps = global_gaps(names, rates, options)
    low = options["ach_pace_min_gap_seconds"]
    high = options["ach_pace_max_gap_minutes"] * 60.0
    spread = options["ach_pace_jitter"] / 100.0
    plan: list[tuple[str, float]] = []
    for name, gap in gaps:
        if name not in todo:
            continue
        if not plan:
            wait = options["ach_pace_first_delay_minutes"] * 60.0
        else:
            wait = gap * (1.0 + spread * (2.0 * rng() - 1.0))
            if high > 0:
                wait = min(wait, high)
            wait = max(wait, low)
        plan.append((name, wait))
    return plan


def estimate_seconds(open_count: int, total: int, options: dict, max_count: int = 0) -> float:
    """Rough run time of one game (the friend's real pauses are only known in the worker)."""
    planned = min(open_count, max_count) if max_count > 0 else open_count
    if planned <= 0:
        return 0.0
    total = max(total, open_count, 1)
    if options["ach_pace_basis"] == "achievement":
        per = options["ach_pace_minutes"] * 60.0
    else:
        per = options["ach_pace_hours"] * 3600.0 / total
    high = options["ach_pace_max_gap_minutes"] * 60.0
    if high > 0:
        per = min(per, high)
    per = max(per, options["ach_pace_min_gap_seconds"])
    return options["ach_pace_first_delay_minutes"] * 60.0 + (planned - 1) * per


# -- friend's unlock times (Steam Web API) -----------------------------------------------------

class FriendError(Exception):
    """``code``: no_key, invalid, not_found, private, no_data or network. Never contains the URL/key."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _get(path: str, params: dict, timeout: float) -> dict:
    req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(params),
                                 headers={"User-Agent": "SteamIdleAutomation"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as exc:
        raise FriendError({400: "no_data", 401: "no_key", 403: "private"}.get(exc.code, "network")) from None
    except Exception:
        raise FriendError("network") from None
    return data if isinstance(data, dict) else {}


def parse_friend_times(payload: dict) -> dict[str, int]:
    """``{API name: unlock time}`` of the unlocked achievements in a GetPlayerAchievements answer."""
    out: dict[str, int] = {}
    for item in ((payload or {}).get("playerstats") or {}).get("achievements") or []:
        try:
            if int(item.get("achieved") or 0):
                out[str(item["apiname"])] = int(item.get("unlocktime") or 0)
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
    return out


def resolve_friend(api_key: str, text: str, timeout: float = 15.0, get=_get) -> str:
    """SteamID64 for whatever was typed."""
    friend = parse_friend(text)
    if friend is None:
        raise FriendError("invalid")
    if friend[0] == "id":
        return friend[1]
    if not api_key:
        raise FriendError("no_key")
    answer = get("ISteamUser/ResolveVanityURL/v1/", {"key": api_key, "vanityurl": friend[1]}, timeout)
    steam_id = str((answer.get("response") or {}).get("steamid") or "")
    if not steam_id:
        raise FriendError("not_found")
    return steam_id


def fetch_friend_times(api_key: str, text: str, appid: int, timeout: float = 15.0, get=_get) -> dict[str, int]:
    """The friend's unlock times for one game; raises :class:`FriendError`."""
    if not api_key:
        raise FriendError("no_key")
    steam_id = resolve_friend(api_key, text, timeout, get)
    times = parse_friend_times(get("ISteamUserStats/GetPlayerAchievements/v1/",
                                   {"key": api_key, "steamid": steam_id, "appid": int(appid)}, timeout))
    if not times:
        raise FriendError("no_data")
    return times


def check_friend(api_key: str, text: str, timeout: float = 15.0, get=_get) -> tuple[str, str, int]:
    """``(SteamID64, display name, visible games)`` – for the "Check" button in the settings."""
    if not api_key:
        raise FriendError("no_key")
    steam_id = resolve_friend(api_key, text, timeout, get)
    players = (get("ISteamUser/GetPlayerSummaries/v2/", {"key": api_key, "steamids": steam_id}, timeout)
               .get("response") or {}).get("players") or []
    if not players:
        raise FriendError("not_found")
    owned = get("IPlayerService/GetOwnedGames/v1/",
                {"key": api_key, "steamid": steam_id, "include_played_free_games": 1}, timeout).get("response") or {}
    count = int(owned.get("game_count") or 0)
    if count <= 0:
        raise FriendError("private")
    return steam_id, str(players[0].get("personaname") or steam_id), count
