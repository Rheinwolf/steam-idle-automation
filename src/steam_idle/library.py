"""Fetches the Steam library via IPlayerService/GetOwnedGames."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass

API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"


class LibraryError(RuntimeError):
    """The library could not be loaded; the message is shown to the user."""


@dataclass(frozen=True)
class Game:
    appid: int
    name: str
    playtime_minutes: int = 0
    has_stats: bool = True  # False when Steam says the game has no stats/achievements

    @property
    def playtime_hours(self) -> float:
        return self.playtime_minutes / 60


def parse_owned_games(payload: dict) -> list[Game]:
    response = payload.get("response")
    if response is None:
        raise LibraryError("Unexpected answer from the Steam Web API.")
    if "games" not in response:
        # Happens when the profile's game details are private.
        raise LibraryError(
            "Steam returned no games. Set 'Game details' to Public in your Steam "
            "privacy settings, then try again."
        )
    games = [
        Game(int(g["appid"]), str(g.get("name") or f"App {g['appid']}"), int(g.get("playtime_forever", 0)),
             bool(g.get("has_community_visible_stats", False)))
        for g in response["games"]
    ]
    return sorted(games, key=lambda g: g.name.lower())


def fetch_owned_games(api_key: str, steam_id: str, timeout: float = 30.0) -> list[Game]:
    query = urllib.parse.urlencode(
        {
            "key": api_key.strip(),
            "steamid": steam_id.strip(),
            "include_appinfo": 1,
            "include_played_free_games": 1,
            "format": "json",
        }
    )
    request = urllib.request.Request(f"{API_URL}?{query}", headers={"User-Agent": "steam-idle-automation"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:
            payload = json.loads(answer.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            raise LibraryError("Steam rejected the API key (HTTP %d). Check the key." % exc.code) from exc
        if exc.code == 400:
            raise LibraryError("Steam rejected the request (HTTP 400). Check the SteamID64.") from exc
        raise LibraryError(f"Steam Web API error: HTTP {exc.code}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise LibraryError(f"Could not reach the Steam Web API: {exc}") from exc
    except ValueError as exc:
        raise LibraryError("The Steam Web API sent an invalid answer.") from exc
    return parse_owned_games(payload)
