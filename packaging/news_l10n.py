"""Copies the texts about the news of the own games from the desktop app into the tables of the phone apps (v3.2.4).

Run:  python packaging/news_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)

``tests/test_game_news.py`` fails when the tables are out of date.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n import TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
KEYS = {
    "nw_title": "gn_title", "nw_game": "gn_open", "nw_look": "cal_look", "nw_read_all": "gn_all_read", "nw_unread": "gn_only_unread", "nw_stars": "gn_only_stars",
    **{f"nw_{view}": f"gn_view_{view}" for view in ("all", "patch", "news", "press")},
    **{f"nw_{same}": f"gn_{same}" for same in ("web", "star", "unstar", "mark_read", "mark_unread", "sum", "progress", "reading", "empty", "none", "loading", "no_text", "cut",
                                               "err_net", "err_busy", "err_changed")},
}
#: the phones number what stands in a sentence
PLACES = {"gn_sum": ("n", "unread"), "gn_progress": ("n", "total"), "gn_reading": ("n", "total")}


def rows(lang: str) -> list[str]:
    out = []
    for key, source in KEYS.items():
        text = TEXTS[lang][source].replace("%", "%%")
        for place, name in enumerate(PLACES.get(source, ()), 1):
            text = text.replace("{" + name + "}", f"%{place}$s")
        out.append(f"{key}\t{text}")
    return out


def phone() -> None:
    for path in sorted(PHONE.glob("*.tsv")):
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if line.partition("\t")[0] not in KEYS]
        path.write_text("\n".join([*keep, *rows(path.stem)]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
