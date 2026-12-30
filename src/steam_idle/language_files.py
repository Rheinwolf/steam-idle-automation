"""The languages of the program (v3.6.0): one file per language in the folder ``languages``.

``languages/catalog.json`` says which languages exist, ``languages/<code>.json`` holds their texts, sorted into areas.
A new language is one new file and one entry in the catalog, no code.

Where a file is looked for, in this order:

1. ``languages`` next to the program: what the Setup put there. An update replaces these files, so they always fit.
2. ``languages`` inside the program: English and the catalog as a reserve; the portable program and the Mac app carry all of them here.
3. ``languages`` in the data folder: fetched later from the release of this version (:mod:`language_store`).
   A file from another version is still used until the right one is there; what it lacks is shown in English.

Only the languages that are asked for are read.
"""
from __future__ import annotations

import json
import sys
import threading
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from types import MappingProxyType
from typing import Optional

FOLDER = "languages"
CATALOG = "catalog.json"
CHECKLIST = "checklist.json"        # only in a built program: SHA-256 and size of every language file of its version
RESERVE = "en"                      # always there; what a language lacks is shown in English


@dataclass(frozen=True)
class Language:
    """One entry of the catalog."""
    code: str
    name: str                       # in the language itself, as in the settings
    english: str
    steam: str = "english"          # Steam's own name for it (?l=…)
    decimal_comma: bool = False     # 1,5 instead of 1.5
    right_to_left: bool = False
    locales: tuple[str, ...] = ()   # what Windows, macOS and Linux call it: "de", "german"


def program_dir() -> Optional[Path]:
    """``languages`` next to the program; ``None`` in the source tree and inside a Mac app, where the bundled one is complete."""
    if not getattr(sys, "frozen", False):
        return None
    here = Path(sys.executable).resolve().parent
    return None if sys.platform == "darwin" and here.name == "MacOS" else here / FOLDER


def bundled_dir() -> Path:
    """``languages`` inside the program, or the folder of the repository."""
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent)) / FOLDER
    return Path(__file__).resolve().parents[2] / FOLDER


def data_dir() -> Path:
    from . import config  # noqa: PLC0415 - config is large, and only needed for a fetched language

    return Path(config.DATA_DIR) / FOLDER


@lru_cache(maxsize=1)
def catalog() -> Mapping[str, Language]:
    """Every language there is, in the order of the settings; installed or not."""
    raw = json.loads((bundled_dir() / CATALOG).read_text(encoding="utf-8"))
    return MappingProxyType({row["code"]: Language(
        row["code"], row["name"], row["english"], row.get("steam", "english"), bool(row.get("decimal_comma")),
        bool(row.get("right_to_left")), tuple(row.get("locales", ()))) for row in raw["languages"]})


@lru_cache(maxsize=1)
def checklist() -> Mapping[str, Mapping]:
    """``{code: {"sha256": …, "size": …}}`` of this version; empty in the source tree."""
    try:
        raw = json.loads((bundled_dir() / CHECKLIST).read_text(encoding="utf-8"))
        return MappingProxyType(dict(raw["files"]))
    except (OSError, ValueError, KeyError, TypeError):
        return MappingProxyType({})


_damaged: dict[Path, tuple[int, int]] = {}      # files that could not be read, and what they looked like then


def _look(path: Path) -> Optional[tuple[int, int]]:
    try:
        stat = path.stat()
        return stat.st_mtime_ns, stat.st_size
    except OSError:
        return None


def _usable(path: Path) -> bool:
    return path.is_file() and (path not in _damaged or _damaged[path] != _look(path))


def path_of(code: str) -> Optional[Path]:
    """The file that is used for ``code``; ``None`` = not installed. A damaged file counts as not there, so another one steps in."""
    if code not in catalog():
        return None
    name = f"{code}.json"
    fixed = [d for d in (program_dir(), bundled_dir()) if d is not None]
    return next((p for d in (*fixed, data_dir()) if _usable(p := d / name)), None)


def available(code: str) -> bool:
    return path_of(code) is not None


def installed() -> list[str]:
    return [code for code in catalog() if available(code)]


def read(path: Path) -> dict[str, dict[str, str]]:
    """``{area: {key: text}}`` of a language file; ``ValueError`` if it is not one."""
    texts = json.loads(path.read_text(encoding="utf-8"))["texts"]
    if not isinstance(texts, dict) or not all(
            isinstance(area, dict) and all(isinstance(text, str) for text in area.values()) for area in texts.values()):
        raise ValueError(f"{path.name} is not a language file")
    return texts


class Texts(Mapping):
    """``{language: {key: text}}``. A language is read when somebody asks for it, and only the installed ones are there."""

    def __init__(self) -> None:
        self._flat: dict[str, dict[str, str]] = {}
        self._lock = threading.Lock()

    def __getitem__(self, code: str) -> dict[str, str]:
        known = self._flat.get(code)
        if known is not None:
            return known
        with self._lock:
            if code not in self._flat:
                while (path := path_of(code)) is not None:
                    try:
                        self._flat[code] = {key: text for area in read(path).values() for key, text in area.items()}
                        break
                    except (OSError, ValueError, KeyError, TypeError) as exc:
                        look = _look(path)
                        if look is None or _damaged.get(path) == look:
                            raise KeyError(code) from exc
                        _damaged[path] = look       # as if it were not there: the next folder, a fetched one, or English
                else:
                    raise KeyError(code)
            return self._flat[code]

    def __contains__(self, code: object) -> bool:
        return code in self._flat or (isinstance(code, str) and available(code))

    def __iter__(self) -> Iterator[str]:
        return iter(installed())

    def __len__(self) -> int:
        return len(installed())

    def forget(self, code: str) -> None:
        """The file has changed or is gone."""
        with self._lock:
            self._flat.pop(code, None)


class Area:
    """One area of all installed languages, for tests and for the scripts in ``packaging``."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.TEXTS = {code: read(path)[name] for code in installed() if (path := path_of(code)) is not None}
        self.LANGS = tuple(self.TEXTS)
        self.KEYS = tuple(self.TEXTS[RESERVE])
        self.rows = {key: tuple(self.TEXTS[code][key] for code in self.LANGS) for key in self.KEYS}
