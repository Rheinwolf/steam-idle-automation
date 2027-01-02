"""Builds the library: Steam Web API, local Steam client cache, installed apps/tools and hand-typed AppIDs."""

from __future__ import annotations

import concurrent.futures
import json
import os
import re
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import ach_sets, config as cfg, demo_check, dlc_sets, env_paths, licence, net_watch
from .debug_log import dlog_debug, dlog_info, dlog_warn
from .give_way import breathe

API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"
TOP_ACHIEVEMENTS_URL = "https://api.steampowered.com/IPlayerService/GetTopAchievementsForGames/v1/"


# Where a title comes from
KIND_GAME = "game"    # owned game (Web API or local Steam license)
KIND_FREE = "free"    # free license (Web API include_free_sub or local FreeOnDemand license)
KIND_APP = "app"      # program (local Steam library or installed manifest)
KIND_TOOL = "tool"    # v4.0.6: what Steam calls a tool (dedicated servers, editors, SDKs)
KIND_DEMO = "demo"    # v4.0.6: a demo by Steam's own word, see demo_check.py
KIND_EXTRA = "extra"  # AppID typed in by hand
KIND_FAMILY = "family"  # v1.6.9: borrowed from the Steam family (family.py)
KINDS = (KIND_GAME, KIND_FREE, KIND_APP, KIND_TOOL, KIND_DEMO, KIND_FAMILY, KIND_EXTRA)
NO_GAMES = frozenset({KIND_APP, KIND_TOOL, KIND_DEMO})     # left out wherever only games are meant


def wanted_kind(kind: str, options: Mapping[str, Any], prefix: str) -> bool:
    """v4.0.6: programs, tools and demos have a switch each (``gone_apps``, ``gone_tools``, ``gone_demos``); everything else may stay."""
    return kind not in NO_GAMES or bool(options[f"{prefix}_{kind}s"])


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
_APPINFO_SHARD = 0x0756442A  # Steam client 12/2026+: appcache/appinfo/appinfo_00.vdf … appinfo_ff.vdf
_SHARD_HEADER = 44           # magic, universe, shard, shard_count, entries, index_size, strings, strtab_size, data_size, 8 bytes
_SHARD_BLOB_SKIP = 20        # every app blob starts with a 20-byte SHA-1, then binary VDF
_PKGINFO_V27 = 0x06565527
_PKGINFO_V28 = 0x06565528
_BILLING_FREE_ON_DEMAND = 12
_PLAYABLE_TYPES = {"game", "application", "tool", "demo"}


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
    achievements_protected: int = 0  # server-only achievements a client cannot unlock
    recent_minutes: int = 0  # v1.9.5: played in the last two weeks, as Steam says

    @property
    def achievements_reachable_done(self) -> bool:
        """Every achievement a client can unlock is unlocked (protected ones do not count)."""
        return (self.achievements_total is not None and self.achievements_total > 0
                and self.achievements_unlocked + self.achievements_protected >= self.achievements_total)

    @property
    def playtime_hours(self) -> float:
        return self.playtime_minutes / 60

    @property
    def has_achievements(self) -> bool:
        if self.achievements_total is not None:
            return self.achievements_total > 0
        return self.has_stats


def own_appids(games: Iterable[Game]) -> set[int]:
    """AppIDs on this account; a game borrowed from the family is not owned (v1.6.9)."""
    return {g.appid for g in games if getattr(g, "kind", "") != KIND_FAMILY}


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
             bool(g.get("has_community_visible_stats", False)), recent_minutes=int(g.get("playtime_2weeks") or 0))
        for g in response["games"]
    ]
    return sorted(games, key=lambda g: g.name.lower())


def fetch_owned_games(api_key: str, steam_id: str, timeout: float = 30.0, free_sub: bool = False, opener: Any = None) -> list[Game]:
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
    t0 = time.monotonic()
    try:
        with (opener or urllib.request.urlopen)(request, timeout=timeout) as answer:
            payload = json.loads(answer.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        dlog_warn("lib", f"GetOwnedGames(free_sub={free_sub}) HTTP {exc.code} ms={(time.monotonic() - t0) * 1000:.0f}")
        if exc.code in (401, 403):
            raise LibraryError("Steam rejected the API key (HTTP %d). Check the key." % exc.code) from exc
        if exc.code == 400:
            raise LibraryError("Steam rejected the request (HTTP 400). Check the SteamID64.") from exc
        raise LibraryError(f"Steam Web API error: HTTP {exc.code}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        dlog_warn("lib", f"GetOwnedGames(free_sub={free_sub}) network error: {exc}")
        raise LibraryError(f"Could not reach the Steam Web API: {exc}") from exc
    except ValueError as exc:
        dlog_warn("lib", f"GetOwnedGames(free_sub={free_sub}) invalid JSON response")
        raise LibraryError("The Steam Web API sent an invalid answer.") from exc
    games = parse_owned_games(payload)
    net_watch.note_minutes(steam_id, {g.appid: g.playtime_minutes for g in games})
    dlog_debug("lib", f"GetOwnedGames(free_sub={free_sub}) returned {len(games)} games in {(time.monotonic() - t0) * 1000:.0f}ms")
    return games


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
                               max_workers: int = 6, steam_path: str = "",
                               log=lambda message: None, server_only: bool = False, opener: Any = None) -> dict[int, tuple[int, int]]:
    """Fetch ``(unlocked, total)`` achievement counts via Web API batches or local Steam cache.

    ``server_only`` (v2.5.1): only what Steam's server says, nothing from this PC's disk."""
    unique = list(dict.fromkeys(int(a) for a in appids if int(a) > 0))
    if not unique:
        return {}
    key = api_key.strip()
    steam = find_steam_folder(steam_path)
    effective_sid = steam_id.strip() or detect_local_steam_id(steam)
    if server_only and not (key and effective_sid):
        return {}
    if not key or not effective_sid:
        t0 = time.monotonic()
        local = read_local_achievement_progress(steam, effective_sid)
        out = {aid: local[aid] for aid in unique if aid in local}
        dlog_debug("lib", f"Local achievement progress: {len(out)}/{len(unique)} matched in {(time.monotonic() - t0) * 1000:.0f}ms")
        return out

    batches = [unique[i:i + batch_size] for i in range(0, len(unique), batch_size)]
    t_all = time.monotonic()
    dlog_debug("lib", f"Fetching achievement progress via Web API: {len(unique)} apps in {len(batches)} batches")

    def _fetch_batch(batch: list[int]) -> dict[int, tuple[int, int]]:
        params: dict[str, object] = {
            "key": key,
            "steamid": effective_sid,
            "max_achievements": 10000,
        }
        for idx, appid in enumerate(batch):
            params[f"appids[{idx}]"] = appid
        query = urllib.parse.urlencode(params)
        req = urllib.request.Request(f"{TOP_ACHIEVEMENTS_URL}?{query}",
                                     headers={"User-Agent": "steam-idle-automation"})
        try:
            with (opener or urllib.request.urlopen)(req, timeout=timeout) as answer:
                payload = json.loads(answer.read().decode("utf-8"))
            return parse_achievement_progress(payload)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            dlog_warn("lib", f"Achievement progress batch ({len(batch)} apps) failed: {exc}")
            log(f"Achievement progress batch skipped: {exc}")
            return {}

    result: dict[int, tuple[int, int]] = {}
    workers = max(1, min(max_workers, len(batches)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for part in pool.map(_fetch_batch, batches):
            result.update(part)
    # Fill any gaps (e.g. unlisted/private titles) from local Steam cache if present
    missing = [aid for aid in unique if aid not in result]
    if missing and steam is not None and not server_only:
        local = read_local_achievement_progress(steam, effective_sid)
        for aid in missing:
            if aid in local:
                result[aid] = local[aid]
    dlog_debug("lib", f"Achievement progress complete: {len(result)}/{len(unique)} resolved in {(time.monotonic() - t_all) * 1000:.0f}ms")
    return result


def apply_achievement_progress(games: Iterable[Game],
                               progress: Mapping[int, tuple[int, int]], *, keep: bool = False) -> list[Game]:
    """Return a copy of ``games`` enriched with fetched ``(unlocked, total)`` counts.

    ``keep``: ``games`` already holds what was unlocked here. Steam reports that late, so a
    lower number does not replace it (v2.1.8).
    """
    out: list[Game] = []
    for game in games:
        counts = progress.get(game.appid)
        if counts is None:
            out.append(game)
        else:
            unlocked, total = counts
            if keep:
                unlocked = min(max(unlocked, game.achievements_unlocked), total)
            out.append(replace(game, achievements_unlocked=unlocked, achievements_total=total,
                               has_stats=(total > 0)))
    return out


def with_achievement_count(games: Iterable[Game], appid: int, unlocked: int, total: int) -> list[Game]:
    """``games`` with the numbers just read from Steam's client for one game. They may be lower
    than before: achievements can be locked again."""
    return [replace(g, achievements_unlocked=unlocked, achievements_total=total, has_stats=total > 0)
            if g.appid == appid else g for g in games]


# -- installed apps and tools ---------------------------------------------------

def find_steam_folder(configured: str = "", *, platform: Optional[str] = None,
                      home: Optional[Path] = None) -> Optional[Path]:
    """The Steam installation folder: configured path, Windows registry, or standard OS locations."""
    plat = sys.platform if platform is None else platform
    home_dir = Path.home() if home is None else Path(home)
    candidates: list[Path] = []
    chosen = env_paths.absolute(configured)
    if chosen:
        candidates.append(Path(chosen))
    if plat == "win32":
        if platform is None:
            try:
                import winreg

                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
                    candidates.append(Path(winreg.QueryValueEx(key, "SteamPath")[0]))
            except OSError:
                pass
        for drive in "CDEFG":
            candidates += [Path(f"{drive}:/Program Files (x86)/Steam"), Path(f"{drive}:/Program Files/Steam"),
                           Path(f"{drive}:/Steam"), Path(f"{drive}:/SteamLibrary")]
    elif plat == "darwin":
        candidates += [
            home_dir / "Library" / "Application Support" / "Steam",
        ]
    else:
        candidates += [
            home_dir / ".steam" / "steam",
            home_dir / ".local" / "share" / "Steam",
            home_dir / ".steam" / "root",
            home_dir / ".var" / "app" / "com.valvesoftware.Steam" / ".local" / "share" / "Steam",
            home_dir / ".var" / "app" / "com.valvesoftware.Steam" / ".steam" / "steam",
            home_dir / "snap" / "steam" / "common" / ".local" / "share" / "Steam",
            home_dir / "snap" / "steam" / "common" / ".steam" / "steam",
        ]
    for path in candidates:
        if (path / "steamapps").is_dir():
            return path
    for path in candidates:  # v1.5.5: a server where no game was ever installed has no steamapps yet
        if (path / "linux64" / "steamclient.so").is_file() and (path / "config").is_dir():
            return path
    return None


_VDF_PAIR = re.compile(r'"([^"]+)"\s+"((?:[^"\\]|\\.)*)"')


def _vdf_values(text: str, key: str) -> list[str]:
    return [value.replace("\\\\", "\\") for k, value in _VDF_PAIR.findall(text) if k.lower() == key]


def library_folders(steam: Path) -> list[Path]:
    """All Steam library folders (the main one plus those in libraryfolders.vdf)."""
    folders, known = [steam], {os.path.normcase(os.path.realpath(steam))}
    try:
        text = (steam / "steamapps" / "libraryfolders.vdf").read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    for value in _vdf_values(text, "path"):
        path = Path(value)
        same = os.path.normcase(os.path.realpath(path))         # v3.4.2: one folder by two names is still one
        if same not in known and (path / "steamapps").is_dir():
            known.add(same)
            folders.append(path)
    return folders


def every_library_there(steam: Path) -> bool:
    """``False``: :func:`library_folders` leaves one out, because its drive is not plugged in, or Steam's list of them cannot be read right now."""
    try:
        text = (steam / "steamapps" / "libraryfolders.vdf").read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return True
    except OSError:
        return False
    return all((Path(value) / "steamapps").is_dir() for value in _vdf_values(text, "path"))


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


def _appinfo_entry(appid: int, kv: dict, apps: dict[int, dict]) -> None:
    common = kv.get("appinfo", {}).get("common", {})
    if isinstance(common, dict):
        name = str(common.get("name") or f"App {appid}")
        app_type = str(common.get("type") or "").lower()
        is_free = bool(common.get("isfreeapp") or common.get("freetodownload")
                       or common.get("freedownload") or common.get("freeondemand"))
        has_stats = bool(common.get("community_visible_stats"))
        apps[appid] = {"name": name, "type": app_type, "free": is_free, "has_stats": has_stats}


def _read_appinfo_shard(buf: bytes, apps: dict[int, dict]) -> None:
    """Parse one ``appcache/appinfo/appinfo_XX.vdf`` shard (format 0x0756442A).

    Layout: 44-byte header, an index of fixed-size entries (appid, data offset, size, …),
    a string table and a data area. Each app blob is a SHA-1 followed by binary VDF
    whose keys are indices into the shard's string table.
    """
    if len(buf) < _SHARD_HEADER:
        return
    (magic, _universe, _shard, _shards, count, index_size,
     str_count, strtab_size, data_size) = struct.unpack_from("<9I", buf, 0)
    if magic != _APPINFO_SHARD or count == 0 or index_size % count:
        return
    stride = index_size // count
    strtab_off = _SHARD_HEADER + index_size
    data_off = strtab_off + strtab_size
    if stride < 12 or data_off > len(buf):
        return
    raw = buf[strtab_off:data_off].split(b"\x00")
    strtab = [s.decode("utf-8", "replace") for s in raw[:str_count]]
    data_end = min(len(buf), data_off + data_size)
    for i in range(count):
        appid, off, size = struct.unpack_from("<3I", buf, _SHARD_HEADER + i * stride)
        start = data_off + off
        if appid == 0 or size <= _SHARD_BLOB_SKIP or start + size > data_end:
            continue
        try:
            kv, _ = _read_bvdf(buf[start:start + size], _SHARD_BLOB_SKIP, strtab)
        except (ValueError, struct.error, IndexError):
            continue
        _appinfo_entry(appid, kv, apps)


def read_appinfo(steam: Optional[Path]) -> dict[int, dict]:
    """Read app names, types and flags from Steam's local app cache.

    Supports the single file ``appcache/appinfo.vdf`` (v27–v29) and the sharded
    ``appcache/appinfo/appinfo_*.vdf`` files newer Steam clients write instead.
    """
    if steam is None:
        return {}
    apps: dict[int, dict] = {}
    shard_dir = steam / "appcache" / "appinfo"
    if shard_dir.is_dir():
        for shard in sorted(shard_dir.glob("appinfo_*.vdf")):
            try:
                _read_appinfo_shard(shard.read_bytes(), apps)
            except OSError:
                continue
    from_shards = len(apps)
    legacy = _read_appinfo_file(steam / "appcache" / "appinfo.vdf")
    for appid, info in legacy.items():
        apps.setdefault(appid, info)
    dlog_debug("lib", f"read_appinfo: sharded={from_shards} single_file={len(legacy)} total={len(apps)}")
    return apps


def _read_appinfo_file(path: Path) -> dict[int, dict]:
    """Read the classic single-file ``appinfo.vdf`` (v27–v29)."""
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
        _appinfo_entry(appid, kv, apps)
        pos = entry_end
    return apps


def read_packageinfo(steam: Optional[Path], weekends: Optional[dict[int, float]] = None) -> dict[int, set[int]]:
    """Read owned non-zero packages from ``appcache/packageinfo.vdf``.

    Returns ``{appid: set_of_billing_types}`` for every AppID covered by a non-zero
    package on this Steam installation (Package 0 is Valve's universal base package
    with 100+ dedicated servers and SDKs and is intentionally excluded).

    ``weekends`` (v1.7.5) is filled with ``{appid: end}`` for games that only a free weekend covers.
    """
    if steam is None:
        return {}
    lasting: set[int] = set()
    broken = False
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
        breathe()       # thousands of packages: without this the window stands still for seconds
        if pkgid == 0xFFFFFFFF:
            break
        if pos + pkg_header >= length:
            break
        pos += pkg_header
        try:
            kv, pos = _read_bvdf(buf, pos, None)
        except (ValueError, struct.error, IndexError):
            broken = True
            break
        if pkgid == 0:
            continue
        pdict = kv.get(str(pkgid), {})
        if not isinstance(pdict, dict):
            continue
        billing = int(pdict.get("billingtype", -1))
        end = licence.weekend_end(pdict) if weekends is not None else None
        appids = pdict.get("appids", {})
        if isinstance(appids, dict):
            for raw in appids.values():
                try:
                    aid = int(raw)
                except (TypeError, ValueError):
                    continue
                owned_apps.setdefault(aid, set()).add(billing)
                if end is None:
                    lasting.add(aid)
                elif weekends is not None:
                    weekends[aid] = max(weekends.get(aid, 0.0), end)
    if weekends is not None:
        for aid in list(weekends):
            if aid in lasting or broken:  # a half-read file could hide the package that lasts
                del weekends[aid]
    return owned_apps


def read_owned_package_ids(steam: Optional[Path]) -> set[int]:
    """Return every non-zero SubID (package ID) present in ``appcache/packageinfo.vdf``."""
    if steam is None:
        return set()
    path = steam / "appcache" / "packageinfo.vdf"
    try:
        buf = path.read_bytes()
    except OSError:
        return set()
    if len(buf) < 8:
        return set()
    magic, _universe = struct.unpack_from("<II", buf, 0)
    if magic == _PKGINFO_V28:
        pkg_header = 32
    elif magic == _PKGINFO_V27:
        pkg_header = 24
    else:
        return set()

    pos = 8
    length = len(buf)
    owned: set[int] = set()
    while pos + 4 <= length:
        (pkgid,) = struct.unpack_from("<I", buf, pos)
        pos += 4
        breathe()       # thousands of packages: without this the window stands still for seconds
        if pkgid == 0xFFFFFFFF:
            break
        if pos + pkg_header >= length:
            break
        pos += pkg_header
        try:
            pos = _skip_bvdf(buf, pos)
        except (ValueError, struct.error, IndexError):
            break
        if pkgid > 0:
            owned.add(pkgid)
    return owned


_owned_packages: tuple[object, frozenset[int], frozenset[int]] = (None, frozenset(), frozenset())


def owned_packages(steam: Path) -> tuple[frozenset[int], frozenset[int]]:
    """AppIDs and SubIDs of ``packageinfo.vdf``. Read again only when Steam has written the file anew."""
    global _owned_packages
    path = steam / "appcache" / "packageinfo.vdf"
    try:
        info = path.stat()
        stamp = (str(path), info.st_mtime_ns, info.st_size)
    except OSError:
        return frozenset(), frozenset()
    kept = _owned_packages
    if kept[0] != stamp:
        kept = (stamp, frozenset(read_packageinfo(steam)), frozenset(read_owned_package_ids(steam)))
        _owned_packages = kept
    return kept[1], kept[2]


_VDF_TOKEN = re.compile(r'"([^"\\]*(?:\\.[^"\\]*)*)"|\{|\}')
_PLAYTIME_RE = re.compile(r'"Playtime"\s+"(\d+)"', re.I)


_LAST_PLAYED_RE = re.compile(r'"LastPlayed"\s+"(\d+)"', re.I)


def read_last_played(path: Path) -> dict[int, int]:
    """AppID -> when it was last started (Unix time), from Steam's ``localconfig.vdf``.

    Steam writes 0 or 86400 for "never"; those games are left out.
    """
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}
    played: dict[int, int] = {}
    for appid, block in _local_app_blocks(text):
        found = _LAST_PLAYED_RE.search(block)
        when = int(found.group(1)) if found else 0
        if when > 86400:
            played[appid] = max(played.get(appid, 0), when)
    return played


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
    for appid, block in _local_app_blocks(text):
        found = _PLAYTIME_RE.search(block)
        playtimes[appid] = max(playtimes.get(appid, 0), int(found.group(1)) if found else 0)
    return playtimes


def _local_app_blocks(text: str) -> Iterable[tuple[int, str]]:
    """(AppID, its block) for every game in the "apps" sections of ``localconfig.vdf``."""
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
                    yield cur_id, block[cur_start:tok.start()]
                    cur_id = cur_start = None
            elif d == 0:
                val = tok.group(1)
                cur_id = int(val) if val.isdigit() else None


def local_steam_library(steam: Optional[Path], steam_id: str = "", types: Optional[dict[int, str]] = None) -> tuple[list[Game], dict[int, int], dict[int, str]]:
    """Build titles from the local Steam client cache (packages + appinfo + local playtimes).

    Catches everything Steam's Web API omits: unplayed or low-playtime free-to-play
    licenses, mods, software/tools and titles missing from ``GetOwnedGames``. ``types`` (v4.0.6) learns what Steam calls each app.
    """
    if steam is None:
        return [], {}, {}
    appinfo = read_appinfo(steam)
    if types is not None:
        types.update({aid: info["type"] for aid, info in appinfo.items() if info["type"]})
    weekends: dict[int, float] = {}
    packages = read_packageinfo(steam, weekends)
    licence.set_library(cfg.DATA_DIR, steam_id, set(packages) - set(weekends), weekends)
    dlc_sets.set_library(cfg.DATA_DIR, steam_id, set(packages) - set(weekends))
    ach_sets.set_library(cfg.DATA_DIR, steam_id)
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
            kind = KIND_APP if info["type"] == "application" else KIND_TOOL
        elif info["type"] == "demo":
            kind = KIND_DEMO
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


_LOGINUSER_BLOCK = re.compile(r'"(7656\d{13})"\s*\{')
_MOST_RECENT_RE = re.compile(r'"MostRecent"\s+"(\d+)"', re.I)
_TIMESTAMP_RE = re.compile(r'"Timestamp"\s+"(\d+)"', re.I)


def detect_local_steam_id(steam: Optional[Path]) -> str:
    """Detect the active SteamID64 from ``config/loginusers.vdf`` (or ``userdata/``)."""
    if steam is None:
        return ""
    loginusers = steam / "config" / "loginusers.vdf"
    try:
        text = loginusers.read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    candidates: list[tuple[int, int, str]] = []
    for match in _LOGINUSER_BLOCK.finditer(text):
        sid = match.group(1)
        i, depth = match.end(), 1
        while i < len(text) and depth > 0:
            ch = text[i]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            i += 1
        block = text[match.end():i - 1]
        mr = _MOST_RECENT_RE.search(block)
        ts = _TIMESTAMP_RE.search(block)
        candidates.append((1 if (mr and mr.group(1) == "1") else 0,
                           int(ts.group(1)) if ts else 0, sid))
    if candidates:
        candidates.sort(reverse=True)
        return candidates[0][2]

    userdata = steam / "userdata"
    if userdata.is_dir():
        ud_candidates: list[tuple[float, str]] = []
        for entry in userdata.iterdir():
            if entry.is_dir() and entry.name.isdigit() and int(entry.name) > 0:
                cfg = entry / "config" / "localconfig.vdf"
                try:
                    mtime = cfg.stat().st_mtime if cfg.is_file() else entry.stat().st_mtime
                except OSError:
                    mtime = 0.0
                ud_candidates.append((mtime, str(STEAMID64_BASE + int(entry.name))))
        if ud_candidates:
            ud_candidates.sort(reverse=True)
            return ud_candidates[0][1]
    return ""


def _skip_bvdf(buf: bytes, pos: int) -> int:
    """Skip one nested Steam binary VDF object without allocating strings."""
    length = len(buf)
    while pos < length:
        kind = buf[pos]
        pos += 1
        if kind in (8, 11):
            return pos
        pos = buf.index(b"\x00", pos) + 1
        if kind == 0:
            pos = _skip_bvdf(buf, pos)
        elif kind == 1:
            pos = buf.index(b"\x00", pos) + 1
        elif kind in (2, 3, 4, 6):
            pos += 4
        elif kind == 5:
            while pos + 1 < length and (buf[pos] or buf[pos + 1]):
                pos += 2
            pos += 2
        elif kind in (7, 10):
            pos += 8
        else:
            raise ValueError(f"Unsupported binary VDF field type {kind}")
    return pos


def _read_bvdf_skipping(buf: bytes, pos: int, skip_keys: set[str]) -> tuple[dict, int]:
    """Parse binary VDF while skipping heavy subtrees such as localized ``display`` blocks."""
    breathe()
    out: dict = {}
    length = len(buf)
    while pos < length:
        kind = buf[pos]
        pos += 1
        if kind in (8, 11):
            break
        key, pos = _read_cstring(buf, pos)
        key_l = key.lower()
        if kind == 0:
            if key_l in skip_keys:
                pos = _skip_bvdf(buf, pos)
                continue
            val, pos = _read_bvdf_skipping(buf, pos, skip_keys)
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
        out[key_l] = val
    return out, pos


def read_local_achievement_progress(steam: Optional[Path], steam_id: str) -> dict[int, tuple[int, int]]:
    """Read cached ``(unlocked, total)`` achievement counts from ``appcache/stats/*.bin``.

    Used when running without a Steam Web API key (or as a fallback for titles the Web API
    did not report). Skips localized ``display`` blocks so hundreds of schemas parse in <1 s.
    """
    if steam is None:
        return {}
    stats_dir = steam / "appcache" / "stats"
    if not stats_dir.is_dir():
        return {}
    account_id = int(steam_id.strip()) - STEAMID64_BASE if steam_id.strip().isdigit() else 0
    progress: dict[int, tuple[int, int]] = {}
    for schema_path in stats_dir.glob("UserGameStatsSchema_*.bin"):
        aid_str = schema_path.stem.rsplit("_", 1)[-1]
        if not aid_str.isdigit():
            continue
        appid = int(aid_str)
        try:
            skv, _ = _read_bvdf_skipping(schema_path.read_bytes(), 0, {"display", "progress"})
        except (OSError, ValueError, struct.error, IndexError):
            continue
        root = skv.get(str(appid)) or (next(iter(skv.values())) if skv else {})
        stats_block = root.get("stats", {}) if isinstance(root, dict) else {}
        ach_bits: dict[str, set[int]] = {}
        if isinstance(stats_block, dict):
            for stat_id, sdef in stats_block.items():
                if not isinstance(sdef, dict):
                    continue
                bits = sdef.get("bits")
                if isinstance(bits, dict) and bits:
                    ach_bits[str(stat_id)] = {int(b) for b in bits if str(b).isdigit()}
        total = sum(len(b) for b in ach_bits.values())
        unlocked = 0
        if total > 0 and account_id > 0:
            user_path = stats_dir / f"UserGameStats_{account_id}_{appid}.bin"
            if user_path.is_file():
                try:
                    ukv, _ = _read_bvdf(user_path.read_bytes(), 0)
                    cache = ukv.get("cache", {}) if isinstance(ukv, dict) else {}
                    if isinstance(cache, dict):
                        for stat_id, valid_bits in ach_bits.items():
                            entry = cache.get(stat_id)
                            if isinstance(entry, dict):
                                mask = int(entry.get("data", 0)) & 0xFFFFFFFF
                                for bit in valid_bits:
                                    if mask & (1 << bit):
                                        unlocked += 1
                except (OSError, ValueError, struct.error, IndexError):
                    pass
        progress[appid] = (min(unlocked, total), total)
    return progress


# Achievements whose schema "permission" has one of the two low bits set can only be
# granted by the game's own server. Steam silently ignores a client-side unlock, so
# trying them again and again is pointless (Steam Achievement Manager shows them as
# "protected" for the same reason).
ACH_PERMISSION_PROTECTED_MASK = 3
# v2.0.4: the same as bytes, for a look before the slow parsing: an int32 or a text field
_PROTECTED_FIELD = re.compile(rb"\x02permission\x00[^\x00\x04\x08\x0c\x10\x14\x18\x1c]|\x01permission\x00[^\x00]*[1-9]",
                              re.IGNORECASE)


def _as_int(value: object) -> int:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return 0


def parse_protected_achievements(buf: bytes, appid: int) -> tuple[set[str], int]:
    """Return ``(protected API names, achievement count)`` from a ``UserGameStatsSchema`` blob."""
    kv, _ = _read_bvdf_skipping(buf, 0, {"display", "progress"})
    root = kv.get(str(appid)) or (next(iter(kv.values())) if kv else {})
    stats_block = root.get("stats", {}) if isinstance(root, dict) else {}
    protected: set[str] = set()
    total = 0
    if not isinstance(stats_block, dict):
        return protected, 0
    for stat_id, sdef in stats_block.items():
        if not isinstance(sdef, dict):
            continue
        bits = sdef.get("bits")
        if not isinstance(bits, dict) or not bits:
            continue
        stat_perm = _as_int(sdef.get("permission", 0))
        for bit_id, bdef in bits.items():
            if not isinstance(bdef, dict):
                continue
            total += 1
            perm = _as_int(bdef.get("permission", 0)) | stat_perm
            if perm & ACH_PERMISSION_PROTECTED_MASK:
                protected.add(str(bdef.get("name") or f"{stat_id}_{bit_id}"))
    return protected, total


def read_protected_achievements(steam: Optional[Path], appid: int) -> set[str]:
    """Protected achievement API names of one game, read from Steam's local schema cache."""
    if steam is None:
        return set()
    path = steam / "appcache" / "stats" / f"UserGameStatsSchema_{appid}.bin"
    try:
        return parse_protected_achievements(path.read_bytes(), appid)[0]
    except (OSError, ValueError, struct.error, IndexError):
        return set()


def read_protected_counts(steam: Optional[Path]) -> dict[int, int]:
    """``appid -> number of protected achievements`` for every cached schema (only > 0)."""
    if steam is None:
        return {}
    stats_dir = steam / "appcache" / "stats"
    if not stats_dir.is_dir():
        return {}
    counts: dict[int, int] = {}
    for schema_path in stats_dir.glob("UserGameStatsSchema_*.bin"):
        aid_str = schema_path.stem.rsplit("_", 1)[-1]
        if not aid_str.isdigit():
            continue
        appid = int(aid_str)
        try:
            blob = schema_path.read_bytes()
            if not _PROTECTED_FIELD.search(blob):
                continue     # nearly every game: taking its schema apart took seconds at every start
            names, _ = parse_protected_achievements(blob, appid)
        except (OSError, ValueError, struct.error, IndexError):
            continue
        if names:
            counts[appid] = len(names)
    return counts


def fetch_library(api_key: str, steam_id: str, steam_path: str = "", extra_ids: Iterable[int] = (),
                  log=lambda message: None,
                  family: Optional[Callable[[str, list[Game], set[int]], list[Game]]] = None) -> list[Game]:
    """The whole library from every available source.

    ``family`` (v1.6.9) gets the SteamID64, the list and the licensed AppIDs and marks or adds borrowed games.

    * With API key (+ SteamID64, auto-detected from Steam if left empty): merges Steam Web API
      cloud data with the local Steam client cache for maximum accuracy and completeness.
    * Without API key: reads the entire library locally from the Steam client cache
      (``appinfo.vdf``, ``packageinfo.vdf``, ``localconfig.vdf``, installed manifests).
    """
    t0 = time.monotonic()
    steam = find_steam_folder(steam_path)
    key = api_key.strip()
    effective_sid = steam_id.strip() or detect_local_steam_id(steam)
    dlog_debug("lib", f"fetch_library start: steam={steam} has_api_key={bool(key)} steam_id={effective_sid or '<none>'} extra_ids={len(list(extra_ids)) if hasattr(extra_ids, '__len__') else '?'}")
    owned: list[Game] = []
    free: list[Game] = []

    if key:
        if not effective_sid:
            raise LibraryError("SteamID64 could not be detected – enter your 17-digit SteamID64 under Settings.")
        owned = fetch_owned_games(key, effective_sid)
        try:
            free = fetch_owned_games(key, effective_sid, free_sub=True)
        except LibraryError as exc:
            log(f"Free licenses skipped: {exc}")
    else:
        if steam is None:
            raise LibraryError(
                "Steam folder not found and no Steam Web API key configured. "
                "Start Steam, set the Steam folder under Settings, or enter an API key."
            )
        log("Local Steam mode (no API key): loading library directly from the local Steam client.")

    types: dict[int, str] = {}
    if steam is None:
        log("Steam folder not found – local library cache and installed apps are skipped.")
        local, local_playtimes, extra_names, installed = [], {}, {}, []
    else:
        t_loc = time.monotonic()
        local, local_playtimes, extra_names = local_steam_library(steam, effective_sid, types)
        installed = installed_apps(steam)
        dlog_debug("lib", f"Local Steam scan: local_games={len(local)} playtimes={len(local_playtimes)} names={len(extra_names)} installed={len(installed)} in {(time.monotonic() - t_loc) * 1000:.0f}ms")
    merged = merge_library(owned, free, installed, extra_ids, local=local,
                           local_playtimes=local_playtimes, extra_names=extra_names)
    if family is not None:
        merged = family(effective_sid, merged, {g.appid for g in (*owned, *free)})
    merged = demo_check.classify(merged, types, cfg.DATA_DIR)
    protected = read_protected_counts(steam)
    if protected:
        merged = [replace(g, achievements_protected=protected[g.appid]) if g.appid in protected else g
                  for g in merged]
        dlog_debug("lib", f"Protected achievements found in {len(protected)} game(s)")
    dlog_info("lib", f"fetch_library complete: merged={len(merged)} (api_owned={len(owned)}, api_free={len(free)}, local={len(local)}, installed={len(installed)}) in {(time.monotonic() - t0) * 1000:.0f}ms")
    return merged
