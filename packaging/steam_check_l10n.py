"""Copies the texts about the Steam check from the desktop app into the tables of the phone apps (v3.3.7).

Only what the page itself says and what the built-in demo needs: the names of the questions come from the PC, in the language of the phone.
Run:  PYTHONPATH=src python packaging/steam_check_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

SAME = ("title", "hint", "look", "copy", "running", "step", "sum_good", "sum_changed", "sum_trouble", "sum_skipped", "col_uses", "col_good", "slow_tag", "s_new",
        *(f"p_{p}" for p in ("price", "search", "market", "library", "level", "friends", "history", "badges")), "s_ok", "s_changed", "s_down", "w_changed", "w_down",
        "g_public", "g_key", "g_login")
KEYS = {**{f"ck_{key}": f"sc_{key}" for key in SAME}, "ck_at": "gw_checked", "ck_phone": "ph_check_hint"}
ORDER = {"ck_step": ("n", "of", "name"), "ck_sum_good": ("good", "n")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
