"""Write the texts about push messages into the phone apps.

    python packaging/phone_push_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_push.py``. The lines that start with push_ are replaced.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_push import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"


def phone() -> None:
    for lang, texts in PHONE_TEXTS.items():
        path = PHONE / f"{lang}.tsv"
        old = path.read_text(encoding="utf-8").splitlines()
        keep = [line for line in old if not line.startswith("push_")]
        # one line of the file per text, so the three steps become three texts
        rows = {f"{name[:-1]}{i}" if "\n" in text else name: part for name, text in texts.items()
                for i, part in enumerate(text.split("\n"), 1)}
        new = [f"{name}\t" + re.sub(r"%(?!\d\$)", "%%", text) for name, text in rows.items()]
        path.write_text("\n".join([*keep, *new]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
