"""Write the texts of the year in review into the phone apps (v5.1.5).

    python packaging/review_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_review.py``; the lines that start with rv_ are replaced and stand before the
road_ lines. With two gaps in a text each gets the number of its place in the English one, because other
languages may turn them round. ``tests/test_remote_review.py`` fails when the files are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import i18n_review  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
# only for the window on the PC: saving pictures, keys, settings, the line in the bar at the top
ONLY_PC = ("rv_save", "rv_save_all", "rv_saved", "rv_remind_line", "rv_hint", "rv_rp_app", "rv_rp_spoken")
KEYS = [key for key in i18n_review.TEXTS["en"] if key not in ONLY_PC and not key.startswith("rv_set_")]


def lines(lang: str) -> list[str]:
    out = []
    for key in KEYS:
        gaps = re.findall(r"\{(\w+)\}", i18n_review.TEXTS["en"][key])
        text = i18n_review.TEXTS[lang][key].replace("%", "%%").replace("\n", "\\n")
        for i, gap in enumerate(gaps, 1):
            text = text.replace("{%s}" % gap, "%s" if len(gaps) == 1 else f"%{i}$s")
        out.append(f"{key}\t{text}")
    return out


def phone() -> None:
    for lang in i18n_review.TEXTS:
        path = PHONE / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("rv_")]
        at = next((i for i, line in enumerate(keep) if line.startswith("road_")), len(keep))
        path.write_text("\n".join([*keep[:at], *lines(lang), *keep[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
