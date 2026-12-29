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
import platform as _platform
import struct
import sys
import time
from ctypes import POINTER, c_bool, c_char_p, c_float, c_int, c_int32, c_uint32, c_void_p, create_string_buffer
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import env_paths

USER_STATS_VERSIONS = ("v013", "v012", "v011", "v010")
STEAM_ERR_MSG_SIZE = 1024  # typedef char SteamErrMsg[1024]

# Binary architecture constants for cross-platform Steamworks library validation
ELF_MACHINE_X86_64 = 0x003E
ELF_MACHINE_AARCH64 = 0x00B7
MACHO_CPU_TYPE_X86_64 = 0x01000007
MACHO_CPU_TYPE_ARM64 = 0x0100000C

INIT_RESULTS = {
    0: "OK",
    1: "FailedGeneric (is the Steam client running?)",
    2: "NoSteamClient (Steam is not running or not logged in)",
    3: "VersionMismatch (DLL is older than the Steam client expects)",
}


class SteamworksError(RuntimeError):
    """Raised when the Steamworks library cannot be loaded or initialized."""


def _is_pe64(path: Path) -> bool:
    """True when ``path`` is a 64-bit (AMD64) Windows PE binary."""
    try:
        with path.open("rb") as fh:
            dos = fh.read(64)
            if len(dos) < 64 or dos[:2] != b"MZ":
                return False
            (pe_off,) = struct.unpack_from("<I", dos, 0x3C)
            fh.seek(pe_off)
            pe = fh.read(6)
            if len(pe) < 6 or pe[:4] != b"PE\x00\x00":
                return False
            (machine,) = struct.unpack_from("<H", pe, 4)
            return machine == 0x8664
    except OSError:
        return False


def _is_elf_arch(path: Path, expected_machine: int = ELF_MACHINE_X86_64) -> bool:
    """True when ``path`` is a 64-bit little-endian ELF shared object matching ``expected_machine``."""
    try:
        with path.open("rb") as fh:
            hdr = fh.read(20)
            if len(hdr) < 20 or hdr[:4] != b"\x7fELF":
                return False
            if hdr[4] != 2 or hdr[5] != 1:  # ELFCLASS64 + ELFDATA2LSB
                return False
            (machine,) = struct.unpack_from("<H", hdr, 18)
            return machine == expected_machine
    except OSError:
        return False


def _is_macho_arch(path: Path, expected_cputype: int = MACHO_CPU_TYPE_ARM64) -> bool:
    """True when ``path`` is a 64-bit Mach-O or Universal/Fat binary containing ``expected_cputype``."""
    try:
        with path.open("rb") as fh:
            hdr = fh.read(8)
            if len(hdr) < 8:
                return False
            magic_be = struct.unpack_from(">I", hdr, 0)[0]
            if magic_be == 0xFEEDFACF:  # 64-bit Mach-O big-endian
                return struct.unpack_from(">I", hdr, 4)[0] == expected_cputype
            if magic_be == 0xCFFAEDFE:  # 64-bit Mach-O little-endian (standard on arm64 & x86_64)
                return struct.unpack_from("<I", hdr, 4)[0] == expected_cputype
            if magic_be in (0xCAFEBABE, 0xBEBAFECA, 0xCAFEBABF, 0xBFBAFECA):
                # Universal (Fat) Mach-O binary – check every architecture slice
                endian = ">" if magic_be in (0xCAFEBABE, 0xCAFEBABF) else "<"
                nfat = struct.unpack_from(f"{endian}I", hdr, 4)[0]
                if nfat <= 0 or nfat > 32:
                    return False
                entry_size = 32 if magic_be in (0xCAFEBABF, 0xBFBAFECA) else 20
                slices = fh.read(nfat * entry_size)
                if len(slices) < nfat * entry_size:
                    return False
                for i in range(nfat):
                    cputype = struct.unpack_from(f"{endian}I", slices, i * entry_size)[0]
                    if cputype == expected_cputype:
                        return True
                return False
            return False
    except OSError:
        return False


def _is_arm64_machine(machine: Optional[str] = None) -> bool:
    arch = (_platform.machine() if machine is None else machine).strip().lower()
    return arch in ("arm64", "aarch64")


def platform_library_names(plat: Optional[str] = None) -> tuple[str, ...]:
    """Preferred Steamworks shared library filenames for ``plat``."""
    target = sys.platform if plat is None else plat
    if target == "win32":
        return ("steam_api64.dll", "steam_api.dll")
    if target == "darwin":
        return ("libsteam_api.dylib",)
    return ("libsteam_api.so",)


def _binary_matches_host(path: Path, plat: Optional[str] = None, machine: Optional[str] = None) -> bool:
    """Validate that a Steamworks shared library matches the target OS & CPU architecture."""
    target = sys.platform if plat is None else plat
    if target == "win32":
        return _is_pe64(path)
    if target == "darwin":
        cpu = MACHO_CPU_TYPE_ARM64 if _is_arm64_machine(machine) else MACHO_CPU_TYPE_X86_64
        return _is_macho_arch(path, cpu)
    elf_m = ELF_MACHINE_AARCH64 if _is_arm64_machine(machine) else ELF_MACHINE_X86_64
    return _is_elf_arch(path, elf_m)


def _has_modern_exports(path: Path) -> bool:
    """Prefer libraries with SteamAPI_InitFlat + ISteamUserStats exports (modern SDK)."""
    try:
        blob = path.read_bytes()
    except OSError:
        return False
    return b"SteamAPI_InitFlat" in blob and b"SteamAPI_ISteamUserStats_SetAchievement" in blob


def _has_flat_user_stats(path: Path) -> bool:
    """True when the library exports the flat achievement API (not an ancient pre-1.24 SDK)."""
    try:
        blob = path.read_bytes()
    except OSError:
        return False
    return b"SteamAPI_ISteamUserStats_SetAchievement" in blob and b"SteamAPI_ISteamUserStats_StoreStats" in blob


def find_steam_dll(steam_folder: Optional[Path], max_candidates: int = 16,
                   *, platform: Optional[str] = None, machine: Optional[str] = None) -> Optional[Path]:
    """Search installed Steam games under ``steamapps/common`` for a matching Steamworks library.

    * Windows: 64-bit ``steam_api64.dll`` (PE64 AMD64)
    * macOS: ``libsteam_api.dylib`` (Mach-O matching ``arm64`` / ``x86_64`` or Universal2; descends into ``.app`` bundles)
    * Linux: ``libsteam_api.so`` (ELF64 matching ``x86_64`` or ``aarch64``)
    """
    if steam_folder is None:
        return None
    from .library import library_folders

    plat = sys.platform if platform is None else platform
    target_name = platform_library_names(plat)[0].lower()
    max_depth = 8 if plat == "darwin" else (4 if plat != "win32" else 3)

    fallback: Optional[Path] = None
    checked = 0
    for lib in library_folders(steam_folder):
        common = lib / "steamapps" / "common"
        if not common.is_dir():
            continue
        # Bounded depth walk keeps discovery fast even with 100+ installed games
        stack: list[tuple[Path, int]] = [(common, 0)]
        while stack and checked < max_candidates:
            folder, depth = stack.pop()
            try:
                entries = sorted(folder.iterdir(), key=lambda p: p.name.lower())
            except OSError:
                continue
            subdirs: list[Path] = []
            for entry in entries:
                if entry.is_file() and entry.name.lower() == target_name:
                    if not _binary_matches_host(entry, plat=plat, machine=machine):
                        continue
                    checked += 1
                    if _has_modern_exports(entry):
                        return entry
                    if fallback is None and _has_flat_user_stats(entry):
                        fallback = entry
                    if checked >= max_candidates:
                        break
                elif depth < max_depth and entry.is_dir() and not entry.is_symlink():
                    subdirs.append(entry)
            for sub in reversed(subdirs):
                stack.append((sub, depth + 1))
    return fallback


def find_dll(explicit: Optional[str] = None, steam_path: str = "",
             *, platform: Optional[str] = None, machine: Optional[str] = None,
             mode: str = "steamclient") -> Path:
    """Return the path to the Steamworks shared library for the current OS & CPU architecture.

    ``mode="steamclient"`` (the default) uses the Steam client's own ``steamclient64.dll``
    and only searches for a game's ``steam_api`` library when Steam's own is missing.
    ``mode="game"`` (debug option) searches the ``explicit`` argument, user data folder,
    executable/project folder, current working directory, package folder and installed
    Steam games for a ``steam_api`` library first and falls back to Steam's own library.
    """
    if explicit:
        path = env_paths.absolute(explicit)     # v3.1.8: always a full path, never the current folder
        if path and os.path.isfile(path):
            return Path(path)
        raise SteamworksError(f"Steamworks library not found: {explicit}")

    from . import config as cfg   # only for the search: 32 helpers need not carry the settings (v2.0.2)
    from . import steamclient

    plat = sys.platform if platform is None else platform
    if steamclient.normalize_mode(mode) == "steamclient":
        own = steamclient.find_steamclient(steam_path, plat=plat)
        if own is not None:
            return own
        # Steam's own library is missing (unusual Steam folder?) – try a game's steam_api
        # library before giving up, so the default never fails where the old one worked.
    names = platform_library_names(plat)
    here = Path(__file__).resolve().parent
    seen: set[Path] = set()
    for folder in (cfg.DATA_DIR, cfg.app_dir(), Path.cwd(), here.parent.parent, here.parent, here):
        if folder in seen:
            continue
        seen.add(folder)
        for name in names:
            candidate = folder / name
            if candidate.is_file() and _binary_matches_host(candidate, plat=plat, machine=machine):
                return candidate

    from .library import find_steam_folder

    steam_folder = find_steam_folder(steam_path, platform=plat)
    found = find_steam_dll(steam_folder, platform=plat, machine=machine)
    if found is not None:
        return found
    own = steamclient.find_steamclient(steam_path, plat=plat, steam_folder=steam_folder)
    if own is not None:
        return own

    if plat == "darwin":
        arch_hint = "arm64 / Universal2" if _is_arm64_machine(machine) else "x86_64 / Universal2"
        raise SteamworksError(
            f"libsteam_api.dylib ({arch_hint}) not found. Install a macOS Steam game shipping a "
            f"Universal2/arm64 Steamworks SDK (1.52+) or copy libsteam_api.dylib into {cfg.DATA_DIR}."
        )
    if plat != "win32":
        arch_hint = "aarch64" if _is_arm64_machine(machine) else "x86_64"
        raise SteamworksError(
            f"libsteam_api.so ({arch_hint}) not found. Install any native Linux Steam game or copy "
            f"libsteam_api.so into {cfg.DATA_DIR}."
        )
    raise SteamworksError(
        "steam_api64.dll not found. Copy it from any installed game folder "
        "(Steam\\steamapps\\common\\<game>) next to the program."
    )


def natural_order(names: list[bytes], rates: dict[str, float]) -> list[bytes]:
    """Most common achievements first (by worldwide unlock rate), unknown ones last; ties keep their order."""
    def key(item: tuple[int, bytes]) -> tuple[int, float, int]:
        idx, name = item
        rate = rates.get(name.decode("utf-8", "replace"))
        return (1, 0.0, idx) if rate is None else (0, -rate, idx)
    return [name for _, name in sorted(enumerate(names), key=key)]


def pause_seconds(delay: float, delay_max: float = 0.0,
                  rng: Optional[Callable[[float, float], float]] = None) -> float:
    """Fixed ``delay``, or a random pause between ``delay`` and ``delay_max`` when that is larger."""
    if delay_max > delay:
        import random
        return (rng or random.uniform)(delay, delay_max)
    return delay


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
        self.last_protected = 0
        self.last_skipped: list[str] = []
        self.last_refused = 0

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

    # -- other apps --------------------------------------------------------
    def _apps(self) -> Optional[int]:
        """The ISteamApps interface, or None when this library has no known way to it."""
        for name in ("SteamAPI_SteamApps_v009", "SteamAPI_SteamApps_v008", "SteamApps"):
            accessor = self._fn(name, c_void_p)
            if accessor is not None and (ptr := accessor()):
                return ptr
        return None

    def _apps_fn(self, method: str, restype, argtypes=()):
        return self._fn(f"SteamAPI_ISteamApps_{method}", restype, [c_void_p, *argtypes])

    def owns_app(self, appid: int) -> Optional[bool]:
        """v2.4.5: does this account have that app or DLC? ``None`` = Steam gives no answer."""
        apps = self._apps()
        if not apps:
            return None
        answers = [fn(apps, appid) for name in ("BIsSubscribedApp", "BIsDlcInstalled")
                   if (fn := self._apps_fn(name, c_bool, [c_uint32])) is not None]
        return any(answers) if answers else None

    # -- achievements ------------------------------------------------------
    def _client_user_stats_versions(self) -> tuple[bytes, ...]:
        """Infer the exact ISteamUserStats ABI version compiled into this DLL.

        Asking ``ISteamClient::GetISteamUserStats`` for the wrong version causes a
        vtable slot mismatch (e.g. v013 removed ``RequestCurrentStats``), so we
        derive the interface version from the DLL's own exported flat wrappers.
        """
        if self._fn("SteamAPI_ISteamUserStats_RequestCurrentStats", c_bool, [c_void_p]) is None:
            return (b"STEAMUSERSTATS_INTERFACE_VERSION013",)
        if self._fn("SteamAPI_ISteamUserStats_GetAchievementProgressLimitsInt32", c_bool,
                    [c_void_p, c_char_p, POINTER(c_int32), POINTER(c_int32)]) is not None:
            return (b"STEAMUSERSTATS_INTERFACE_VERSION012",)
        return (b"STEAMUSERSTATS_INTERFACE_VERSION011", b"STEAMUSERSTATS_INTERFACE_VERSION010")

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
        # SDK 1.35–1.49 DLLs expose the flat ISteamUserStats_* functions without a
        # standalone accessor; acquire the matching interface pointer via ISteamClient.
        steam_client = self._fn("SteamClient", c_void_p)
        get_user = self._fn("SteamAPI_GetHSteamUser", c_int32) or self._fn("GetHSteamUser", c_int32)
        get_pipe = self._fn("SteamAPI_GetHSteamPipe", c_int32) or self._fn("GetHSteamPipe", c_int32)
        get_us = self._fn("SteamAPI_ISteamClient_GetISteamUserStats", c_void_p,
                          [c_void_p, c_int32, c_int32, c_char_p])
        if steam_client and get_user and get_pipe and get_us:
            client, huser, hpipe = steam_client(), get_user(), get_pipe()
            if client and huser and hpipe:
                for iface in self._client_user_stats_versions():
                    ptr = get_us(client, huser, hpipe, iface)
                    if ptr:
                        self.log(f"Using {iface.decode('ascii')} via ISteamClient")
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
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        deadline = time.monotonic() + timeout
        count = 0
        while time.monotonic() < deadline:
            self.run_callbacks()
            count = get_num(stats)
            if count:
                if get_name is None or get_state is None:
                    break
                # Wait until UserStatsReceived_t has actually populated user state,
                # not just the cached schema count, so StoreStats succeeds reliably.
                first = get_name(stats, 0)
                achieved = c_bool(False)
                if first and get_state(stats, first, ctypes.byref(achieved)):
                    break
            time.sleep(0.2)
        return count

    def _store_stats(self, stats: int, store) -> None:
        self.run_callbacks()
        if store(stats):
            self.run_callbacks()
            return
        time.sleep(0.5)
        self.run_callbacks()
        if not store(stats):
            raise SteamworksError("StoreStats failed – achievements may not be saved.")
        self.run_callbacks()

    def unlock_achievements(self, max_count: int = 0, delay_seconds: float = 0.0,
                            should_stop: Callable[[], bool] = lambda: False,
                            on_unlock: Optional[Callable[[int, int, str], None]] = None,
                            skip: Optional[set[str]] = None, order: Optional[dict[str, float]] = None,
                            delay_max_seconds: float = 0.0,
                            rng: Optional[Callable[[float, float], float]] = None,
                            planner: Optional[Callable[[list[str], list[str]], list[tuple[str, float]]]] = None,
                            on_wait: Optional[Callable[[int, int, float], None]] = None,
                            on_start: Optional[Callable[[int, int], None]] = None,
                            settle: Optional[Callable[[float], float]] = None) -> tuple[int, int, int]:
        """Unlock achievements, optionally capped at ``max_count`` and spaced by ``delay_seconds``.

        ``skip`` holds API names that must not be touched (protected, server-only
        achievements); how many locked ones were skipped ends up in ``self.last_protected``,
        their names in ``self.last_skipped``.

        An achievement Steam refuses (``self.last_refused`` counts them) costs no pause: nothing
        was unlocked, so there is nothing to keep apart (v2.4.5).

        Returns ``(newly_unlocked, total, remaining_locked)``. When ``delay_seconds`` > 0,
        ``StoreStats`` is called after each individual achievement so Steam records
        distinct unlock timestamps, and waiting aborts promptly when ``should_stop`` triggers.

        Natural unlocking: ``order`` maps API names to their worldwide unlock rate,
        so the most common achievements come first (unknown ones last, schema order
        kept), and with ``delay_max_seconds`` > ``delay_seconds`` every pause is a
        random length in between.

        Playthrough pace (v1.5.4): ``planner(locked, all_unprotected)`` returns the order and
        the seconds to wait before each achievement (see :mod:`unlock_pacing`); the delay
        arguments are not used then. ``on_wait(number, planned, seconds)`` runs before each wait.
        ``settle(seconds)`` has the last word on a wait, e.g. to keep the night free (v2.5.4).

        ``on_start(already_unlocked, total)`` runs once before the first unlock (v2.1.8): the
        window counts from there, because the library may be older or newer than this run.
        """
        total = self.load_stats()
        if total == 0:
            return 0, 0, 0
        stats = self._user_stats()
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        set_ach = self._stats_fn("SetAchievement", c_bool, [c_char_p])
        store = self._stats_fn("StoreStats", c_bool)
        if not (get_name and set_ach and store):
            raise SteamworksError("Achievement functions are missing in this DLL.")

        skip_names = {n.encode("utf-8") for n in (skip or ())}
        self.last_protected = self.last_refused = 0
        self.last_skipped = []
        locked: list[bytes] = []
        achieved_before = 0
        possible: list[str] = []  # everything a client may unlock, done or not
        for index in range(total):
            name = get_name(stats, index)
            if not name:
                continue
            if name not in skip_names:
                possible.append(name.decode("utf-8", "replace"))
            if get_state is not None:
                achieved = c_bool(False)
                if get_state(stats, name, ctypes.byref(achieved)) and achieved.value:
                    achieved_before += 1
                    continue
            if name in skip_names:
                self.last_protected += 1
                self.last_skipped.append(name.decode("utf-8", "replace"))
                continue
            locked.append(name)
        if on_start is not None and get_state is not None:
            on_start(achieved_before, total)

        if not locked:
            return 0, total, 0

        if planner is not None:
            return self._unlock_planned(stats, set_ach, store, locked, total, max_count, should_stop, on_unlock,
                                        planner([n.decode("utf-8", "replace") for n in locked], possible), on_wait, settle)
        if order:
            locked = natural_order(locked, order)
        batch = locked[:max_count] if max_count > 0 else locked
        unlocked = 0
        attempted = 0
        if delay_seconds <= 0:
            for name in batch:
                if should_stop():
                    break
                attempted += 1
                if set_ach(stats, name):
                    unlocked += 1
                    if on_unlock is not None:
                        on_unlock(unlocked, len(batch), name.decode("utf-8", "replace"))
                else:
                    self.last_refused += 1
            if unlocked:
                self._store_stats(stats, store)
        else:
            for idx, name in enumerate(batch):
                if should_stop():
                    break
                attempted += 1
                if set_ach(stats, name):
                    unlocked += 1
                    self._store_stats(stats, store)
                    if on_unlock is not None:
                        on_unlock(unlocked, len(batch), name.decode("utf-8", "replace"))
                else:
                    self.last_refused += 1
                    continue
                if idx + 1 < len(batch):
                    wait_until = time.monotonic() + pause_seconds(delay_seconds, delay_max_seconds, rng)
                    while time.monotonic() < wait_until:
                        if should_stop():
                            break
                        self.run_callbacks()
                        time.sleep(min(0.25, max(0.0, wait_until - time.monotonic())))
                    if should_stop():
                        break
        self.run_callbacks()
        return unlocked, total, max(0, len(locked) - attempted)

    def _unlock_planned(self, stats, set_ach, store, locked: list[bytes], total: int, max_count: int,
                        should_stop, on_unlock, plan: list[tuple[str, float]], on_wait,
                        settle=None) -> tuple[int, int, int]:
        """Unlock one by one, waiting before each as planned; every unlock is stored at once."""
        by_name = {n.decode("utf-8", "replace"): n for n in locked}
        batch = [(by_name[name], wait) for name, wait in plan if name in by_name]
        if max_count > 0:
            batch = batch[:max_count]
        unlocked = attempted = 0
        refused = False
        for number, (name, wait) in enumerate(batch, 1):
            if refused:         # its pause was spent on the one before
                wait = 0.0
            if settle is not None:
                wait = settle(wait)
            if wait > 0 and on_wait is not None:
                on_wait(number, len(batch), wait)
            wait_until = time.monotonic() + wait
            while not should_stop() and time.monotonic() < wait_until:
                self.run_callbacks()
                time.sleep(min(0.25, max(0.0, wait_until - time.monotonic())))
            if should_stop():
                break
            attempted += 1
            refused = not set_ach(stats, name)
            if refused:
                self.last_refused += 1
            else:
                unlocked += 1
                self._store_stats(stats, store)
                if on_unlock is not None:
                    on_unlock(unlocked, len(batch), name.decode("utf-8", "replace"))
        self.run_callbacks()
        return unlocked, total, max(0, len(locked) - attempted)

    def list_achievements(self, skip: Optional[set[str]] = None) -> list[dict]:
        """Every achievement of the game with its state, for the achievement view.

        Each entry: ``name`` (API name), ``display``, ``desc``, ``hidden``,
        ``achieved``, ``unlocktime`` (Unix time, 0 = unknown) and ``protected``.
        Texts come in the language of the Steam client.
        """
        total = self.load_stats()
        if total == 0:
            return []
        stats = self._user_stats()
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        get_time = self._stats_fn("GetAchievementAndUnlockTime", c_bool,
                                  [c_char_p, POINTER(c_bool), POINTER(c_uint32)])
        get_attr = self._stats_fn("GetAchievementDisplayAttribute", c_char_p, [c_char_p, c_char_p])
        if get_name is None:
            raise SteamworksError("GetAchievementName is missing in this DLL.")
        skip = skip or set()

        def attr(name: bytes, key: bytes) -> str:
            if get_attr is None:
                return ""
            raw = get_attr(stats, name, key)
            return raw.decode("utf-8", "replace") if raw else ""

        items: list[dict] = []
        for index in range(total):
            name = get_name(stats, index)
            if not name:
                continue
            achieved = c_bool(False)
            stamp = c_uint32(0)
            if get_time is not None:
                get_time(stats, name, ctypes.byref(achieved), ctypes.byref(stamp))
            elif get_state is not None:
                get_state(stats, name, ctypes.byref(achieved))
            api = name.decode("utf-8", "replace")
            items.append({
                "name": api,
                "display": attr(name, b"name") or api,
                "desc": attr(name, b"desc"),
                "hidden": attr(name, b"hidden") == "1",
                "achieved": bool(achieved.value),
                "unlocktime": int(stamp.value) if achieved.value else 0,
                "protected": api in skip,
            })
        return items

    def achievement_states(self, load: bool = True) -> dict[str, bool]:
        """API name -> unlocked (v2.5.9). ``load=False`` reads what Steam holds right now, after a change."""
        if load and not self.load_stats():
            return {}
        stats = self._user_stats()
        get_num = self._stats_fn("GetNumAchievements", c_uint32)
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        if not (get_num and get_name and get_state):
            raise SteamworksError("Achievement functions are missing in this DLL.")
        out: dict[str, bool] = {}
        for index in range(get_num(stats)):
            name = get_name(stats, index)
            achieved = c_bool(False)
            if name and get_state(stats, name, ctypes.byref(achieved)):
                out[name.decode("utf-8", "replace")] = bool(achieved.value)
        return out

    def set_achievements(self, unlock: Iterable[str] = (), lock: Iterable[str] = (),
                         skip: Optional[set[str]] = None, closed: Iterable[str] = ()) -> list[tuple[str, str]]:
        """Unlock and lock (clear) exactly the named achievements, then save once.

        Returns ``(name, result)`` pairs, result = ``unlocked``, ``locked``,
        ``unchanged``, ``protected``, ``closed``, ``unknown`` or ``failed``. ``closed``: not unlocked,
        because they need a DLC the account lacks or are archived (v2.5.9); locking them again is fine.
        """
        total = self.load_stats()
        stats = self._user_stats()
        get_name = self._stats_fn("GetAchievementName", c_char_p, [c_uint32])
        get_state = self._stats_fn("GetAchievement", c_bool, [c_char_p, POINTER(c_bool)])
        set_ach = self._stats_fn("SetAchievement", c_bool, [c_char_p])
        clear_ach = self._stats_fn("ClearAchievement", c_bool, [c_char_p])
        store = self._stats_fn("StoreStats", c_bool)
        if not (get_name and set_ach and clear_ach and store):
            raise SteamworksError("Achievement functions are missing in this DLL.")
        known: set[str] = set()
        for index in range(total):
            raw = get_name(stats, index)
            if raw:
                known.add(raw.decode("utf-8", "replace"))
        skip, shut = skip or set(), set(closed)
        results: list[tuple[str, str]] = []
        changed = 0
        for want, names in ((True, list(unlock)), (False, list(lock))):
            for api in names:
                if api not in known:
                    results.append((api, "unknown"))
                    continue
                if api in skip:
                    results.append((api, "protected"))
                    continue
                if want and api in shut:
                    results.append((api, "closed"))
                    continue
                key = api.encode("utf-8")
                if get_state is not None:
                    current = c_bool(False)
                    if get_state(stats, key, ctypes.byref(current)) and bool(current.value) == want:
                        results.append((api, "unchanged"))
                        continue
                ok = set_ach(stats, key) if want else clear_ach(stats, key)
                if ok:
                    changed += 1
                    results.append((api, "unlocked" if want else "locked"))
                else:
                    results.append((api, "failed"))
        if changed:
            self._store_stats(stats, store)
        self.run_callbacks()
        return results

    # -- stats (stats editor, B) -------------------------------------------
    def _stat_functions(self):
        """``(get_int, get_float, set_int, set_float)``; a missing one is None.

        Modern flat API: ``GetStatInt32``/``GetStatFloat``/``SetStatInt32``/``SetStatFloat``;
        SDKs before 1.49 exported the overloads as ``GetStat`` (int32) and ``GetStat0`` (float).
        """
        def pick(modern: str, old: str, restype, argtypes):
            return self._stats_fn(modern, restype, argtypes) or self._stats_fn(old, restype, argtypes)

        return (pick("GetStatInt32", "GetStat", c_bool, [c_char_p, POINTER(c_int32)]),
                pick("GetStatFloat", "GetStat0", c_bool, [c_char_p, POINTER(c_float)]),
                pick("SetStatInt32", "SetStat", c_bool, [c_char_p, c_int32]),
                pick("SetStatFloat", "SetStat0", c_bool, [c_char_p, c_float]))

    def _read_stat(self, stats: int, name: bytes, kind: str, get_i, get_f) -> Optional[float]:
        if kind == "int":
            if get_i is None:
                return None
            out = c_int32(0)
            return float(out.value) if get_i(stats, name, ctypes.byref(out)) else None
        if get_f is None:
            return None
        outf = c_float(0.0)
        return float(outf.value) if get_f(stats, name, ctypes.byref(outf)) else None

    def load_user_stats(self, probe: Iterable[tuple[str, str]] = (), timeout: float = 15.0) -> None:
        """Ask Steam for the user's stats and wait until the first ``probe`` stat answers."""
        stats = self._user_stats()
        request = self._stats_fn("RequestCurrentStats", c_bool)
        if request is not None:
            request(stats)
        get_i, get_f, _, _ = self._stat_functions()
        probe = list(probe)
        get_num = self._stats_fn("GetNumAchievements", c_uint32)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            self.run_callbacks()
            if probe:
                name, kind = probe[0]
                if self._read_stat(stats, name.encode("utf-8"), kind, get_i, get_f) is not None:
                    return
            elif get_num is not None and get_num(stats):
                return
            time.sleep(0.2)

    def list_stats(self, defs: Iterable[tuple[str, str]]) -> list[tuple[str, Optional[float]]]:
        """Current value of every ``(name, kind)`` stat; None = Steam did not answer."""
        defs = list(defs)
        self.load_user_stats(defs)
        stats = self._user_stats()
        get_i, get_f, _, _ = self._stat_functions()
        if get_i is None and get_f is None:
            raise SteamworksError("GetStat is missing in this DLL.")
        kinds = {"int": "int", "float": "float", "avgrate": "float"}
        return [(name, self._read_stat(stats, name.encode("utf-8"), kinds.get(kind, "int"), get_i, get_f))
                for name, kind in defs]

    def set_stats(self, changes: Iterable[tuple[str, str, float]]) -> list[tuple[str, str]]:
        """Set every ``(name, kind, value)`` stat, then save once.

        Returns ``(name, result)`` pairs, result = ``set``, ``unchanged`` or ``failed``.
        """
        changes = list(changes)
        self.load_user_stats([(n, k) for n, k, _ in changes])
        stats = self._user_stats()
        get_i, get_f, set_i, set_f = self._stat_functions()
        store = self._stats_fn("StoreStats", c_bool)
        if store is None or (set_i is None and set_f is None):
            raise SteamworksError("SetStat/StoreStats is missing in this DLL.")
        results: list[tuple[str, str]] = []
        changed = 0
        for name, kind, value in changes:
            key = name.encode("utf-8")
            current = self._read_stat(stats, key, kind, get_i, get_f)
            if kind == "int":
                want = int(value)
                if current is not None and int(current) == want:
                    results.append((name, "unchanged"))
                    continue
                ok = bool(set_i and set_i(stats, key, c_int32(want)))
            else:
                if current is not None and abs(current - float(value)) < 1e-9:
                    results.append((name, "unchanged"))
                    continue
                ok = bool(set_f and set_f(stats, key, c_float(float(value))))
            results.append((name, "set" if ok else "failed"))
            changed += int(ok)
        if changed:
            self._store_stats(stats, store)
        self.run_callbacks()
        return results

    def reset_all_stats(self, achievements_too: bool = False) -> bool:
        """Steam's ``ResetAllStats``: every stat back to its default (optionally every achievement too)."""
        self.load_user_stats()
        stats = self._user_stats()
        reset = self._stats_fn("ResetAllStats", c_bool, [c_bool])
        store = self._stats_fn("StoreStats", c_bool)
        if reset is None or store is None:
            raise SteamworksError("ResetAllStats is missing in this DLL.")
        if not reset(stats, bool(achievements_too)):
            return False
        self._store_stats(stats, store)
        self.run_callbacks()
        return True

    def unlock_all_achievements(self) -> tuple[int, int]:
        """Unlock every achievement at once. Returns (newly_unlocked, total)."""
        unlocked, total, _ = self.unlock_achievements()
        return unlocked, total


def environment_for(appid: int, base: Optional[dict] = None) -> dict:
    """Return a copy of the environment with the Steam AppID variables set.

    ``SteamOverlayGameId`` is intentionally omitted so Steam's game overlay
    renderer does not hook the headless background worker.
    """
    env = dict(os.environ if base is None else base)
    env["SteamAppId"] = str(appid)
    env["SteamGameId"] = str(appid)
    env.pop("SteamOverlayGameId", None)
    return env
