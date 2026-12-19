"""Installation and disk space (checklist item H).

Reads every Steam library folder (``libraryfolders.vdf``): free and used space of the
drive, every installed app with its size (``SizeOnDisk`` from ``appmanifest_*.acf``) and
last played/updated time, and the leftovers Steam tends to forget:

* ``steamapps/shadercache/<appid>`` and ``steamapps/workshop/content/<appid>`` of apps
  that are no longer installed in that library,
* ``steamapps/downloading/*`` and ``steamapps/temp/*`` of apps that are not being updated.

Only leftovers can be removed by the app, and only into the recycle bin (Windows: the
Recycle Bin via PowerShell/VisualBasic, macOS: ``~/.Trash``, Linux: the freedesktop
trash), so a mistake can be undone. Games themselves are uninstalled by Steam
(``steam://uninstall/<appid>``), never by the app.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

from .library import library_folders

_PAIR = re.compile(r'"([^"]+)"\s+"((?:[^"\\]|\\.)*)"')

KIND_SHADER = "shadercache"
KIND_WORKSHOP = "workshop"
KIND_DOWNLOAD = "downloading"
KIND_TEMP = "temp"
LEFTOVER_KINDS = (KIND_SHADER, KIND_WORKSHOP, KIND_DOWNLOAD, KIND_TEMP)


@dataclass
class InstalledApp:
    appid: int
    name: str
    library: Path
    installdir: str = ""
    size: int = 0
    last_played: int = 0
    last_updated: int = 0
    state_flags: int = 0

    @property
    def path(self) -> Path:
        return self.library / "steamapps" / "common" / self.installdir

    @property
    def updating(self) -> bool:
        # StateFlags 4 = fully installed; anything with "update required/running" bits is busy.
        return bool(self.state_flags & (2 | 256 | 512 | 1024))


@dataclass
class Leftover:
    kind: str
    appid: int
    path: Path
    size: int
    library: Path


@dataclass
class LibraryFolder:
    path: Path
    total: int = 0
    free: int = 0
    apps: list[InstalledApp] = field(default_factory=list)

    @property
    def used(self) -> int:
        return max(0, self.total - self.free)

    @property
    def apps_size(self) -> int:
        return sum(a.size for a in self.apps)


@dataclass
class StorageReport:
    folders: list[LibraryFolder] = field(default_factory=list)
    leftovers: list[Leftover] = field(default_factory=list)

    @property
    def apps(self) -> list[InstalledApp]:
        return sorted((a for f in self.folders for a in f.apps), key=lambda a: -a.size)

    @property
    def leftover_size(self) -> int:
        return sum(item.size for item in self.leftovers)


def _int(value: str) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def parse_manifest(text: str, library: Path) -> Optional[InstalledApp]:
    values: dict[str, str] = {}
    for key, value in _PAIR.findall(text):
        values.setdefault(key.lower(), value.replace("\\\\", "\\"))
    appid = _int(values.get("appid", ""))
    if appid <= 0:
        return None
    return InstalledApp(
        appid=appid,
        name=values.get("name") or f"App {appid}",
        library=library,
        installdir=values.get("installdir", ""),
        size=_int(values.get("sizeondisk", "")),
        last_played=_int(values.get("lastplayed", "")),
        last_updated=_int(values.get("lastupdated", "")),
        state_flags=_int(values.get("stateflags", "")),
    )


def folder_size(path: Path) -> int:
    total = 0
    for root, _dirs, files in os.walk(path, onerror=lambda e: None):
        for name in files:
            try:
                total += os.lstat(os.path.join(root, name)).st_size
            except OSError:
                pass
    return total


def _numbered_dirs(base: Path) -> list[tuple[int, Path]]:
    out = []
    try:
        for child in base.iterdir():
            if child.is_dir() and child.name.isdigit():
                out.append((int(child.name), child))
    except OSError:
        pass
    return out


def scan_library(library: Path, size_of: Callable[[Path], int] = folder_size,
                 disk_usage: Callable[[Path], tuple[int, int, int]] = shutil.disk_usage) -> tuple[LibraryFolder, list[Leftover]]:
    folder = LibraryFolder(library)
    try:
        total, _used, free = disk_usage(library)
        folder.total, folder.free = int(total), int(free)
    except OSError:
        pass
    steamapps = library / "steamapps"
    for manifest in sorted(steamapps.glob("appmanifest_*.acf")):
        try:
            app = parse_manifest(manifest.read_text(encoding="utf-8", errors="replace"), library)
        except OSError:
            continue
        if app is not None:
            folder.apps.append(app)
    installed = {a.appid for a in folder.apps}
    busy = {a.appid for a in folder.apps if a.updating}
    leftovers: list[Leftover] = []
    for kind, base, keep in (
        (KIND_SHADER, steamapps / "shadercache", installed),
        (KIND_WORKSHOP, steamapps / "workshop" / "content", installed),
        (KIND_DOWNLOAD, steamapps / "downloading", busy),
        (KIND_TEMP, steamapps / "temp", busy),
    ):
        for appid, path in _numbered_dirs(base):
            if appid in keep:
                continue
            size = size_of(path)
            if size > 0 or kind in (KIND_DOWNLOAD, KIND_TEMP):
                leftovers.append(Leftover(kind, appid, path, size, library))
    return folder, leftovers


def scan(steam: Optional[Path], **kw) -> StorageReport:
    report = StorageReport()
    if steam is None:
        return report
    for library in library_folders(steam):
        folder, leftovers = scan_library(library, **kw)
        report.folders.append(folder)
        report.leftovers.extend(leftovers)
    report.leftovers.sort(key=lambda item: -item.size)
    return report


def human_size(n: int) -> str:
    value = float(max(0, n))
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.0f} {unit}" if unit in ("B", "KB") else f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} TB"


def format_time(stamp: int) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp > 0 else ""


def is_safe_leftover(path: Path, library: Path) -> bool:
    """Only folders inside ``steamapps/{shadercache,workshop/content,downloading,temp}`` named by an AppID."""
    try:
        rel = Path(path).resolve().relative_to(Path(library).resolve() / "steamapps")
    except (ValueError, OSError):
        return False
    parts = rel.parts
    if not parts or not parts[-1].isdigit():
        return False
    return parts[:-1] in (("shadercache",), ("workshop", "content"), ("downloading",), ("temp",))


def _ps_quote(text: str) -> str:
    return "'" + text.replace("'", "''") + "'"


def move_to_trash(path: Path, platform: Optional[str] = None,
                  run: Callable[..., subprocess.CompletedProcess] = subprocess.run) -> tuple[bool, str]:
    """Moves a folder to the recycle bin. Returns ``(ok, detail)``."""
    path = Path(path)
    plat = platform or sys.platform
    if not path.exists():
        return True, "already gone"
    try:
        if plat.startswith("win"):
            script = ("Add-Type -AssemblyName Microsoft.VisualBasic; "
                      "[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory("
                      f"{_ps_quote(str(path))}, 'OnlyErrorDialogs', 'SendToRecycleBin')")
            res = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                      capture_output=True, text=True, timeout=600,
                      creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            if res.returncode != 0:
                return False, (res.stderr or res.stdout or f"exit {res.returncode}").strip()[:300]
            return True, "recycle bin"
        if plat == "darwin":
            trash = Path.home() / ".Trash"
            target = _unique(trash / path.name)
            trash.mkdir(exist_ok=True)
            shutil.move(str(path), str(target))
            return True, str(target)
        return _freedesktop_trash(path)
    except (OSError, subprocess.SubprocessError) as exc:
        return False, str(exc)


def _unique(target: Path) -> Path:
    if not target.exists():
        return target
    for i in range(2, 10000):
        cand = target.with_name(f"{target.name} {i}")
        if not cand.exists():
            return cand
    return target.with_name(f"{target.name} {int(time.time())}")


def _freedesktop_trash(path: Path) -> tuple[bool, str]:
    base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "Trash"
    files, info = base / "files", base / "info"
    files.mkdir(parents=True, exist_ok=True)
    info.mkdir(parents=True, exist_ok=True)
    target = _unique(files / path.name)
    (info / f"{target.name}.trashinfo").write_text(
        "[Trash Info]\n"
        f"Path={urllib.parse.quote(str(path.resolve()))}\n"
        f"DeletionDate={time.strftime('%Y-%m-%dT%H:%M:%S')}\n",
        encoding="utf-8",
    )
    shutil.move(str(path), str(target))
    return True, str(target)
