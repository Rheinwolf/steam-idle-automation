"""Steam Replay (v5.0.6): what Steam itself writes about the year, for a page in the year in review.

Steam's Replay page gets its numbers from ``ISaleFeatureService/GetUserYearInReview``. Without a login
the service answers only for people whose Replay is public, so the app asks as the account itself: with
the web login when it belongs to this account, else with the Web API key, else without either.

Only numbers from the answer are passed on. Steam gives exact seconds for the year, for each month and
for the ten most played games; every other game is a rounded share and is therefore left out here.
Nothing is saved: Steam keeps the Replay of past years. No window code.
"""
from __future__ import annotations

import http.client
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Optional

from . import community_login, other_device

URL = "https://api.steampowered.com/ISaleFeatureService/GetUserYearInReview/v1/"
PAGE = "https://store.steampowered.com/replay/{year}"
FIRST_YEAR = 2022               # the first Steam Replay
TIMEOUT = 20
MAX_BYTES = 8_000_000
OPEN = ("browser", "steam")

LOADING, READY, SIGNIN, NONE, NETWORK, CHANGED = "loading", "ready", "signin", "none", "network", "changed"


@dataclass
class Replay:
    """``state`` says whether the numbers count or why there are none."""
    year: int
    state: str = LOADING
    seconds: int = 0
    sessions: int = 0
    games: int = 0
    new_games: int = 0
    achievements: Optional[int] = None
    streak: int = 0                                                 # days in a row
    months: list[int] = field(default_factory=lambda: [0] * 12)     # seconds
    top: list[tuple[int, int]] = field(default_factory=list)        # (appid, seconds), exact


class _Refused(Exception):
    """Steam does not show this Replay to whoever asked."""


def _box(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _rows(value: Any) -> list[dict]:
    return [x for x in value if isinstance(x, dict)] if isinstance(value, list) else []


def _int(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def page_address(year: int, where: str = "browser") -> str:
    address = PAGE.format(year=int(year))
    return "steam://openurl/" + address if where == "steam" else address


def parse(answer: Any, year: int) -> Replay:
    """Steam's answer as a :class:`Replay`; an empty one means Steam has none for this year."""
    stats = _box(_box(_box(answer).get("response")).get("stats"))
    play = _box(stats.get("playtime_stats"))
    total = _box(play.get("total_stats"))
    out = Replay(year, NONE)
    if _int(stats.get("year")) != year or not _int(total.get("total_playtime_seconds")):
        return out
    out.state = READY
    out.seconds, out.sessions = _int(total["total_playtime_seconds"]), _int(total.get("total_sessions"))
    games = [g for g in _rows(play.get("game_summary")) if _int(g.get("appid"))]
    out.games, out.new_games = len(games), sum(g.get("new_this_year") is True for g in games)
    summary = _box(play.get("summary_stats"))
    if "total_achievements" in summary:
        out.achievements = _int(summary["total_achievements"])
    out.streak = _int(_box(play.get("playtime_streak")).get("longest_consecutive_days"))
    for month in _rows(play.get("months")):
        at = time.gmtime(_int(month.get("rtime_month")))            # Steam's months begin at 0:00 UTC
        if at.tm_year == year:
            out.months[at.tm_mon - 1] = _int(_box(month.get("stats")).get("total_playtime_seconds"))
    top = [(_int(g.get("appid")), _int(_box(g.get("stats")).get("total_playtime_seconds")))
           for g in _rows(play.get("games"))]
    out.top = sorted((x for x in top if all(x)), key=lambda x: (-x[1], x[0]))
    return out


def _ask(steamid: str, year: int, login: Mapping[str, str], opener: Callable[..., Any]) -> Any:
    query = urllib.parse.urlencode({"steamid": steamid, "year": year, **login})
    req = urllib.request.Request(f"{URL}?{query}", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with opener(req, timeout=TIMEOUT) as resp:
            result = _int((getattr(resp, "headers", None) or {}).get("x-eresult"))
            text = resp.read(MAX_BYTES).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:       # never pass the address on: it holds the login
        code = exc.code
        exc.close()
        if code in (400, 401, 403):
            raise _Refused from None
        raise OSError(f"HTTP {code}") from None
    if result > 1:
        # 8 and 15: private, or there is no Replay. Steam does not say which.
        if result in (5, 8, 9, 15, 42):
            raise _Refused
        raise OSError(f"Steam {result}")
    return json.loads(text)


def fetch(steamid: str, year: int, login_secure: str = "", api_key: str = "",
          opener: Callable[..., Any] = urllib.request.urlopen) -> Replay:
    """The Replay of one account and year. Never raises for anything Steam or the network does."""
    if not steamid.isdigit() or year < FIRST_YEAR:
        return Replay(year, NONE)
    owner, _token = community_login.split(login_secure)
    token = other_device.token_from_login(login_secure) if str(owner) == steamid else ""
    logins: list[dict[str, str]] = []
    if token:
        logins.append({"access_token": token})
    if api_key:
        logins.append({"key": api_key})
    trouble = ""
    for login in [*logins, {}]:
        try:
            found = parse(_ask(steamid, year, login, opener), year)
        except _Refused:
            continue
        except ValueError:
            trouble = CHANGED
            continue
        except (OSError, http.client.HTTPException):
            trouble = NETWORK
            continue
        if found.state == READY:
            return found
    return Replay(year, trouble or (NONE if token else SIGNIN))
