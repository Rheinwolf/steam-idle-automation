"""Update check for the Python/Tkinter edition.

Both editions (Python/Tkinter and Flutter/Dart) ship in the same GitHub
release but update independently: each one only looks at its own files and
its own section of the release notes.

Release notes are written with one ``## `` heading per edition, e.g.
``## 🐍 Python/Tkinter`` and ``## 🎯 Flutter/Dart``; :func:`edition_notes`
returns the part that belongs to this edition.
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

from . import __version__

REPO = "Rheinwolf/steam-idle-automation"
LATEST_URL = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES_URL = f"https://github.com/{REPO}/releases/latest"

EDITION = "Python/Tkinter"
EDITION_TAG = "Python-Tkinter"  # part of every file name of this edition
NOTES_MARKER = "python"         # word that identifies this edition's notes heading

_VERSION_RE = re.compile(r"(\d+)\.(\d+)(?:\.(\d+))?")


def parse_version(text: str) -> tuple[int, int, int]:
    """``"v2.8.0"`` → ``(2, 8, 0)``; unknown text → ``(0, 0, 0)``."""
    m = _VERSION_RE.search(text or "")
    if not m:
        return (0, 0, 0)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0))


def is_newer(latest: str, current: str = __version__) -> bool:
    return parse_version(latest) > parse_version(current)


@dataclass
class ReleaseInfo:
    version: str
    page_url: str
    notes: str = ""
    assets: dict[str, str] = field(default_factory=dict)  # file name → download URL

    def asset_for(self, kind: str) -> Optional[tuple[str, str]]:
        """Returns ``(name, url)`` of this edition's file, ``kind`` = ``"Setup"`` or ``"Portable"``."""
        for name, url in self.assets.items():
            if EDITION_TAG.lower() in name.lower() and f"-{kind}".lower() in name.lower():
                if kind == "Setup" and not name.lower().endswith(".exe"):
                    continue
                return name, url
        return None


def edition_notes(body: str, marker: str = NOTES_MARKER) -> str:
    """Cuts this edition's section out of the release notes.

    Looks for a ``## …`` heading that contains ``marker`` and returns the text
    up to the next ``## `` heading. Without such a heading the whole body is
    returned, so older releases still show something useful.
    """
    lines = (body or "").splitlines()
    out: list[str] = []
    inside = False
    found = False
    for line in lines:
        if line.startswith("## "):
            if inside:
                break
            if marker.lower() in line.lower():
                inside = found = True
                continue
        elif inside:
            out.append(line)
    if not found:
        return (body or "").strip()
    return "\n".join(out).strip()


def plain_text(markdown: str) -> str:
    """Release notes without Markdown marks, for a plain text box."""
    lines = []
    for line in (markdown or "").splitlines():
        line = re.sub(r"\*\*|__|`", "", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        line = re.sub(r"^(\s*)[-*] ", r"\1• ", line)
        line = re.sub(r"^#+\s*", "", line)
        lines.append(line)
    return "\n".join(lines).strip()


def parse_release(data: dict) -> ReleaseInfo:
    tag = str(data.get("tag_name") or "")
    assets = {
        str(a.get("name")): str(a.get("browser_download_url"))
        for a in data.get("assets") or []
        if a.get("name") and a.get("browser_download_url")
    }
    version = ".".join(str(n) for n in parse_version(tag))
    return ReleaseInfo(
        version=version,
        page_url=str(data.get("html_url") or RELEASES_URL),
        notes=edition_notes(str(data.get("body") or "")),
        assets=assets,
    )


def fetch_latest(timeout: float = 10.0,
                 opener: Callable[..., object] = urllib.request.urlopen) -> ReleaseInfo:
    """Asks GitHub for the newest release (raises ``OSError``/``ValueError`` on failure)."""
    req = urllib.request.Request(LATEST_URL, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": f"SteamIdleAutomation-Python/{__version__}",
    })
    with opener(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
        data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("unexpected answer from GitHub")
    return parse_release(data)


def check_for_update(current: str = __version__, **kwargs) -> Optional[ReleaseInfo]:
    """Returns the newer release, or ``None`` when this edition is up to date."""
    info = fetch_latest(**kwargs)
    return info if is_newer(info.version, current) else None


def is_installed_copy(executable_dir: Optional[Path] = None) -> bool:
    """True for a copy installed with the Setup (Windows), False for Portable or source."""
    if not getattr(sys, "frozen", False) and executable_dir is None:
        return False
    exe_dir = executable_dir or Path(sys.executable).resolve().parent
    return (exe_dir / "installed.flag").is_file()


def download(url: str, name: str, progress: Optional[Callable[[int, int], None]] = None,
             timeout: float = 30.0) -> Path:
    """Downloads ``url`` into the temp folder and returns the file path."""
    target = Path(tempfile.gettempdir()) / name
    req = urllib.request.Request(url, headers={"User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        tmp = target.with_suffix(target.suffix + ".part")
        with open(tmp, "wb") as fh:
            while True:
                chunk = resp.read(256 * 1024)
                if not chunk:
                    break
                fh.write(chunk)
                done += len(chunk)
                if progress:
                    progress(done, total)
    os.replace(tmp, target)
    return target
