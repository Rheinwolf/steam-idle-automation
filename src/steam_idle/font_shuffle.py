"""Another font every now and then (v3.6.6). When it is due, which one comes next, and what is remembered. No window in here.

One's own choice (``qt_font`` and its sisters) is never touched. The font that was drawn lies in a small file of its own, so switching
this off, or that file getting lost, simply brings one's own fonts back. Nothing is loaded from the internet: only fonts that are on
this computer already take part.
"""
from __future__ import annotations

import calendar
import contextlib
import random
import time
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import font_files as ff, font_store as fs, safe_store

FILE = "font_shuffle.json"
UNITS = ("minutes", "hours", "days", "weeks", "months")
SECONDS = {"minutes": 60, "hours": 3600, "days": 86_400, "weeks": 604_800}
EVERY = (1, 999)
PROGRAM, FAVOURITES, PC, ALL = SOURCES = ("program", "favourites", "pc", "all")
WHERE = {PROGRAM: (fs.BUNDLED, fs.LOADED), PC: (fs.INSTALLED, fs.OWN), ALL: (fs.BUNDLED, fs.LOADED, fs.OWN, fs.INSTALLED)}
ONE, TITLES, MIXED = PARTS = ("one", "titles", "mixed")
ENOUGH = 3                      # fonts to shuffle
MOST_FAVOURITES = 500
MOST_SEEN = 5000
SAMPLE = 200                    # longest test text


# -- settings --------------------------------------------------------------------------------------
def options_from(source: Any) -> dict[str, Any]:
    """All settings of the shuffle and of the test text, checked. ``source`` = Settings or a map."""
    def get(key: str) -> Any:
        return source.get(key) if isinstance(source, Mapping) else getattr(source, key, None)

    def one_of(key: str, allowed: tuple[str, ...], usual: str) -> str:
        return get(key) if get(key) in allowed else usual

    def number(key: str, low: int, high: int, usual: int) -> int:
        value = get(key)
        return max(low, min(high, int(value))) if isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) < 1e9 else usual

    kinds, sample = get("font_shuffle_kinds"), get("font_sample")
    return {
        "font_shuffle": get("font_shuffle") is True,
        "font_shuffle_every": number("font_shuffle_every", *EVERY, 1),
        "font_shuffle_unit": one_of("font_shuffle_unit", UNITS, "days"),
        "font_shuffle_from": one_of("font_shuffle_from", SOURCES, PROGRAM),
        "font_shuffle_parts": one_of("font_shuffle_parts", PARTS, ONE),
        "font_shuffle_kinds": [k for k in fs.KINDS if k in kinds] if isinstance(kinds, (list, tuple)) else list(fs.KINDS),
        "font_shuffle_start": get("font_shuffle_start") is True,
        "font_shuffle_fair": get("font_shuffle_fair") is not False,
        "font_shuffle_tell": get("font_shuffle_tell") is not False,
        "font_favourites": clean_names(get("font_favourites")),
        "font_sample": "".join(c for c in sample if c.isprintable())[:SAMPLE] if isinstance(sample, str) else "",
        "font_sample_size": number("font_sample_size", 8, 72, 22),
        "font_sample_list": get("font_sample_list") is True,
    }


def clean_names(value: Any) -> list[str]:
    names = (fs.clean_family(v) for v in value) if isinstance(value, (list, tuple)) else ()
    return list(dict.fromkeys(n for n in names if n))[:MOST_FAVOURITES]


# -- what is remembered ----------------------------------------------------------------------------
def _file(folder: Optional[Path] = None) -> Path:
    from . import config as cfg
    return Path(folder or cfg.DATA_DIR) / FILE


def load(folder: Optional[Path] = None) -> dict[str, Any]:
    """``last`` = when it changed, ``now`` = which font each part got, ``files`` = theirs from own folders, ``seen`` = already had."""
    raw = safe_store.read_json(_file(folder), {}, expect=dict) or {}
    last, now = raw.get("last"), raw.get("now")
    return {
        "last": float(last) if isinstance(last, (int, float)) and not isinstance(last, bool) and 0 < last < 1e11 else 0.0,
        "now": {r: fs.clean_family(now[r]) for r in fs.ROLES if fs.clean_family(now.get(r))} if isinstance(now, dict) else {},
        "files": fs.clean_paths(raw.get("files")),
        "language": raw["language"] if isinstance(raw.get("language"), str) else "",
        "seen": [s for s in raw["seen"] if isinstance(s, str)][-MOST_SEEN:] if isinstance(raw.get("seen"), list) else [],
    }


def current(options: Any, language: str, folder: Optional[Path] = None) -> Optional[dict[str, Any]]:
    """What the shuffle has drawn, for the start of the program. ``None`` = one's own fonts: it is off, or the language is another now."""
    state = load(folder) if getattr(options, "font_shuffle", False) else None
    return state if state and state["now"] and state["language"] == language else None


def save(state: Mapping[str, Any], folder: Optional[Path] = None) -> None:
    with contextlib.suppress(OSError):      # a full disk: it still counts until the program ends
        safe_store.atomic_write_json(_file(folder), dict(state), keep_backup=False)


# -- when ------------------------------------------------------------------------------------------
def next_at(last: float, every: int, unit: str) -> float:
    if unit != "months":
        return last + every * SECONDS[unit]
    day = datetime.fromtimestamp(last)
    year, month = divmod(day.year * 12 + day.month - 1 + every, 12)
    if year > 9998:
        return last + every * 30 * 86_400
    return day.replace(year=year, month=month + 1, day=min(day.day, calendar.monthrange(year, month + 1)[1])).timestamp()


def wait(state: Mapping[str, Any], options: Mapping[str, Any], now: Optional[float] = None) -> float:
    """Seconds until the next font, 0 = now. However long the program was off, that is one change and not a hundred."""
    now = time.time() if now is None else now
    if not state["now"] or not state["last"] or state["last"] > now + 60:       # the clock of the PC was wrong: begin again
        return 0.0
    return max(0.0, next_at(state["last"], options["font_shuffle_every"], options["font_shuffle_unit"]) - now)


# -- which -----------------------------------------------------------------------------------------
def pool(fonts: Iterable[fs.Font], options: Mapping[str, Any], language: str) -> list[fs.Font]:
    """The fonts that may come. One that cannot write the language never does, not even as a favourite. Of those with the program, hardly
    any can write Arabic and none Chinese, Japanese or Korean (each would be many megabytes). Then the others on this computer join in."""
    source, names = options["font_shuffle_from"], {n.casefold() for n in options["font_favourites"]}
    kinds = options["font_shuffle_kinds"] or fs.KINDS
    fonts, out = list(fonts), []
    if source == PROGRAM and few(fonts, language):
        source = ALL
    for font in fonts:
        if not font.here or font.family in fs.GAP_FONTS or not ff.covers(font.scripts, language):
            continue
        if source == FAVOURITES:
            if fs.clean_family(font.family).casefold() in names:
                out.append(font)
        elif font.source in WHERE[source] and font.kind in kinds:
            out.append(font)
    return out


def few(fonts: Iterable[fs.Font], language: str) -> bool:
    """Too few with the program for a shuffle that deserves the name?"""
    return sum(f.source in WHERE[PROGRAM] and f.family not in fs.GAP_FONTS and ff.covers(f.scripts, language) for f in fonts) < ENOUGH


def order(fonts: Iterable[fs.Font], seen: Iterable[str], current: str, fair: bool, rng: Optional[random.Random] = None) -> list[fs.Font]:
    """Shuffled: those that have not been there yet first, the one that is there now last."""
    out = list(fonts)
    (rng or random).shuffle(out)
    had = set(seen) if fair else set()
    return sorted(out, key=lambda f: (fs.clean_family(f.family) == current, f.family in had))


def draw(fonts: Iterable[fs.Font], options: Mapping[str, Any], language: str, state: Mapping[str, Any], good: Callable[[fs.Font], bool],
         rng: Optional[random.Random] = None, now: Optional[float] = None, own: Mapping[str, str] = {}) -> Optional[dict[str, Any]]:
    """The next state, or ``None`` when no font fits. ``good`` has a close look at a font: is it readable, does it have every letter?
    ``own`` = what each part has without the shuffle: drawn first of all, one's own font would look as if nothing had happened."""
    may = pool(fonts, options, language)
    seen, before = list(state["seen"]), state["now"]
    fair = options["font_shuffle_fair"]
    if fair and may and {f.family for f in may} <= set(seen):
        gone = {f.family for f in may}
        seen = [s for s in seen if s not in gone]       # everyone had a turn: a new round
    parts, looked = options["font_shuffle_parts"], {}
    roles = {ONE: (fs.TEXT,), TITLES: (fs.TITLE,), MIXED: fs.ROLES}[parts]
    chosen: dict[str, fs.Font] = {}
    for role in roles:
        fixed = role == fs.FIXED
        taken = {f.family for f in chosen.values()}
        for font in order((f for f in may if (f.kind == fs.MONO) == fixed or parts != MIXED), seen, before.get(role) or own.get(role, ""), fair, rng):
            if font.family in taken:
                continue
            if font.key not in looked:
                looked[font.key] = good(font)
            if looked[font.key]:
                chosen[role] = font
                break
    if not chosen:
        return None
    names = {r: fs.clean_family(f.family) for r, f in chosen.items()}
    if parts == ONE:
        names |= {fs.TITLE: names[fs.TEXT], fs.LIST: names[fs.TEXT]}
    used = list(dict.fromkeys(f.family for f in chosen.values()))
    return {"last": time.time() if now is None else now, "now": names,
            "files": [str(p) for f in chosen.values() if f.source == fs.OWN for p in f.files],
            "seen": [s for s in seen if s not in used][-MOST_SEEN + len(used):] + used if fair else []}


def letters(texts: Mapping[str, Any]) -> str:
    """Every letter and digit the texts of a language are written with. One that hardly ever turns up (a foreign name) does not count,
    except among thousands of characters, where that is normal."""
    count: Counter[str] = Counter()

    def read(value: Any) -> None:
        if isinstance(value, str):
            count.update(value)
        elif isinstance(value, Mapping):
            for v in value.values():
                read(v)
        elif isinstance(value, (list, tuple)):
            for v in value:
                read(v)

    read(texts)
    return "".join(sorted(c for c, n in count.items() if (n > 2 or ord(c) >= 0x2E80) and not 0x2000 <= ord(c) < 0x2C00
                          and not 0xFE00 <= ord(c) <= 0xFE0F and (unicodedata.category(c)[0] in "LM" or unicodedata.category(c) == "Nd")))


def alphabet(found: str) -> str:
    """The letters of a language to try a font with: A to Z and its own, those of another script first."""
    own = [c for c in found if c.isalpha() and not c.isascii()]
    other = "".join(c for c in own if not unicodedata.name(c, "").startswith("LATIN"))
    latin = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz" + "".join(c for c in own if c not in other)
    return (f"{other[:SAMPLE - len(latin) - 1]} {latin}" if other else latin)[:SAMPLE]
