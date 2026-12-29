"""The fonts of the program (v3.6.1): where they are, which there are, and how another one gets here. No window in here.

What is in the folders is what there is (v3.6.5): a font more is one more to choose, one less is gone, a broken one is skipped. Three places:

* ``fonts`` next to the program or inside it: about 60 families that come with it, a few small ones for scripts a system may lack, and
  whatever somebody puts there, in a folder of its own or just so;
* ``own_fonts`` in the data folder: what somebody loaded or put there (not "fonts", because the data can lie next to the program);
* any other folders of the person (``font_folders``). They are only read, nothing in them is ever changed.

``catalogue.json`` only lists the free fonts of Google Fonts that can be loaded, and knows a little more about those that are here. Without
it nothing can be loaded, and all else works as before. The program asks nobody anything until a person presses
"Load"; then the font file comes from Google's server and must have exactly the checksum the catalogue says.
"""
from __future__ import annotations

import contextlib
import hashlib
import http.client
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import font_files as ff, safe_store

FOLDER = "fonts"
OWN_FOLDER = "own_fonts"         # also in folder_move._DATA_DIRS
CATALOGUE = "catalogue.json"
INDEX_FILE = "font_index.json"
LICENCE_FILE = "LICENCE.txt"
FILES_AT = "https://fonts.gstatic.com/s/"
LIST_URL = "https://fonts.google.com/download/list?family="
PAGE_URL = "https://fonts.google.com/specimen/"
USER_AGENT = "SteamIdleAutomation"
MOST_BYTES = 25_000_000
MOST_FILES = 50_000             # of one's own folders together
VERSION = 1

BUNDLED, LOADED, OWN, INSTALLED, WEB = SOURCES = ("bundled", "loaded", "own", "installed", "web")
SANS, SERIF, DISPLAY, HAND, MONO, OTHER = KINDS = ("sans", "serif", "display", "hand", "mono", "other")
TEXT, TITLE, LIST, FIXED = ROLES = ("qt_font", "qt_font_title", "qt_font_list", "qt_font_mono")
STANDARD = {"OFL": "OFL-1.1.txt", "Apache": "Apache-2.0.txt", "UFL": "UFL-1.0.txt"}
LICENCE_NAMES = {"OFL": "SIL Open Font License 1.1", "Apache": "Apache License 2.0", "UFL": "Ubuntu Font Licence 1.0"}

# What packaging/gen_fonts.py puts into "fonts": something for every taste, small enough for the download. The program looks into the folder.
SHIPPED_FONTS = (
    "Inter", "Roboto", "Open Sans", "Lato", "Montserrat", "Poppins", "Nunito", "Raleway", "Work Sans", "Source Sans 3", "Fira Sans",
    "IBM Plex Sans", "DM Sans", "Outfit", "Figtree", "Lexend", "Atkinson Hyperlegible Next", "Urbanist", "Manrope", "Quicksand",
    "Comfortaa", "Rubik", "Exo 2", "Space Grotesk", "Oswald", "Bebas Neue", "Overpass", "Titillium Web", "Lora", "Playfair Display",
    "EB Garamond", "Source Serif 4", "Crimson Pro", "Bitter", "JetBrains Mono", "Fira Code", "Source Code Pro", "IBM Plex Mono",
    "Space Mono", "Orbitron", "Audiowide", "Oxanium", "Rajdhani", "Chakra Petch", "VT323", "Press Start 2P", "Pixelify Sans",
    "Silkscreen", "Bungee", "Bangers", "Creepster", "Cinzel", "UnifrakturMaguntia", "Special Elite", "Comic Neue", "Caveat", "Pacifico",
    "Dancing Script", "Patrick Hand", "Lobster",
)
# So that no script stays empty boxes on a system without a font for it (small Linux systems most of all).
GAP_FONTS = (
    "Noto Sans Arabic", "Noto Nastaliq Urdu", "Noto Sans Hebrew", "Noto Sans Devanagari", "Noto Sans Bengali", "Noto Sans Gurmukhi",
    "Noto Sans Gujarati", "Noto Sans Tamil", "Noto Sans Telugu", "Noto Sans Kannada", "Noto Sans Malayalam", "Noto Sans Sinhala",
    "Noto Sans Thai", "Noto Sans Lao", "Noto Sans Khmer", "Noto Sans Myanmar", "Noto Sans Georgian", "Noto Sans Armenian",
    "Noto Sans Ethiopic",
)
PREVIEWS = "previews"           # the names of all families, drawn: a page has 60 rows in the order of the catalogue
PREVIEW_ROWS, PREVIEW_SIZE = 60, (440, 40)

# Fonts of the system that write a script well, then the small ones that come with the program. Whoever lacks one just skips it.
FOR_SCRIPT: dict[str, tuple[str, ...]] = {
    "arabic": ("Segoe UI", "Geeza Pro", "Noto Sans Arabic"), "urdu": ("Urdu Typesetting", "Noto Nastaliq Urdu"),
    "hebrew": ("Segoe UI", "Arial Hebrew", "Noto Sans Hebrew"),
    "devanagari": ("Nirmala UI", "Kohinoor Devanagari", "Noto Sans Devanagari"), "bengali": ("Nirmala UI", "Kohinoor Bangla", "Noto Sans Bengali"),
    "gurmukhi": ("Nirmala UI", "Gurmukhi MN", "Noto Sans Gurmukhi"), "gujarati": ("Nirmala UI", "Kohinoor Gujarati", "Noto Sans Gujarati"),
    "tamil": ("Nirmala UI", "Tamil Sangam MN", "Noto Sans Tamil"), "telugu": ("Nirmala UI", "Kohinoor Telugu", "Noto Sans Telugu"),
    "kannada": ("Nirmala UI", "Kannada Sangam MN", "Noto Sans Kannada"), "malayalam": ("Nirmala UI", "Malayalam Sangam MN", "Noto Sans Malayalam"),
    "sinhala": ("Nirmala UI", "Sinhala Sangam MN", "Noto Sans Sinhala"), "thai": ("Leelawadee UI", "Thonburi", "Noto Sans Thai"),
    "lao": ("Leelawadee UI", "Lao Sangam MN", "Noto Sans Lao"), "khmer": ("Leelawadee UI", "Khmer Sangam MN", "Noto Sans Khmer"),
    "myanmar": ("Myanmar Text", "Myanmar Sangam MN", "Noto Sans Myanmar"), "georgian": ("Segoe UI", "Helvetica Neue", "Noto Sans Georgian"),
    "armenian": ("Segoe UI", "Mshtakan", "Noto Sans Armenian"), "ethiopic": ("Ebrima", "Kefa", "Noto Sans Ethiopic"),
    "japanese": ("Yu Gothic UI", "Meiryo", "Hiragino Sans", "Noto Sans CJK JP", "Noto Sans JP"),
    "korean": ("Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans CJK KR", "Noto Sans KR"),
    "chinese_s": ("Microsoft YaHei UI", "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "Noto Sans SC"),
    "chinese_t": ("Microsoft JhengHei UI", "Microsoft JhengHei", "PingFang TC", "Noto Sans CJK TC", "Noto Sans TC"),
}
ALWAYS = ("Segoe UI", "Microsoft YaHei", "PingFang SC")         # what the window has used so far


class Failed(RuntimeError):
    """A font could not be loaded. The text is a key of the translations."""


@dataclass(frozen=True)
class Font:
    """One family in the list."""
    family: str
    source: str
    kind: str = OTHER
    scripts: tuple[str, ...] = ()
    files: tuple[Path, ...] = ()            # empty = not on this computer, or a font of the system
    size: int = 0
    licence: str = ""
    copyright: str = ""
    web: tuple[tuple[str, str, int, str], ...] = ()      # file name, address behind FILES_AT, bytes, SHA-256
    number: int = -1                        # place in the catalogue, where its picture is

    @property
    def here(self) -> bool:
        return self.source != WEB

    @property
    def key(self) -> str:
        return f"{self.source}:{self.family}"


# -- settings --------------------------------------------------------------------------------------
def clean_family(value: Any) -> str:
    """A family name, or "" for the font the program has always had."""
    text = re.sub(r"[\x00-\x1f\"';{}<>\\]", "", value if isinstance(value, str) else "").strip()
    return text[:120]


def clean_paths(value: Any, most: int = 50) -> list[str]:
    """Absolute paths, each one once."""
    out: list[str] = []
    for item in value if isinstance(value, (list, tuple)) else ():
        if isinstance(item, str) and item.strip() and os.path.isabs(item.strip()) and "\0" not in item and item.strip() not in out:
            out.append(item.strip())
    return out[:most]


def options_from(source: Any) -> dict[str, Any]:
    """All settings of the fonts, checked. ``source`` = Settings or a map."""
    def get(key: str) -> Any:
        return source.get(key) if isinstance(source, Mapping) else getattr(source, key, None)

    return {**{role: clean_family(get(role)) for role in ROLES}, "qt_font_files": clean_paths(get("qt_font_files")),
            "font_folders": clean_paths(get("font_folders"), 20), "font_web": get("font_web") is not False}


# -- places ----------------------------------------------------------------------------------------
def shipped() -> Path:
    """The ``fonts`` folder that came with the program, with catalogue, licences and pictures: the one that has them, else the first there is."""
    places = _places()
    return next((p for p in places if (p / CATALOGUE).is_file()), next((p for p in places if p.is_dir()), places[-1]))


def _places() -> list[Path]:
    """Next to the program, inside it, or in the source tree."""
    if getattr(sys, "frozen", False):
        return [Path(sys.executable).resolve().parent / FOLDER, Path(getattr(sys, "_MEIPASS", "")) / FOLDER]
    return [Path(__file__).resolve().parents[2] / FOLDER]


def roots() -> list[Path]:
    """All folders the program looks through by itself. Next to a one-file program somebody can put a folder of their own."""
    return [p for p in dict.fromkeys((shipped(), *_places(), loaded_dir())) if p.is_dir()]


def loaded_dir() -> Path:
    from . import config as cfg
    return Path(cfg.DATA_DIR) / OWN_FOLDER


def folder_name(family: str) -> str:
    """The folder of a family: letters and digits only, so it is allowed everywhere and never leaves ``fonts``."""
    return re.sub(r"[^0-9A-Za-z]+", "_", family).strip("_") or "font"


def files_in(folder: Path) -> tuple[Path, ...]:
    """The fonts of one folder, broken ones left out."""
    try:
        return tuple(sorted((p for p in folder.iterdir() if p.suffix.lower() in ff.ENDINGS and ff.whole(p)),
                            key=lambda p: ("-Regular" not in p.name, p.name)))
    except OSError:
        return ()


def files_of(family: str, known: Iterable[str] = ()) -> tuple[Path, ...]:
    """The files of a chosen family without reading a catalogue: this runs before the first window is there."""
    for root in roots():
        found = files_in(root / folder_name(family))
        if found:
            return found
    out = []
    for path in map(Path, known):
        try:
            if clean_family(ff.read_font(path).family) == family:         # the settings keep the cleaned name
                out.append(path)
        except (OSError, ff.NotAFont):
            continue
    return tuple(out) or _by_name().get(family, ())


def name_of(path: Path, family: str) -> str:
    """How a family in ``fonts`` is called. "Inter" calls itself "Inter 18pt", there the folder knows better."""
    folder = path.parent.name
    size = re.fullmatch(r"(.+) \d+pt", family)
    return size[1] if size and folder_name(size[1]) == folder else family


@lru_cache(maxsize=1)
def _by_name() -> dict[str, tuple[Path, ...]]:
    """``{family: files}`` of the folders of the program, read once. Only the names, so it is there at once."""
    found: dict[str, list[Path]] = {}
    for root in roots():
        for entry in _walk(root, lambda: False, ()):
            path = Path(entry.path)
            try:
                if ff.whole(path):
                    found.setdefault(clean_family(name_of(path, ff.read_font(path).family)), []).append(path)
            except (OSError, ff.NotAFont):
                continue
    return {name: tuple(sorted(paths, key=lambda p: ("-Regular" not in p.name, p.name))[:4]) for name, paths in found.items() if name}


def families() -> list[str]:
    """The names to choose from: everything in ``fonts`` and ``own_fonts`` but the small ones that only fill gaps."""
    return sorted((name for name in _by_name() if name not in GAP_FONTS), key=str.casefold)


def changed() -> None:
    """A font was loaded or deleted."""
    _by_name.cache_clear()


# -- the lists -------------------------------------------------------------------------------------
def catalogue(folder: Optional[Path] = None) -> list[Font]:
    """Everything the catalogue knows. What is here says so, and the folders decide about that, not the catalogue."""
    root = folder or shipped()
    try:
        rows = json.loads((root / CATALOGUE).read_text(encoding="utf-8"))["families"]
    except (OSError, ValueError, KeyError, TypeError):
        return []
    mine, out = loaded_dir(), []
    have: dict[str, tuple[str, tuple[Path, ...]]] = {}
    for place in (mine, *([folder] if folder else reversed([p for p in roots() if p != mine]))):
        with contextlib.suppress(OSError):
            have.update((p.name, (LOADED if place == mine else BUNDLED, files)) for p in place.iterdir() if p.is_dir() and (files := files_in(p)))
    for number, r in enumerate(rows):
        web = tuple((str(n), str(p), int(s), str(h)) for n, p, s, h in r["files"])
        font = Font(r["family"], WEB, r["kind"], tuple(r["scripts"]), (), sum(f[2] for f in web), r["licence"], r["copyright"], web, number)
        name = folder_name(font.family)
        if name in have:
            source, files = have[name]
            font = replace(font, source=source, files=files)
        out.append(font)
    return out


def _walk(folder: Path, stop: Callable[[], bool], skip: Collection[str]) -> Iterable[os.DirEntry]:
    todo = [str(folder)]
    while todo and not stop():
        try:
            with os.scandir(todo.pop()) as entries:
                for e in sorted(entries, key=lambda e: e.name):
                    if e.is_dir(follow_symlinks=False):
                        if e.path not in skip:
                            todo.append(e.path)
                    elif e.name.lower().endswith(ff.ENDINGS) and e.is_file():
                        yield e
        except OSError:
            continue


def _kind(path: Path, info: ff.FontInfo, known: Mapping[str, str]) -> str:
    """What the catalogue says, else the names of the folders (many collections are sorted that way), else the font itself."""
    if info.family.casefold() in known:
        return known[info.family.casefold()]
    words = {p.casefold() for p in path.parts[-4:-1]}
    for kind, names in ((MONO, {"mono", "monospace"}), (SERIF, {"serif"}), (SANS, {"sans", "sans-serif", "sans serif"}),
                        (HAND, {"hand", "handwriting", "script"}), (DISPLAY, {"display"})):
        if words & names:
            return kind
    return MONO if info.mono else OTHER


def scan(folders: Iterable[str | Path], cache: Path, known: Optional[Mapping[str, str]] = None, *, skip: Collection[str] = (),
         stop: Callable[[], bool] = lambda: False, progress: Callable[[int], None] = lambda n: None) -> tuple[list[Font], int]:
    """All families in these folders and how many files could not be read. Files that did not change are not read again.
    ``skip``: folders that are listed already, the loaded fonts."""
    old = safe_store.read_json(cache, {}, expect=dict) or {}
    before = old.get("files") if old.get("v") == VERSION and isinstance(old.get("files"), dict) else {}
    now: dict[str, list] = {}
    groups: dict[str, list[tuple[Path, ff.FontInfo, int]]] = {}
    broken, program = 0, roots()
    for folder in folders:
        for e in _walk(Path(folder), stop, skip):
            if len(now) >= MOST_FILES:
                break
            if e.path in now:
                continue
            try:
                st = e.stat()
                kept = before.get(e.path)
                if kept and kept[0] == st.st_mtime_ns and kept[1] == st.st_size:
                    info = ff.FontInfo(*kept[2][:5], tuple(kept[2][5]), *kept[2][6:]) if kept[2] else None
                else:
                    try:
                        info = ff.read_font(e.path)
                    except ff.NotAFont:
                        info = None
            except (OSError, TypeError, ValueError):
                broken += 1
                continue
            now[e.path] = [st.st_mtime_ns, st.st_size, [list(v) if isinstance(v, tuple) else v for v in info.__dict__.values()] if info else None]
            if info is None:
                broken += 1
            else:
                path = Path(e.path)
                name = name_of(path, info.family) if any(root in path.parents for root in program) else info.family
                groups.setdefault(name, []).append((path, info, st.st_size))
            if len(now) % 100 == 0:
                progress(len(now))
    if not stop() and now != before:
        with contextlib.suppress(OSError):          # a full disk: the list is right all the same, the next time takes longer
            safe_store.atomic_write_json(cache, {"v": VERSION, "files": now}, indent=None, keep_backup=False)
    out = []
    for family, members in groups.items():
        first = ff.first_of((p, i) for p, i, _s in members)
        assert first is not None
        path, info = first
        # one normal and one bold file are enough for a window; a family can have a hundred
        bold = min((m for m in members if not m[1].italic and 600 <= m[1].weight <= 800 and m[0] != path),
                   key=lambda m: (abs(m[1].weight - 700), len(m[0].name)), default=None)
        files = (path,) if bold is None else (path, bold[0])
        out.append(Font(family, OWN, _kind(path, info, known or {}), info.scripts, files, sum(s for p, _i, s in members if p in files),
                        info.licence, info.copyright))
    return sorted(out, key=lambda f: f.family.casefold()), broken


def merge(known: Iterable[Font], own: Iterable[Font], installed: Mapping[str, Iterable[str]] = {}) -> list[Font]:
    """One line for each family. ``installed``: the fonts of the system and their scripts. The first of these wins: with the program, loaded, own folder, system, catalogue."""
    best: dict[str, Font] = {}
    order = {s: i for i, s in enumerate(SOURCES)}
    listed = list(known)
    facts = {f.family.casefold(): f for f in listed}
    system = []
    for name, scripts in installed.items():
        same = facts.get(name.casefold())
        system.append(Font(name, INSTALLED, same.kind if same else OTHER, tuple(scripts) or (same.scripts if same else ())))
    for f in (*listed, *own, *system):
        have = best.get(f.family.casefold())
        if have is None or order[f.source] < order[have.source]:
            best[f.family.casefold()] = f
    return sorted(best.values(), key=lambda f: f.family.casefold())


def present(folders: Iterable[str | Path] = (), cache: Optional[Path] = None, *, stop: Callable[[], bool] = lambda: False) -> list[Font]:
    """Every family whose files are here: in the folders of the program and in ``folders``. Nothing of the system, nothing to be loaded."""
    from . import config as cfg

    known = [f for f in catalogue() if f.here]
    own, _broken = scan([*roots(), *folders], cache or Path(cfg.CACHE_DIR) / INDEX_FILE, {f.family.casefold(): f.kind for f in known},
                        skip=listed(known), stop=stop)
    return merge(known, own)


def listed(known: Iterable[Font]) -> set[str]:
    """Folders ``scan`` need not read again: the catalogue has told about them."""
    return {str(f.files[0].parent) for f in known if f.files}


def fits(font: Font, words: Iterable[str], kind: str = "", source: str = "", script: str = "") -> bool:
    name = font.family.casefold()
    return (not kind or font.kind == kind) and (not source or font.source == source) and (not script or script in font.scripts) \
        and all(w in name for w in words)


# -- which font writes what the chosen one cannot ---------------------------------------------------
def fallbacks(language: str) -> list[str]:
    """Names behind the chosen font, best first. Qt takes the first that has the letter, so no box stays empty."""
    first = [n for script in ff.needs(language) for n in FOR_SCRIPT.get(script, ())]
    rest = [n for names in FOR_SCRIPT.values() for n in names]
    return list(dict.fromkeys([*first, *ALWAYS, *rest]))


def chain(family: str, language: str, there: Callable[[str], bool] = lambda _n: True) -> list[str]:
    """The font families of the window. ``there``: is this one on the computer? Names that are not cost time in every lookup."""
    return [n for n in dict.fromkeys([family, *fallbacks(language)]) if n and (n == family or there(n))]


# -- loading one -----------------------------------------------------------------------------------
def licence_text(kind: str, holder: str, standard: Optional[Path] = None) -> str:
    """The licence as it has to lie next to the font: whose it is, then the text."""
    text = ((standard or shipped() / "licences") / STANDARD[kind]).read_text(encoding="utf-8")
    return (f"{holder}\n\n" if holder else "") + text


def _get(url: str, opener: Callable[..., Any], most: int) -> bytes:
    try:
        with opener(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=30) as r:
            data = r.read(most + 1)
    except urllib.error.HTTPError as exc:
        exc.close()
        raise Failed("fonts_gone" if exc.code in (400, 404, 410) else "fonts_no_net") from None
    except (OSError, ValueError, http.client.HTTPException) as exc:
        raise Failed("fonts_no_net") from exc
    if len(data) > most:
        raise Failed("fonts_wrong")
    return data


def _newer(font: Font, opener: Callable[..., Any]) -> dict[str, str]:
    """Google gives a font a new address with each new version. Where are the files of this family today?"""
    text = _get(LIST_URL + urllib.parse.quote_plus(font.family), opener, 3_000_000).decode("utf-8", "replace")
    try:
        refs = json.loads(text[text.index("{"):])["manifest"]["fileRefs"]
        return {str(r["filename"]).rsplit("/", 1)[-1]: str(r["url"]) for r in refs if str(r["url"]).startswith(FILES_AT)}
    except (ValueError, KeyError, TypeError):
        raise Failed("fonts_gone") from None


def load(font: Font, opener: Callable[..., Any] = urllib.request.urlopen, *, stop: Callable[[], bool] = lambda: False) -> Font:
    """Fetch a font of the catalogue into the data folder, with its licence. Raises ``Failed``."""
    got: list[tuple[str, bytes]] = []
    newer: Optional[dict[str, str]] = None
    for name, path, _size, checksum in font.web:
        if stop():
            raise Failed("fonts_stopped")
        if not re.fullmatch(r"[\w\-\[\], ]+\.(ttf|otf)", name, re.IGNORECASE):
            raise Failed("fonts_wrong")
        try:
            data = _get(FILES_AT + path, opener, MOST_BYTES)
            if hashlib.sha256(data).hexdigest() != checksum:
                raise Failed("fonts_wrong")
        except Failed as exc:
            if str(exc) != "fonts_gone":
                raise
            newer = _newer(font, opener) if newer is None else newer
            if name not in newer:
                if got:
                    break                       # the bold cut is gone, the normal one is enough
                raise
            data = _get(newer[name], opener, MOST_BYTES)
            try:                                # no checksum for this one, so look inside
                family = ff.read_font(io.BytesIO(data)).family
            except ff.NotAFont:
                raise Failed("fonts_wrong") from None
            if folder_name(font.family).casefold()[:4] != folder_name(family).casefold()[:4]:
                raise Failed("fonts_wrong") from None
        got.append((name, data))
    folder = loaded_dir() / folder_name(font.family)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / LICENCE_FILE).write_text(licence_text(font.licence, font.copyright), encoding="utf-8")
        for name, data in got:
            part = folder / (name + ".part")
            try:
                part.write_bytes(data)
                os.replace(part, folder / name)
            except OSError:
                with contextlib.suppress(OSError):
                    part.unlink(missing_ok=True)
                raise
    except OSError as exc:
        raise Failed("fonts_no_write") from exc
    changed()
    return replace(font, source=LOADED, files=files_in(folder), size=sum(len(d) for _n, d in got))


def remove(font: Font) -> Font:
    """Delete a loaded font again. Only what ``load`` puts into its folder, never anything else."""
    folder = loaded_dir() / folder_name(font.family)
    for name in (*(f[0] for f in font.web), LICENCE_FILE):
        (folder / name).unlink(missing_ok=True)
    try:
        folder.rmdir()
    except OSError:
        pass                    # somebody put something else there
    changed()
    return replace(font, source=WEB, files=(), size=sum(f[2] for f in font.web))
