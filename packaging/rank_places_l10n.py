"""Copies the texts of the next places on Steam Ladder from the desktop app into the tables of the phone apps (v2.9.2) and of its buttons (v3.0.0, v4.0.7).

Run:  PYTHONPATH=src python packaging/rank_places_l10n.py   (then packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"d_places": "rk_col_place", "d_place_up": "rk_place_up", "d_place_down": "rk_place_down", "d_place_same": "rk_place_same",
        "d_place_estimated": "rk_place_estimated", "d_place_measured": "rk_place_measured",
        "d_area_country": "rk_country", "d_area_region": "rk_region", "d_area_world": "rk_world",
        "d_rank_ladder": "rk_ladder_state", "d_ladder_ask": "rk_ladder_btn", "d_ladder_load": "rk_ladder_load", "d_ladder_all": "rk_all_title", "d_ladder_state": "rk_all_state", "d_ladder_missing": "rk_all_missing",
        "d_ladder_gap": "chase_col_gap", "d_ladder_speed": "chase_col_speed", "d_ladder_none": "trophy_empty", "d_ladder_fresh": "rk_ladder_fresh", "d_ladder_wait": "rk_ladder_wait",
        "d_ladder_asking": "rk_ladder_asking", "d_ladder_limit": "rk_ladder_limit", **{f"d_ladder_{code}": f"rk_err_{code}" for code in ("key", "unknown", "throttled", "network")}}
ORDER = {"d_rank_ladder": ("when", "hours"), "d_ladder_limit": ("n", "most"), "d_ladder_missing": ("place", "hours")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        names: list[str] = []
        text = re.sub(r"\{(\w+)\}", lambda m: names.append(m[1]) or f"%{ORDER.get(key, ('n', 'when')).index(m[1]) + 1}$s", TEXTS[path.stem][source].replace("%", "%%"))
        if key not in ORDER and "n" not in names:
            text = text.replace("%2$s", "%1$s")
        lines.append(f"{key}\t{text}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
