"""Copies the texts of the party at a goal from the desktop app into the tables of the phone apps (v3.0.7).

Run:  PYTHONPATH=src python packaging/milestones_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {**{key: key for key in ("pty_title", "pty_joke_0", "pty_joke_1", "pty_joke_2", "pty_line", "pty_line_old", "pty_show", "pty_window",
                                "pty_hint", "pty_share", "pty_none", "pty_pic_total", "pty_pic_days", "pty_pic_games")},
        **{"pty_form_" + key: "party_pic_form_" + key for key in ("wide", "square", "story")},
        "pty_day": "rk_day", "pty_days": "rk_days"}
ORDER = {"pty_line": ("goal", "when")}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in KEYS]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        if key.startswith("pty_form_"):     # a phone has no room for the size in pixels
            text = re.split(r"\s*[(（]", text)[0]
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
