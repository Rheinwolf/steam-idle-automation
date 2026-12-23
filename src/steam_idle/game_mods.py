"""Mods that live in their own GitHub repository (v4.0.0).

Every mod is developed, versioned and released on its own; this app only connects them. A game in
``game_cheats.json`` lists its mods under ``mods``:

* ``repo``/``asset``: where the newest release is and which of its files is the setup (``*`` = version),
* ``install``/``uninstall``: arguments for a run without a window (``{game}`` = the game folder),
* ``folder_of``: the file that marks the game folder (it can be a subfolder of the Steam folder),
* ``file``/``version``: the installed mod file and how to read its version.

Only repositories of :data:`OWNER` are accepted, the file must come from GitHub over HTTPS and match the
SHA-256 checksum GitHub reports, otherwise nothing is started. Own game files (``cheats_own_file``) cannot
add mods, because a mod is a program.
"""
from __future__ import annotations

import fnmatch
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

from . import __version__, updater

OWNER = "rheinwolf"
_REPO_RE = re.compile(r"^[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}$")
MAX_DEPTH = 3
TIMEOUT = 180


class ModError(Exception):
    """``code`` is ``windows`` / ``no_game`` / ``download`` / ``setup``."""

    def __init__(self, code: str, detail: str = ""):
        super().__init__(detail or code)
        self.code, self.detail = code, detail


@dataclass
class ModRelease:
    version: str
    name: str
    url: str
    sha256: str
    page: str


def check_mod(mod: dict) -> str:
    """``""`` when an entry is usable, else what is wrong with it."""
    try:
        repo = mod["repo"]
        if not _REPO_RE.match(repo) or repo.split("/")[0].lower() != OWNER:
            return "repo"
        if not mod["name"] or not mod["asset"].endswith(".exe"):
            return "name/asset"
        if not all("{game}" in mod[k] for k in ("install", "uninstall")):
            return "arguments"
        for path in (mod["file"], mod["folder_of"]):
            if ".." in path or path.startswith(("/", "\\")) or ":" in path:
                return "path"
        re.compile(mod["version"])
    except (KeyError, TypeError, AttributeError, re.error) as exc:
        return f"missing {exc}"
    return ""


def page_url(mod: dict) -> str:
    return f"https://github.com/{mod['repo']}"


def game_folder(mod: dict, install_dir: Optional[Path]) -> Optional[Path]:
    """The folder with ``folder_of``: the Steam folder itself or a few levels below it."""
    if install_dir is None:
        return None
    level = [Path(install_dir)]
    for _ in range(MAX_DEPTH):
        below: list[Path] = []
        for folder in level:
            try:
                if (folder / mod["folder_of"]).is_file():
                    return folder
                below += sorted(p for p in folder.iterdir() if p.is_dir() and not p.is_symlink())
            except OSError:
                continue
        level = below[:200]
    return None


def installed_version(mod: dict, folder: Optional[Path]) -> str:
    """Version of the installed mod, ``"?"`` when it cannot be read, ``""`` when it is not there."""
    if folder is None:
        return ""
    path = Path(folder) / mod["file"]
    try:
        with open(path, "rb") as fh:
            head = fh.read(256 * 1024).decode("utf-8", "replace")
    except OSError:
        return ""
    m = re.search(mod["version"], head)
    return m.group(1) if m else "?"


def parse_release(mod: dict, data: dict) -> ModRelease:
    """The setup file of a release (raises ValueError when it has none or no checksum)."""
    info = updater.parse_release(data)
    for name, url in info.assets.items():
        if fnmatch.fnmatchcase(name.lower(), mod["asset"].lower()):
            digest = info.digests.get(name, "")
            if not digest:
                raise ValueError("no checksum")
            return ModRelease(info.version, name, url, digest, str(data.get("html_url") or page_url(mod)))
    raise ValueError("no setup file in the newest release")


def fetch_latest(mod: dict, timeout: float = 10.0,
                 opener: Callable[..., object] = urllib.request.urlopen) -> ModRelease:
    """The newest release of a mod (raises OSError/ValueError)."""
    problem = check_mod(mod)
    if problem:
        raise ValueError(problem)
    req = urllib.request.Request(f"https://api.github.com/repos/{mod['repo']}/releases/latest", headers={
        "Accept": "application/vnd.github+json", "User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    with opener(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
        data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("unexpected answer from GitHub")
    return parse_release(mod, data)


def latest(mod: dict, settings: object = None, fetch: Callable[[dict], ModRelease] = fetch_latest) -> ModRelease:
    """v4.5.7: :func:`fetch_latest`, but GitHub is only asked again when the kept answer is too old.

    For the display. An installation asks GitHub itself, so that name and checksum are the ones of this moment.
    """
    from . import kept
    known = kept.load_mod(mod["id"], ModRelease, kept.hours_for(settings, kept.MODS, kept.MODS_HOURS))
    if known is None:
        known = fetch(mod)
        kept.save_mod(mod["id"], known)
    return known


def has_update(installed: str, latest: str) -> bool:
    return bool(installed) and updater.is_newer(latest, installed)


def run_setup(mod: dict, release: ModRelease, folder: Optional[Path], *, remove: bool = False,
              opener: Callable[..., object] = urllib.request.urlopen,
              runner: Callable[..., "subprocess.CompletedProcess"] = subprocess.run,
              platform: str = sys.platform) -> str:
    """Download the mod's own setup, check it and run it without a window -> the version now installed."""
    problem = check_mod(mod)
    if problem:
        raise ModError("setup", problem)
    if platform != "win32":
        raise ModError("windows")
    if folder is None or not (Path(folder) / mod["folder_of"]).is_file():
        raise ModError("no_game")
    try:
        exe = updater.download(release.url, release.name, sha256=release.sha256, opener=opener)
    except (OSError, ValueError) as exc:
        raise ModError("download", str(exc)) from exc
    try:
        args = [a.replace("{game}", str(folder)) for a in mod["uninstall" if remove else "install"]]
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        try:
            done = runner([str(exe), *args], cwd=str(exe.parent), stdin=subprocess.DEVNULL, capture_output=True,
                          timeout=TIMEOUT, creationflags=flags)
        except (OSError, subprocess.SubprocessError) as exc:
            raise ModError("setup", str(exc)) from exc
        if done.returncode != 0:
            text = (done.stdout or b"") + (done.stderr or b"")
            lines = [x.strip() for x in text.decode("utf-8", "replace").splitlines() if x.strip()]
            raise ModError("setup", lines[-1] if lines else f"exit code {done.returncode}")
    finally:
        shutil.rmtree(exe.parent, ignore_errors=True)
    now = installed_version(mod, folder)
    if remove == bool(now):                    # the setup said yes, the game folder says no
        raise ModError("setup", mod["file"])
    return now
