"""Copies the texts about the Steam Cloud from the desktop app into the tables of the phone apps (v3.5.3). What several pages say, like "look now",
comes from the page about the games that are no longer for sale (gone_l10n.py), the errors of the web login from the page about prices (paid_l10n.py).

Run:  PYTHONPATH=src python packaging/cloud_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"cf_title": "cl_title", "cf_hint": "cl_hint", "cf_sum": "cl_sum", "cf_progress": "cl_progress", "cf_now": "cl_now", "cf_these": "cl_these", "cf_copy": "cl_col_copy", "cf_none": "cl_state_none", "cf_new": "cl_state_new",
        **{f"cf_show_{x}": f"cl_show_{x}" for x in ("all", "open", "absent", "gone")}, "cf_err_page": "cl_err_page", "cf_err_failed": "cl_plain_bad", "cf_phone": "ph_cloud_hint"}
ORDER = {"cf_sum": ("games", "files", "size", "copied"), "cf_progress": ("done", "total", "name")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
