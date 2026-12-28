"""Copies the texts of both comparisons with friends from the desktop app into the tables of the phone apps (v3.2.1, v3.2.6).

Run:  python packaging/friends_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)

With two gaps in a text each gets the number of its place in the English one, because other languages may turn them
round. ``tests/test_remote_friends.py`` fails when the tables are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n import TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
SAME = """fc_title fc_view_friends fc_view_games fc_load fc_col_total fc_col_recent fc_col_games fc_col_shared fc_col_ahead
fc_col_best fc_me fc_state_private fc_state_no_hours fc_line_place fc_line_above fc_line_below fc_line_two fc_reading fc_done
fc_never fc_err_key fc_err_closed fc_why_private fc_why_no_hours fc_by_total fc_by_recent fc_played fc_search
fc_show_ahead fc_show_behind fc_phone_note
fa_title fa_col_unlocked fa_col_perfect fa_col_average fa_col_started fa_col_best fa_col_rare fa_by_unlocked fa_by_perfect
fa_by_average fa_started fa_line_above fa_line_below fa_line_two fa_done fa_why_private fa_yes fa_loading fa_no_achievements
fa_line_game fa_mine_closed fa_has_all fa_has_theirs fa_has_mine fa_has_both fa_has_nobody""".split()
OURS = ("fc_", "fa_")
KEYS = {**{key: key for key in SAME}, "fc_state_new": "sw_state_new", "fc_state_error": "sw_state_error",
        "fc_err_limit": "mk_err_limit", "fc_err_offline": "mk_err_offline", "fc_err_unknown": "mk_err_unknown",
        "fc_loading": "sw_loading_friends", "fc_checked": "gw_checked", "fc_profile": "sw_profile", "fc_again": "sw_again", "fa_secret": "achv_hidden"}


def rows(lang: str) -> list[str]:
    out = []
    for key, source in KEYS.items():
        gaps, text = re.findall(r"\{(\w+)\}", TEXTS["en"][source]), TEXTS[lang][source].replace("%", "%%")
        for i, gap in enumerate(gaps, 1):
            text = text.replace("{%s}" % gap, "%s" if len(gaps) == 1 else f"%{i}$s")
        out.append(f"{key}\t{text}")
    return out


def phone() -> None:
    for path in sorted(PHONE.glob("*.tsv")):
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith(OURS)]
        at = next((i for i, line in enumerate(keep) if line.startswith(("fleet_", "net_", "road_"))), len(keep))
        path.write_text("\n".join([*keep[:at], *rows(path.stem), *keep[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
