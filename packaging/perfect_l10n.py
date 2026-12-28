"""Copies the texts about lost 100 % from the desktop app into the tables of the phone apps (v3.2.0).

Run:  PYTHONPATH=src python packaging/perfect_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {**{"pf_" + key: "perfect_" + key for key in (
    "title", "hint", "sum", "none", "never", "look", "looking", "net", "hidden", "unlock", "ask", "what_new", "what_gone", "what_old",
    "state_back", "state_free", "state_wait", "state_hand")},
        "pf_checked": "gw_checked", "pf_mute": "cal_mute", "pf_unmute": "cal_unmute", "pf_muted": "cal_muted"}
ORDER = {"pf_sum": ("n", "lost")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
