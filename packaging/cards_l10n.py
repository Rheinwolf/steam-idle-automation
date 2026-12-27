"""Write the texts of the trading card sweep into the phone apps (v3.0.4).

    python packaging/cards_l10n.py && python packaging/relay_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_cards.py`` (``PHONE``); the lines that start with cards_ are replaced.
``tests/test_card_farming.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n import TEXTS  # noqa: E402
from steam_idle.i18n_cards import LANGS, PHONE  # noqa: E402

STRINGS = ROOT / "mobile" / "shared" / "strings"


def lines(lang: str) -> list[str]:
    """As the apps read it: ``{time}`` becomes ``%1$s``."""
    def ready(key: str) -> str:
        return re.sub(r"\{(\w+)\}", lambda m: f"%{PHONE[key].index(m[1]) + 1}$s", TEXTS[lang][key].replace("%", "%%"))
    return [f"{key}\t{ready(key)}" for key in PHONE]


if __name__ == "__main__":
    for lang in LANGS:
        path = STRINGS / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("cards_")]
        path.write_text("\n".join([*keep, *lines(lang)]) + "\n", encoding="utf-8", newline="\n")
