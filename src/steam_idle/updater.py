"""Update check of the PC program.

Until v4.7.0 a second program for the PC (Flutter/Dart) was in the same GitHub release. This one only
looks at its own files (``Python-Tkinter`` in the name) and its own section of the release notes.

Release notes have one ``## `` heading per program, ``## 🖥️ Desktop app <!-- python -->`` is ours; :func:`edition_notes`
returns that part. What concerns everybody stands once under ``## ✨ Desktop app + phone app <!-- in both programs -->``.
The comments carry the words that this and every older version looks for (up to v4.7.8 they were the visible heading);
:func:`release_notes` puts the shared section in front (v3.9.3) and drops the comments.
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
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Optional
from urllib.parse import urlsplit

from . import __version__

REPO = "Rheinwolf/steam-idle-automation"
RELEASES_API_URL = f"https://api.github.com/repos/{REPO}/releases?per_page=20"
RELEASES_URL = f"https://github.com/{REPO}/releases/latest"

EDITION_TAG = "Python-Tkinter"  # part of every file name of this edition
NOTES_MARKER = "python"         # word in the heading of our section of the notes
SHARED_MARKER = "in both programs"  # in the heading of the changes everybody gets (since v3.6.4)

# Bounded numbers: a file or answer with an endless run of digits must neither take long nor break int().
_VERSION_RE = re.compile(r"(?<!\d)(\d{1,9})\.(\d{1,9})(?:\.(\d{1,9}))?")

# Downloads only come from GitHub over HTTPS (release files redirect to these hosts).
TRUSTED_HOSTS = ("github.com", "objects.githubusercontent.com", "release-assets.githubusercontent.com")
_SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,150}$")
_COMMENT_RE = re.compile(r"<!--.*?-->")
_DIGEST_RE = re.compile(r"^sha256:([0-9a-f]{64})$")

# v4.1.4: what to do while the files of the newest version are still being built
PREVIOUS, WAIT, EARLY = "previous", "wait", "early"
UNFINISHED = (PREVIOUS, WAIT, EARLY)
BUILD_HOURS = 6                 # a version without its files after this time is broken, not "being built"
OPTIONS = {
    "update_unfinished": PREVIOUS,      # take the newest finished one | wait | take it as soon as our file is there
    "update_check_start": True,         # look right after the start
    "update_check_plan": "every",       # v4.2.0 (update_watch): every ... | push = when told (update_push)
    "update_check_every": 6,
    "update_check_unit": "hours",       # minutes | hours | days | weeks | months
    "update_push_rest_hours": 24,       # v4.2.8, push: look this often anyway
    "update_push_spread_seconds": 30,   # push: up to this long after the message, so not everybody comes at once
    "update_pending_minutes": 15,       # ... and this often while a new version is being built
    "update_log_language": "",          # change log: "" = language of the program
    "update_log_others": False,         # change log: also the phone app (and the second PC program, up to v4.7.0)
    "update_log_tests": False,          # change log: also the lines about new tests
    # v4.2.0 (update_auto): off | load and tell | install by itself, and when that is welcome
    "update_mode": "load",
    "update_install_when": "unused",    # unused = our windows were not in front | away | no_games | start | now
    "update_quiet_minutes": 5,          # ... for this long
    "update_hours_on": False,           # only between these hours of the day
    "update_hours_from": 2,
    "update_hours_to": 7,
    "update_countdown_seconds": 30,     # notice with "Now" and "Later" before it starts, 0 = without
    "update_later_hours": 4,            # what "Later" means
    "update_min_age_hours": 0,          # let others try a new version first
    "update_min_gap_hours": 0,          # at least this long between two automatic updates
    "update_tell_after": True,          # say afterwards what was installed
    # v4.6.3 (version_back): going back to an older version
    "update_back_updates": "stay",      # afterwards: stay = off, but still told | quiet = off | keep = as they are
    "update_back_backup": True,         # copy settings and lists first
    "update_back_keep": 5,              # so many copies
}
CHOICES = {
    "update_unfinished": UNFINISHED,
    "update_mode": ("off", "load", "auto"),
    "update_check_plan": ("every", "push"),
    "update_check_unit": ("minutes", "hours", "days", "weeks", "months"),
    "update_install_when": ("unused", "away", "no_games", "start", "now"),
    "update_back_updates": ("stay", "quiet", "keep"),
}
LIMITS = {
    "update_check_every": (1, 999),
    "update_push_rest_hours": (1, 168),
    "update_push_spread_seconds": (0, 600),
    "update_pending_minutes": (5, 240),
    "update_quiet_minutes": (1, 240),
    "update_hours_from": (0, 23),
    "update_hours_to": (0, 23),
    "update_countdown_seconds": (0, 600),
    "update_later_hours": (1, 168),
    "update_min_age_hours": (0, 336),
    "update_min_gap_hours": (0, 336),
    "update_back_keep": (1, 50),
}


def options_from(settings: object) -> dict:
    """The options of a Settings object or a dict, every one with a valid value."""
    get = settings.get if isinstance(settings, dict) else lambda key, default: getattr(settings, key, default)
    out: dict = {}
    for key, default in OPTIONS.items():
        raw = get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in CHOICES:
            out[key] = raw if raw in CHOICES[key] else default
        elif key == "update_log_language":
            out[key] = raw if isinstance(raw, str) and re.fullmatch(r"[a-z]{2}(-[A-Z]{2})?", raw) else ""
        else:
            low, high = LIMITS[key]
            try:
                out[key] = max(low, min(int(float(raw)), high))
            except (TypeError, ValueError, OverflowError):
                out[key] = default
    return out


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
    unfinished: bool = False    # v4.1.4: a "pre-release" on GitHub, its files are still being built
    published: str = ""         # 2026-12-22T04:42:05Z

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
    shared_head, own_head = (_COMMENT_RE.sub("", head).rstrip() for head in (shared_head, own_head))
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
        unfinished=bool(data.get("prerelease")),
        published=str(data.get("published_at") or ""),
    )


@dataclass
class Look:
    """What a look at GitHub found (v4.1.4)."""
    offer: Optional[ReleaseInfo] = None         # the version to change to, its file for this copy is there
    building: Optional[ReleaseInfo] = None      # an even newer one whose files are still being built
    releases: list[ReleaseInfo] = field(default_factory=list)   # newest first

    @property
    def newest(self) -> Optional[ReleaseInfo]:
        return self.offer or self.building


def fetch_releases(timeout: float = 15.0,
                   opener: Callable[..., object] = urllib.request.urlopen) -> list[ReleaseInfo]:
    """The last releases, highest version first (raises ``OSError``/``ValueError`` on failure)."""
    req = urllib.request.Request(RELEASES_API_URL, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": f"SteamIdleAutomation-Python/{__version__}",
    })
    with opener(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
        data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, list):
        raise ValueError("unexpected answer from GitHub")
    found = [parse_release(d) for d in data if isinstance(d, dict) and not d.get("draft")]
    return sorted((r for r in found if r.version != "0.0.0"), key=lambda r: parse_version(r.version), reverse=True)


def _just_out(release: ReleaseInfo, now: Optional[datetime]) -> bool:
    try:
        out = datetime.fromisoformat(release.published.replace("Z", "+00:00"))
        return (now or datetime.now(timezone.utc)) - out < timedelta(hours=BUILD_HOURS)
    except (ValueError, TypeError):
        return True


def choose(releases: list[ReleaseInfo], current: str, has_file: Callable[[ReleaseInfo], bool],
           unfinished: str = PREVIOUS, now: Optional[datetime] = None) -> Look:
    """The newest finished version, and the one that is still being built.

    A release is on GitHub 10 to 30 minutes before its files are. Until v4.1.3 the program only
    knew the newest one and could offer nothing but the download page during that time.
    """
    newer = [r for r in releases if is_newer(r.version, current)]
    offer = next((r for r in newer if has_file(r) and (not r.unfinished or unfinished == EARLY)), None)
    building = newer[0] if newer and newer[0] is not offer and _just_out(newer[0], now) else None
    if unfinished == WAIT and building is not None:
        offer = None
    return Look(offer, building, releases)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_a, **_k):  # type: ignore[no-untyped-def]
        return None


def newest_number(timeout: float = 15.0, opener: Optional[Callable[..., object]] = None) -> str:
    """The number of the newest finished version, read from where ``…/releases/latest`` points to.

    This page does not count against GitHub's limit of 60 questions an hour, so looking every
    minute is fine. ``""`` = the answer was not understood.
    """
    req = urllib.request.Request(RELEASES_URL, method="HEAD",
                                 headers={"User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    try:
        with (opener or urllib.request.build_opener(_NoRedirect).open)(req, timeout=timeout) as resp:  # type: ignore[attr-defined]
            target = resp.headers.get("Location") or ""
    except urllib.error.HTTPError as exc:
        if exc.code not in (301, 302, 303, 307, 308):
            raise
        target = exc.headers.get("Location") or ""
    number = parse_version(target.rsplit("/tag/", 1)[1]) if "/tag/" in target else (0, 0, 0)
    return "" if number == (0, 0, 0) else ".".join(str(n) for n in number)


def look(has_file: Callable[[ReleaseInfo], bool], unfinished: str = PREVIOUS,
         current: str = __version__, **kwargs) -> Look:
    """Ask GitHub and choose (see :func:`choose`)."""
    return choose(fetch_releases(**kwargs), current, has_file, unfinished)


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
