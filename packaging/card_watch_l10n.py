"""Copies the texts of the card watch from the desktop app into the tables of the phone apps (v3.3.1).

Run:  PYTHONPATH=src python packaging/card_watch_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {**{key: key for key in ("cw_title", "cw_next", "cw_soon", "cw_none_new", "cw_why_play", "cw_why_schedule", "cw_why_refund", "cw_why_few", "cw_why_stopped")},
        "cw_checked": "gw_checked", "cw_off": "ph_cw_off"}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    lines += [key + "\t" + re.sub(r"\{\w+\}", "%1$s", TEXTS[path.stem][source].replace("%", "%%")) for key, source in KEYS.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
