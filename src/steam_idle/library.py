"""Builds the library: Steam Web API, local Steam client cache, installed apps/tools and hand-typed AppIDs."""

from __future__ import annotations

import concurrent.futures
import json
import re
import struct
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Iterable, Mapping, Optional

API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"
TOP_ACHIEVEMENTS_URL = "https://api.steampowered.com/IPlayerService/GetTopAchievementsForGames/v1/"


# Where a title comes from
KIND_GAME = "game"    # owned game (Web API or local Steam license)
KIND_FREE = "free"    # free license (Web API include_free_sub or local FreeOnDemand license)
KIND_APP = "app"      # app, tool or software (local Steam library or installed manifest)
KIND_EXTRA = "extra"  # AppID typed in by hand
KINDS = (KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA)

# Steam's own helpers that are installed like apps but are no titles to idle
SYSTEM_APPIDS = {228980, 1070560, 1391110, 1628350, 1493710, 1826330, 2180100, 2230260, 961940, 1420170}
SYSTEM_NAME = re.compile(r"redistributable|steamworks common|proton|steam linux runtime|steamvr", re.I)

# Steamworks SDK sample app (Package 0) – used by the Test button, should not pollute the real library
SPACEWAR_APPID = 480
STEAMID64_BASE = 76561197960265728

# Local appinfo.vdf / packageinfo.vdf constants
_APPINFO_V27 = 0x07564427
_APPINFO_V28 = 0x07564428
_APPINFO_V29 = 0x07564429
_PKGINFO_V27 = 0x06565527
_PKGINFO_V28 = 0x06565528
_BILLING_FREE_ON_DEMAND = 12
_PLAYABLE_TYPES = {"game", "application", "tool"}


class LibraryError(RuntimeError):
    """The library could not be loaded; the message is shown to the user."""


@dataclass(frozen=True)
class Game:
    appid: int
    name: str
    playtime_minutes: int = 0
    has_stats: bool = True  # False when Steam says the game has no stats/achievements
    kind: str = KIND_GAME
    achievements_unlocked: int = 0
    achievements_total: Optional[int] = None  # None = not loaded yet; 0 = confirmed no achievements

    @property
    def playtime_hours(self) -> float:
        return self.playtime_minutes / 60

    @property
    def has_achievements(self) -> bool:
        if self.achievements_total is not None:
            return self.achievements_total > 0
        return self.has_stats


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


def parse_achievement_progress(payload: dict) -> dict[int, tuple[int, int]]:
    """Parse ``IPlayerService/GetTopAchievementsForGames`` into ``{appid: (unlocked, total)}``."""
    games = payload.get("response", {}).get("games")
    if not isinstance(games, list):
        return {}
    progress: dict[int, tuple[int, int]] = {}
    for entry in games:
        try:
            appid = int(entry["appid"])
            total = max(0, int(entry.get("total_achievements", 0)))
            unlocked = len(entry.get("achievements") or ())
        except (KeyError, TypeError, ValueError):
            continue
        progress[appid] = (min(unlocked, total) if total > 0 else 0, total)
    return progress


def fetch_achievement_progress(api_key: str, steam_id: str, appids: Iterable[int],
                               batch_size: int = 100, timeout: float = 30.0,
                               max_workers: int = 6,
                               log=lambda message: None) -> dict[int, tuple[int, int]]:
    """Fetch ``(unlocked, total)`` achievement counts in batches of 100 titles."""
    unique = list(dict.fromkeys(int(a) for a in appids if int(a) > 0))
    if not unique or not api_key.strip() or not steam_id.strip():
        return {}
    batches = [unique[i:i + batch_size] for i in range(0, len(unique), batch_size)]

    def _fetch_batch(batch: list[int]) -> dict[int, tuple[int, int]]:
        params: dict[str, object] = {
            "key": api_key.strip(),
            "steamid": steam_id.strip(),
            "max_achievements": 10000,
        }
        for idx, appid in enumerate(batch):
            params[f"appids[{idx}]"] = appid
        query = urllib.parse.urlencode(params)
        req = urllib.request.Request(f"{TOP_ACHIEVEMENTS_URL}?{query}",
                                     headers={"User-Agent": "steam-idle-automation"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as answer:
                payload = json.loads(answer.read().decode("utf-8"))
            return parse_achievement_progress(payload)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            log(f"Achievement progress batch skipped: {exc}")
            return {}

    result: dict[int, tuple[int, int]] = {}
    workers = max(1, min(max_workers, len(batches)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for part in pool.map(_fetch_batch, batches):
            result.update(part)
    return result


def apply_achievement_progress(games: Iterable[Game],
                               progress: Mapping[int, tuple[int, int]]) -> list[Game]:
    """Return a copy of ``games`` enriched with fetched ``(unlocked, total)`` counts."""
    out: list[Game] = []
    for game in games:
        counts = progress.get(game.appid)
        if counts is None:
            out.append(game)
        else:
            unlocked, total = counts
            out.append(replace(game, achievements_unlocked=unlocked, achievements_total=total,
                               has_stats=(total > 0)))
    return out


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


# -- local Steam client cache (appinfo.vdf, packageinfo.vdf, localconfig.vdf) --

def _read_cstring(buf: bytes, pos: int) -> tuple[str, int]:
    end = buf.index(b"\x00", pos)
    return buf[pos:end].decode("utf-8", "replace"), end + 1


def _read_bvdf(buf: bytes, pos: int, string_table: Optional[list[str]] = None) -> tuple[dict, int]:
    """Parse one Steam binary VDF object starting at ``pos``."""
    out: dict = {}
    length = len(buf)
    while pos < length:
        kind = buf[pos]
        pos += 1
        if kind in (8, 11):  # end of table
            break
        if string_table is not None:
            (idx,) = struct.unpack_from("<I", buf, pos)
            pos += 4
            key = string_table[idx]
        else:
            key, pos = _read_cstring(buf, pos)
        if kind == 0:
            val, pos = _read_bvdf(buf, pos, string_table)
        elif kind == 1:
            val, pos = _read_cstring(buf, pos)
        elif kind == 2:
            (val,) = struct.unpack_from("<i", buf, pos)
            pos += 4
        elif kind == 3:
            (val,) = struct.unpack_from("<f", buf, pos)
            pos += 4
        elif kind in (4, 6):
            (val,) = struct.unpack_from("<I", buf, pos)
            pos += 4
        elif kind == 5:
            # Rare UTF-16LE null-terminated wide string
            end = pos
            while end + 1 < length and (buf[end] or buf[end + 1]):
                end += 2
            val = buf[pos:end].decode("utf-16-le", "replace")
            pos = end + 2
        elif kind == 7:
            (val,) = struct.unpack_from("<Q", buf, pos)
            pos += 8
        elif kind == 10:
            (val,) = struct.unpack_from("<q", buf, pos)
            pos += 8
        else:
            raise ValueError(f"Unsupported binary VDF field type {kind}")
        out[key.lower()] = val
    return out, pos


def read_appinfo(steam: Optional[Path]) -> dict[int, dict]:
    """Read app names, types and flags from ``appcache/appinfo.vdf`` (v27–v29)."""
    if steam is None:
        return {}
    path = steam / "appcache" / "appinfo.vdf"
    try:
        buf = path.read_bytes()
    except OSError:
        return {}
    if len(buf) < 8:
        return {}
    magic, _universe = struct.unpack_from("<II", buf, 0)
    if magic == _APPINFO_V29:
        if len(buf) < 16:
            return {}
        (strtab_off,) = struct.unpack_from("<Q", buf, 8)
        if strtab_off < 16 or strtab_off + 4 > len(buf):
            return {}
        pos = strtab_off
        (str_count,) = struct.unpack_from("<I", buf, pos)
        pos += 4
        strtab: Optional[list[str]] = []
        try:
            for _ in range(str_count):
                s, pos = _read_cstring(buf, pos)
                strtab.append(s)
        except (ValueError, IndexError):
            return {}
        pos, end_limit, entry_header = 16, strtab_off, 60
    elif magic == _APPINFO_V28:
        strtab, pos, end_limit, entry_header = None, 8, len(buf), 60
    elif magic == _APPINFO_V27:
        strtab, pos, end_limit, entry_header = None, 8, len(buf), 40
    else:
        return {}

    apps: dict[int, dict] = {}
    while pos + 8 <= end_limit:
        appid, size = struct.unpack_from("<II", buf, pos)
        pos += 8
        if appid == 0:
            break
        entry_end = pos + size
        if entry_end > end_limit or size <= entry_header:
            break
        try:
            kv, _ = _read_bvdf(buf, pos + entry_header, strtab)
        except (ValueError, struct.error, IndexError):
            pos = entry_end
            continue
        common = kv.get("appinfo", {}).get("common", {})
        if isinstance(common, dict):
            name = str(common.get("name") or f"App {appid}")
            app_type = str(common.get("type") or "").lower()
            is_free = bool(common.get("isfreeapp") or common.get("freetodownload")
                           or common.get("freedownload") or common.get("freeondemand"))
            has_stats = bool(common.get("community_visible_stats"))
            apps[appid] = {"name": name, "type": app_type, "free": is_free, "has_stats": has_stats}
        pos = entry_end
    return apps


def read_packageinfo(steam: Optional[Path]) -> dict[int, set[int]]:
    """Read owned non-zero packages from ``appcache/packageinfo.vdf``.

    Returns ``{appid: set_of_billing_types}`` for every AppID covered by a non-zero
    package on this Steam installation (Package 0 is Valve's universal base package
    with 100+ dedicated servers and SDKs and is intentionally excluded).
    """
    if steam is None:
        return {}
    path = steam / "appcache" / "packageinfo.vdf"
    try:
        buf = path.read_bytes()
    except OSError:
        return {}
    if len(buf) < 8:
        return {}
    magic, _universe = struct.unpack_from("<II", buf, 0)
    if magic == _PKGINFO_V28:
        pkg_header = 32  # sha1(20) + change_number(4) + pics_token(8)
    elif magic == _PKGINFO_V27:
        pkg_header = 24  # sha1(20) + change_number(4)
    else:
        return {}

    pos = 8
    length = len(buf)
    owned_apps: dict[int, set[int]] = {}
    while pos + 4 <= length:
        (pkgid,) = struct.unpack_from("<I", buf, pos)
        pos += 4
        if pkgid == 0xFFFFFFFF:
            break
        if pos + pkg_header >= length:
            break
        pos += pkg_header
        try:
            kv, pos = _read_bvdf(buf, pos, None)
        except (ValueError, struct.error, IndexError):
            break
        if pkgid == 0:
            continue
        pdict = kv.get(str(pkgid), {})
        if not isinstance(pdict, dict):
            continue
        billing = int(pdict.get("billingtype", -1))
        appids = pdict.get("appids", {})
        if isinstance(appids, dict):
            for raw in appids.values():
                try:
                    aid = int(raw)
                except (TypeError, ValueError):
                    continue
                owned_apps.setdefault(aid, set()).add(billing)
    return owned_apps


_VDF_TOKEN = re.compile(r'"([^"\\]*(?:\\.[^"\\]*)*)"|\{|\}')
_PLAYTIME_RE = re.compile(r'"Playtime"\s+"(\d+)"', re.I)


def read_local_playtimes(steam: Optional[Path], steam_id: str) -> dict[int, int]:
    """Read per-AppID playtime (in minutes) from ``userdata/<account>/config/localconfig.vdf``."""
    if steam is None or not steam_id.strip().isdigit():
        return {}
    account_id = int(steam_id.strip()) - STEAMID64_BASE
    if account_id <= 0:
        return {}
    path = steam / "userdata" / str(account_id) / "config" / "localconfig.vdf"
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}

    playtimes: dict[int, int] = {}
    for match in re.finditer(r'"apps"\s*\{', text, re.I):
        i, depth = match.end(), 1
        while i < len(text) and depth > 0:
            ch = text[i]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            i += 1
        block = text[match.end():i - 1]
        d = 0
        cur_id: Optional[int] = None
        cur_start: Optional[int] = None
        for tok in _VDF_TOKEN.finditer(block):
            s = tok.group(0)
            if s == "{":
                if d == 0 and cur_id is not None:
                    cur_start = tok.end()
                d += 1
            elif s == "}":
                d -= 1
                if d == 0 and cur_id is not None and cur_start is not None:
                    sub = block[cur_start:tok.start()]
                    pm = _PLAYTIME_RE.search(sub)
                    minutes = int(pm.group(1)) if pm else 0
                    playtimes[cur_id] = max(playtimes.get(cur_id, 0), minutes)
                    cur_id = cur_start = None
            elif d == 0:
                val = tok.group(1)
                cur_id = int(val) if val.isdigit() else None
    return playtimes


def local_steam_library(steam: Optional[Path], steam_id: str = "") -> tuple[list[Game], dict[int, int], dict[int, str]]:
    """Build titles from the local Steam client cache (packages + appinfo + local playtimes).

    Catches everything Steam's Web API omits: unplayed or low-playtime free-to-play
    licenses, mods, software/tools and titles missing from ``GetOwnedGames``.
    """
    if steam is None:
        return [], {}, {}
    appinfo = read_appinfo(steam)
    packages = read_packageinfo(steam)
    playtimes = read_local_playtimes(steam, steam_id)
    names = {aid: info["name"] for aid, info in appinfo.items() if info.get("name")}

    # Every AppID in a non-zero owned package, plus played titles from localconfig (e.g. TF2/Dota 2 in pkg 0)
    candidate_ids = set(packages) | {aid for aid, mins in playtimes.items() if mins > 0 and aid != SPACEWAR_APPID}
    games: list[Game] = []
    for appid in sorted(candidate_ids):
        if appid in SYSTEM_APPIDS:
            continue
        info = appinfo.get(appid)
        if info is None or info["type"] not in _PLAYABLE_TYPES:
            continue
        name = info["name"]
        if SYSTEM_NAME.search(name):
            continue
        if info["type"] in ("application", "tool"):
            kind = KIND_APP
        else:
            billings = packages.get(appid)
            is_free_license = info["free"] or not billings or billings == {_BILLING_FREE_ON_DEMAND}
            kind = KIND_FREE if is_free_license else KIND_GAME
        games.append(Game(appid, name, playtimes.get(appid, 0), info["has_stats"], kind))
    return games, playtimes, names


def merge_library(owned: Iterable[Game], free: Iterable[Game], installed: Iterable[Game],
                  extra_ids: Iterable[int], local: Iterable[Game] = (),
                  local_playtimes: Optional[Mapping[int, int]] = None,
                  extra_names: Optional[Mapping[int, str]] = None) -> list[Game]:
    """One list without duplicates; the first source that knows a title wins."""
    playtimes = local_playtimes or {}
    names: dict[int, str] = dict(extra_names or {})
    result: dict[int, Game] = {}
    for game in owned:
        pt = max(game.playtime_minutes, playtimes.get(game.appid, 0))
        result.setdefault(game.appid, replace(game, kind=KIND_GAME, playtime_minutes=pt))
    for game in free:
        pt = max(game.playtime_minutes, playtimes.get(game.appid, 0))
        result.setdefault(game.appid, replace(game, kind=KIND_FREE, playtime_minutes=pt))
    for game in local:
        pt = max(game.playtime_minutes, playtimes.get(game.appid, 0))
        result.setdefault(game.appid, replace(game, playtime_minutes=pt))
    for game in installed:
        names.setdefault(game.appid, game.name)
        pt = max(game.playtime_minutes, playtimes.get(game.appid, 0))
        result.setdefault(game.appid, replace(game, kind=KIND_APP, has_stats=False, playtime_minutes=pt))
    for appid in extra_ids:
        result.setdefault(appid, Game(appid, names.get(appid, f"App {appid}"),
                                      playtime_minutes=playtimes.get(appid, 0), kind=KIND_EXTRA))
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
        log("Steam folder not found – local library cache and installed apps are skipped.")
        local, local_playtimes, extra_names, installed = [], {}, {}, []
    else:
        local, local_playtimes, extra_names = local_steam_library(steam, steam_id)
        installed = installed_apps(steam)
    return merge_library(owned, free, installed, extra_ids, local=local,
                         local_playtimes=local_playtimes, extra_names=extra_names)
