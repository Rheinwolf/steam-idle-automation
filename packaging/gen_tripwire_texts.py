"""Writes the Flutter texts of the tripwire (v4.3.7) from src/steam_idle/i18n_tripwire.py.

The German texts become lib/core/tripwire_texts.dart; what is missing in the 16 other tables is
added at their end. Run it again after a change of the Python texts.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "packaging")]
from gen_market_texts import quote  # noqa: E402
from steam_idle.i18n_tripwire import TEXTS  # noqa: E402

LIB = ROOT / "flutter_preview" / "lib" / "core"
NOTE = "  // v4.3.7 tripwire (packaging/gen_tripwire_texts.py)\n"


def main() -> None:
    german = TEXTS["de"]
    lines = ["// GENERATED from src/steam_idle/i18n_tripwire.py (German) by packaging/gen_tripwire_texts.py.",
             "// The texts are the keys of the l10n tables; named placeholders ({names}) are filled by tripT().",
             "// ignore_for_file: lines_longer_than_80_chars", "", "const Map<String, String> kTripDe = {",
             *(f"  {quote(k)}: {quote(v)}," for k, v in german.items()), "};", ""]
    (LIB / "tripwire_texts.dart").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    for lang, texts in TEXTS.items():
        if lang == "de":
            continue
        path = LIB / f"l10n_{lang.lower().replace('-', '_')}.dart"
        # only this block may be replaced: later versions add theirs after it
        table = re.sub(re.escape(NOTE) + r"(?:  '.*\n)*", "", path.read_text(encoding="utf-8"))
        added = {quote(german[k]): quote(v) for k, v in texts.items() if f"  {quote(german[k])}:" not in table}
        end = table.rindex("\n};") + 1
        path.write_text(table[:end] + NOTE + "".join(f"  {k}: {v},\n" for k, v in added.items()) + table[end:],
                        encoding="utf-8", newline="\n")
        print(lang, len(added))


if __name__ == "__main__":
    main()
