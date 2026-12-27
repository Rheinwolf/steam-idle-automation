"""Copies the texts of the catch-up calculator from the desktop app into the tables of the phone apps (v3.0.8).

Run:  python packaging/chase_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)

``tests/test_chase.py`` fails when the tables are out of date.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n import TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
KEYS = {"d_chase": "chase_title", "d_chase_pace": "chase_pace", **{"d_chase_" + k: "chase_" + k for k in ("still", "same", "nonstop", "passed", "keeps", "grows", "unknown")}}


def rows(lang: str) -> list[str]:
    return [f"{key}\t" + TEXTS[lang][source].replace("%", "%%") for key, source in KEYS.items()]


def phone() -> None:
    for path in sorted(PHONE.glob("*.tsv")):
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if line.partition("\t")[0] not in KEYS]
        path.write_text("\n".join([*keep, *rows(path.stem)]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
