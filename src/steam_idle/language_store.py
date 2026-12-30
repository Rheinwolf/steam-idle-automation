"""Languages that were not installed: fetch them later, keep them up to date, remove them (v3.6.0).

A fetched file comes from the release tag of exactly this version and is only kept if size and SHA-256 are those of the
checklist inside the program. It goes into the data folder, so nobody needs admin rights for a language.

:class:`LanguageDesk` does the work next to the engine. By itself (``language_autofetch``) it fetches

* the language chosen in the settings, if its file is missing,
* a fetched file again after an update of the program,
* the language of a phone that asked for one the PC does not have.

A system language that is not installed is *not* fetched by itself: whoever left it out in the Setup meant it.
"""
from __future__ import annotations

import hashlib
import http.client
import os
import threading
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import __version__, language_files as lf, updater
from .i18n import LANGUAGE_NAMES, MISSED, TEXTS, wanted_language

RAW_URL = f"https://raw.githubusercontent.com/{updater.REPO}/v{{version}}/{lf.FOLDER}/{{code}}.json"
MAX_BYTES = 8 * 1024 * 1024
RETRY_SECONDS = 1800.0      # offline at the start: look again

# Where a language is
RESERVE, INSIDE, PROGRAM, FETCHED, NONE = "reserve", "inside", "program", "fetched", "none"
# Why it could not be fetched or removed
OFFLINE, MISSING, DAMAGED, FOLDER, IN_USE = "offline", "missing", "damaged", "folder", "in_use"
KNOWN = "known"             # still the same as last time: nothing to say, only the list changes


class StoreError(Exception):
    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(detail or reason)
        self.reason = reason


def place(code: str) -> str:
    path = lf.path_of(code)
    if path is None:
        return NONE
    if code == lf.RESERVE:
        return RESERVE
    folder = path.parent
    return PROGRAM if folder == lf.program_dir() else INSIDE if folder == lf.bundled_dir() else FETCHED


def size(code: str) -> int:
    """Bytes of the file here, or of the one that would be fetched; 0 = unknown."""
    path = lf.path_of(code)
    try:
        return path.stat().st_size if path is not None else int(lf.checklist().get(code, {}).get("size", 0))
    except OSError:
        return 0


def fits(code: str, data: bytes) -> bool:
    wanted = lf.checklist().get(code)
    return wanted is None or (len(data) == wanted["size"] and hashlib.sha256(data).hexdigest() == wanted["sha256"])


def outdated(code: str) -> bool:
    """A fetched file from another version of the program."""
    if place(code) != FETCHED:
        return False
    try:
        return not fits(code, (lf.data_dir() / f"{code}.json").read_bytes())
    except OSError:
        return True


def fetch(code: str, opener: Optional[Callable[..., Any]] = None) -> Path:
    """Loads one language and puts it into the data folder. Raises :class:`StoreError`."""
    if code not in LANGUAGE_NAMES:
        raise StoreError(MISSING, code)
    request = urllib.request.Request(RAW_URL.format(version=__version__, code=code),
                                     headers={"User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    try:
        with (opener or urllib.request.urlopen)(request, timeout=20.0) as answer:
            data = answer.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise StoreError(MISSING if exc.code == 404 else OFFLINE, f"HTTP {exc.code}") from exc
    except (OSError, ValueError, http.client.HTTPException) as exc:
        raise StoreError(OFFLINE, str(exc)) from exc
    if len(data) > MAX_BYTES or not fits(code, data):
        raise StoreError(DAMAGED, f"{len(data)} bytes, another checksum")
    target = lf.data_dir() / f"{code}.json"
    fresh = target.with_name(target.name + ".new")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        fresh.write_bytes(data)
        lf.read(fresh)
        os.replace(fresh, target)
    except (ValueError, KeyError, TypeError) as exc:
        fresh.unlink(missing_ok=True)
        raise StoreError(DAMAGED, str(exc)) from exc
    except OSError as exc:
        _drop(fresh)
        raise StoreError(FOLDER, str(exc)) from exc
    TEXTS.forget(code)
    return target


def _drop(path: Path) -> None:
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass


def removable(code: str, setting: str) -> bool:
    return place(code) in (PROGRAM, FETCHED) and code != wanted_language(setting)


def remove(code: str, setting: str) -> None:
    """Deletes the file, also in the program folder; an update then leaves that language out."""
    if not removable(code, setting):
        raise StoreError(IN_USE)
    try:
        for folder in (lf.program_dir(), lf.data_dir()):
            if folder is not None:
                (folder / f"{code}.json").unlink(missing_ok=True)
    except OSError as exc:
        raise StoreError(FOLDER, str(exc)) from exc
    TEXTS.forget(code)


def tidy() -> None:
    """A fetched file is not needed any more once the program folder has the language.

    Next to a portable program both are the same folder: there nothing is spare.
    """
    if any(folder is not None and _same(folder, lf.data_dir()) for folder in (lf.program_dir(), lf.bundled_dir())):
        return
    for code in LANGUAGE_NAMES:
        spare = lf.data_dir() / f"{code}.json"
        if place(code) not in (FETCHED, NONE) and lf.path_of(code) != spare and spare.is_file():
            _drop(spare)


def _same(one: Path, other: Path) -> bool:
    return os.path.normcase(os.path.realpath(one)) == os.path.normcase(os.path.realpath(other))


class LanguageDesk:
    """Fetches in the background. ``changed(code, reason)``: a language is here (""), or why not."""

    def __init__(self, settings: Callable[[], Any], *, changed: Callable[[str, str], None],
                 log: Callable[[str], None] = lambda _line: None, opener: Optional[Callable[..., Any]] = None) -> None:
        self.settings, self.changed, self.log, self.opener = settings, changed, log, opener
        self.busy: set[str] = set()
        self._lock = threading.Lock()
        self._next = 0.0
        self._failed: set[str] = set()      # not asked for again by itself: there is no such file in this version
        self._later: dict[str, float] = {}  # did not work just now: not before this time by itself
        self._told: dict[str, str] = {}     # why a language could not be fetched by itself; said once
        self._now = 0.0

    def wanted(self) -> list[str]:
        """What is to be fetched without a question."""
        s = self.settings()
        if not s.language_autofetch:
            return []
        codes = [s.language] if s.language in LANGUAGE_NAMES and not lf.available(s.language) else []
        codes += [code for code in lf.installed() if outdated(code)]
        codes += [code for code in sorted(MISSED) if not lf.available(code)]
        return [code for code in dict.fromkeys(codes) if code not in self._failed and self._later.get(code, 0.0) <= self._now]

    def tick(self, now: float) -> None:
        self._now = now
        if (now >= self._next or MISSED) and not self.busy:
            if not self._next:
                tidy()
            self._next = now + RETRY_SECONDS
            wanted = self.wanted()
            MISSED.clear()
            self._later.update((code, now + RETRY_SECONDS) for code in wanted)      # a phone asks every few seconds
            self.fetch(wanted, asked=False)

    def chosen(self) -> None:
        """Somebody has picked a language in the settings: that is an order, also without ``language_autofetch``."""
        code = self.settings().language
        if code in LANGUAGE_NAMES and not lf.available(code):
            self.fetch([code])

    def fetch(self, codes: Iterable[str], asked: bool = True) -> None:
        """``asked``: somebody pressed for it and wants to hear in any case; by itself the same trouble is told once."""
        with self._lock:
            new = [code for code in codes if code not in self.busy]
            self.busy.update(new)
        if new:
            threading.Thread(target=self._work, args=(new, asked), name="languages", daemon=True).start()

    def _work(self, codes: list[str], asked: bool) -> None:
        for code in codes:
            reason = detail = ""
            try:
                fetch(code, self.opener)
            except StoreError as exc:
                reason, detail = exc.reason, str(exc)
                if reason in (MISSING, DAMAGED):
                    self._failed.add(code)
            except Exception as exc:  # noqa: BLE001 - one language must not hold up the others
                reason, detail = FOLDER, f"{type(exc).__name__}: {exc}"
            finally:
                self.busy.discard(code)
            known = self._told.get(code, "") if reason else ""
            if reason:
                self._told[code] = reason
            else:
                self._told.pop(code, None)
            if not asked and known == reason and reason:
                self.changed(code, KNOWN)
                continue
            self.log(f"language {code}: " + (f"{reason} ({detail})" if reason else "fetched"))
            self.changed(code, reason)
