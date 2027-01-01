"""Is every language there everywhere (v3.6.3)? A language is never half there: whoever adds one adds all of this.

    python packaging/language_complete.py          every language in every place
    python packaging/language_complete.py id vi    only these

The list for a new language is PLACES below, from top to bottom; tests/test_language_complete.py runs it, so a language with a
gap turns the tests red. What a language needs is decided in ``places_of()``, and ``languages.areas_of()`` for the texts of
the program itself. Not in this repository, so nothing checks it: the forms of the feedback repository and the language's own
section on Discord (made from ``discord_texts.py`` once the version is out).
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections.abc import Callable
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "packaging"), str(ROOT / "src"), str(ROOT / "integrations" / "steam-deck" / "py_modules")]

import languages  # noqa: E402

DOCS, WIKI = ROOT / "docs" / "i18n", ROOT / "docs" / "wiki"
ANDROID = ROOT / "mobile" / "android-native" / "app" / "src" / "main"
APPLE = ROOT / "mobile" / "ios-native"
PROSE = 60          # an English line longer than this that stands in a translation word for word was forgotten
HEAD = re.compile(r"^(?:## \[(\d+\.\d+\.\d+)\]|\| (\d+\.\d+\.\d+) \| .+ \| ✅ \|$)", re.M)      # change logs, the roadmap


def english(page: str) -> Path:
    """The English page to a translated one: some lie in docs/ or .github/, so that the main folder stays short."""
    return next((p for p in (ROOT / page, ROOT / "docs" / page, ROOT / ".github" / page) if p.is_file()), ROOT / page)


def versions(path: Path) -> set[str]:
    return {log or road for log, road in HEAD.findall(read(path))}


@cache
def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def missing(path: Path, *words: str) -> list[str]:
    """What of ``words`` this file does not have."""
    text = read(path)
    return [f"{path.relative_to(ROOT).as_posix()}: {word} is missing" for word in words if word not in text]


def names() -> dict[str, str]:
    return {row["code"]: row["name"] for row in languages.catalog()}


@cache
def prose(path: Path) -> set[str]:
    """The sentences of a page: no code, no links, no tables of names."""
    out, code = set(), False
    for line in read(path).splitlines():
        code ^= line.lstrip().startswith("```")
        plain = re.sub(r"`[^`]*`|\]\([^)]*\)|https?://\S+|<[^>]+>", "", line)
        if not code and len(re.findall(r"\b[a-z]{2,}\b", plain)) >= 8 and len(plain) > PROSE and " · [" not in line:
            out.add(line.strip())
    return out


def translated(english: Path, own: Path) -> list[str]:
    if not own.is_file():
        return [f"{own.relative_to(ROOT).as_posix()} is missing"]
    left = prose(english) & prose(own)
    return [f"{own.relative_to(ROOT).as_posix()}: still English: {line[:90]}" for line in sorted(left)]


# -- the places ----------------------------------------------------------------------

@cache
def texts() -> list[str]:
    return languages.problems()


def program(code: str) -> list[str]:
    return [line for line in texts() if line.startswith((f"{code}:", f"{code}.json"))]


def github(code: str) -> list[str]:
    out: list[str] = []
    for page in sorted({p.name for p in DOCS.glob("*/*.md")}):
        own = DOCS / code / page
        out += translated(english(page), own)
        out += [f"{own.relative_to(ROOT).as_posix()}: v{v} is missing" for v in sorted(versions(english(page)) - versions(own))]
        if page.startswith("CHANGELOG"):
            continue
        for other in (english(page), *DOCS.glob(f"*/{page}")):        # the row of languages at the top
            if other != own:
                out += missing(other, f"]({os.path.relpath(DOCS, other.parent) if other == english(page) else '..'}/{code}/{page})".replace("\\", "/"))
    return out


def dialect_page(code: str) -> list[str]:
    """Where a dialect is explained (v3.8.1): in the wiki of its language, with a picture. The README of its language has a few lines
    that lead there. It has no README of its own and stands in no row of languages."""
    parent = next((row.get("dialect_of") for row in languages.catalog() if row["code"] == code), "") or languages.RESERVE
    page, shot = f"{parent}-Dialects", f"docs/screenshots/{code}/playtime.webp"
    home = WIKI / ("Home.md" if parent == languages.RESERVE else f"{parent}-Home.md")
    front = ROOT / "README.md" if parent == languages.RESERVE else DOCS / parent / "README.md"
    out = [] if (ROOT / shot).is_file() else [f"{shot} is missing: run docs/readme_screenshots.py {code}"]
    out += missing(WIKI / f"{page}.md", f"\n## {names()[code]}\n", f"main/{shot})")
    return out + missing(front, f"/wiki/{page})", f"**{names()[code]}**") + missing(home, f"]({page}")


def pictures(code: str) -> list[str]:
    folder = ROOT / "docs" / "screenshots"
    return [f"docs/screenshots/{code}/{p.name} is missing" for p in sorted((folder / "de").iterdir()) if not (folder / code / p.name).is_file()]


def privacy(code: str) -> list[str]:
    """One file for all languages: the row at the top names them, then one section each."""
    out = []
    for page in ("PRIVACY-Android.md", "PRIVACY-iPhone.md"):
        out += missing(ROOT / "docs" / page, names()[code].replace("Brasil", "BR"))
        if len(re.findall(r"^#{1,2} ", read(ROOT / "docs" / page), re.M)) < len([c for c in names() if "privacy" in places_of(c)]) + 1:
            out.append(f"docs/{page}: a section is missing")
    return out


def wiki(code: str) -> list[str]:
    prefixes = tuple(f"{c}-" for c in names())
    out = []
    for page in sorted(WIKI.glob("*.md")):
        if not page.name.startswith((*prefixes, "_")):
            out += translated(page, WIKI / f"{code}-{page.name}")
    for page in (WIKI / "_Sidebar.md", WIKI / "Home.md", *(WIKI / f"{c}-Home.md" for c in names() if c not in ("en", code))):
        out += missing(page, f"]({code}-Home)") if page.is_file() else []
    from steam_idle import mcp_core
    out += [] if code in mcp_core.WIKI_LANGS else [f"src/steam_idle/mcp_core.py: WIKI_LANGS without {code}"]
    return out + missing(ROOT / "docs" / "wiki" / "Developer-Guide.md", f" {code}")


def change_log_window(code: str) -> list[str]:
    from steam_idle import changelog
    kotlin = ANDROID / "kotlin/io/github/rheinwolf/steamidle/remote/core/ChangeLog.kt"
    return ([] if code in changelog.LANGUAGES else [f"src/steam_idle/changelog.py: LANGUAGES without {code}"]) + missing(kotlin, f'"{code}"')


def phones(code: str) -> list[str]:
    import gen_mobile_strings as gen
    keys = {line.split("\t", 1)[0] for line in read(languages.STRINGS / "en.tsv").splitlines() if "\t" in line}
    own = {line.split("\t", 1)[0]: line.partition("\t")[2] for line in read(languages.STRINGS / f"{code}.tsv").splitlines()}
    out = [f"mobile/shared/strings/{code}.tsv: {key} is missing" for key in sorted(keys) if not own.get(key, "").strip()]
    if code in languages.dialects():        # phones do not know dialects: both apps read this list, and speak like the language
        return out + missing(languages.DIALECTS, f"{code}\t")
    for folder in (ANDROID / "res" / f"values-{gen.ANDROID_LANG.get(code, code)}", APPLE / "Localized" / f"{gen.APPLE_LANG.get(code, code)}.lproj"):
        out += [] if folder.is_dir() else [f"{folder.relative_to(ROOT).as_posix()} is missing: run packaging/gen_mobile_strings.py"]
    out += missing(ANDROID / "kotlin/io/github/rheinwolf/steamidle/remote/core/Voice.kt", f'"{code}" to "')
    return out + missing(APPLE / "SIARemote/Core/L10n.swift", f'"{code}"') + missing(APPLE / "SIARemote/Core/Voice.swift", f'("{code}", "')


def browser(code: str) -> list[str]:
    if code in languages.dialects():        # browsers do not know dialects: they stand in one file, for the settings of the extension
        return missing(ROOT / "integrations" / "browser-extension" / "lib" / "dialects.js", f'"{code}": {{')
    folder = ROOT / "integrations" / "browser-extension" / "_locales"
    english = json.loads(read(folder / "en" / "messages.json"))
    own = json.loads(read(folder / code.replace("-", "_") / "messages.json") or "{}")
    return [f"browser extension, {code}: {key} is missing" for key in sorted(set(english) - set(own))]


def claude_plugin(code: str) -> list[str]:
    path = ROOT / "integrations" / "claude-plugin" / "hooks" / "texts.ts"
    return [] if re.search(rf"^  '?{re.escape(code)}'?: row\(", read(path), re.M) else [f"{path.relative_to(ROOT).as_posix()}: {code} is missing"]


def steam_deck(code: str) -> list[str]:
    from sia_deck import store
    folder = ROOT / "integrations" / "steam-deck"
    texts = json.loads(read(folder / "src" / "texts.json"))
    out = [f"steam deck, {code}: {key} is missing" for key in texts["en"] if not texts.get(code, {}).get(key)]
    out += [] if code in store.LANGUAGES else [f"integrations/steam-deck/py_modules/sia_deck/store.py: LANGUAGES without {code}"]
    return out + missing(folder / "src" / "i18n.ts", names()[code]) + missing(folder / "dist" / "index.js", names()[code])


def discord(code: str) -> list[str]:
    import discord_texts
    out = [] if f"docs/i18n/{code}/" in {row.folder for row in discord_texts.LANGUAGES} else [f"packaging/discord_texts.py: LANGUAGES without {code}"]
    return out + ([] if code in discord_texts.MORE else [f"packaging/discord_texts.py: MORE without {code}"])


PLACES: dict[str, Callable[[str], list[str]]] = {
    "program": program,                         # languages/<code>.json with the Setups; packaging/setup_languages/<code>.isl if Inno Setup has none
    "github": github,                           # docs/i18n/<code>/: README, change logs and every other page; the rows of languages
    "dialect page": dialect_page,               # only dialects: a section in docs/wiki/<language>-Dialects.md, a few lines in the README of the language
    "pictures": pictures,                       # docs/screenshots/<code>/ for the README
    "privacy": privacy,                         # docs/PRIVACY-*.md
    "wiki": wiki,                               # docs/wiki/<code>-*.md, the side bar, the start pages, the help for AI assistants
    "change log window": change_log_window,     # which translations the program and the Android app look for
    "phones": phones,                           # mobile/shared/strings/<code>.tsv, then gen_mobile_strings.py; voice commands
    "browser": browser,                         # packaging/browser_l10n.py
    "claude plugin": claude_plugin,
    "steam deck": steam_deck,                   # then: npm run build
    "discord": discord,
}


def places_of(code: str) -> set[str]:
    """The places a language must be in to count as complete: every one. A dialect (v3.6.9) has no README, no wiki, no change
    logs and no section on Discord of its own, there its language speaks for it and explains it."""
    if code == languages.RESERVE:
        return set()
    return {"program", "dialect page", "phones", "browser", "claude plugin", "steam deck"} if code in languages.dialects() else set(PLACES) - {"dialect page"}


def gaps(code: str) -> list[str]:
    return [line for place, look in PLACES.items() if place in places_of(code) for line in look(code)]


def main(argv: list[str]) -> int:
    bad, codes = 0, languages.codes()
    if unknown := sorted(set(argv) - set(codes)):
        raise SystemExit(f"not in languages/catalog.json: {', '.join(unknown)}")
    for code in [code for code in codes if not argv or code in argv]:      # the catalog's own words become paths, never what was typed
        found = gaps(code)
        bad += len(found)
        print(f"{code}: {'complete' if not found else f'{len(found)} gaps'}", *(f"  {line}" for line in found[:20]), sep="\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
