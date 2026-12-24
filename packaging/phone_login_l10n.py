"""Write the texts of the Steam sign-in with the phone into the phone apps.

    python packaging/phone_login_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_phone_login.py``. The lines that start with login_ are replaced.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_phone_login import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"


def phone() -> None:
    for lang, texts in PHONE_TEXTS.items():
        path = PHONE / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("login_")]
        new = [f"{name}\t" + text.replace("%", "%%").replace("{name}", "%1$s") for name, text in texts.items()]
        path.write_text("\n".join([*keep, *new]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
