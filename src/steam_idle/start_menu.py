"""One shortcut called "Steam Idle Automation", also for copies installed long ago (v5.0.8).

The Setup used to make a Start menu folder "Steam Idle Automation (Python-Tkinter)" with two entries, and
"Installed apps" showed "(Python/Tkinter)". A new Setup cleans that up, but most copies never see one again:
they update themselves. So the program changes the name signs as well. The program folder keeps its name:
the uninstaller, the update task and the taskbar all know the program by that path.

An all-users installation needs admin rights for this. They are never asked for: the helper of the updater
(:func:`steam_idle.self_update.helper_main`) or the update task (:mod:`steam_idle.update_permission`) does it.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from typing import Any, Callable, Optional

NAME = "Steam Idle Automation"
OLD_NAME = "Steam Idle Automation (Python-Tkinter)"
OLD_TITLE = "Steam Idle Automation (Python/Tkinter)"
GROUP_VALUE = "Inno Setup: Icon Group"
ROOT = r"Software\Microsoft\Windows\CurrentVersion\Uninstall"
# FOLDERID_… of Windows: Start menu "Programs" and desktop, for all users and for this one
FOLDERS = {True: ("{0139D44E-6AFE-49F2-8690-3DAFCAE6FFB8}", "{C4AA340D-F20F-4863-AFEF-F87EF2E6BA25}"),
           False: ("{A77F5D77-2E2B-44C3-A6A2-ABA601054A51}", "{B4BFCC3A-DB2C-424C-B029-7FE99A87C641}")}


# -- shortcuts ---------------------------------------------------------------------------------
def outdated_links(programs: Path, desktop: Path) -> bool:
    return (programs / OLD_NAME).is_dir() or (desktop / f"{OLD_NAME}.lnk").is_file()


def _rename(old: Path, new: Path) -> bool:
    if not old.is_file():
        return False
    if new.exists():
        old.unlink()
    else:
        os.replace(old, new)
    return True


def tidy_links(programs: Path, desktop: Path) -> int:
    """Returns how many shortcuts were renamed or removed. Files the Setup did not make stay where they are."""
    group, done = programs / OLD_NAME, 0
    if group.is_dir() and not group.is_symlink():
        done += _rename(group / f"{OLD_NAME}.lnk", programs / f"{NAME}.lnk")
        for link in group.glob("*.lnk"):        # "Uninstall …", "… entfernen": "Installed apps" does that
            if OLD_NAME in link.name:
                link.unlink()
                done += 1
        try:
            group.rmdir()
        except OSError:
            pass
    done += _rename(desktop / f"{OLD_NAME}.lnk", desktop / f"{NAME}.lnk")
    return done


# -- "Installed apps" --------------------------------------------------------------------------
def new_title(title: str) -> str:
    return re.sub("^" + re.escape(OLD_TITLE), NAME, title)


class Windows:  # pragma: no cover - Windows only, see packaging/ci_all_users_update.ps1
    """The installed copy in ``folder``: where its name signs hang."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.all_users: Optional[bool] = None       # None: this folder was not made by the Setup
        import winreg
        from .self_update import UNINSTALL_KEY
        self.key_name = ROOT + "\\" + UNINSTALL_KEY
        for hive, everybody in ((winreg.HKEY_LOCAL_MACHINE, True), (winreg.HKEY_CURRENT_USER, False)):
            try:
                with self._open(hive) as key:
                    where = str(winreg.QueryValueEx(key, "InstallLocation")[0])
            except OSError:
                continue
            if os.path.normcase(os.path.normpath(where)) == os.path.normcase(os.path.normpath(str(folder))):
                self.hive, self.all_users = hive, everybody
                return

    def _open(self, hive: int, more: int = 0) -> Any:
        import winreg
        return winreg.OpenKey(hive, self.key_name, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY | more)

    def places(self) -> tuple[Path, Path]:
        programs, desktop = (known_folder(guid) for guid in FOLDERS[bool(self.all_users)])
        return programs, desktop

    def title(self) -> str:
        import winreg
        with self._open(self.hive) as key:
            return str(winreg.QueryValueEx(key, "DisplayName")[0])

    def set_title(self, title: str) -> None:
        import winreg
        with self._open(self.hive, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, "DisplayName", 0, winreg.REG_SZ, title)
            winreg.SetValueEx(key, GROUP_VALUE, 0, winreg.REG_SZ, NAME)


def known_folder(guid: str) -> Path:  # pragma: no cover - Windows only
    import ctypes
    raw = (ctypes.c_ubyte * 16)()
    ctypes.windll.ole32.CLSIDFromString(ctypes.c_wchar_p(guid), raw)    # type: ignore[attr-defined]
    text = ctypes.c_wchar_p()
    if ctypes.windll.shell32.SHGetKnownFolderPath(raw, 0, None, ctypes.byref(text)):  # type: ignore[attr-defined]
        raise OSError(f"Windows does not know the folder {guid}")
    try:
        return Path(str(text.value))
    finally:
        ctypes.windll.ole32.CoTaskMemFree(text)     # type: ignore[attr-defined]


def _copy(folder: Optional[Path], system: Optional[Callable[[Path], Any]]) -> Any:
    if folder is None or (sys.platform != "win32" and system is None):
        return None
    copy = (system or Windows)(folder)
    return None if copy.all_users is None else copy


def outdated(folder: Optional[Path], system: Optional[Callable[[Path], Any]] = None) -> Optional[bool]:
    """Do old names still hang somewhere? ``None``: no; ``True``: for all users (admin rights); ``False``: for this one."""
    try:
        copy = _copy(folder, system)
        if copy is not None and (new_title(copy.title()) != copy.title() or outdated_links(*copy.places())):
            return copy.all_users
    except OSError:
        pass
    return None


def tidy(folder: Optional[Path], system: Optional[Callable[[Path], Any]] = None) -> int:
    """New names for an installed copy; returns how many things changed. Never raises: an update must not fail over it."""
    done = 0
    try:
        copy = _copy(folder, system)
        if copy is None:
            return 0
        title = copy.title()
        if new_title(title) != title:
            copy.set_title(new_title(title))
            done += 1
        done += tidy_links(*copy.places())
    except OSError:
        pass
    return done
