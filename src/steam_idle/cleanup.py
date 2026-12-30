"""Safe cleanup for Steam's leftover artifacts on non-installed games.

When a worker connects to Steam for an uninstalled game via ``SteamAPI_Init``,
Steam itself creates two harmless leftovers on disk/registry and keeps the AppID
in its running client memory until Steam restarts:

1. An empty ``steamapps/shadercache/<appid>`` folder tree (0 files).
2. An orphaned ``HKCU\\Software\\Valve\\Steam\\Apps\\<appid>`` registry key
   holding only ``Name`` (without ``Installed = 1``).

This module removes **only** those empty/orphaned leftovers for AppIDs that have
no ``appmanifest_<appid>.acf`` in any Steam library folder and are neither
installed nor running. Genuinely installed games and non-empty caches are never
touched.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Optional, Protocol

from .debug_log import dlog_debug, dlog_info, dlog_warn
from .library import library_folders

STEAM_APPS_REG_PATH = r"Software\Valve\Steam\Apps"
SAFE_REGISTRY_VALUES = frozenset({"Name", "Running", "Updating"})
CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
DETACHED_PROCESS = 0x00000008 if sys.platform == "win32" else 0
CREATE_NEW_PROCESS_GROUP = 0x00000200 if sys.platform == "win32" else 0


@dataclass
class CleanupResult:
    shadercache_removed: int = 0
    registry_removed: int = 0

    @property
    def total(self) -> int:
        return self.shadercache_removed + self.registry_removed


class RegistryBackend(Protocol):
    def list_appids(self) -> list[int]: ...
    def inspect_app(self, appid: int) -> Optional[tuple[dict[str, Any], int]]: ...
    def delete_app(self, appid: int) -> bool: ...


class _WindowsRegistryBackend:
    """Thin winreg wrapper for ``HKCU\\Software\\Valve\\Steam\\Apps``."""

    def __init__(self) -> None:
        import winreg
        self._winreg = winreg

    def list_appids(self) -> list[int]:
        winreg = self._winreg
        result: list[int] = []
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, STEAM_APPS_REG_PATH) as key:
                idx = 0
                while True:
                    try:
                        name = winreg.EnumKey(key, idx)
                        idx += 1
                    except OSError:
                        break
                    if name.isdigit():
                        result.append(int(name))
        except OSError:
            return []
        return result

    def inspect_app(self, appid: int) -> Optional[tuple[dict[str, Any], int]]:
        winreg = self._winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, f"{STEAM_APPS_REG_PATH}\\{appid}") as sk:
                subkey_count, value_count, _ = winreg.QueryInfoKey(sk)
                values: dict[str, Any] = {}
                for i in range(value_count):
                    name, val, _ = winreg.EnumValue(sk, i)
                    values[name] = val
                return values, subkey_count
        except OSError:
            return None

    def delete_app(self, appid: int) -> bool:
        winreg = self._winreg
        try:
            winreg.DeleteKey(winreg.HKEY_CURRENT_USER, f"{STEAM_APPS_REG_PATH}\\{appid}")
            return True
        except OSError:
            return False


def installed_appids(steam_folder: Path) -> set[int]:
    """Return every AppID that has an ``appmanifest_<id>.acf`` in any Steam library."""
    found: set[int] = set()
    for lib in library_folders(steam_folder):
        steamapps = lib / "steamapps"
        if not steamapps.is_dir():
            continue
        try:
            for manifest in steamapps.glob("appmanifest_*.acf"):
                tail = manifest.stem.rsplit("_", 1)[-1]
                if tail.isdigit():
                    found.add(int(tail))
        except OSError:
            continue
    return found


def is_empty_dir_tree(path: Path) -> bool:
    """True only when ``path`` is a real directory tree containing zero files or symlinks."""
    if not path.is_dir() or path.is_symlink():
        return False
    stack = [path]
    try:
        while stack:
            current = stack.pop()
            for entry in current.iterdir():
                if entry.is_symlink():
                    return False
                if entry.is_dir():
                    stack.append(entry)
                else:
                    return False
    except OSError:
        return False
    return True


def _is_orphaned_registry_entry(values: dict[str, Any], subkey_count: int) -> bool:
    """True only for Steam's leftover key on an uninstalled, non-running app."""
    if subkey_count != 0:
        return False
    if not values:
        return True
    if not set(values.keys()).issubset(SAFE_REGISTRY_VALUES):
        return False
    if values.get("Running", 0) != 0 or values.get("Updating", 0) != 0:
        return False
    return True


def cleanup_steam_leftovers(steam_folder: Optional[Path], appids: Optional[Iterable[int]] = None,
                            clean_registry: bool = True,
                            registry_backend: Optional[RegistryBackend] = None) -> CleanupResult:
    """Remove empty ``shadercache/<id>`` folders and orphaned registry keys for uninstalled games.

    When ``appids`` is ``None``, scans all Steam library folders and the registry.
    When ``appids`` is given, only inspects those specific AppIDs.
    Any AppID present in ``installed_appids(steam_folder)`` is strictly skipped.
    """
    result = CleanupResult()
    if steam_folder is None or not Path(steam_folder).is_dir():
        return result

    steam = Path(steam_folder)
    installed = installed_appids(steam)
    target: Optional[set[int]] = None if appids is None else {int(a) for a in appids if int(a) > 0} - installed

    # 1. Remove empty shadercache/<appid> folders for non-installed games
    for lib in library_folders(steam):
        sc_root = lib / "steamapps" / "shadercache"
        if not sc_root.is_dir():
            continue
        if target is None:
            try:
                candidates = [p for p in sc_root.iterdir() if p.is_dir() and p.name.isdigit()]
            except OSError:
                continue
        else:
            candidates = [sc_root / str(aid) for aid in target]
        for folder in candidates:
            if not folder.name.isdigit():
                continue
            aid = int(folder.name)
            if aid in installed:
                continue
            if is_empty_dir_tree(folder):
                try:
                    shutil.rmtree(folder)
                    result.shadercache_removed += 1
                    dlog_debug("cleanup", f"Removed empty shadercache dir: {folder}")
                except OSError as exc:
                    dlog_debug("cleanup", f"Could not remove shadercache dir {folder}: {exc}")

    # 2. Remove orphaned HKCU\Software\Valve\Steam\Apps\<appid> keys (Windows or injected backend)
    if clean_registry:
        backend = registry_backend
        if backend is None and sys.platform == "win32":
            backend = _WindowsRegistryBackend()
        if backend is not None:
            reg_ids = backend.list_appids() if target is None else sorted(target)
            for aid in reg_ids:
                if aid in installed:
                    continue
                info = backend.inspect_app(aid)
                if info is None:
                    continue
                values, subkeys = info
                if _is_orphaned_registry_entry(values, subkeys) and backend.delete_app(aid):
                    result.registry_removed += 1
                    dlog_debug("cleanup", f"Removed orphaned registry key: HKCU\\{STEAM_APPS_REG_PATH}\\{aid}")

    if result.total > 0:
        dlog_debug("cleanup", f"cleanup_steam_leftovers finished: shadercache={result.shadercache_removed}, registry={result.registry_removed}")
    return result


def steam_is_running() -> bool:
    """True when the Steam client is running on Windows, macOS, or Linux."""
    if sys.platform == "win32":
        try:
            out = subprocess.check_output(
                ["tasklist", "/FI", "IMAGENAME eq steam.exe", "/NH"],
                creationflags=CREATE_NO_WINDOW,
                stderr=subprocess.DEVNULL,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            return "steam.exe" in out.lower()
        except OSError:
            return False
    proc_name = "steam_osx" if sys.platform == "darwin" else "steam"
    try:
        res = subprocess.run(
            ["pgrep", "-x", proc_name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=5,
        )
        return res.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def steam_is_closed() -> bool:
    """v3.5.0: True only when the list of programs could be read and Steam is not in it. Never "I do not know"."""
    try:
        if sys.platform == "win32":
            out = subprocess.check_output(["tasklist", "/NH"], creationflags=CREATE_NO_WINDOW, stderr=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace", timeout=20).lower()
            return "svchost.exe" in out and "steam.exe" not in out          # Windows never runs without the first one
        return subprocess.run(["pgrep", "-x", "steam_osx" if sys.platform == "darwin" else "steam"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5).returncode == 1
    except (OSError, subprocess.SubprocessError):
        return False


def _linux_steam_command(steam_folder: Optional[Path]) -> Optional[list[str]]:
    if steam_folder is not None and ".var/app/com.valvesoftware.Steam" in str(steam_folder):
        flatpak = shutil.which("flatpak")
        if flatpak:
            return [flatpak, "run", "com.valvesoftware.Steam"]
    steam_bin = shutil.which("steam")
    if steam_bin:
        return [steam_bin]
    flatpak = shutil.which("flatpak")
    if flatpak:
        return [flatpak, "run", "com.valvesoftware.Steam"]
    return None


def restart_steam(steam_folder: Optional[Path], wait_seconds: float = 20.0) -> tuple[bool, str]:
    """Gracefully shut down and relaunch the Steam client without signing out.

    Works on Windows, macOS, and Linux (native + Flatpak).
    Returns ``(ok, code)`` where ``code`` is one of ``"restarted"``, ``"unsupported"``,
    ``"steam_not_found"``, ``"shutdown_timeout"``, or ``"error"``.
    """
    if sys.platform == "win32":
        if steam_folder is None:
            return False, "steam_not_found"
        steam_exe = Path(steam_folder) / "steam.exe"
        if not steam_exe.is_file():
            return False, "steam_not_found"
        try:
            if steam_is_running():
                dlog_info("cleanup", f"Sending -shutdown to {steam_exe}")
                subprocess.Popen([str(steam_exe), "-shutdown"], creationflags=CREATE_NO_WINDOW)
                deadline = time.monotonic() + wait_seconds
                while time.monotonic() < deadline:
                    if not steam_is_running():
                        break
                    time.sleep(0.5)
                else:
                    dlog_warn("cleanup", f"Steam did not exit within {wait_seconds:.0f}s during restart.")
                    return False, "shutdown_timeout"
                time.sleep(0.5)
            dlog_info("cleanup", f"Relaunching Steam silently: {steam_exe} -silent")
            subprocess.Popen(
                [str(steam_exe), "-silent"],
                creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP,
                close_fds=True,
            )
            return True, "restarted"
        except OSError as exc:
            dlog_warn("cleanup", f"restart_steam failed: {exc}")
            return False, "error"

    if sys.platform == "darwin":
        steam_app = Path("/Applications/Steam.app")
        if not steam_app.exists() and not (Path.home() / "Applications" / "Steam.app").exists():
            return False, "steam_not_found"
        try:
            if steam_is_running():
                dlog_info("cleanup", "Sending graceful quit to macOS Steam.app")
                subprocess.run(
                    ["osascript", "-e", 'tell application "Steam" to quit'],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=10,
                )
                deadline = time.monotonic() + wait_seconds
                while time.monotonic() < deadline:
                    if not steam_is_running():
                        break
                    time.sleep(0.5)
                else:
                    dlog_warn("cleanup", f"macOS Steam did not exit within {wait_seconds:.0f}s.")
                    return False, "shutdown_timeout"
                time.sleep(0.5)
            dlog_info("cleanup", "Relaunching macOS Steam silently")
            subprocess.Popen(
                ["open", "-g", "-a", "Steam", "--args", "-silent"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
                close_fds=True,
            )
            return True, "restarted"
        except (OSError, subprocess.TimeoutExpired) as exc:
            dlog_warn("cleanup", f"macOS restart_steam failed: {exc}")
            return False, "error"

    cmd = _linux_steam_command(steam_folder)
    if cmd is None:
        return False, "steam_not_found"
    try:
        if steam_is_running():
            dlog_info("cleanup", f"Sending -shutdown via {' '.join(cmd)}")
            subprocess.Popen(
                [*cmd, "-shutdown"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            deadline = time.monotonic() + wait_seconds
            while time.monotonic() < deadline:
                if not steam_is_running():
                    break
                time.sleep(0.5)
            else:
                dlog_warn("cleanup", f"Linux Steam did not exit within {wait_seconds:.0f}s.")
                return False, "shutdown_timeout"
            time.sleep(0.5)
        dlog_info("cleanup", f"Relaunching Linux Steam silently: {' '.join(cmd)} -silent")
        subprocess.Popen(
            [*cmd, "-silent"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
            close_fds=True,
        )
        return True, "restarted"
    except OSError as exc:
        dlog_warn("cleanup", f"Linux restart_steam failed: {exc}")
        return False, "error"
