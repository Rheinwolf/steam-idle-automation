"""What is inside a font file (v3.6.1): its name, its weight and which scripts it can write.

Plain Python and nothing else: the list of an own folder with thousands of fonts is read in the background, without the
window and without telling the system about any of them. The generator of the catalogue (``packaging/gen_fonts.py``) uses
the same code, so both say the same about a font.
"""
from __future__ import annotations

import struct
import unicodedata
from bisect import bisect_right
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO, Iterable, Optional

from .env_paths import absolute

ENDINGS = (".ttf", ".otf", ".ttc", ".otc")
_MOST = 40_000_000          # a table larger than that is a broken file

# A font counts for a script when it has all of these letters. They are the ones that tell scripts apart, not all of them.
PROBES: dict[str, str] = {
    "basic": "AZaz09",
    "latin": "AZaz09äöüßéèêñçãõÄÖÜ",
    "latin_ext": "ąćęłńóśźżğışİőűčřžůă",
    "vietnamese": "ăâđêôơưạảấậẽệịọộớợụứỹ",
    "greek": "αβγδωΑΩάέώ",
    "cyrillic": "абвгдяюёйщъыАЯ",
    "cyrillic_ext": "іїєґІЇЄҐ",
    "arabic": "ابتجحدرسعفقكلمنهوي",
    "urdu": "ٹڈڑںھہےگچپ",
    "hebrew": "אבגדהוזחלםתש",
    "devanagari": "अआकखगनमरहािी्",
    "bengali": "অআকখগনমরহািী্",
    "gurmukhi": "ਅਆਕਖਗਨਮਰਹਾਿੀ",
    "gujarati": "અઆકખગનમરહાિી",
    "tamil": "அஆகஙசநமரனாிீ",
    "telugu": "అఆకఖగనమరహాిీ",
    "kannada": "ಅಆಕಖಗನಮರಹಾಿೀ",
    "malayalam": "അആകഖഗനമരഹാിീ",
    "sinhala": "අආකගනමරහාිී",
    "thai": "กขคงนมรสหอะาิ",
    "lao": "ກຂຄງນມຣສຫອະາ",
    "khmer": "កខគងនមរសហអា",
    "myanmar": "ကခဂငနမရသဟအာ",
    "georgian": "აბგდევზთიკ",
    "armenian": "աբգդեզէըԱԲ",
    "ethiopic": "ሀለመሰረበተነአከ",
    "japanese": "あいうアイウ日本語設定時間",
    "korean": "가나다한국어설정시간",
    "chinese_s": "设置时间游戏简体语",
    "chinese_t": "設定時間遊戲繁體語",
}

# What a language needs. One that is missing here is written in Latin letters, which is right for most of the world.
NEEDS: dict[str, tuple[str, ...]] = {
    "en": ("basic",), "de": ("latin",), "fr": ("latin",), "es": ("latin",), "it": ("latin",), "pt-BR": ("latin",), "nl": ("latin",),
    "id": ("basic",), "ms": ("basic",), "sw": ("basic",), "fil": ("basic",), "vi": ("vietnamese",), "el": ("greek",),
    "ru": ("cyrillic",), "bg": ("cyrillic",), "uk": ("cyrillic", "cyrillic_ext"), "ja": ("japanese",), "ko": ("korean",),
    "zh-CN": ("chinese_s",), "zh-TW": ("chinese_t",), "ar": ("arabic",), "fa": ("arabic",), "ur": ("arabic", "urdu"), "he": ("hebrew",),
    "hi": ("devanagari",), "mr": ("devanagari",), "ne": ("devanagari",), "bn": ("bengali",), "pa": ("gurmukhi",), "gu": ("gujarati",),
    "ta": ("tamil",), "te": ("telugu",), "kn": ("kannada",), "ml": ("malayalam",), "si": ("sinhala",), "th": ("thai",), "lo": ("lao",),
    "km": ("khmer",), "my": ("myanmar",), "ka": ("georgian",), "hy": ("armenian",), "am": ("ethiopic",),
}
_OTHER = ("latin", "latin_ext")


class NotAFont(ValueError):
    """The file is broken, or it is something else with the ending of a font."""


@dataclass(frozen=True)
class FontInfo:
    family: str
    style: str
    weight: int                 # 400 = normal, 700 = bold
    italic: bool
    mono: bool
    scripts: tuple[str, ...]
    copyright: str = ""
    licence: str = ""           # what the file itself says about its licence


def needs(language: str) -> tuple[str, ...]:
    """What the file of the language says, else what we know about it, else the letters of its own name (v3.6.5)."""
    from . import language_files

    about = language_files.catalog().get(language)
    said = tuple(s for s in about.scripts if s in PROBES) if about else ()
    return said or NEEDS.get(language) or NEEDS.get(language.split("-")[0]) or (script_of(about.name) if about else ()) or _OTHER


def script_of(text: str) -> tuple[str, ...]:
    """The script most letters of a name are in; () for Latin ones. By the names Unicode gives them: "THAI CHARACTER KO KAI"."""
    found = [unicodedata.name(c, "").split(" ", 1)[0].casefold() for c in text if c.isalpha()]
    word = max(found, key=found.count, default="")
    return ("japanese",) if word in ("hiragana", "katakana") else ("korean",) if word == "hangul" else ("chinese_s",) if word == "cjk" \
        else (word,) if word in PROBES and word != "latin" else ()


def covers(scripts: Iterable[str], language: str) -> bool:
    """Can a font with these scripts write everything of this language?"""
    return set(needs(language)) <= set(scripts)


def _tables(f: BinaryIO) -> dict[bytes, tuple[int, int]]:
    f.seek(0)
    head = f.read(16)
    start = 0
    if head[:4] == b"ttcf":                     # several fonts in one file: the first one speaks for all
        start = struct.unpack(">I", head[12:16])[0]
        f.seek(start)
        head = f.read(12)
    if head[:4] not in (b"\0\1\0\0", b"OTTO", b"true"):
        raise NotAFont("no font")
    count = struct.unpack(">H", head[4:6])[0]
    f.seek(start + 12)
    raw = f.read(16 * count)
    return {raw[i:i + 4]: struct.unpack(">II", raw[i + 8:i + 16]) for i in range(0, len(raw) - 15, 16)}


def whole(path: Path) -> bool:
    """A quick look, a few hundred bytes: is it a font, and is its end there? For lists that must not wait."""
    try:
        with open(path, "rb") as f:
            tables = _tables(f)
            size = f.seek(0, 2)
    except (OSError, NotAFont, struct.error):
        return False
    return bool(tables) and all(at + length <= size for at, length in tables.values())


def _table(f: BinaryIO, tables: dict[bytes, tuple[int, int]], tag: bytes) -> bytes:
    at, size = tables.get(tag, (0, 0))
    if not size or size > _MOST:
        return b""
    f.seek(at)
    return f.read(size)


def _names(raw: bytes) -> dict[int, str]:
    """The texts of the font, English ones first."""
    if len(raw) < 6:
        return {}
    count, texts = struct.unpack(">HH", raw[2:6])
    best: dict[int, tuple[int, str]] = {}
    for i in range(count):
        entry = raw[6 + 12 * i:18 + 12 * i]
        if len(entry) < 12:
            break
        platform, _encoding, language, name, size, at = struct.unpack(">6H", entry)
        data = raw[texts + at:texts + at + size]
        if platform in (0, 3):
            text, rank = data.decode("utf-16-be", "replace"), 3 if language == 0x409 else 1
        elif platform == 1:
            text, rank = data.decode("mac_roman", "replace"), 2 if language == 0 else 0
        else:
            continue
        text = text.replace("\0", "").strip()
        if text and rank > best.get(name, (-1, ""))[0]:
            best[name] = (rank, text)
    return {name: text for name, (_rank, text) in best.items()}


class _Letters:
    """Which characters the font has: a sorted list of ranges."""

    def __init__(self, raw: bytes) -> None:
        self.starts: list[int] = []
        self.ends: list[int] = []
        found: dict[int, bytes] = {}
        for i in range(struct.unpack(">H", raw[2:4])[0] if len(raw) >= 4 else 0):
            entry = raw[4 + 8 * i:12 + 8 * i]
            if len(entry) < 8:
                break
            platform, _encoding, at = struct.unpack(">HHI", entry)
            if platform in (0, 3) and len(raw) >= at + 4:
                found[struct.unpack(">H", raw[at:at + 2])[0]] = raw[at:]
        if 12 in found:
            self._twelve(found[12])
        elif 4 in found:
            self._four(found[4])

    def _add(self, start: int, end: int) -> None:
        if start <= end:
            self.starts.append(start)
            self.ends.append(end)

    def _twelve(self, raw: bytes) -> None:
        count = struct.unpack(">I", raw[12:16])[0]
        for start, end, _glyph in struct.iter_unpack(">III", raw[16:16 + 12 * count]):
            self._add(start, end)

    def _four(self, raw: bytes) -> None:
        n = struct.unpack(">H", raw[6:8])[0] // 2
        ends = struct.unpack(f">{n}H", raw[14:14 + 2 * n])
        starts = struct.unpack(f">{n}H", raw[16 + 2 * n:16 + 4 * n])
        for start, end in zip(starts, ends):
            if start != 0xFFFF:
                self._add(start, end)

    def has(self, char: str) -> bool:
        code = ord(char)
        i = bisect_right(self.starts, code) - 1
        return i >= 0 and code <= self.ends[i]


def read_font(source: Path | str | BinaryIO) -> FontInfo:
    """Raises ``NotAFont`` for a broken file or no full path, and ``OSError`` for a file that cannot be opened."""
    if isinstance(source, (str, Path)):
        path = absolute(str(source))
        if not path:
            raise NotAFont("not a full path")
        with open(path, "rb") as f:
            return read_font(f)
    try:
        tables = _tables(source)
        names = _names(_table(source, tables, b"name"))
        letters = _Letters(_table(source, tables, b"cmap"))
        os2, post = _table(source, tables, b"OS/2"), _table(source, tables, b"post")
        weight = struct.unpack(">H", os2[4:6])[0] if len(os2) >= 6 else 400
        chosen = struct.unpack(">H", os2[62:64])[0] if len(os2) >= 64 else 0
        fixed = len(post) >= 16 and struct.unpack(">I", post[12:16])[0] != 0
    except (struct.error, IndexError, MemoryError) as exc:
        raise NotAFont(str(exc)) from exc
    family = names.get(16) or names.get(1) or ""
    if not family or not letters.starts:
        raise NotAFont("no name or no letters")
    style = names.get(17) or names.get(2) or ""
    return FontInfo(family[:120], style[:80], weight if 1 <= weight <= 1000 else 400, bool(chosen & 1) or "italic" in style.casefold(), fixed,
                    tuple(s for s, probe in PROBES.items() if all(letters.has(c) for c in probe)),
                    names.get(0, "")[:300], (names.get(13) or names.get(14) or "")[:300])


def sample(scripts: Iterable[str], language: str, text: str) -> str:
    """What a preview shows: ``text`` where the font can write the language, else letters it really has."""
    have = tuple(scripts)
    if covers(have, language) or not have:
        return text
    return "Aa Bb Cc 123" if have[0] == "basic" else " ".join(PROBES[have[0]][:10])


def first_of(paths: Iterable[tuple[Path, FontInfo]]) -> Optional[tuple[Path, FontInfo]]:
    """The file of a family that stands for it: upright and closest to the normal weight."""
    return min(paths, key=lambda p: (p[1].italic, abs(p[1].weight - 400), len(p[0].name)), default=None)
