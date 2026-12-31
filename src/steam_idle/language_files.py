"""The languages of the program: every one is a file in a folder called ``languages``, and nothing else (v3.6.5).

What is in the folders is what there is. At the start they are looked through once: of each file only its first lines are read, where it
says what it is called, which way it is written and so on (``about``). The texts are read when somebody asks for that language.

* A file more = a language more to choose. A file less = that language is gone. No list anywhere has to be changed for it.
* A broken file is skipped; :data:`skipped` remembers why, for the log.
* If the chosen language is not there it is English, without English any other one, and without any file the program still starts.

``languages/<code>.json`` is looked for in up to three folders, and one language can have several files. The upper one wins, and what it
lacks comes from the one below:

1. ``<code>.own.json`` in any of them: texts of one's own. Who changes a file next to the program finds a copy under this name in the
   data folder, so no update takes it away (:func:`language_store.rescue`).
2. ``<code>.json`` in the data folder: put there by hand.
3. ``<code>.json`` next to the program: what the Setup put there. An update replaces these files.
4. ``<code>.json`` inside the program: English as a reserve; the portable program and the Mac app carry all of them here.
5. ``<code>.fetched.json`` in the data folder: loaded later from the release of this version (:mod:`language_store`).

``offers.json`` inside a built program only says what can be fetched. Without it nothing is on offer, and all else works as before.
"""
from __future__ import annotations

import json
import re
import sys
import threading
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

FOLDER = "languages"
OFFERS = "offers.json"              # only in a built program: about, SHA-256 and size of every language of its version
OTHER_FILES = {"offers", "catalog", "checklist"}        # the last two: from v3.6.0 to v3.6.4
RESERVE = "en"                      # what a language lacks is shown in English
OWN, FETCHED = "own", "fetched"     # <code>.own.json, <code>.fetched.json
_HEAD = 4096                        # "about" stands at the top of a file
_NAME = re.compile(r"([a-z0-9]{2,12}(?:[-_][a-z0-9]{1,12}){0,3})(?:\.(own|fetched))?\.json", re.IGNORECASE)


@dataclass(frozen=True)
class Language:
    """What a file says about its language. Whatever it leaves out has a usual value."""
    code: str
    name: str                       # in the language itself, as in the settings
    english: str
    steam: str = "english"          # Steam's own name for it (?l=…)
    decimal_comma: bool = False     # 1,5 instead of 1.5
    right_to_left: bool = False
    locales: tuple[str, ...] = ()   # what Windows, macOS and Linux call it: "de", "german"
    scripts: tuple[str, ...] = ()   # what a font has to have for it, see font_files.PROBES; empty = found out
    dialect_of: str = ""            # v3.6.6: the language it belongs to; dialects have a list of their own


def language_of(code: str, about: Mapping[str, Any]) -> Language:
    def text(key: str, usual: str) -> str:
        value = about.get(key)
        return " ".join(value.split())[:60] if isinstance(value, str) and value.strip() else usual

    def words(key: str, usual: tuple[str, ...]) -> tuple[str, ...]:
        value = about.get(key)
        return tuple(w.strip() for w in value if isinstance(w, str) and w.strip()) if isinstance(value, (list, tuple)) else usual

    name = text("name", code)
    return Language(code, name, text("english", name), text("steam", "english"), about.get("decimal_comma") is True,
                    about.get("right_to_left") is True, words("locales", (code,)), words("scripts", ()),
                    parent if (parent := text("dialect_of", "")) != code else "")


# -- the folders -----------------------------------------------------------------------------------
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
    from . import config  # noqa: PLC0415 - config is large, and only needed for the folder

    return Path(config.DATA_DIR) / FOLDER


# -- looking through them --------------------------------------------------------------------------
def head(path: Path) -> dict[str, Any]:
    """What a file says about itself, without reading its texts. ``ValueError`` if it is broken or something else."""
    with open(path, "rb") as f:
        top = f.read(_HEAD)
        f.seek(max(0, path.stat().st_size - 64))
        if not f.read().rstrip().endswith(b"}"):
            raise ValueError("the end of the file is missing")
    text = top.decode("utf-8-sig", "ignore").lstrip()
    first, colon, rest = text[1:].partition(":")
    if text.startswith("{") and colon and first.strip() == '"about"':
        try:
            about = json.JSONDecoder().raw_decode(rest.lstrip())[0]
            if isinstance(about, dict):
                return about
        except ValueError:
            pass            # longer than the first lines, or broken: the whole file tells
    raw = _load(path)
    return raw["about"] if isinstance(raw.get("about"), dict) else {}


def _load(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(raw, dict) or not isinstance(raw.get("texts"), dict):
        raise ValueError("no texts in it")
    return raw


def read(path: Path) -> dict[str, dict[str, str]]:
    """``{area: {key: text}}`` of a language file; ``ValueError`` if it is not one."""
    texts = _load(path)["texts"]
    if not all(isinstance(area, dict) and all(isinstance(text, str) for text in area.values()) for area in texts.values()):
        raise ValueError(f"{path.name} is not a language file")
    return texts


@dataclass
class _State:
    files: dict[str, list[Path]] = field(default_factory=dict)          # best first
    known: dict[str, Language] = field(default_factory=dict)            # here or on offer, in the order of the settings
    offers: dict[str, dict[str, Any]] = field(default_factory=dict)
    prefixes: list[tuple[str, str]] = field(default_factory=list)
    fetched: set[Path] = field(default_factory=set)


skipped: dict[str, str] = {}            # file -> why it is not used
_state: Optional[_State] = None
_lock = threading.RLock()


def _offers() -> dict[str, dict[str, Any]]:
    try:
        rows = json.loads((bundled_dir() / OFFERS).read_text(encoding="utf-8"))["languages"]
        return {str(row["code"]): row for row in rows if int(row["size"]) > 0 and len(str(row["sha256"])) == 64}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def _find() -> _State:
    state = _State(offers=_offers())
    proper = {code.casefold(): code for code in state.offers}
    program, bundled, data = program_dir(), bundled_dir(), data_dir()
    ranks: dict[str, list[tuple[int, Path, dict[str, Any]]]] = {}
    folders = list(dict.fromkeys(d for d in (program, bundled, data) if d is not None))
    for folder in folders:
        try:
            paths = sorted(p for p in folder.iterdir() if p.suffix.lower() == ".json")
        except OSError:
            continue
        for path in paths:
            name = _NAME.fullmatch(path.name)
            if path.stem.casefold() in OTHER_FILES or path.name.startswith("."):
                continue
            if name is None:
                skipped[str(path)] = "its name is not a language code"
                continue
            try:
                about = head(path)
            except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
                skipped[str(path)] = f"{type(exc).__name__}: {exc}"
                continue
            code = name[1].replace("_", "-")
            code = proper.setdefault(code.casefold(), code)
            kind = (name[2] or "").lower()
            if folder == data and folder not in (program, bundled):
                # v3.6.0 to v3.6.4 fetched under the plain name, and those files did not say what else they know
                rank = 1 if not kind and (code not in state.offers or "locales" in about) else 4
            else:
                rank = 2 if folder == program else 3
            ranks.setdefault(code, []).append((0 if kind == OWN else 4 if kind == FETCHED else rank, path, about))
    abouts = {code: dict(row) for code, row in state.offers.items()}
    for code, rows in ranks.items():
        rows.sort(key=lambda row: row[0])
        state.files[code] = [path for _rank, path, _about in rows]
        state.fetched.update(path for rank, path, _about in rows if rank == 4)
        for _rank, _path, about in reversed(rows):
            abouts.setdefault(code, {}).update(about)
    _arrange(state, {code: language_of(code, about) for code, about in abouts.items()})
    return state


def _arrange(state: _State, languages: dict[str, Language]) -> None:
    names = [language.name.casefold() for language in languages.values()]
    twice = {name for name in names if names.count(name) > 1}
    for code, language in languages.items():
        if language.name.casefold() in twice and language.name != code:
            languages[code] = Language(**{**language.__dict__, "name": f"{language.name} ({code})"})
    state.known = {code: languages[code] for code in sorted(
        languages, key=lambda c: (c != RESERVE, bool(languages[c].dialect_of), languages[c].name.casefold(), c))}
    # the longest one first: "zh_tw" before "zh". Nobody gets a dialect without asking, but a system in one is no reason for English
    state.prefixes = sorted(((prefix.lower().replace("-", "_"), language.dialect_of or code) for code, language in state.known.items()
                             if not language.dialect_of or language.dialect_of in state.known for prefix in language.locales),
                            key=lambda row: (-len(row[0]), row[1] not in state.files))


def _now() -> _State:
    global _state
    if _state is None:
        with _lock:
            if _state is None:
                _state = _find()
    return _state


def rescan() -> None:
    """Something in the folders has changed."""
    global _state
    with _lock:
        skipped.clear()
        _state = _find()


def catalog() -> Mapping[str, Language]:
    """Every language that is here or can be fetched: English first, then by name, the dialects behind all others."""
    return _now().known


def dialect_of(code: str) -> str:
    """The language this dialect belongs to; "" = it is a language of its own."""
    known = _now().known.get(code)
    return known.dialect_of if known else ""


def offers() -> Mapping[str, Mapping[str, Any]]:
    """What can be fetched for this version, with ``sha256`` and ``size``; empty in the source tree."""
    return _now().offers


def prefixes() -> list[tuple[str, str]]:
    """``("zh_tw", "zh-TW")``: how systems call the languages."""
    return _now().prefixes


def files(code: str) -> list[Path]:
    """All files of a language, the best one first."""
    return list(_now().files.get(code, ()))


def path_of(code: str) -> Optional[Path]:
    """The file that is used first for ``code``; ``None`` = not here."""
    return next(iter(_now().files.get(code, ())), None)


def available(code: str) -> bool:
    return bool(_now().files.get(code))


def installed() -> list[str]:
    state = _now()
    return [code for code in state.known if state.files.get(code)]


def complete(path: Path) -> bool:
    """Files that came with the program have every text of this version, so nothing below them is needed."""
    return not path.stem.lower().endswith((f".{OWN}", f".{FETCHED}")) and path.parent in (program_dir(), bundled_dir())


def is_fetched(path: Path) -> bool:
    return path in _now().fetched


class Names(Mapping):
    """``{code: name in the language itself}`` of all languages that are here or on offer, as it is right now.
    A language whose file is gone is called by its code."""

    def __getitem__(self, code: str) -> str:
        language = catalog().get(code)
        return language.name if language else code

    def __contains__(self, code: object) -> bool:
        return code in catalog()

    def __iter__(self) -> Iterator[str]:
        return iter(tuple(catalog()))

    def __len__(self) -> int:
        return len(catalog())


class Texts(Mapping):
    """``{language: {key: text}}``. A language is read when somebody asks for it, and only those in the folders are there."""

    def __init__(self) -> None:
        self._flat: dict[str, dict[str, str]] = {}
        self._lock = threading.Lock()

    def __getitem__(self, code: str) -> dict[str, str]:
        """``KeyError`` for a language that is not here; English is then empty, so that nobody has to ask first."""
        known = self._flat.get(code)
        if known is not None:
            return known
        with self._lock:
            if code not in self._flat:
                texts = self._read(code)
                if texts is None:
                    if code == RESERVE:
                        return {}
                    raise KeyError(code)
                self._flat[code] = texts
            return self._flat[code]

    @staticmethod
    def _read(code: str) -> Optional[dict[str, str]]:
        out: Optional[dict[str, str]] = None
        for path in files(code):
            try:
                texts = {key: text for area in read(path).values() for key, text in area.items()}
            except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
                skipped[str(path)] = f"{type(exc).__name__}: {exc}"
                with _lock:             # as if it were not there: the next file, or another language
                    left = _now().files.get(code, [])
                    if path in left:
                        left.remove(path)
                continue
            out = {**texts, **(out or {})}
            if complete(path):
                break
        return out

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


class Live:
    """A list that is made when somebody reads it, for the choices in the settings: what is in the folders is known only then."""

    def __init__(self, make: Callable[[], tuple]) -> None:
        self._make = make

    def __iter__(self) -> Iterator[Any]:
        return iter(self._make())

    def __len__(self) -> int:
        return len(self._make())

    def __getitem__(self, at: Any) -> Any:
        return self._make()[at]


class Area:
    """One area of all installed languages, for tests and for the scripts in ``packaging``."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.TEXTS = {code: read(path)[name] for code in installed() if (path := path_of(code)) is not None}
        self.LANGS = tuple(self.TEXTS)
        self.KEYS = tuple(self.TEXTS[RESERVE])
        self.rows = {key: tuple(self.TEXTS[code][key] for code in self.LANGS) for key in self.KEYS}
