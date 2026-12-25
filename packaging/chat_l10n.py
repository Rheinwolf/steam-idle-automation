"""Write the texts of the messenger into the phone apps (v4.9.6).

    python packaging/chat_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_chat.py``; the lines that start with ch_ or chat_ are replaced and stand before the
road_ lines. ``tests/test_chat_texts.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_chat import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
OWN = ("ch_", "chat_")


def lines(lang: str) -> list[str]:
    """No text has more than one placeholder."""
    return [f"{key}\t" + re.sub(r"\{\w+\}", "%1$s", text.replace("%", "%%")) for key, text in PHONE_TEXTS[lang].items()]


def phone() -> None:
    for lang in PHONE_TEXTS:
        path = PHONE / f"{lang}.tsv"
        old = path.read_text(encoding="utf-8").splitlines()
        keep = [line for line in old if not line.startswith((*OWN, "net_", "road_"))]
        road = [line for line in old if line.startswith(("net_", "road_"))]       # net_l10n.py and relay_l10n.py want those at the end
        path.write_text("\n".join([*keep, *lines(lang), *road]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
