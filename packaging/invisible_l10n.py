"""Copies the texts of "invisible to friends" from the desktop app into the tables of the phone apps (v3.2.9).

Run:  PYTHONPATH=src python packaging/invisible_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"iv_" + key: "inv_" + key for key in (
    "title", "show", "hide", "unsure", "st_idle", "st_busy", "st_hidden", "st_back", "st_skip", "why_unknown", "why_refused", "why_open", "why_stuck",
    "s_invisible", "s_offline", "s_online", "s_away", "s_busy")}            # one gap at most

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        lines.append(key + "\t" + re.sub(r"\{\w+\}", "%1$s", TEXTS[path.stem][source].replace("%", "%%")))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
