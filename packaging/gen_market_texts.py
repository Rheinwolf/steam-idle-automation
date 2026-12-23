"""Writes the Flutter texts of "Inventory & market" from i18n_market.py and i18n_trade.py in src/steam_idle.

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
from steam_idle import i18n_market, i18n_trade  # noqa: E402

KEYS = (*i18n_market.KEYS, *i18n_trade.KEYS)
TEXTS = {lang: {**texts, **i18n_trade.TEXTS[lang]} for lang, texts in i18n_market.TEXTS.items()}

LIB = ROOT / "flutter_preview" / "lib" / "core"
NOTE = "  // inventory & market (packaging/gen_market_texts.py)\n"


def quote(text: str) -> str:
    return "'" + text.replace("\\", "\\\\").replace("'", "\\'").replace("$", "\\$").replace("\n", "\\n") + "'"


def main() -> None:
    german = TEXTS["de"]
    lines = ["// GENERATED from src/steam_idle/i18n_market.py and i18n_trade.py (German) by packaging/gen_market_texts.py.",
             "// The texts are the keys of the l10n tables; named placeholders ({n}) are filled by marketT().",
             "// ignore_for_file: lines_longer_than_80_chars", "", "const Map<String, String> kMarketDe = {"]
    lines += [f"  {quote(k)}: {quote(german[k])}," for k in KEYS if k != "mk_comma"] + ["};", ""]
    target = LIB / "market_texts.dart"
    before = set(re.findall(r"^  'mk_\w+': ('.*'),$", target.read_text(encoding="utf-8"), flags=re.M))
    gone = before - {quote(german[k]) for k in KEYS}
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    for lang, texts in TEXTS.items():
        if lang == "de":
            continue
        path = LIB / f"l10n_{lang.lower().replace('-', '_')}.dart"
        table = path.read_text(encoding="utf-8")
        for source in gone:
            table = re.sub("^  " + re.escape(source) + ": '.*',\\n", "", table, flags=re.M)
        added: dict[str, str] = {}
        for key in KEYS[1:]:      # not mk_comma: Flutter has its own number format
            source = quote(german[key])
            if f"  {source}:" not in table:
                added.setdefault(source, quote(texts[key]))
        if not added:
            path.write_text(table, encoding="utf-8", newline="\n")
            continue
        end = table.rindex("\n};") + 1
        block = NOTE + "".join(f"  {k}: {v},\n" for k, v in added.items())
        path.write_text(table[:end] + block + table[end:], encoding="utf-8", newline="\n")
        print(lang, len(added))


if __name__ == "__main__":
    main()
