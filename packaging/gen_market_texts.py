"""Writes the Flutter texts of "Inventory & market" from src/steam_idle/i18n_market.py
and those of the Inventory tab from i18n_inventory.py.

The German texts become lib/core/market_texts.dart; what is missing in the 16 other tables is
added at their end. Run it again after a change of the Python texts.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import i18n_inventory, i18n_market  # noqa: E402

KEYS = [*i18n_market.KEYS, *i18n_inventory.KEYS]
TEXTS = {lang: {**i18n_market.TEXTS[lang], **i18n_inventory.TEXTS[lang]} for lang in i18n_market.TEXTS}

LIB = ROOT / "flutter_preview" / "lib" / "core"
NOTE = "  // v4.0.4 inventory & market (packaging/gen_market_texts.py)\n"


def quote(text: str) -> str:
    return "'" + text.replace("\\", "\\\\").replace("'", "\\'").replace("$", "\\$").replace("\n", "\\n") + "'"


def main() -> None:
    german = TEXTS["de"]
    lines = ["// GENERATED from src/steam_idle/i18n_market.py and i18n_inventory.py (German) by packaging/gen_market_texts.py.",
             "// The texts are the keys of the l10n tables; named placeholders ({n}) are filled by marketT().",
             "// ignore_for_file: lines_longer_than_80_chars", "", "const Map<String, String> kMarketDe = {"]
    lines += [f"  {quote(k)}: {quote(german[k])}," for k in KEYS if k != "mk_comma"] + ["};", ""]
    (LIB / "market_texts.dart").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    own = tuple(f"  {quote(text)}:" for text in german.values())
    for lang, texts in TEXTS.items():
        if lang == "de":
            continue
        path = LIB / f"l10n_{lang.lower().replace('-', '_')}.dart"
        table = path.read_text(encoding="utf-8")
        # only the own block, at its old place: other features have added theirs behind it
        place = table.find(NOTE)
        block = re.match(r"(?:  '.*\n)*", table[place + len(NOTE):])[0] if place >= 0 else ""
        foreign = "".join(line for line in block.splitlines(True) if not line.startswith(own))
        if place < 0:
            place = table.rindex("\n};") + 1
        else:
            table = table[:place] + foreign + table[place + len(NOTE) + len(block):]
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
