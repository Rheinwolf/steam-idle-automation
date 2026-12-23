"""Writes the Flutter texts of "Inventory & market" from i18n_market.py and i18n_trade.py in src/steam_idle
and those of the Inventory tab from i18n_inventory.py.

The German texts become lib/core/market_texts.dart; what is missing in the 16 other tables is
added at their end, and what a changed German text leaves behind is taken out. Nothing else in the
tables is touched. Run it again after a change of the Python texts.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import i18n_inventory, i18n_market, i18n_trade  # noqa: E402

SOURCES = (i18n_market, i18n_trade, i18n_inventory)
KEYS = [key for source in SOURCES for key in source.KEYS]
TEXTS = {lang: {k: v for source in SOURCES for k, v in source.TEXTS[lang].items()} for lang in i18n_market.TEXTS}

LIB = ROOT / "flutter_preview" / "lib" / "core"
NOTE = "  // inventory & market (packaging/gen_market_texts.py)\n"
NOTE_RE = r"  // (?:v4\.0\.4 )?inventory & market \(packaging/gen_market_texts\.py\)\n"


def quote(text: str) -> str:
    return "'" + text.replace("\\", "\\\\").replace("'", "\\'").replace("$", "\\$").replace("\n", "\\n") + "'"


def main() -> None:
    german = TEXTS["de"]
    lines = ["// GENERATED from i18n_market.py, i18n_trade.py and i18n_inventory.py (German) by packaging/gen_market_texts.py.",
             "// The texts are the keys of the l10n tables; named placeholders ({n}) are filled by marketT().",
             "// ignore_for_file: lines_longer_than_80_chars", "", "const Map<String, String> kMarketDe = {"]
    lines += [f"  {quote(k)}: {quote(german[k])}," for k in KEYS if k != "mk_comma"] + ["};", ""]
    target = LIB / "market_texts.dart"
    before = set(re.findall(r"^  'mk_\w+': ('.*'),$", target.read_text(encoding="utf-8"), flags=re.M))
    gone = before - {quote(german[k]) for k in KEYS}
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    own = tuple(f"  {quote(text)}:" for text in german.values())
    for lang, texts in TEXTS.items():
        if lang == "de":
            continue
        path = LIB / f"l10n_{lang.lower().replace('-', '_')}.dart"
        table = path.read_text(encoding="utf-8")
        for source in gone:
            table = re.sub("^  " + re.escape(source) + ": '.*',\\n", "", table, flags=re.M)
        # only the own block, at its old place: other features have added theirs behind it
        blocks = list(re.finditer(NOTE_RE + r"(?:  '.*\n)*", table))
        place = blocks[0].start() if blocks else table.rindex("\n};") + 1
        for old in reversed(blocks):
            foreign = "".join(line for line in old[0].splitlines(True)[1:] if not line.startswith(own))
            table = table[:old.start()] + foreign + table[old.end():]
        added: dict[str, str] = {}
        for key in KEYS:
            if key == "mk_comma":       # Flutter has its own number format
                continue
            source = quote(german[key])
            if f"  {source}:" not in table:
                added.setdefault(source, quote(texts[key]))
        block = NOTE + "".join(f"  {k}: {v},\n" for k, v in added.items())
        path.write_text(table[:place] + block + table[place:], encoding="utf-8", newline="\n")
        print(lang, len(added))


if __name__ == "__main__":
    main()
