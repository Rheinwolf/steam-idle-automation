"""Copies the texts of the electricity costs from the desktop app into the tables of the phone apps (v3.0.9).

Run:  PYTHONPATH=src python packaging/power_cost_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"d_cost": "cost_title", **{f"d_cost_{key}": f"cost_p_{key}" for key in ("today", "week", "month", "year", "all")},
        **{f"d_cost_{key}": f"cost_{key}" for key in ("estimate", "typical", "since", "none", "around", "thousand")}, "d_cost_extra": "cost_extra_note"}
ORDER = {"d_cost_estimate": ("watts", "price")}        # the others have one gap at most

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        order = ORDER.get(key)
        text = re.sub(r"\{(\w+)\}", lambda m: f"%{order.index(m[1]) + 1 if order else 1}$s", TEXTS[path.stem][source].replace("%", "%%"))
        lines.append(f"{key}\t{text}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
