"""Copies the texts about the paid prices from the desktop app into the tables of the phone apps (v3.3.0).

Run:  PYTHONPATH=src python packaging/paid_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {**{"pay_" + key: "paid_" + key for key in (
    "title", "hint", "never", "look", "looking", "sum", "refunded", "per_hour", "unknown", "err_login", "err_page", "err_net", "err_other", "refundable",
    "state_until", "state_back", "state_unknown", "state_none", "state_extra", "kind_gift", "kind_ingame")},
        "pay_checked": "gw_checked", "pay_phone": "ph_paid_hint"}
ORDER = {"pay_sum": ("spent", "n")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
