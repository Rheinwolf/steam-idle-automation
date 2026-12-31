"""Copies the texts about the Steam level from the desktop app into the tables of the phone apps (v3.3.5).

They are called sl_* there: lv_* already belongs to the Live Activity.
Run:  PYTHONPATH=src python packaging/steam_level_l10n.py   (then packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

SAME = ("title", "goal", "goal_next", "goal_ten", "goal_own", "own", "look", "prices", "reading", "now", "left", "pace", "when", "gives", "from", "rare", "need", "reached", "plan", "held",
        "opened", "unknown", "first", "login", "free", "old", "ask", "none", "out_dear", "out_drops", "out_foil", "out_level", "out_sale", "out_skipped", "err_noid", "err_key", "err_net", "err_private")
KEYS = {**{f"sl_{key}": f"lv_{key}" for key in SAME}, "sl_err_nokey": "fc_err_key"}
ORDER = {"sl_now": ("level", "xp"), "sl_left": ("left", "next"), "sl_pace": ("xp", "days"), "sl_when": ("goal", "date"), "sl_gives": ("goal", "friends", "showcases", "booster"),
         "sl_from": ("badges", "cards", "foil", "other"), "sl_rare": ("name", "people"), "sl_need": ("goal", "need"), "sl_plan": ("steps", "free", "cost", "reaches")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    old, new = path.read_text(encoding="utf-8").splitlines(), []
    at = next((i for i, x in enumerate(old) if x.startswith("sl_")), len(old))
    lines = [x for x in old if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        new.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join([*lines[:at], *new, *lines[at:]]) + "\n", encoding="utf-8", newline="\n")
