"""Copies the texts of "Buy missing cards" from the desktop app into the tables of the phone apps (v3.2.7).

Run:  python packaging/buy_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)

``tests/test_card_buy.py`` fails when the tables are out of date.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n import TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"
SAME = """buy_title buy_hint buy_load buy_prices buy_cart buy_next buy_col_need buy_col_cost buy_col_owned buy_sum buy_picked buy_never
buy_reading buy_none buy_nothing buy_confirm buy_yes buy_pages buy_note buy_opened buy_state_new buy_state_ready buy_state_short
buy_state_opened buy_gone buy_library buy_all_done buy_all_run buy_all_renew buy_all_limit buy_all_busy buy_all_failed buy_all_trouble
buy_all_off buy_all_rest buy_state_soon buy_state_failed buy_state_from buy_goal buy_goal_hint buy_goal_set buy_goal_level
buy_order buy_order_fewest buy_order_cheap buy_order_name buy_gain_next buy_gain_next_open buy_gain_all buy_gain_reach
buy_gain_open buy_gain_short buy_gain_made buy_gain_drops buy_gain_full""".split()
KEYS = {**{key: key for key in SAME}, **{f"buy_err_{x}": f"mk_err_{x}" for x in ("login", "limit", "offline", "refused", "unknown", "changed")},
        "buy_waiting": "mk_waiting", "buy_loading": "mk_loading", "buy_level": "mk_col_level", "buy_foil": "mk_kind_foil", "buy_order_played": "cards_order_most_played"}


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
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("buy_")]
        at = next((i for i, line in enumerate(keep) if line.startswith(("fc_", "fleet_", "net_", "road_"))), len(keep))
        path.write_text("\n".join([*keep[:at], *rows(path.stem), *keep[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
