"""Update check for the Python/Tkinter edition.

Both editions (Python/Tkinter and Flutter/Dart) ship in the same GitHub
release but update independently: each one only looks at its own files and
its own section of the release notes.

Release notes are written with one ``## `` heading per edition, e.g.
``## 🐍 Python/Tkinter`` and ``## 🎯 Flutter/Dart``; :func:`edition_notes`
returns the part that belongs to this edition. Changes that concern both
programs stand once under ``## ✨ What's new in both programs``;
:func:`release_notes` puts that section in front (v3.9.3).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import sys
import tempfile
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional
from urllib.parse import urlsplit

from . import __version__

REPO = "Rheinwolf/steam-idle-automation"
LATEST_URL = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES_URL = f"https://github.com/{REPO}/releases/latest"

EDITION = "Python/Tkinter"
EDITION_TAG = "Python-Tkinter"  # part of every file name of this edition
NOTES_MARKER = "python"         # word that identifies this edition's notes heading
SHARED_MARKER = "in both programs"  # heading of the changes both programs share (since v3.6.4)

# Bounded numbers: a file or answer with an endless run of digits must neither take long nor break int().
_VERSION_RE = re.compile(r"(?<!\d)(\d{1,9})\.(\d{1,9})(?:\.(\d{1,9}))?")

# Downloads only come from GitHub over HTTPS (release files redirect to these hosts).
TRUSTED_HOSTS = ("github.com", "objects.githubusercontent.com", "release-assets.githubusercontent.com")
_SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,150}$")
_DIGEST_RE = re.compile(r"^sha256:([0-9a-f]{64})$")


class UpdateVerifyError(ValueError):
    """The download is not from GitHub, has an unsafe name or a wrong checksum."""


def is_trusted_url(url: str) -> bool:
    """True for an ``https://`` address on GitHub (or its release download hosts)."""
    try:
        parts = urlsplit(url or "")
    except ValueError:
        return False
    host = (parts.hostname or "").lower()
    return parts.scheme == "https" and host in TRUSTED_HOSTS


def safe_file_name(name: str) -> str:
    """A release file name that cannot leave the download folder (no ``..``, no slashes)."""
    base = (name or "").replace("\\", "/").rsplit("/", 1)[-1]
    if not _SAFE_NAME_RE.match(base) or ".." in base:
        raise UpdateVerifyError(f"unsafe file name: {name!r}")
    return base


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
    digests: dict[str, str] = field(default_factory=dict)  # file name → SHA-256 (hex) from GitHub

    def asset_for(self, kind: str, arm64: Optional[bool] = None) -> Optional[tuple[str, str]]:
        """Returns ``(name, url)`` of this edition's file, ``kind`` = ``"Setup"``, ``"Portable"`` or ``"Update"``.

        ``"Update"`` is the program folder as a zip (``…-windows-x64-Update.zip``)
        that the built-in updater swaps in without a Setup (v3.6.8).

        The native Windows ARM64 build (``…-windows-arm64-…``) only updates to
        ARM64 files, every other build never picks them (v3.6.1). Since v3.6.7
        ``"Setup"`` is the one ``…-Windows-Setup.exe`` (both programs, both
        architectures); the program's own Setup is only used without it.
        """
        want_arm = is_windows_arm64_build() if arm64 is None else arm64
        if kind == "Setup":
            # v3.6.7: ONE Windows Setup for both programs and both architectures
            # (it picks x64/ARM64 itself and pre-selects the installed programs).
            for name, url in self.assets.items():
                if name.lower().endswith("-windows-setup.exe"):
                    return name, url
        for name, url in self.assets.items():
            low = name.lower()
            if EDITION_TAG.lower() in low and f"-{kind}".lower() in low:
                if kind == "Setup" and not low.endswith(".exe"):
                    continue
                if kind == "Update" and not low.endswith(".zip"):
                    continue
                if ("-windows-arm64-" in low) != want_arm:
                    continue
                return name, url
        return None


def is_windows_arm64_build() -> bool:
    """True when this program itself runs as native Windows ARM64 code.

    An x64 build in Windows' emulation on an ARM laptop reports ``AMD64`` here.
    """
    if sys.platform != "win32":
        return False
    import platform
    return platform.machine().strip().lower() in ("arm64", "aarch64")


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


def _section(body: str, marker: str) -> tuple[str, str]:
    """``(heading, text)`` of the first ``## `` section whose heading contains ``marker``."""
    heading, out = "", []
    for line in (body or "").splitlines():
        if line.startswith("## "):
            if heading:
                break
            if marker.lower() in line.lower():
                heading = line
        elif heading:
            out.append(line)
    return heading, "\n".join(out).strip()


def release_notes(body: str, marker: str = NOTES_MARKER) -> str:
    """What the update window shows: the shared changes first, then this edition's own.

    v3.9.3: since v3.6.4 shared changes are written only once, in their own
    section. The window still cut out this edition's section alone and so
    mostly said "No individual changes". The download hint ("Single files …")
    is no news and is left out.
    """
    shared_head, shared = _section(body, SHARED_MARKER)
    own_head, own = _section(body, marker)
    own = "\n".join(l for l in own.splitlines() if not l.startswith("**Single files**")).strip()
    if not shared:
        return own if own_head else edition_notes(body, marker)
    parts = [f"{shared_head}\n\n{shared}"]
    if own:
        parts.append(f"{own_head}\n\n{own}")
    return "\n\n".join(parts)


def plain_text(markdown: str) -> str:
    """Release notes without Markdown marks, for a plain text box."""
    lines = []
    for line in (markdown or "").splitlines():
        line = re.sub(r"\*\*|__|`", "", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        line = re.sub(r"^(\s*)[-*] ", r"\1• ", line)
        line = re.sub(r"^#+\s*", "", line)
        lines.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def parse_release(data: dict) -> ReleaseInfo:
    tag = str(data.get("tag_name") or "")
    assets = {
        str(a.get("name")): str(a.get("browser_download_url"))
        for a in data.get("assets") or []
        if a.get("name") and a.get("browser_download_url")
    }
    digests: dict[str, str] = {}
    for a in data.get("assets") or []:
        m = _DIGEST_RE.match(str(a.get("digest") or "").strip().lower())
        if a.get("name") and m:
            digests[str(a.get("name"))] = m.group(1)
    version = ".".join(str(n) for n in parse_version(tag))
    return ReleaseInfo(
        version=version,
        page_url=str(data.get("html_url") or RELEASES_URL),
        notes=release_notes(str(data.get("body") or "")),
        assets=assets,
        digests=digests,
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
             timeout: float = 30.0, sha256: str = "",
             opener: Callable[..., object] = urllib.request.urlopen) -> Path:
    """Downloads ``url`` into a new private temp folder and returns the file path.

    Security (v3.2.8): only HTTPS addresses on GitHub are fetched, the file name
    cannot point outside the folder, the folder is fresh (nothing can be planted
    there beforehand) and, when GitHub reports a SHA-256 checksum for the file,
    the download must match it or it is deleted and :class:`UpdateVerifyError`
    is raised. The file is started afterwards, so this is what stands between a
    tampered download and a program that runs with admin rights.
    """
    if not is_trusted_url(url):
        raise UpdateVerifyError(f"refusing to download from {url!r}")
    base = safe_file_name(name)
    expected = (sha256 or "").strip().lower()
    if expected and not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise UpdateVerifyError("invalid checksum")
    folder = Path(tempfile.mkdtemp(prefix="sia-update-"))
    target = folder / base
    tmp = folder / (base + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    digest = hashlib.sha256()
    with opener(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
        final_url = getattr(resp, "geturl", lambda: url)()
        if not is_trusted_url(final_url):
            raise UpdateVerifyError(f"download was redirected to {final_url!r}")
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        with open(tmp, "wb") as fh:
            while True:
                chunk = resp.read(256 * 1024)
                if not chunk:
                    break
                fh.write(chunk)
                digest.update(chunk)
                done += len(chunk)
                if progress:
                    progress(done, total)
    if expected and not hmac.compare_digest(digest.hexdigest(), expected):
        try:
            tmp.unlink()
        except OSError:
            pass
        raise UpdateVerifyError("checksum mismatch: the download is damaged or was changed")
    os.replace(tmp, target)
    return target
