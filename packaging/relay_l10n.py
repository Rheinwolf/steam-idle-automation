"""Write the texts of the letter box into the phone apps (v4.5.9).

    python packaging/relay_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_relay.py``; the lines that start with road_ are replaced.
``tests/test_relay_setup.py`` fails when the files are out of date.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_relay import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"


def phone() -> None:
    for lang, texts in PHONE_TEXTS.items():
        path = PHONE / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("road_")]
        new = [f"{name}\t" + text.replace("%", "%%") for name, text in texts.items()]
        path.write_text("\n".join([*keep, *new]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
