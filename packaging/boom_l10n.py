"""Write the texts of the self-destruct mode into the phone apps (v5.0.4).

    python packaging/boom_l10n.py && python packaging/relay_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_boom.py``; the lines that start with boom_ are replaced.
``tests/test_self_destruct.py`` fails when the files are out of date.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_boom import LANGS, PHONE, phone_text  # noqa: E402

STRINGS = ROOT / "mobile" / "shared" / "strings"


def lines(lang: str) -> list[str]:
    return [f"{key}\t{phone_text(lang, key)}" for key in PHONE]


if __name__ == "__main__":
    for lang in LANGS:
        path = STRINGS / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("boom_")]
        path.write_text("\n".join([*keep, *lines(lang)]) + "\n", encoding="utf-8", newline="\n")
