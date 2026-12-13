"""Builds the library: Steam Web API, free licenses, installed apps/tools and hand-typed AppIDs."""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Iterable, Optional

API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"


# Where a title comes from
KIND_GAME = "game"    # owned game (Web API)
KIND_FREE = "free"    # free license (Web API with include_free_sub)
KIND_APP = "app"      # installed app, tool or software that the Web API does not list
KIND_EXTRA = "extra"  # AppID typed in by hand
KINDS = (KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA)

# Steam's own helpers that are installed like apps but are no titles to idle
SYSTEM_APPIDS = {228980, 1070560, 1391110, 1628350, 1493710, 1826330, 2180100, 2230260, 961940, 1420170}
SYSTEM_NAME = re.compile(r"redistributable|steamworks common|proton|steam linux runtime|steamvr", re.I)


class LibraryError(RuntimeError):
    """The library could not be loaded; the message is shown to the user."""


@dataclass(frozen=True)
class Game:
    appid: int
    name: str
    playtime_minutes: int = 0
    has_stats: bool = True  # False when Steam says the game has no stats/achievements
    kind: str = KIND_GAME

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


def fetch_owned_games(api_key: str, steam_id: str, timeout: float = 30.0, free_sub: bool = False) -> list[Game]:
    query = urllib.parse.urlencode(
        {
            "key": api_key.strip(),
            "steamid": steam_id.strip(),
            "include_appinfo": 1,
            "include_played_free_games": 1,
            "include_free_sub": 1 if free_sub else 0,
            "skip_unvetted_apps": 0,  # also list titles Valve has not reviewed yet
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


# -- installed apps and tools ---------------------------------------------------

def find_steam_folder(configured: str = "") -> Optional[Path]:
    """The Steam installation folder: the configured one, the registry, or common places."""
    candidates: list[Path] = []
    if configured.strip():
        candidates.append(Path(configured.strip()))
    if sys.platform == "win32":
        try:
            import winreg

            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
                candidates.append(Path(winreg.QueryValueEx(key, "SteamPath")[0]))
        except OSError:
            pass
        for drive in "CDEFG":
            candidates += [Path(f"{drive}:/Program Files (x86)/Steam"), Path(f"{drive}:/Program Files/Steam"),
                           Path(f"{drive}:/Steam"), Path(f"{drive}:/SteamLibrary")]
    else:
        home = Path.home()
        candidates += [home / ".steam/steam", home / ".local/share/Steam"]
    for path in candidates:
        if (path / "steamapps").is_dir():
            return path
    return None


_VDF_PAIR = re.compile(r'"([^"]+)"\s+"((?:[^"\\]|\\.)*)"')


def _vdf_values(text: str, key: str) -> list[str]:
    return [value.replace("\\\\", "\\") for k, value in _VDF_PAIR.findall(text) if k.lower() == key]


def library_folders(steam: Path) -> list[Path]:
    """All Steam library folders (the main one plus those in libraryfolders.vdf)."""
    folders = [steam]
    try:
        text = (steam / "steamapps" / "libraryfolders.vdf").read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    for value in _vdf_values(text, "path"):
        path = Path(value)
        if path not in folders and (path / "steamapps").is_dir():
            folders.append(path)
    return folders


def installed_apps(steam: Optional[Path]) -> list[Game]:
    """Everything installed through Steam (games, apps, tools, software), from appmanifest_*.acf."""
    if steam is None:
        return []
    found: dict[int, Game] = {}
    for folder in library_folders(steam):
        for manifest in sorted((folder / "steamapps").glob("appmanifest_*.acf")):
            try:
                text = manifest.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            ids, names = _vdf_values(text, "appid"), _vdf_values(text, "name")
            if not ids or not ids[0].isdigit():
                continue
            appid = int(ids[0])
            name = names[0] if names else f"App {appid}"
            if appid in SYSTEM_APPIDS or SYSTEM_NAME.search(name):
                continue
            found[appid] = Game(appid, name, kind=KIND_APP)
    return list(found.values())


def merge_library(owned: Iterable[Game], free: Iterable[Game], installed: Iterable[Game],
                  extra_ids: Iterable[int]) -> list[Game]:
    """One list without duplicates; the first source that knows a title wins."""
    result: dict[int, Game] = {}
    for game in owned:
        result.setdefault(game.appid, replace(game, kind=KIND_GAME))
    for game in free:
        result.setdefault(game.appid, replace(game, kind=KIND_FREE))
    names = {}
    for game in installed:
        names[game.appid] = game.name
        result.setdefault(game.appid, replace(game, kind=KIND_APP, has_stats=False))
    for appid in extra_ids:
        result.setdefault(appid, Game(appid, names.get(appid, f"App {appid}"), kind=KIND_EXTRA))
    return sorted(result.values(), key=lambda g: g.name.lower())


def fetch_library(api_key: str, steam_id: str, steam_path: str = "", extra_ids: Iterable[int] = (),
                  log=lambda message: None) -> list[Game]:
    """The whole library from every source. Only the first Web API call may fail hard."""
    owned = fetch_owned_games(api_key, steam_id)
    try:
        free = fetch_owned_games(api_key, steam_id, free_sub=True)
    except LibraryError as exc:
        log(f"Free licenses skipped: {exc}")
        free = []
    steam = find_steam_folder(steam_path)
    if steam is None:
        log("Steam folder not found – installed apps and tools are skipped.")
    installed = installed_apps(steam)
    return merge_library(owned, free, installed, extra_ids)
