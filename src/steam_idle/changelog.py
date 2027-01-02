"""The change log inside the program (v1.7.1): every version, in the language of the program.

The change logs lie translated in the repository (``docs/i18n/<language>/CHANGELOG*.md``; English: ``CHANGELOG.md``, the others in ``docs/``). They are
read from the tag of the version in question, kept in the cache folder (loaded in the background as
soon as a version is known, :func:`keep`) and put together here: per
version first what everybody got, then what only this program got. Without a translation the
English file is shown, without a connection the last loaded one plus the release texts.

No window code; checked against ``tests/fixtures/shared/changelog.json``.
"""
from __future__ import annotations

import re
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import __version__, cache_store, language_files, updater
from .debug_log import dlog_info, dlog_warn

RAW_URL = f"https://raw.githubusercontent.com/{updater.REPO}/v{{version}}/{{path}}"
SHARED = "shared"
OWN = "python"
FILES = {SHARED: "CHANGELOG.md", "python": "CHANGELOG-Python.md", "flutter": "CHANGELOG-Flutter.md",
         "mobile": "CHANGELOG-Mobile.md"}
LAST_FLUTTER = "2.2.8"                      # up to this version there was a second program for the PC
# Languages the changelogs are translated into, everybody else reads them in English.
LANGUAGES = ("de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi", "id",
             "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga")
CACHE_FILE = "changelog_cache.json"         # a document in steam_cache.db since v2.1.3; an old file is taken over once
MAX_BYTES = 4 * 1024 * 1024
COUNT = 2           # every version was numbered again after v5.5.2 (v5.4.0 became v3.0.2): 2 = the count of today

_HEAD_RE = re.compile(r"^## \[(\d{1,9}\.\d{1,9}\.\d{1,9})\](.*)$")
_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
_TESTS_RE = re.compile(r"^- \*\*[^*]{1,30}\*\*\s*[:：]?\s*\+\d")          # "- **Tests:** +22 (`tests/…`)"
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_INLINE_RE = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|\*([^*\s][^*]*)\*")
_lock = threading.Lock()


@dataclass(frozen=True)
class Entry:
    """One version. ``parts`` = (program, Markdown text); empty: nothing changed in what is shown."""
    version: str
    date: str = ""
    parts: tuple[tuple[str, str], ...] = ()
    english: bool = False       # v3.2.7: a part of it is not there in the wanted language


@dataclass
class Loaded:
    files: dict[str, str] = field(default_factory=dict)     # shared/python/flutter/mobile -> text
    foreign: set[str] = field(default_factory=set)          # files that are not there in the wanted language
    offline: bool = False       # GitHub could not be reached

    @property
    def english(self) -> bool:
        return bool(self.foreign)


def file_path(kind: str, language: str) -> str:
    return f"docs/i18n/{language}/{FILES[kind]}" if language in LANGUAGES else f"{'' if kind == SHARED else 'docs/'}{FILES[kind]}"


# -- read ------------------------------------------------------------------------------------
def parse(text: str) -> dict[str, tuple[str, str]]:
    """``version -> (date, text)`` of one change log."""
    out: dict[str, tuple[str, str]] = {}
    version, date, lines = "", "", []
    for line in [*(text or "").splitlines(), "## [0.0.0]"]:
        head = _HEAD_RE.match(line)
        if head is None:
            lines.append(line)
            continue
        if version and version not in out:
            out[version] = (date, "\n".join(lines).strip())
        found = _DATE_RE.search(head.group(2))
        version, date, lines = head.group(1), found.group(0) if found else "", []
    return out


def tidy(text: str, tests: bool = False) -> str:
    """Without the sentence that only points to the shared log and, unless wanted, without the test lines."""
    lines = [line for line in text.splitlines()
             if not ("CHANGELOG.md)" in line and not line.startswith(("-", "#", " ")))
             and (tests or not _TESTS_RE.match(line))]
    kept = "\n".join(lines).strip()
    return _LINK_RE.sub(lambda m: m.group(0) if m.group(2).startswith("https://") else m.group(1), kept)


def build(files: dict[str, str], upto: str, own: str = OWN, others: bool = False, tests: bool = False,
          foreign: Iterable[str] = ()) -> list[Entry]:
    """All versions up to ``upto``, newest first. A version that only changed another program stays in, without text."""
    logs = {kind: parse(files.get(kind, "")) for kind in FILES}
    shown = [SHARED, own, *(k for k in FILES if others and k not in (SHARED, own))]
    versions = {v for log in logs.values() for v in log if not updater.is_newer(v, upto)}
    out = []
    for version in sorted(versions, key=updater.parse_version, reverse=True):
        date = next((log[version][0] for log in logs.values() if version in log and log[version][0]), "")
        parts = ((kind, tidy(logs[kind][version][1], tests)) for kind in shown if version in logs[kind])
        parts = tuple((kind, text) for kind, text in parts if text)
        out.append(Entry(version, date, parts, any(kind in foreign for kind, _text in parts)))
    return out


def with_releases(entries: list[Entry], releases: Iterable[updater.ReleaseInfo], upto: str,
                  foreign: bool = True) -> list[Entry]:
    """Add versions the files do not have (offline copy) from the English release texts (``foreign``: not what is read)."""
    known = {e.version for e in entries}
    extra = [Entry(r.version, r.published[:10], ((SHARED, tidy(r.notes)),), foreign) for r in releases
             if r.version not in known and r.notes and not updater.is_newer(r.version, upto)]
    return sorted([*entries, *extra], key=lambda e: updater.parse_version(e.version), reverse=True)


def newest(releases: Iterable[updater.ReleaseInfo], upto: str) -> str:
    """How far the window reaches: up to the newest version there is, also one that is still being built."""
    return max([upto, *(r.version for r in releases)], key=updater.parse_version)


def mark(version: str, releases: Iterable[updater.ReleaseInfo], t: Callable, current: str = __version__) -> str:
    """What stands behind a version: new, installed, and "(Preview)" as long as it is not finished (v2.2.0)."""
    word = t("upd_log_is_new") if updater.is_newer(version, current) else t("upd_log_installed") if version == current else ""
    if any(r.version == version and r.unfinished for r in releases):
        word = f"{word} ({t('upd_log_preview')})".strip()
    return f"  ·  {word}" if word else ""


# -- load ------------------------------------------------------------------------------------
def _fetch(url: str, opener: Callable[..., object]) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": f"SteamIdleAutomation-Python/{__version__}"})
    with opener(req, timeout=12.0) as resp:  # type: ignore[attr-defined]
        data = resp.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("change log too large")
    return data.decode("utf-8")


def _read_cache(path: Path) -> tuple[str, dict[str, str]]:
    """(version, files). No version: "Refresh" in the cache table marked it old, the texts are still good."""
    try:
        data = cache_store.load(path, {})
    except Exception as exc:  # noqa: BLE001 - a broken database must not hide the change log
        dlog_warn("update", f"change log not read from the cache: {exc}")
        data = {}
    data = data if isinstance(data, dict) else {}
    if data.get("count") != COUNT and updater.is_newer(str(data.get("version") or "0"), __version__):
        return "", {}       # v3.2.7: left by a 5.x of the old count; its texts stand under other numbers
    files = data.get("files")
    files = {str(k): v for k, v in files.items() if isinstance(v, str)} if isinstance(files, dict) else {}
    return "" if data.get("fetched") == 0 else str(data.get("version") or ""), files


def _language(settings: object, app_language: str) -> str:
    """A dialect has no change logs of its own (v3.6.9): those of its language."""
    language = updater.options_from(settings)["update_log_language"] or app_language
    return language_files.dialect_of(language) or language


def keep(settings: object, version: str, app_language: str, cache_dir: Path,
         opener: Callable[..., object] = urllib.request.urlopen) -> None:
    """v2.1.3: put the whole change log into the cache now, not only when somebody opens it."""
    load(version, _language(settings, app_language), cache_dir / CACHE_FILE, opener)


def keep_in_background(settings: object, version: str, app_language: str, cache_dir: Path) -> None:
    threading.Thread(target=keep, args=(settings, version, app_language, cache_dir),
                     name="changelog-keep", daemon=True).start()


def stored(settings: object, version: str, app_language: str, cache_dir: Path,
           releases: Iterable[updater.ReleaseInfo] = ()) -> Optional[Log]:
    """What the cache holds, at once and without the internet; None: nothing yet."""
    got = Loaded()
    old = _read_cache(cache_dir / CACHE_FILE)[1]
    language = _language(settings, app_language)
    for kind in FILES:
        wanted = file_path(kind, language)
        for path in dict.fromkeys((wanted, file_path(kind, "en"))):
            if old.get(path):
                got.files[kind] = old[path]
                if path != wanted:
                    got.foreign.add(kind)
                break
    return _log(settings, app_language, version, got, releases) if got.files else None


def load(version: str, language: str, cache: Path,
         opener: Callable[..., object] = urllib.request.urlopen, fresh: bool = False) -> Loaded:
    """The four change logs as of ``version``: from the cache, else from GitHub.

    ``fresh`` (v3.2.7): everything from GitHub. What the cache holds is only replaced once the new texts are all there."""
    version = ".".join(str(n) for n in updater.parse_version(version))
    out = Loaded()
    with _lock:
        old_version, old = _read_cache(cache)
        current = not fresh and old_version != "" and not updater.is_newer(version, old_version)  # newer files hold the older versions
        files = dict(old) if current else {}
        for kind in FILES:
            wanted, english = file_path(kind, language), file_path(kind, "en")
            for path in dict.fromkeys((wanted, english)):
                if path not in files and not out.offline:
                    try:
                        files[path] = _fetch(RAW_URL.format(version=version, path=path), opener)
                    except urllib.error.HTTPError as exc:
                        dlog_info("update", f"change log {path} of v{version}: HTTP {exc.code}")
                        if exc.code == 404:
                            files[path] = ""            # there is none in this version: do not ask again
                        else:
                            out.offline = True          # GitHub has it, only not right now
                    except (OSError, ValueError) as exc:
                        dlog_warn("update", f"change log not loaded: {exc}")
                        out.offline = True
                text = files.get(path) or (old.get(path) if out.offline else None)
                if text:
                    out.files[kind] = text
                    if path != wanted:
                        out.foreign.add(kind)
                    break
        if not out.offline and not any(files.values()):     # a version nobody has published: what was there stays
            out.offline = True
            for kind in FILES:
                for path in (file_path(kind, "en"), file_path(kind, language)):
                    if old.get(path):
                        out.files[kind] = old[path]
        if not out.offline and (not current or files != old):
            try:
                cache_store.save(cache, {"version": old_version if current else version, "files": files,
                                         "count": COUNT, "fetched": round(time.time())})
            except Exception as exc:  # noqa: BLE001 - only loaded again next time
                dlog_warn("update", f"change log not kept: {exc}")
    return out


@dataclass
class Log:
    entries: list[Entry] = field(default_factory=list)
    english: bool = False
    offline: bool = False


def read(settings: object, version: str, app_language: str, cache_dir: Path,
         releases: Iterable[updater.ReleaseInfo] = (), **kwargs) -> Log:
    """Everything the window shows, with the person's options."""
    return _log(settings, app_language, version,
                load(version, _language(settings, app_language), cache_dir / CACHE_FILE, **kwargs), releases)


def _log(settings: object, app_language: str, version: str, got: Loaded,
         releases: Iterable[updater.ReleaseInfo]) -> Log:
    opts = updater.options_from(settings)
    entries = build(got.files, version, OWN, opts["update_log_others"], opts["update_log_tests"], got.foreign)
    wants_english = (opts["update_log_language"] or app_language) not in LANGUAGES
    full = with_releases(entries, releases, version, not wants_english)
    return Log(full, any(e.english for e in full), got.offline)


# -- show ------------------------------------------------------------------------------------
def matches(entry: Entry, words: str) -> bool:
    """Every word of the search is somewhere in this version."""
    text = " ".join((entry.version, entry.date, *(t for _k, t in entry.parts))).lower()
    return all(word in text for word in words.lower().split())


def title(kind: str, version: str, t: Callable[..., str]) -> str:
    """Who a part concerns: the desktop app, the phone app or (above the shared changes) both.

    Up to v2.2.8 "shared" meant the two programs for the PC, so nothing is claimed there.
    """
    desktop, phone = t("app_desktop"), t("app_phone")
    if kind == SHARED:
        return f"✨ {desktop} + {phone}" if updater.is_newer(version, LAST_FLUTTER) else ""
    return {"python": f"🖥️ {desktop}", "flutter": f"🎯 {desktop} (Flutter)", "mobile": f"📱 {phone}"}[kind]


def markdown(entries: Iterable[Entry], nothing: str, t: Callable[..., str]) -> str:
    """The versions one below the other; ``nothing`` = text for a version without changes here."""
    out = []
    for e in entries:
        out.append(f"## v{e.version}" + (f" · {e.date}" if e.date else ""))
        for kind, text in e.parts:
            head = title(kind, e.version, t)
            if head and not text.startswith("## "):      # the text of a release brings its own headings
                out.append(f"### {head}")
            out.append(re.sub(r"^#{1,6} ", "#### ", text, flags=re.M))
        if not e.parts:
            out.append(nothing)
    return "\n\n".join(out)


def lines(text: str) -> list[tuple[str, list[tuple[str, str]]]]:
    """Markdown as ``(kind, [(text, style)])`` for windows without a Markdown view.

    kind: ``h2`` version, ``h3`` program, ``h4`` heading, ``li`` list item, ``p`` text; style: ``""``, ``b``, ``code``, ``i``.
    """
    out = []
    for raw in text.splitlines():
        line = _LINK_RE.sub(r"\1", raw).rstrip()
        if not line.strip():
            continue
        head = re.match(r"^(#{1,6}) +(.*)$", line)
        item = re.match(r"^\s*[-*] +(.*)$", line)
        kind = f"h{max(2, min(4, len(head.group(1))))}" if head else "li" if item else "p"
        body = head.group(2) if head else item.group(1) if item else line.strip()
        spans, pos = [], 0
        for m in _INLINE_RE.finditer(body):
            if m.start() > pos:
                spans.append((body[pos:m.start()], ""))
            style = "b" if m.group(1) is not None else "code" if m.group(2) is not None else "i"
            spans.append((m.group(1) or m.group(2) or m.group(3), style))
            pos = m.end()
        if pos < len(body):
            spans.append((body[pos:], ""))
        out.append((kind, spans))
    return out
