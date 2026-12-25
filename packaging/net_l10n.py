"""Write the texts about an internet outage into the phone apps (v4.8.9).

    python packaging/net_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_net.py``; the lines that start with net_ are replaced and stand before the
road_ lines. ``tests/test_net_watch.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import i18n_net  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
KEEP = "net_ask\t"        # the home network question of the Android app, not from here


def phone() -> None:
    for lang, texts in i18n_net.TEXTS.items():
        path = PHONE / f"{lang}.tsv"
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("net_") or line.startswith(KEEP)]
        new = [f"{key}\t" + re.sub(r"\{\w+\}", "%s", texts[key].replace("%", "%%")) for key in i18n_net.PHONE]
        at = next((i for i, line in enumerate(lines) if line.startswith("road_")), len(lines))
        path.write_text("\n".join([*lines[:at], *new, *lines[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
