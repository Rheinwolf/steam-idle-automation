"""Copies the texts about the DLCs of the own games from the desktop app into the tables of the phone apps (v3.4.9). What both pages say, like
"look now", comes from the page about the games that are no longer for sale (gone_l10n.py).

Run:  PYTHONPATH=src python packaging/addons_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"ad_title": "addon_title", "ad_hint": "addon_hint", "ad_progress": "addon_progress", "ad_sum": "addon_sum", "ad_sum_cost": "addon_sum_cost", "ad_sum_save": "addon_sum_save",
        "ad_unsure": "addon_unsure", **{f"ad_show_{x}": f"addon_show_{x}" for x in ("all", "sale", "free", "news", "games")}, **{f"ad_state_{x}": f"addon_state_{x}" for x in ("free", "soon", "off")},
        "ad_have": "addon_have", "ad_left": "addon_col_left", "ad_err_changed": "addon_err_changed"}
ORDER = {"ad_progress": ("done", "total"), "ad_sum": ("n", "games", "sale"), "ad_sum_save": ("price", "full"), "ad_have": ("have", "all")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
