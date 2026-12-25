"""Updates without window code: which file fits this copy, tidying up afterwards, handing games over."""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterable, Optional

from . import (__version__, autostart, config as cfg, handoff, safe_store, self_update, start_menu, update_auto,
               update_permission, updater)
from .debug_log import dlog_info, dlog_warn

EDITION = "python"
WAIT_FOR_OLD = 15.0


def swap_file(info: updater.ReleaseInfo) -> Optional[tuple[str, str]]:
    """Name and address of the ``…-Update.zip`` this copy can swap in by itself, else ``None``."""
    if sys.platform != "win32":
        return None
    copy = self_update.detect_copy()
    if not copy.can_swap or copy.exe is None:
        return None
    if copy.kind == self_update.KIND_ONEFILE and (self_update.data_next_to(cfg.DATA_DIR, copy.exe.parent)
                                                  or not self_update.folder_writable(copy.exe.parent)):
        return None     # a new program folder would not find its data, or could not be made
    return info.asset_for("Update")


def setup_file(info: updater.ReleaseInfo) -> Optional[tuple[str, str]]:
    """The Setup, for an installed copy that cannot swap its files."""
    return info.asset_for("Setup") if sys.platform == "win32" and updater.is_installed_copy() else None


def has_file(info: updater.ReleaseInfo) -> bool:
    """Is there something for this copy yet? (v4.1.4: a release is visible before its files are)"""
    if sys.platform == "win32":
        if self_update.detect_copy().can_swap:
            return info.asset_for("Update") is not None
        return any("-windows-" in name.lower() for name in info.assets)
    system = "macos" if sys.platform == "darwin" else "linux"
    return any(f"-{system}-" in name.lower() for name in info.assets)


def look(settings: object, seen: Optional[updater.Look] = None, sign_only: bool = False) -> updater.Look:
    """Ask GitHub. ``sign_only``: a frequent look, ``seen`` still holds as long as the newest number is known."""
    if sign_only and seen is not None:
        known = max([__version__, *(r.version for r in seen.releases if not r.unfinished)], key=updater.parse_version)
        number = updater.newest_number()
        if number and not updater.is_newer(number, known):
            return seen
    return updater.look(has_file, updater.options_from(settings)["update_unfinished"])


# -- before the change ------------------------------------------------------------------
def installs_alone(copy: Optional[self_update.CopyInfo] = None) -> bool:
    """Can this copy change to a new version without a question of Windows? Not on the window's thread."""
    copy = copy or self_update.detect_copy()
    return copy.can_swap and (not self_update.needs_elevation(copy) or update_permission.granted(copy))


def install(zip_path: Path, info: updater.ReleaseInfo, quietly: bool = False, exactly: bool = False) -> Path:
    """Put the new files in place. On failure nothing has changed. May ask Windows for admin rights.

    ``quietly``: an automatic update, a question of Windows would come out of nowhere.
    ``exactly``: this version and no other (v4.6.3). The task of update_permission always takes the newest.
    """
    copy = self_update.detect_copy()
    if not self_update.needs_elevation(copy):
        return self_update.install(zip_path, copy)
    if not exactly and update_permission.granted(copy):
        try:
            return update_permission.install(copy, info.version)
        except self_update.SelfUpdateError as exc:
            if quietly:
                raise
            dlog_warn("update", f"{exc}, asking Windows instead")
    elif quietly:
        raise self_update.SelfUpdateError("no permission to install by itself")
    dlog_info("update", f"{copy.folder} needs admin rights, asking Windows")
    return self_update.install_elevated(zip_path, copy, info.version, info.digests.get(zip_path.name, ""))


def restart_command(new_exe: Path) -> list[str]:
    copy = self_update.detect_copy()
    return self_update.restart_command(new_exe, os.getpid(),
                                       copy.exe if copy.kind == self_update.KIND_ONEFILE else None)


def baton_file() -> Path:
    return handoff.app_handoff_file(cfg.DATA_DIR, EDITION)


def save_baton(jobs: Iterable[handoff.HandoffJob], modes: Iterable[str], extra: Optional[dict] = None) -> None:
    """``extra``: how the window looked (see :func:`window_extra`)."""
    try:
        handoff.save_app_handoff(baton_file(), handoff.Handoff(
            edition=EDITION, old_pid=os.getpid(), created=time.time(), version_from=__version__,
            jobs=list(jobs), modes=list(modes), extra=extra or {}))
    except OSError as exc:
        dlog_warn("update", f"hand-over file not written: {exc}")


def icon_file() -> str:
    """The picture of the program as a .png, for the notifications of Windows."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2]))
    path = base / "assets" / "icon.png"
    return str(path) if path.is_file() else ""


def options(settings: object) -> dict:
    return updater.options_from(settings)


def window_extra(state: str, page: str, auto: bool, free: Optional[dict] = None,
                 stopped: Optional[dict] = None) -> dict:
    """``state``: tray | minimized | behind | front; the new version comes back the same way.

    ``free``: :func:`steam_idle.handoff.free_note` if packages are being added.
    ``stopped``: what rests after "Stop everything", see :meth:`steam_idle.stop_all.Hold.note`.
    """
    return {"auto": auto, "page": page, "window": state, **({"free": free} if free else {}),
            **({"stop_hold": stopped} if stopped else {})}


def set_mode(settings: cfg.Settings, mode: str) -> None:
    settings.update_mode = mode
    settings.update_auto_download = mode != update_auto.OFF


def start_setup(path: Path) -> None:
    dlog_info("update", f"starting installer {path}")
    if sys.platform == "win32":
        # /SIAUPDATE: the Setup waits for this window to go instead of asking.
        os.startfile(str(path), arguments="/SIAUPDATE")  # type: ignore[attr-defined,call-arg]
    else:
        subprocess.Popen([str(path)])


# -- after the change --------------------------------------------------------------------
def wait_for_old_version(argv: list[str], timeout: float = WAIT_FOR_OLD) -> None:
    """Let the old window close completely first (ports, icon next to the clock)."""
    old_pid, _replaced = self_update.parse_after_update(argv)
    deadline = time.monotonic() + timeout
    while old_pid and time.monotonic() < deadline and handoff.pid_alive(old_pid):
        time.sleep(0.2)


def after_update(argv: list[str], settings: cfg.Settings) -> tuple[bool, Optional[handoff.Handoff]]:
    """First steps of every start: tidy up; was this an update, and what did the old version leave running?"""
    copy = self_update.detect_copy()
    if copy.kind == self_update.KIND_FOLDER and copy.folder is not None:
        removed = self_update.sweep_leftovers(copy.folder)
        if removed:
            dlog_info("update", f"removed {removed} file(s) of the previous version")
    old_pid, replaced = self_update.parse_after_update(argv)
    if old_pid is None:
        return False, None
    replaced = self_update.old_onefile_beside(replaced, sys.executable) if replaced is not None else None
    if replaced is not None:
        _remember_old_portable(replaced)
        if settings.autostart and autostart.is_enabled():
            try:
                autostart.set_enabled(True)     # the sign-in entry now points at the program folder
            except OSError as exc:
                dlog_warn("update", f"could not move the autostart entry: {exc}")
    return True, handoff.load_app_handoff(handoff.app_handoff_file(cfg.DATA_DIR, EDITION), EDITION)


def tidy_names() -> None:
    """Old names in the Start menu, on the desktop and in "Installed apps" (v5.0.8). Not on the window's thread."""
    copy = self_update.detect_copy()
    if copy.kind != self_update.KIND_FOLDER or (everybody := start_menu.outdated(copy.folder)) is None:
        return
    try:
        done = update_permission.tidy_names(copy) if everybody else start_menu.tidy(copy.folder)
        dlog_info("update", "old shortcut names changed" if done else "old shortcut names stay until the next update")
    except (self_update.SelfUpdateError, OSError) as exc:
        dlog_warn("update", f"old shortcut names not changed: {exc}")


def _leftover_file() -> Path:
    return cfg.DATA_DIR / self_update.LEFTOVER_FILE_NAME


def _remember_old_portable(path: Path) -> None:
    paths = set(safe_store.read_json(_leftover_file(), default=[], expect=list) or [])
    paths.add(str(path))
    try:
        safe_store.atomic_write_json(_leftover_file(), sorted(paths), keep_backup=False)
    except Exception as exc:  # noqa: BLE001 - only the tidying up is lost
        dlog_warn("update", f"could not remember {path}: {exc}")


def sweep_old_portables() -> bool:
    """Delete the old Portable .exe. True: a game of the old version still uses one, try again later."""
    file, left = _leftover_file(), []
    for raw in safe_store.read_json(file, default=None, expect=list) or []:
        path = self_update.old_onefile_beside(str(raw), sys.executable)
        if path is None or not path.exists():
            continue
        try:
            path.unlink()
            dlog_info("update", f"deleted the old Portable {path}")
        except OSError:
            left.append(str(path))
    try:
        if left:
            safe_store.atomic_write_json(file, sorted(left), keep_backup=False)
        else:
            os.unlink(safe_store.inside(cfg.DATA_DIR, file.name))
    except Exception:  # noqa: BLE001
        pass
    return bool(left)
