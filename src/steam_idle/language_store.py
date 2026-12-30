"""Languages that were not installed: fetch them later, keep them up to date, remove them (v3.6.0).

A fetched file comes from the release tag of exactly this version and is only kept if size and SHA-256 are those of the
list inside the program (``offers.json``). It goes into the data folder as ``<code>.fetched.json``, so nobody needs admin rights for a
language, and only files with that name are ever renewed or tidied away: a file somebody put there stays as it is (v3.6.5).

:class:`LanguageDesk` does the work next to the engine. By itself (``language_autofetch``) it fetches

* the language chosen in the settings, if its file is missing,
* a fetched file again after an update of the program,
* the language of a phone that asked for one the PC does not have.

A system language that is not installed is *not* fetched by itself: whoever left it out in the Setup meant it.
What does not work by itself is only written into the log. Who pressed a button gets an answer.
"""
from __future__ import annotations

import contextlib
import hashlib
import http.client
import json
import os
import shutil
import threading
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import __version__, language_files as lf, updater
from .i18n import MISSED, TEXTS, wanted_language

RAW_URL = f"https://raw.githubusercontent.com/{updater.REPO}/v{{version}}/{lf.FOLDER}/{{code}}.json"
MAX_BYTES = 8 * 1024 * 1024
RETRY_SECONDS = 1800.0      # offline at the start: look again

# Where a language is
RESERVE, INSIDE, PROGRAM, FETCHED, NONE, OWN = "reserve", "inside", "program", "fetched", "none", "own"
# Why it could not be fetched or removed
OFFLINE, MISSING, DAMAGED, FOLDER, IN_USE = "offline", "missing", "damaged", "folder", "in_use"
KNOWN = "known"             # nobody asked: nothing to say, only the list changes


class StoreError(Exception):
    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(detail or reason)
        self.reason = reason


def place(code: str) -> str:
    path = lf.path_of(code)
    if path is None:
        return NONE
    if lf.is_fetched(path):
        return FETCHED
    if not lf.complete(path) or (lf.offers() and code not in lf.offers()):
        return OWN
    return RESERVE if code == lf.RESERVE else PROGRAM if path.parent == lf.program_dir() else INSIDE


def size(code: str) -> int:
    """Bytes of the file here, or of the one that would be fetched; 0 = unknown."""
    path = lf.path_of(code)
    try:
        return path.stat().st_size if path is not None else int(lf.offers().get(code, {}).get("size", 0))
    except OSError:
        return 0


def fits(code: str, data: bytes) -> bool:
    wanted = lf.offers().get(code)
    return wanted is None or (len(data) == wanted["size"] and hashlib.sha256(data).hexdigest() == wanted["sha256"])


def outdated(code: str) -> bool:
    """A fetched file from another version of the program, and no file of this version is there."""
    files = lf.files(code)
    old = next((path for path in files if lf.is_fetched(path)), None)
    if old is None or any(lf.complete(path) for path in files):
        return False
    try:
        return not fits(code, old.read_bytes())
    except OSError:
        return True


def renew(code: str) -> None:
    """The files of this language have changed."""
    lf.rescan()
    TEXTS.forget(code)


def fetch(code: str, opener: Optional[Callable[..., Any]] = None) -> Path:
    """Loads one language and puts it into the data folder. Raises :class:`StoreError`."""
    if code not in lf.offers():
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
    target = lf.data_dir() / f"{code}.{lf.FETCHED}.json"
    older = [path for path in lf.files(code) if lf.is_fetched(path) and path != target]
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
    for path in older:          # from v3.6.0 to v3.6.4 they had no name of their own
        _drop(path)
    renew(code)
    return target


def _drop(path: Path) -> None:
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass


def removable(code: str, setting: str) -> bool:
    return place(code) in (PROGRAM, FETCHED) and code != wanted_language(setting)


def remove(code: str, setting: str) -> None:
    """Deletes what the Setup or the program itself put there; an update then leaves that language out. Never a file of one's own."""
    if place(code) == OWN:
        raise StoreError(OWN)
    if not removable(code, setting):
        raise StoreError(IN_USE)
    try:
        for path in lf.files(code):
            path.unlink(missing_ok=True)
    except OSError as exc:
        raise StoreError(FOLDER, str(exc)) from exc
    finally:
        renew(code)


def tidy() -> None:
    """A fetched file is not needed any more once the program folder has the language."""
    for code in lf.installed():
        files = lf.files(code)
        spare = [path for path in files if lf.is_fetched(path)] if any(lf.complete(path) for path in files) else []
        for path in spare:
            _drop(path)
        if spare:
            renew(code)


def rescue() -> list[str]:
    """Somebody changed a file next to the program. The next update would replace it, so a copy goes into the data folder and counts first."""
    folder, out = lf.program_dir(), []
    try:
        version = json.loads((lf.bundled_dir() / lf.OFFERS).read_text(encoding="utf-8"))["version"]
    except (OSError, ValueError, KeyError, TypeError):
        return out
    if folder is None or version != __version__:        # an update is just being put in place
        return out
    for code in lf.offers():
        path = next((p for p in lf.files(code) if p.parent == folder and lf.complete(p)), None)
        copy = lf.data_dir() / f"{code}.{lf.OWN}.json"
        with contextlib.suppress(OSError):
            if path is None or copy.exists() and copy.stat().st_mtime_ns >= path.stat().st_mtime_ns:
                continue
            data = path.read_bytes()
            if not fits(code, data.replace(b"\r\n", b"\n")):
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, copy)
                out.append(code)
    return out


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
        self._told: dict[str, str] = {}     # why a language could not be fetched by itself; logged once
        self._now = 0.0

    def wanted(self) -> list[str]:
        """What is to be fetched without a question."""
        s = self.settings()
        if not s.language_autofetch:
            return []
        codes = [s.language] if s.language in lf.offers() and not lf.available(s.language) else []
        codes += [code for code in lf.installed() if outdated(code)]
        codes += [code for code in sorted(MISSED) if code in lf.offers() and not lf.available(code)]
        return [code for code in dict.fromkeys(codes) if code not in self._failed and self._later.get(code, 0.0) <= self._now]

    def tick(self, now: float) -> None:
        self._now = now
        if (now >= self._next or MISSED) and not self.busy:
            if not self._next:
                tidy()
                for path, why in list(lf.skipped.items()):
                    self.log(f"language file {path} skipped: {why}")
                for code in rescue():
                    self.log(f"language {code}: its file next to the program was changed, a copy that no update touches is in {lf.data_dir()}")
            self._next = now + RETRY_SECONDS
            wanted = self.wanted()
            MISSED.clear()
            self._later.update((code, now + RETRY_SECONDS) for code in wanted)      # a phone asks every few seconds
            self.fetch(wanted, asked=False)

    def chosen(self) -> None:
        """Somebody has picked a language in the settings: that is an order, also without ``language_autofetch``."""
        code = self.settings().language
        if code in lf.offers() and not lf.available(code):
            self.fetch([code])

    def fetch(self, codes: Iterable[str], asked: bool = True) -> None:
        """``asked``: somebody pressed for it and wants to hear how it went; else trouble only goes into the log, the same one once."""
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
            if asked or not reason or known != reason:
                self.log(f"language {code}: " + (f"{reason} ({detail})" if reason else "fetched"))
            self.changed(code, KNOWN if reason and not asked else reason)
