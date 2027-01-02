"""Everything around the language files in ``languages/``. What is in the folder is what there is (v3.6.5), there is no list of languages.

    python packaging/languages.py check         every language complete, same {placeholders}, no key twice, generated files fresh
    python packaging/languages.py new sv Svenska Swedish      languages/sv.json with the English texts, ready to be translated
    python packaging/languages.py open id       what is still missing in languages/id.json or still reads as in English
    python packaging/languages.py fold          takes src/steam_idle/i18n_*.py (TEXTS = {language: {key: text}}) into the files
    python packaging/languages.py put folder    copies the files next to a built program (a folder in this repository)
    python packaging/languages.py write         sorts the files and writes what comes from them: the Setup (.isi, .dart), the phone texts

A new language: ``new``, translate, ``write``, ``check``. No code. The first line of a file (``about``) says what the program has to know:
``name`` in the language itself, ``english``, ``locales`` = what Windows, macOS and Linux call it, ``steam`` = Steam's name for it, and where it
is so ``decimal_comma`` (1,5) and ``right_to_left``.
What else a language needs before it counts as complete (GitHub, wiki, phones, …): ``language_complete.py``.

A dialect (v3.6.9) also says ``dialect_of``: "de". It stands behind all languages and in a list of its own, nothing suggests it, the Setup does not
ask about it and always brings it along, and a text it lacks is shown in that language before it is shown in English.

``phone_shared.json`` names the texts that the phone apps have in common with the PC. ``write`` puts them into
``mobile/shared/strings/*.tsv``; afterwards run ``gen_mobile_strings.py``.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import locale
import os
import re
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import language_files as lf  # noqa: E402
from steam_idle.readable_json import dumps_readable, natural_key  # noqa: E402

FOLDER = ROOT / "languages"
SOURCE = ROOT / "src" / "steam_idle"
SHARED = ROOT / "packaging" / "phone_shared.json"
STRINGS = ROOT / "mobile" / "shared" / "strings"
DIALECTS = STRINGS / "dialects.txt"
SETUP = ROOT / "packaging" / "languages.isi"
WINDOW = ROOT / "packaging" / "installer_ui" / "lib" / "languages.dart"
# v3.6.3: the area "setup" speaks for both Setups: setup_win_* in the classic Windows wizard, setup_sh_* in the
# terminal and in simple Linux dialogs, setup_mac_* in the README of the Mac image, everything else in the animated window
SETUP_AREA = "setup"
# v4.1.9: both Setups show the notice about Steam's rules, with the words of the program
RISK_AREA = "risk"
RISK_TEXTS = ("risk_title", "risk_text", "risk_not_valve", "risk_ok")
SETUP_TEXTS = ROOT / "packaging" / "setup_texts.isi"
WINDOW_TEXTS = ROOT / "packaging" / "installer_ui" / "lib" / "texts.dart"
# The wizard's own sentences ("Welcome to the … Setup Wizard"). Inno Setup brings those languages along; for the
# others there is packaging/setup_languages/<code>.isl.
WIZARD = ROOT / "packaging" / "setup_languages"
INNO_HAS = {"ar": "Arabic", "bg": "Bulgarian", "ca": "Catalan", "cs": "Czech", "da": "Danish", "de": "German", "es": "Spanish",
            "fi": "Finnish", "fr": "French", "he": "Hebrew", "hu": "Hungarian", "hy": "Armenian", "it": "Italian", "ja": "Japanese",
            "ko": "Korean", "nl": "Dutch", "nb": "Norwegian", "pl": "Polish", "pt-BR": "BrazilianPortuguese", "pt-PT": "Portuguese",
            "ru": "Russian", "sk": "Slovak", "sl": "Slovenian", "sv": "Swedish", "ta": "Tamil", "th": "Thai", "tr": "Turkish",
            "uk": "Ukrainian"}
RESERVE = "en"
FACTS = ("name", "english", "locales", "steam", "decimal_comma", "right_to_left", "scripts", "dialect_of")
Areas = dict[str, dict[str, str]]


def below(folder: Path, name: str) -> Path:
    """``name`` in ``folder``, never outside of it: what is typed on the command line ends up as a path."""
    base = os.path.normpath(str(folder))
    path = os.path.normpath(os.path.join(base, name))
    if not path.startswith(base + os.sep):
        raise SystemExit(f"{name} is not in {base}")
    return Path(path)


def file_of(code: str) -> Path:
    return below(FOLDER, f"{code}.json")


def files() -> list[Path]:
    return [path for path in sorted(FOLDER.glob("*.json")) if path.stem not in lf.OTHER_FILES]


def catalog() -> list[dict]:
    """What the files say about themselves, in the order of the settings: English first, then by name, the dialects behind all others."""
    rows = []
    for path in files():
        language = lf.language_of(path.stem, lf.head(path))
        rows.append({"code": path.stem, **{fact: getattr(language, fact) for fact in FACTS}})
    return sorted(rows, key=lambda row: (row["code"] != RESERVE, bool(row["dialect_of"]), row["name"].casefold(), row["code"]))


def codes() -> list[str]:
    return [row["code"] for row in catalog()]


def areas_of(code: str) -> set[str]:
    """The areas a language must have to count as complete: every one that English has. The Setups do not speak dialects (v3.6.9)."""
    return set(load(RESERVE)) - ({SETUP_AREA} if code in dialects() else set())


def setup_codes() -> list[str]:
    """The languages the Setups speak and offer. Dialects are a small joke: they come along without a question (v3.6.9)."""
    return [code for code in codes() if SETUP_AREA in areas_of(code)]


def dialects() -> list[str]:
    return [row["code"] for row in catalog() if row.get("dialect_of")]


def load(code: str) -> Areas:
    return json.loads(file_of(code).read_text(encoding="utf-8"))["texts"]


def flat(areas: Areas) -> dict[str, str]:
    return {key: text for area in areas.values() for key, text in area.items()}


def save(code: str, areas: Areas, about: dict | None = None) -> None:
    """``about``: for a new file; an old one keeps its own."""
    about = about or lf.head(file_of(code))
    about = {**{fact: about[fact] for fact in FACTS if fact in about}, **{fact: value for fact, value in about.items() if fact not in FACTS}}
    lines = ["{", f'  "about": {json.dumps(about, ensure_ascii=False)},', '  "texts": {']
    named = [area for area in sorted(areas, key=natural_key) if areas[area]]
    for i, area in enumerate(named):        # always one text per line, even in a small area
        lines.append(f"    {json.dumps(area)}: {{")
        keys = sorted(areas[area], key=natural_key)
        lines += [f"      {json.dumps(key)}: {json.dumps(areas[area][key], ensure_ascii=False)}{',' if key != keys[-1] else ''}" for key in keys]
        lines.append("    }" + ("," if i < len(named) - 1 else ""))
    _write(file_of(code), "\n".join([*lines, "  }", "}"]) + "\n")


def _write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


# -- checks -------------------------------------------------------------------

def slots(text: str) -> set[str]:
    return {re.split(r"[.\[!:]", name, maxsplit=1)[0] for _, name, _, _ in string.Formatter().parse(text) if name is not None}


def problems() -> list[str]:
    """What would show up as English or break in one language only. Empty = all is well."""
    out, rows = [], catalog()
    out += [f"{row['code']}: another language has the same {fact}" for fact in ("name", "english") for row in rows
            if sum(other[fact] == row[fact] for other in rows) > 1]
    for path in files():
        about = lf.head(path)
        out += [f"{path.stem}: the first line does not say its {fact}" for fact in ("name", "english", "locales", "steam") if not about.get(fact)]
        out += [f"{path.stem}: {fact} in the first line means nothing" for fact in about if fact not in FACTS]
    whole = {row["code"] for row in rows if not row["dialect_of"]}
    out += [f"{row['code']}: dialect_of names no language" for row in rows if row["dialect_of"] and row["dialect_of"] not in whole]
    base = load(RESERVE)
    english = flat(base)
    for code in codes():
        path, twice = FOLDER / f"{code}.json", []

        def pairs(rows: list[tuple]) -> dict:
            names = [name for name, _ in rows]
            twice.extend(sorted({name for name in names if names.count(name) > 1}) if len(set(names)) != len(names) else [])
            return dict(rows)

        areas, needed = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs)["texts"], areas_of(code)
        seen: dict[str, str] = {}
        for area, texts in areas.items():
            for key, text in texts.items():
                if key in seen:
                    twice.append(f"{key} ({seen[key]} and {area})")
                seen[key] = area
                if key not in base.get(area, {}):
                    out.append(f"{code}: {area}.{key} is not in English")
                elif not isinstance(text, str) or bool(text.strip()) != bool(english[key].strip()):
                    out.append(f"{code}: {area}.{key} is empty")
                else:
                    try:
                        if slots(text) != slots(english[key]):
                            out.append(f"{code}: {area}.{key} has other placeholders than English")
                    except ValueError as exc:
                        out.append(f"{code}: {area}.{key}: {exc}")
        out += [f"{code}: {name} is there twice" for name in twice]
        out += [f"{code}: {area}.{key} is missing" for area, texts in base.items() if area in needed
                for key in texts if key not in areas.get(area, {})]
        if code != RESERVE and SETUP_AREA in needed and code not in INNO_HAS and not (WIZARD / f"{code}.isl").is_file():
            out.append(f"{code}: Inno Setup has no wizard in this language, packaging/setup_languages/{code}.isl is missing")
    return out


def still_english(code: str) -> list[str]:
    mine, english = flat(load(code)) if file_of(code).is_file() else {}, flat(load(RESERVE))
    return [key for key, text in english.items() if mine.get(key, text) == text and re.search(r"[a-zA-Z]{3}", re.sub(r"\{\w+\}", "", text))]


# -- texts from Python modules --------------------------------------------------

def fold(modules: list[Path] | None = None) -> list[str]:
    """v3.6.0: ``i18n_fonts.py`` with ``TEXTS`` becomes the area "fonts" of every language file; the module is deleted."""
    modules = sorted(SOURCE.glob("i18n_*.py")) if modules is None else modules
    done, every = [], {code: load(code) for code in codes()}
    for path in modules:
        texts = importlib.import_module(f"steam_idle.{path.stem}").TEXTS
        area = path.stem.removeprefix("i18n_")
        if missing := sorted(set(every) - set(texts)):
            raise SystemExit(f"{path.name} lacks {', '.join(missing)}")
        for code, areas in every.items():
            for other in areas.values():
                for key in texts[code]:
                    other.pop(key, None)        # the newer module wins, as before
            areas[area] = {**areas.get(area, {}), **texts[code]}
        done.append(area)
    for code, areas in every.items():
        save(code, areas)
    for path in modules:
        path.unlink()
    return done


# -- texts of the phone apps ------------------------------------------------------

def phone_line(code_texts: dict[str, str], spec: dict) -> str:
    """The text as the apps read it: ``{time}`` becomes ``%1$s`` or ``%s``, one line of the file."""
    text = code_texts[spec["pc"]].replace("%", "%%")
    for slot, sign in spec.get("slots", {}).items():
        text = text.replace("{" + slot + "}", sign)
    return text.replace("\n", "\\n")


def phone_files() -> dict[Path, str]:
    """``{path: new content}`` of mobile/shared/strings with the texts the phones share with the PC."""
    shared, out = json.loads(SHARED.read_text(encoding="utf-8"))["texts"], {}
    for path in sorted(STRINGS.glob("*.tsv")):
        texts, lines = flat(load(path.stem)), []
        for line in path.read_text(encoding="utf-8").splitlines():
            name = line.split("\t", 1)[0]
            lines.append(f"{name}\t{phone_line(texts, shared[name])}" if name in shared else line)
        out[path] = "\n".join(lines) + "\n"
    return out


def phone_dialects() -> str:
    """``dialects.txt``: code, the language it belongs to and its name. The phone apps offer them in a list of their own."""
    return "".join(f"{row['code']}\t{row['dialect_of']}\t{row['name']}\n" for row in catalog() if row["dialect_of"] and (STRINGS / f"{row['code']}.tsv").is_file())


# -- the Windows Setup --------------------------------------------------------------

def windows_ids(code: str) -> list[str]:
    """What Windows calls the language: "P07" for every German, "0404" for one Chinese of several."""
    from steam_idle.i18n import language_from_locale  # noqa: PLC0415

    # Neither sort orders (above 0xFFFF) nor neutral ones (below 0x400, from 0x7800): Windows never names them as its
    # language, and which of them are in the table depends on the version of Python. So do a few countries.
    table = {**locale.windows_locale, 0x380A: "es_UY", 0x580A: "es_419", 0x5C0A: "es_CU"}
    all_ids = {number: language_from_locale(name) for number, name in table.items() if 0x400 <= number < 0x7800}
    out = []
    for number in sorted(n for n, lang in all_ids.items() if lang == code):
        same = {lang for n, lang in all_ids.items() if n & 0x3FF == number & 0x3FF}
        out.append(f"P{number & 0x3FF:02X}" if same == {code} else f"{number:04X}")
    return sorted(set(out))


def setup_text() -> str:
    """``languages.isi``: the list of languages for the Setup."""
    rows, spoken = [row for row in catalog() if row["code"] in setup_codes()], dialects()
    # A section first: the file is included right after [Code], where a comment line would be read as Pascal.
    lines = ["[Setup]", "; Written by packaging/languages.py from the files in languages/. Do not edit, run: python packaging/languages.py write", "",
             "; installer.iss copies the files, installer_combo.iss only needs the list",
             "#ifdef LanguageFiles", "[Files]"]
    source = r"..\dist\SteamIdleAutomation\languages"
    lines += [f"Source: \"{source}\\{row['code']}.json\"; DestDir: \"{{app}}\\languages\"; Flags: ignoreversion; Check: LanguageWanted('{row['code']}')"
              for row in rows]
    if spoken:
        lines += ["; Dialects: nobody is asked, and only one that was removed in the program stays away",
                  *(f"Source: \"{source}\\{code}.json\"; DestDir: \"{{app}}\\languages\"; Flags: ignoreversion; Check: DialectWanted('{code}')" for code in spoken)]
    lines += ["", "[InstallDelete]"]
    lines += [f"Type: files; Name: \"{{app}}\\languages\\{row['code']}.json\"; Check: LanguageUnwanted('{row['code']}')"
              for row in rows if row["code"] != RESERVE]
    # what somebody put there themselves stays; the program or an update may have brought a file the Setup does not know of
    lines += ["", "[UninstallDelete]", *(f"Type: files; Name: \"{{app}}\\languages\\{code}.json\"" for code in [*(row["code"] for row in rows), *spoken]),
              "Type: files; Name: \"{app}\\languages\\*.fetched.json\"", "Type: dirifempty; Name: \"{app}\\languages\""]
    lines += ["#endif", "", "[Code]", "const", f"  LanguageCount = {len(rows)};", f"  Dialects = '{''.join(code + ',' for code in spoken)}';", "",
              "{ code | name in the language itself | English name | what Windows calls it (primary language, or language and country in hex) }",
              "function LanguageRow(Index: Integer): String;", "begin", "  case Index of"]
    for i, row in enumerate(rows):
        text = "|".join((row["code"], row["name"], row["english"], ",".join(windows_ids(row["code"])))).replace("'", "''")
        lines.append(f"    {i}: Result := '{text}';")
    lines += ["  else", "    Result := '';", "  end;", "end;", ""]
    return "\n".join(lines)


def window_text() -> str:
    """``languages.dart``: the same list for the animated Setup window."""
    lines = ["// Written by packaging/languages.py from the files in languages/. Do not edit, run: python packaging/languages.py write", "",
             "/// (code, name in the language itself, English name)", "const setupLanguages = <(String, String, String)>["]
    lines += [f"  ({dart(row['code'])}, {dart(row['name'])}, {dart(row['english'])})," for row in catalog() if row["code"] in setup_codes()]
    return "\n".join([*lines, "];", ""])


def inno_name(code: str) -> str:
    """How the Windows Setup calls the language. The first two keep their old names: installations remember them."""
    return {"en": "english", "de": "german"}.get(code, code.replace("-", "_"))


def setup_texts() -> str:
    """``setup_texts.isi``: languages and texts of the classic Windows wizard."""
    lines = ["[Languages]", "; Written by packaging/languages.py from languages/*.json. Do not edit, run: python packaging/languages.py write",
             "; Default.isl first: a sentence missing in a language comes in English."]
    for code in setup_codes():
        more = "" if code == RESERVE else rf",setup_languages\{code}.isl" if (WIZARD / f"{code}.isl").is_file() else rf",compiler:Languages\{INNO_HAS[code]}.isl"
        lines.append(f'Name: "{inno_name(code)}"; MessagesFile: "compiler:Default.isl{more}"')
    lines += ["", "[CustomMessages]", "; SetupCode = what the program calls the language"]
    for code in setup_codes():
        lines.append(f"{inno_name(code)}.SetupCode={code}")
        for key, text in load(code)[SETUP_AREA].items():
            if key.startswith("setup_win_"):
                name = "".join(part.capitalize() for part in key.removeprefix("setup_win_").split("_"))
                text = re.sub(r"\{a(\d)\}", r"%\1", text.replace("%", "%%")).replace("\n", "%n")
                lines.append(f"{inno_name(code)}.{name}={text}")
        for key in RISK_TEXTS[:3]:
            name, text = "".join(part.capitalize() for part in key.split("_")), load(code)[RISK_AREA][key]
            lines.append(f"{inno_name(code)}.{name}={text.replace('%', '%%')}")
    return "\n".join([*lines, ""])


def setup_locales(code: str) -> list[str]:
    """What the systems call this language, and its dialects: the Setup asks about none of them, but English would be the wrong answer (v3.7.0)."""
    return [name for row in catalog() if code in (row["code"], row.get("dialect_of")) for name in row["locales"]]


def dart(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'").replace("$", "\\$").replace("\n", "\\n") + "'"


def window_texts() -> str:
    """``texts.dart``: the texts of the animated Setup window."""
    rows = {row["code"]: row for row in catalog()}
    lines = ["// Written by packaging/languages.py from languages/*.json. Do not edit, run: python packaging/languages.py write", "",
             "/// Languages written from right to left.",
             "const setupRightToLeft = {" + ", ".join(dart(code) for code in setup_codes() if rows[code].get("right_to_left")) + "};", "",
             "/// Beginnings of the names systems use, the longest first → language.", "const setupLocales = <(String, String)>["]
    names = [(name.lower().replace("-", "_"), code) for code in setup_codes() for name in setup_locales(code)]
    lines += [f"  ({dart(name)}, {dart(code)})," for name, code in sorted(names, key=lambda row: -len(row[0]))]
    lines += ["];", "", "/// language → key → text", "const setupTexts = <String, Map<String, String>>{"]
    for code in setup_codes():
        lines.append(f"  {dart(code)}: {{")
        lines += [f"    {dart(key.removeprefix('setup_'))}: {dart(text)}," for key, text in load(code)[SETUP_AREA].items()
                  if not key.startswith(("setup_win_", "setup_sh_", "setup_mac_"))]
        lines += [f"    {dart(key)}: {dart(load(code)[RISK_AREA][key])}," for key in RISK_TEXTS]
        lines.append("  },")
    return "\n".join([*lines, "};", ""])


def terminal_texts() -> str:
    """For setup.sh on Linux: ``code|key|text``, a line break as ``\\n``."""
    borrowed = ("setup_yes", "setup_language", "setup_win_languages_memo")
    return "".join(f"{code}|{key.removeprefix('setup_sh_').removeprefix('setup_')}|" + text.replace("\n", "\\n") + "\n"
                   for code in setup_codes() for key, text in load(code)[SETUP_AREA].items()
                   if key.startswith("setup_sh_") or key in borrowed)


# -- the built program ------------------------------------------------------------------

def put_into(folder: Path, only: set[str] | None = None) -> Path:
    """Copies the files to ``folder``, on every system with the same bytes as on GitHub (LF)."""
    folder.mkdir(parents=True, exist_ok=True)
    for path in files():
        if only is None or path.stem in only:
            (folder / path.name).write_bytes(path.read_bytes().replace(b"\r\n", b"\n"))
    return folder


def offers(version: str) -> str:
    """``offers.json`` for the built program: what can be fetched, with SHA-256 and size, so that a fetched file is known to be the right one."""
    out = []
    for row in catalog():
        data = (FOLDER / f"{row['code']}.json").read_bytes().replace(b"\r\n", b"\n")
        out.append({**row, "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)})
    return dumps_readable({"version": version, "languages": out})


def stale() -> list[str]:
    """Generated files that do not fit the language files any more."""
    out = [path.name for path, text in phone_files().items() if path.read_text(encoding="utf-8") != text]
    if (DIALECTS.read_text(encoding="utf-8") if DIALECTS.is_file() else "") != phone_dialects():
        out.append(DIALECTS.name)
    out += [path.name for path, text in setup_files().items() if not path.is_file() or path.read_text(encoding="utf-8-sig") != text]
    return out


def setup_files() -> dict[Path, str]:
    return {SETUP: setup_text(), SETUP_TEXTS: setup_texts(), WINDOW: window_text(), WINDOW_TEXTS: window_texts()}


def write() -> None:
    for code in codes():
        save(code, load(code))
    for path, text in phone_files().items():
        _write(path, text)
    _write(DIALECTS, phone_dialects())
    for path, text in setup_files().items():
        path.write_text(text, encoding="utf-8-sig" if path.suffix == ".isi" else "utf-8", newline="\n")


def main(argv: list[str]) -> int:
    what = argv[0] if argv else "check"
    if what == "check":
        found = problems() or [f"{name} is out of date: python packaging/languages.py write" for name in stale()]
        print("\n".join(found) or f"{len(codes())} languages, {len(flat(load(RESERVE)))} texts each: all is well")
        return 1 if found else 0
    if what == "write":
        write()
    elif what == "fold":
        print("taken in: " + (", ".join(fold()) or "nothing"))
        write()
    elif what == "new" and len(argv) == 4:
        code, name, english = argv[1:]
        if file_of(code).exists():
            raise SystemExit(f"languages/{code}.json is there already")
        # "german": Windows names a language in English
        save(code, load(RESERVE), {"name": name, "english": english, "locales": [code.lower(), english.lower()], "steam": english.lower()})
        print(f"languages/{code}.json: look at its first line, then translate")
    elif what == "put" and len(argv) == 2:
        # the stand-ins in tests.yml: the files next to the program, and inside it what it knows of (v3.6.9)
        folder = put_into(below(ROOT, argv[1]), set(codes()))
        inside = folder.parent / "_internal" / lf.FOLDER
        inside.mkdir(parents=True, exist_ok=True)
        (inside / lf.OFFERS).write_text(offers("0.0.1"), encoding="utf-8", newline="\n")
    elif what == "open" and len(argv) == 2:
        print("\n".join(still_english(argv[1])))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
