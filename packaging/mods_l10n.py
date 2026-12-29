"""Copies the texts about the mods from the Steam Workshop from the desktop app into the tables of the phone apps (v3.5.9). What several pages say,
like "look now", comes from the page about the games that are no longer for sale (gone_l10n.py), "copy" from the page about the Steam Cloud (cloud_l10n.py).

Run:  PYTHONPATH=src python packaging/mods_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"mo_title": "mods_title", "mo_hint": "mods_hint", "mo_sum": "mods_sum", "mo_progress": "mods_progress", "mo_now": "mods_now", "mo_this": "mods_this", "mo_web": "med_web", "mo_none": "mods_empty",
        **{f"mo_show_{x}": f"mods_show_{x}" for x in ("all", "gone", "waits", "fresh", "since", "left")}, **{f"mo_state_{x}": f"mods_state_{x}" for x in ("gone", "unsure", "lost", "waits", "fresh", "unknown", "ok", "left")},
        "mo_err_page": "mods_err_page", "mo_err_doubt": "mods_err_doubt", "mo_err_nosteam": "save_no_steam", "mo_err_failed": "mods_plain_bad", "mo_phone": "ph_mods_hint"}
ORDER = {"mo_sum": ("n", "games", "size", "gone", "copied"), "mo_progress": ("done", "total", "name")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
