"""Thin ctypes wrapper around Valve's Steamworks flat API (steam_api64.dll).

Different games ship different SDK versions of the DLL, so every function is
looked up defensively and several fallbacks are tried:

* Initialization: ``SteamAPI_InitFlat`` (SDK 1.59+), then ``SteamAPI_Init``
  (older SDKs), then ``SteamInternal_SteamAPI_Init``.
* User stats interface: ``SteamAPI_SteamUserStats_v013`` down to ``v010``,
  then the legacy exported accessor ``SteamUserStats``.
* ``RequestCurrentStats`` was removed in SDK 1.61 (stats load automatically);
  it is only called when the DLL still exports it.

The environment variables ``SteamAppId`` / ``SteamGameId`` must be set before
this module loads the DLL – the worker takes care of that.
"""

from __future__ import annotations

import ctypes
import os
import sys
import time
from ctypes import POINTER, c_bool, c_char_p, c_int, c_uint32, c_void_p, create_string_buffer
from pathlib import Path
from typing import Callable, Optional

DLL_NAMES = ("steam_api64.dll", "steam_api.dll", "libsteam_api.so", "libsteam_api.dylib")
USER_STATS_VERSIONS = ("v013", "v012", "v011", "v010")
STEAM_ERR_MSG_SIZE = 1024  # typedef char SteamErrMsg[1024]

INIT_RESULTS = {
    0: "OK",
    1: "FailedGeneric (is the Steam client running?)",
    2: "NoSteamClient (Steam is not running or not logged in)",
    3: "VersionMismatch (DLL is older than the Steam client expects)",
}


class SteamworksError(RuntimeError):
    """Raised when the Steamworks library cannot be loaded or initialized."""


def find_dll(explicit: Optional[str] = None) -> Path:
    """Return the path to the Steamworks DLL.

    Search order: ``explicit`` argument, the current working directory, the
    project root (two levels above this file) and this package's folder.
    """
    if explicit:
        path = Path(explicit)
        if path.is_file():
            return path
        raise SteamworksError(f"DLL not found: {path}")
    here = Path(__file__).resolve().parent
    for folder in (Path.cwd(), here.parent.parent, here.parent, here):
        for name in DLL_NAMES:
            candidate = folder / name
            if candidate.is_file():
                return candidate
    raise SteamworksError(
        "steam_api64.dll not found. Copy it from any installed game folder "
        "(Steam\\steamapps\\common\\<game>) next to start.bat."
    )


class Steamworks:
    """Minimal Steamworks session for exactly one AppID."""

    def __init__(self, dll_path: Path, log: Callable[[str], None] = print) -> None:
        self.log = log
        self.dll_path = Path(dll_path)
        loader = ctypes.WinDLL if sys.platform == "win32" else ctypes.CDLL  # type: ignore[attr-defined]
        try:
            self.lib = loader(str(self.dll_path))
        except OSError as exc:  # wrong architecture, missing file, ...
            raise SteamworksError(f"Could not load {self.dll_path.name}: {exc}") from exc
        self._stats: Optional[int] = None
        self.initialized = False

    # -- helpers -----------------------------------------------------------
    def _fn(self, name: str, restype=None, argtypes=()):
        """Return the exported function ``name`` or None if it does not exist."""
        try:
            fn = getattr(self.lib, name)
        except AttributeError:
            return None
        fn.restype = restype
        fn.argtypes = list(argtypes)
        return fn

    # -- lifecycle ---------------------------------------------------------
    def init(self) -> str:
        """Initialize the Steam API. Returns the method that worked."""
        init_flat = self._fn("SteamAPI_InitFlat", c_int, [c_char_p])
        if init_flat is not None:
            err = create_string_buffer(STEAM_ERR_MSG_SIZE)
            result = init_flat(err)
            if result == 0:
                self.initialized = True
                return "SteamAPI_InitFlat"
            detail = err.value.decode("utf-8", "replace") or INIT_RESULTS.get(result, f"code {result}")
            raise SteamworksError(f"SteamAPI_InitFlat failed: {detail}")

        init_legacy = self._fn("SteamAPI_Init", c_bool)
        if init_legacy is not None:
            if init_legacy():
                self.initialized = True
                return "SteamAPI_Init"
            raise SteamworksError(
                "SteamAPI_Init failed – is Steam running, and do you own this game?"
            )

        init_internal = self._fn("SteamInternal_SteamAPI_Init", c_int, [c_char_p, c_char_p])
        if init_internal is not None:
            err = create_string_buffer(STEAM_ERR_MSG_SIZE)
            result = init_internal(None, err)
            if result == 0:
                self.initialized = True
                return "SteamInternal_SteamAPI_Init"
            detail = err.value.decode("utf-8", "replace") or INIT_RESULTS.get(result, f"code {result}")
            raise SteamworksError(f"SteamInternal_SteamAPI_Init failed: {detail}")

        raise SteamworksError("This DLL exports no known Steam API init function.")

    def run_callbacks(self) -> None:
        fn = self._fn("SteamAPI_RunCallbacks")
        if fn is not None:
            fn()

    def shutdown(self) -> None:
        if not self.initialized:
            return
        fn = self._fn("SteamAPI_Shutdown")
        if fn is not None:
            fn()
        self.initialized = False

    # -- achievements ------------------------------------------------------
    def _user_stats(self) -> int:
        if self._stats:
            return self._stats
        for version in USER_STATS_VERSIONS:
            accessor = self._fn(f"SteamAPI_SteamUserStats_{version}", c_void_p)
            if accessor is not None:
                ptr = accessor()
                if ptr:
                    self.log(f"Using ISteamUserStats {version}")
                    self._stats = ptr
                    return ptr
        legacy = self._fn("SteamUserStats", c_void_p)
        if legacy is not None:
            ptr = legacy()
            if ptr:
                self.log("Using legacy SteamUserStats() accessor")
                self._stats = ptr
                return ptr
        raise SteamworksError("No ISteamUserStats interface found in this DLL.")

    def _stats_fn(self, method: str, restype, argtypes=()):
        return self._fn(f"SteamAPI_ISteamUserStats_{method}", restype, [c_void_p, *argtypes])

    def load_stats(self, timeout: float = 15.0) -> int:
        """Make sure the user's stats are available; return the achievement count."""
        stats = self._user_stats()
        request = self._stats_fn("RequestCurrentStats", c_bool)
        if request is not None:  # removed in SDK 1.61
            request(stats)
        get_num = self._stats_fn("GetNumAchievements", c_uint32)
        if get_num is None:
            raise SteamworksError("GetNumAchievements is missing in this DLL.")
        deadline = time.monotonic() + timeout
        count = 0
        while time.monotonic() < deadline:
            self.run_callbacks()
            count = get_num(stats)
            if count:
                break
            time.sleep(0.25)
        return count

    def unlock_all_achievements(self) -> tuple[int, int]:
        """Unlock every achievement. Returns (newly_unlocked, total)."""
        total = self.load_stats()
        if total == 0:
            return 0, 0
        stats = self._user_stats()
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        set_ach = self._stats_fn("SetAchievement", c_bool, [c_char_p])
        store = self._stats_fn("StoreStats", c_bool)
        if not (get_name and set_ach and store):
            raise SteamworksError("Achievement functions are missing in this DLL.")
        unlocked = 0
        for index in range(total):
            name = get_name(stats, index)
            if not name:
                continue
            if get_state is not None:
                achieved = c_bool(False)
                if get_state(stats, name, ctypes.byref(achieved)) and achieved.value:
                    continue
            if set_ach(stats, name):
                unlocked += 1
        if unlocked and not store(stats):
            raise SteamworksError("StoreStats failed – achievements may not be saved.")
        self.run_callbacks()
        return unlocked, total


def environment_for(appid: int, base: Optional[dict] = None) -> dict:
    """Return a copy of the environment with the Steam AppID variables set."""
    env = dict(os.environ if base is None else base)
    env["SteamAppId"] = str(appid)
    env["SteamGameId"] = str(appid)
    env["SteamOverlayGameId"] = str(appid)
    return env
