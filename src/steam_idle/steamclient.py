"""Talk to Steam through the Steam client's own library (steamclient64.dll).

This is how Steam Achievement Manager does it: instead of borrowing a
``steam_api64.dll`` from some installed game, we load ``steamclient64.dll``
(``steamclient.so`` / ``steamclient.dylib``) straight from the Steam
installation. That library always matches the running Steam client, so there
is no SDK version guessing and no game has to be installed at all.

The library exports only ``CreateInterface`` plus two callback helpers; all
real work goes through C++ interfaces. An interface pointer points at a
virtual table (an array of function pointers), so we call method *n* by
reading slot *n* of that table. Because we ask Steam for one exact interface
version (``SteamClient017`` / ``STEAMUSERSTATS_INTERFACE_VERSION012``), the
slot numbers below are fixed – Steam keeps serving old interface versions
for old games, which is exactly what makes this stable.

The worker still has to set ``SteamAppId`` in the environment before the
library is loaded; Steam reads it when the pipe connects.
"""

from __future__ import annotations

import ctypes
import os
import sys
from ctypes import POINTER, Structure, c_bool, c_char_p, c_int32, c_uint8, c_void_p
from pathlib import Path
from typing import Callable, Optional

from .steamworks import Steamworks, SteamworksError

# "steamclient" (default) = Steam's own steamclient64.dll; "game" = debug option: a game's
# steam_api64.dll (falls back to Steam's own when no game ships one). The old value "auto"
# (default until v3.7.x) is read as "steamclient".
MODES = ("steamclient", "game")
DEFAULT_MODE = "steamclient"

CLIENT_VERSION = b"SteamClient017"
USER_VERSIONS = (b"SteamUser023", b"SteamUser021", b"SteamUser020")
USER_STATS_VERSION = b"STEAMUSERSTATS_INTERFACE_VERSION012"

# ISteamClient (SteamClient017 … 020 share these first slots)
CLIENT_SLOTS = {
    "GetISteamUser": 5,
    "CreateSteamPipe": 0,
    "BReleaseSteamPipe": 1,
    "ConnectToGlobalUser": 2,
    "ReleaseUser": 4,
    "GetISteamFriends": 8,
    "GetISteamUserStats": 13,
    # 14 GetISteamGameServerStats
    "GetISteamApps": 15,
}
FRIENDS_VERSIONS = (b"SteamFriends017", b"SteamFriends015")
APPS_VERSION = b"STEAMAPPS_INTERFACE_VERSION008"
APPS_SLOTS = {"BIsSubscribedApp": 6, "BIsDlcInstalled": 7}

# ISteamUserStats v012 (v011 had the same order; v013 dropped slot 0)
USER_STATS_SLOTS = {
    "RequestCurrentStats": 0,
    # 1–4 GetStat/SetStat overloads (see below), 5 UpdateAvgRateStat
    "GetAchievement": 6,
    "SetAchievement": 7,
    "ClearAchievement": 8,
    "GetAchievementAndUnlockTime": 9,
    "StoreStats": 10,
    # 11 GetAchievementIcon
    "GetAchievementDisplayAttribute": 12,
    # 13 IndicateAchievementProgress
    "GetNumAchievements": 14,
    "GetAchievementName": 15,
    # 16 RequestUserStats, 17–18 GetUserStat overloads, 19–20 GetUserAchievement(+Time)
    "ResetAllStats": 21,
}

# The GetStat/SetStat overloads (slots 1–4). MSVC puts overloaded virtual methods in
# reverse order (float before int32, the order Steam Achievement Manager uses on
# Windows); GCC/Clang (Linux, macOS) keep the header order (int32 first).
if sys.platform == "win32":
    USER_STATS_SLOTS.update({"GetStatFloat": 1, "GetStatInt32": 2, "SetStatFloat": 3, "SetStatInt32": 4})
else:
    USER_STATS_SLOTS.update({"GetStatInt32": 1, "GetStatFloat": 2, "SetStatInt32": 3, "SetStatFloat": 4})

FUNCTYPE = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)  # identical on x64


def normalize_mode(value: object) -> str:
    text = str(value or "").strip().lower()
    return text if text in MODES else DEFAULT_MODE


def is_steamclient(path: object) -> bool:
    """True when ``path`` names the Steam client library rather than a game's steam_api."""
    name = str(path).replace("\\", "/").rsplit("/", 1)[-1].lower()
    return name in ("steamclient64.dll", "steamclient.dll", "steamclient.so", "steamclient.dylib")


def candidate_paths(steam_folder: Optional[Path], *, plat: Optional[str] = None,
                    home: Optional[Path] = None) -> list[Path]:
    """Where the Steam client keeps its 64-bit library on each OS."""
    target = sys.platform if plat is None else plat
    home_dir = Path.home() if home is None else Path(home)
    out: list[Path] = []
    if target == "win32":
        if steam_folder is not None:
            out.append(steam_folder / "steamclient64.dll")
    elif target == "darwin":
        if steam_folder is not None:
            out.append(steam_folder / "Steam.AppBundle" / "Steam" / "Contents" / "MacOS" / "steamclient.dylib")
        out.append(home_dir / "Library" / "Application Support" / "Steam" / "Steam.AppBundle" / "Steam"
                   / "Contents" / "MacOS" / "steamclient.dylib")
    else:
        out.append(home_dir / ".steam" / "sdk64" / "steamclient.so")
        if steam_folder is not None:
            out.append(steam_folder / "linux64" / "steamclient.so")
        out.append(home_dir / ".local" / "share" / "Steam" / "linux64" / "steamclient.so")
    return out


def find_steamclient(steam_path: str = "", *, plat: Optional[str] = None,
                     home: Optional[Path] = None, steam_folder: Optional[Path] = None) -> Optional[Path]:
    """The Steam client's own library, or None when Steam is not installed."""
    if steam_folder is None:
        from .library import find_steam_folder
        steam_folder = find_steam_folder(steam_path, platform=plat, home=home)
    for path in candidate_paths(steam_folder, plat=plat, home=home):
        if path.is_file():
            return path
    return None


class _CallbackMsg(Structure):
    _fields_ = [("user", c_int32), ("callback", c_int32), ("param", POINTER(c_uint8)), ("size", c_int32)]


def _vtable_fn(obj: int, slot: int, restype, argtypes=()):
    """Method ``slot`` of the C++ object at ``obj`` as a callable taking ``(obj, *args)``."""
    vtable = ctypes.cast(obj, POINTER(c_void_p))[0]
    if not vtable:
        raise SteamworksError("Steam returned an interface without a method table.")
    address = ctypes.cast(vtable, POINTER(c_void_p))[slot]
    if not address:
        return None
    return FUNCTYPE(restype, c_void_p, *argtypes)(address)


class SteamClientSession(Steamworks):
    """Same interface as :class:`Steamworks`, backed by Steam's own steamclient library."""

    def __init__(self, dll_path: Path, log: Callable[[str], None] = print) -> None:
        self.log = log
        self.dll_path = Path(dll_path)
        folder = str(self.dll_path.parent)
        self._dll_dir = None
        try:
            if sys.platform == "win32":
                # steamclient64.dll needs tier0_s64.dll & co. from the same folder
                if hasattr(os, "add_dll_directory"):
                    self._dll_dir = os.add_dll_directory(folder)
                self.lib = ctypes.WinDLL(str(self.dll_path), winmode=0x00000008)  # type: ignore[attr-defined]
            else:
                self.lib = ctypes.CDLL(str(self.dll_path))
        except OSError as exc:
            raise SteamworksError(f"Could not load {self.dll_path.name}: {exc}") from exc
        self._stats: Optional[int] = None
        self.initialized = False
        self.last_protected = 0
        self.last_skipped: list[str] = []
        self.last_refused = 0
        self._client: Optional[int] = None
        self._pipe = 0
        self._user = 0

    def _client_fn(self, name: str, restype, argtypes=()):
        assert self._client
        return _vtable_fn(self._client, CLIENT_SLOTS[name], restype, argtypes)

    # -- lifecycle ---------------------------------------------------------
    def init(self) -> str:
        create = self._fn("CreateInterface", c_void_p, [c_char_p, POINTER(c_int32)])
        if create is None:
            raise SteamworksError(f"{self.dll_path.name} exports no CreateInterface – not a Steam client library?")
        code = c_int32(0)
        client = create(CLIENT_VERSION, ctypes.byref(code))
        if not client:
            raise SteamworksError(f"Steam refused {CLIENT_VERSION.decode()} (code {code.value}).")
        self._client = client
        pipe = self._client_fn("CreateSteamPipe", c_int32)(client)
        if not pipe:
            raise SteamworksError("CreateSteamPipe failed – is the Steam client running?")
        self._pipe = pipe
        user = self._client_fn("ConnectToGlobalUser", c_int32, [c_int32])(client, pipe)
        if not user:
            self._client_fn("BReleaseSteamPipe", c_bool, [c_int32])(client, pipe)
            self._pipe = 0
            raise SteamworksError("ConnectToGlobalUser failed – is Steam running and logged in?")
        self._user = user
        self.initialized = True
        return "steamclient"

    def run_callbacks(self) -> None:
        """Drain Steam's callback queue for our pipe (we do not need the contents)."""
        if not self._pipe:
            return
        get = self._fn("Steam_BGetCallback", c_bool, [c_int32, POINTER(_CallbackMsg), POINTER(c_int32)])
        free = self._fn("Steam_FreeLastCallback", c_bool, [c_int32])
        if get is None or free is None:
            return
        msg, call = _CallbackMsg(), c_int32(0)
        for _ in range(64):
            if not get(self._pipe, ctypes.byref(msg), ctypes.byref(call)):
                break
            free(self._pipe)

    def shutdown(self) -> None:
        if not self.initialized or not self._client:
            return
        try:
            if self._user:
                self._client_fn("ReleaseUser", None, [c_int32, c_int32])(self._client, self._pipe, self._user)
            if self._pipe:
                self._client_fn("BReleaseSteamPipe", c_bool, [c_int32])(self._client, self._pipe)
        finally:
            self._user = self._pipe = 0
            self.initialized = False
            if self._dll_dir is not None:
                self._dll_dir.close()
                self._dll_dir = None

    def logged_on(self) -> bool:
        """v1.5.5: True when a user is signed in *and* connected (``ISteamUser::BLoggedOn``).

        Without an AppID ``ConnectToGlobalUser`` also works while nobody is signed in,
        so the plain connection proves nothing."""
        if not self.initialized or not self._client:
            return False
        get_user = self._client_fn("GetISteamUser", c_void_p, [c_int32, c_int32, c_char_p])
        for version in USER_VERSIONS:
            ptr = get_user(self._client, self._user, self._pipe, version)
            if ptr:
                return bool(_vtable_fn(ptr, 1, c_bool)(ptr))  # 0 GetHSteamUser, 1 BLoggedOn
        raise SteamworksError("Steam refused every known ISteamUser version.")

    def persona_state(self) -> int:
        """v3.2.9: how the friends see the signed-in person (``ISteamFriends::GetPersonaState``, an EPersonaState)."""
        if not self.initialized or not self._client:
            raise SteamworksError("not connected")
        get = self._client_fn("GetISteamFriends", c_void_p, [c_int32, c_int32, c_char_p])
        for version in FRIENDS_VERSIONS:
            ptr = get(self._client, self._user, self._pipe, version)
            if ptr:
                return int(_vtable_fn(ptr, 2, c_int32)(ptr))  # 0 GetPersonaName, 1 SetPersonaName, 2 GetPersonaState
        raise SteamworksError("Steam refused every known ISteamFriends version.")

    # -- other apps --------------------------------------------------------
    def _apps(self) -> Optional[int]:
        if not self.initialized or not self._client:
            return None
        get = self._client_fn("GetISteamApps", c_void_p, [c_int32, c_int32, c_char_p])
        return get(self._client, self._user, self._pipe, APPS_VERSION) if get is not None else None

    def _apps_fn(self, method: str, restype, argtypes=()):
        return _vtable_fn(self._apps(), APPS_SLOTS[method], restype, argtypes)

    # -- achievements ------------------------------------------------------
    def _user_stats(self) -> int:
        if self._stats:
            return self._stats
        if not self.initialized or not self._client:
            raise SteamworksError("Not connected to Steam.")
        get_us = self._client_fn("GetISteamUserStats", c_void_p, [c_int32, c_int32, c_char_p])
        ptr = get_us(self._client, self._user, self._pipe, USER_STATS_VERSION)
        if not ptr:
            raise SteamworksError(f"Steam refused {USER_STATS_VERSION.decode()}.")
        self.log(f"Using {USER_STATS_VERSION.decode()} via steamclient")
        self._stats = ptr
        return ptr

    def _stats_fn(self, method: str, restype, argtypes=()):
        slot = USER_STATS_SLOTS.get(method)
        if slot is None:
            return None
        return _vtable_fn(self._user_stats(), slot, restype, argtypes)
