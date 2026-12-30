"""Copies the texts about Steam's launch options from the desktop app into the tables of the phone apps (v3.5.0).

Run:  PYTHONPATH=src python packaging/launch_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {"ln_title": "lo_title", "ln_hint": "lo_hint", "ln_phone": "ph_launch_hint", "ln_look": "med_scan", "ln_reading": "lo_reading", "ln_at": "trophy_at", "ln_never": "lo_not_read", "ln_empty": "lo_empty",
        "ln_sum": "lo_sum", "ln_waits": "lo_waits", "ln_waits_hand": "lo_waits_hand", "ln_will": "lo_will", "ln_will_none": "lo_will_none",
        **{f"ln_show_{x}": f"lo_show_{x}" for x in ("set", "planned", "odd")}, **{f"ln_hint_{x}": f"lo_hint_{x}" for x in ("quote", "twice", "command", "linux")},
        "ln_err_nosteam": "save_no_steam", **{f"ln_err_{x}": f"lo_err_{x}" for x in ("noaccount", "nofile", "changed", "write", "running")}}
ORDER = {"ln_sum": ("n", "all")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
