"""Go back to an older version (v2.2.0), from the change log window.

Swapping the files is the same as for an update (:mod:`self_update`). What is different is everything
around it, because an old program does not know what came after it:

* its automatic updates would pull it up again at once, so they are switched off (:func:`hold`),
* it may drop settings it does not know (all before v1.0.2 do), so they are noted first and the gaps are
  filled when this version or a newer one starts again (:func:`come_back`),
* it may stumble over newer files, so a copy of the data folder is kept (:func:`backup`),
* the person reads all that in a warning that cannot be clicked away for :data:`WAIT_SECONDS` seconds.

Analogy: moving back into the old flat. The furniture bought since may not fit through the door, so it
goes into storage with a list, and the list is still there when you move out again.

No window code.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import __version__, config as cfg, folder_move, safe_store, updater
from .debug_log import dlog_info, dlog_warn

WAIT_SECONDS = 10               # on purpose no setting: nobody should skip the warning
SECRETS_SINCE = "1.3.6"         # older versions cannot open the encrypted API key and Steam login
RELEASE_URL = f"https://api.github.com/repos/{updater.REPO}/releases/tags/v{{version}}"
COUNT = 2           # all versions were numbered again after v5.5.2: 2 = the count of today
NOTE_FILE = "version_back_python.json"
BACKUPS = "version_backups"     # also in folder_move._DATA_DIRS
STAY, QUIET, KEEP = "stay", "quiet", "keep"
SWITCHES = ("update_mode", "update_auto_download", "check_updates")

_BACKUP_RE = re.compile(r"v\d+\.\d+\.\d+-\d{8}-\d{6}(?:-\d+)?")
# a whole browser profile (the login itself is in config.json); fonts and languages: big, untouched by an update, loaded again
_SKIP_DIRS = ("steam_login_profile", "own_fonts", "languages", BACKUPS)
_SKIP_FILES = re.compile(r"(?:update_handoff|update_leftovers|version_back)_\w+\.json.*|resume\.json.*", re.IGNORECASE)


class VersionMissing(Exception):
    """This version is in the change log, but there is no release of it on GitHub."""


# -- which versions, which warnings ----------------------------------------------------------
def possible(version: str, installed: str = __version__, unfinished: Iterable[str] = ()) -> bool:
    """Older than the installed one and completely built."""
    return updater.is_newer(installed, version) and version not in unfinished \
        and updater.parse_version(version) != (0, 0, 0)


def warnings(version: str, swap: bool) -> list[str]:
    """Text keys of what the person has to know, the most important first."""
    return ["vb_warn_data", *(["vb_warn_secrets"] if updater.is_newer(SECRETS_SINCE, version) else []),
            "vb_warn_swap" if swap else "vb_warn_page"]


def find(version: str, timeout: float = 15.0,
         opener: Callable[..., object] = urllib.request.urlopen) -> updater.ReleaseInfo:
    """The release of exactly this version, with its files."""
    number = ".".join(str(n) for n in updater.parse_version(version))
    req = urllib.request.Request(RELEASE_URL.format(version=number), headers={
        "Accept": "application/vnd.github+json", "User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    try:
        with opener(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise VersionMissing(number) from exc
        raise
    info = updater.parse_release(data) if isinstance(data, dict) else None
    if info is None or info.version != number:
        raise ValueError("unexpected answer from GitHub")
    return info


# -- the copy of the data folder -------------------------------------------------------------
def _inside(folder: Path, name: str) -> Path:
    """``folder/name`` as a real path, refused when it would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise OSError(f"leads out of the folder: {name!r}")
    return Path(full)


def backup(data_dir: Path, version: str = __version__, keep: int = 5, now: Optional[float] = None) -> Path:
    """Copy settings and lists to ``version_backups``; no caches, they are loaded again. Raises ``OSError``."""
    shelf = _inside(data_dir, BACKUPS)
    name = f"v{version}-" + time.strftime("%Y%m%d-%H%M%S", time.localtime(now))
    target, n = _inside(shelf, name), 1
    while target.exists():
        n += 1
        target = _inside(shelf, f"{name}-{n}")
    try:
        target.mkdir(parents=True)
        for rel in folder_move.files_of(folder_move.DATA, Path(data_dir)):
            if not {*_SKIP_DIRS}.isdisjoint(Path(rel).parts) or _SKIP_FILES.fullmatch(rel):
                continue
            goal = _inside(target, rel)
            goal.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(_inside(data_dir, rel), goal)
    except OSError:
        shutil.rmtree(target, ignore_errors=True)       # half a copy is worse than none
        raise
    _prune(shelf, keep, target)
    dlog_info("update", f"copy of settings and lists: {target}")
    return target


def _prune(shelf: Path, keep: int, newest: Path) -> None:
    """Only folders with a name of ours, oldest first, never the one just made."""
    try:
        found = [p for p in shelf.iterdir() if _BACKUP_RE.fullmatch(p.name) and p.is_dir() and not p.is_symlink()]
    except OSError:
        return
    found = sorted((p for p in found if p != newest), key=lambda p: p.name.split("-", 1)[1], reverse=True)
    for path in found[max(0, keep - 1):]:
        shutil.rmtree(path, ignore_errors=True)


# -- the note for the way up -----------------------------------------------------------------
def held(settings: Mapping[str, Any], choice: str) -> dict[str, Any]:
    """The update switches for the old version. Those before v1.7.7 only know ``update_auto_download``."""
    if choice == KEEP:
        return {}
    tell = settings.get("check_updates", True) is not False or settings.get("update_mode") != "off"
    return {"update_mode": "off", "update_auto_download": False, "check_updates": choice == STAY and tell}


def make_note(config: Mapping[str, Any], to: str, choice: str, installed: str = __version__,
              old: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """``old``: the note of an earlier step down. It knows more settings than the config of today."""
    settings = dict(config)
    top = installed
    if old and isinstance(old.get("settings"), dict) and updater.is_newer(str(old.get("from")), installed):
        top = str(old["from"])
        settings = {**old["settings"], **{k: v for k, v in config.items() if k not in SWITCHES}}
    return {"from": top, "held": held(config, choice), "settings": settings, "to": to}


def filled(config: Mapping[str, Any], note: Mapping[str, Any]) -> dict[str, Any]:
    """The config of today plus what the old version dropped. What it knew stays as it is now."""
    before = note.get("settings")
    before = before if isinstance(before, dict) else {}
    out = {**before, **config}
    switched = note.get("held")
    if isinstance(switched, dict) and switched and all(config.get(k, v) == v for k, v in switched.items()):
        for key in SWITCHES:            # nobody touched them meanwhile: as they were before
            if key in before:
                out[key] = before[key]
            else:
                out.pop(key, None)
    return out


def old_count(note: Mapping[str, Any]) -> bool:
    """v3.2.7: written before all versions were numbered again (v5.4.0 became v3.0.2), so its number says nothing today."""
    return note.get("count") != COUNT and updater.parse_version(str(note.get("from") or "")) >= (4, 0, 0)


def due(note: Mapping[str, Any], installed: str = __version__) -> bool:
    return old_count(note) or not updater.is_newer(str(note.get("from") or ""), installed)


def hold(settings: object, to: str, choice: str, save: Callable[[Any], None], data_dir: Optional[Path] = None) -> None:
    """Last step before the old version starts: note everything, then switch its updates off."""
    folder = Path(data_dir or cfg.DATA_DIR)
    save(settings)
    config = safe_store.read_json(folder / "config.json", default={}, expect=dict) or {}
    old = safe_store.read_json(folder / NOTE_FILE, default=None, expect=dict)
    if old and old_count(old):
        old = None                      # come_back() has already put its settings back
    note = {**make_note(config, to, choice, old=old), "count": COUNT}
    safe_store.atomic_write_json(folder / NOTE_FILE, note, keep_backup=False)
    for key, value in note["held"].items():
        setattr(settings, key, value)
    save(settings)


def come_back(data_dir: Optional[Path] = None, installed: str = __version__) -> bool:
    """Before the settings are read at every start. True: gaps an older version left were filled."""
    folder = Path(data_dir or cfg.DATA_DIR)
    try:
        file = _inside(folder, NOTE_FILE)
        if not file.is_file():
            return False
        note = safe_store.read_json(file, default=None, expect=dict)
        if note is not None:
            if not due(note, installed):
                return False
            path = folder / "config.json"
            config = safe_store.read_json(path, default=None, expect=dict)
            if config is not None:
                safe_store.atomic_write_json(path, filled(config, note))
                dlog_info("update", f"back from v{note.get('to')}: settings it did not know are there again")
        os.unlink(file)
        return note is not None
    except Exception as exc:  # noqa: BLE001 - the program must start; it tries again next time
        dlog_warn("update", f"settings from before going back not restored: {exc}")
        return False


# -- the whole way, off the window's thread ---------------------------------------------------
class BackupFailed(Exception):
    """No copy, so nothing else was touched either."""


def told(settings: object, version: str, swap: bool, t: Callable[..., str], data_dir: Optional[Path] = None) -> list[str]:
    """What the warning says, line by line."""
    opts = updater.options_from(settings)
    lines = [t(key) for key in warnings(version, swap)]
    if opts["update_back_backup"]:
        lines.append(t("vb_backup", folder=str(Path(data_dir or cfg.DATA_DIR) / BACKUPS)))
    if swap:
        lines.append(f"{t('update_back_updates')}: {t('update_back_updates_' + opts['update_back_updates'])}")
    return lines


def save_first(settings: object, data_dir: Optional[Path] = None) -> None:
    """The copy, if it is wanted. Raises :class:`BackupFailed`."""
    opts = updater.options_from(settings)
    if opts["update_back_backup"]:
        try:
            backup(Path(data_dir or cfg.DATA_DIR), keep=opts["update_back_keep"])
        except OSError as exc:
            raise BackupFailed(str(exc)) from exc


def carry_out(settings: object, info: updater.ReleaseInfo, file: tuple[str, str],
              progress: Optional[Callable[[int, int], None]] = None) -> Path:
    """Copy, load, swap. Returns the program to start; on any exception the program files are as before."""
    from . import update_tools      # it knows this copy; imported late, the rules above do not need it
    save_first(settings)
    name, url = file
    dlog_info("update", f"going back to v{info.version}: {name}")
    path = updater.download(url, name, progress, sha256=info.digests.get(name, ""))
    return update_tools.install(path, info, exactly=True)
