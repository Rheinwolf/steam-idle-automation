"""Write the texts of the phone list into the phone apps (v4.9.5).

    python packaging/phones_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_phones.py``; the lines that start with fleet_ are replaced.
``tests/test_phones.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_phones import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
ORDER = ("name", "time", "way", "n")    # {name} is always alone, {time} comes before {way} and {n}


def for_phones(text: str) -> str:
    names = [n for n in ORDER if "{" + n + "}" in text]
    return re.sub(r"\{(\w+)\}", lambda m: f"%{names.index(m[1]) + 1}$s", text.replace("%", "%%"))


def lines(lang: str) -> list[str]:
    return [f"{name}\t{for_phones(text)}" for name, text in PHONE_TEXTS[lang].items()]


def phone() -> None:
    for lang in PHONE_TEXTS:
        path = PHONE / f"{lang}.tsv"
        old = path.read_text(encoding="utf-8").splitlines()
        keep = [line for line in old if not line.startswith(("fleet_", "net_", "road_"))]
        road = [line for line in old if line.startswith(("net_", "road_"))]       # net_l10n.py and relay_l10n.py want those at the end
        path.write_text("\n".join([*keep, *lines(lang), *road]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
