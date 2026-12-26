"""Write the texts of the tripwire page into the phone apps (v5.2.4).

    python packaging/tripwire_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_tripwire_help.py``; the lines that start with tw_ are replaced and stand before the
road_ lines. ``tests/test_tripwire.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import i18n_tripwire, i18n_tripwire_help as own  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"


def lines(lang: str) -> list[str]:
    def text(key: str) -> str:
        slots = own.SLOTS.get(key, ())
        out = i18n_tripwire.TEXTS[lang][key].replace("%", "%%")
        return re.sub(r"\{(\w+)\}", lambda m: f"%{slots.index(m[1]) + 1}$s" if slots else "%s", out)
    return [f"{key}\t{text(key)}" for key in own.PHONE]


def phone() -> None:
    for lang in i18n_tripwire.TEXTS:
        path = PHONE / f"{lang}.tsv"
        rest = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("tw_")]
        at = next((i for i, line in enumerate(rest) if line.startswith("road_")), len(rest))
        path.write_text("\n".join([*rest[:at], *lines(lang), *rest[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
