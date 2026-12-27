"""Write the texts of the page "Program settings" into the phone apps (v2.9.8).

    python packaging/pcset_l10n.py && python packaging/gen_mobile_strings.py

Source is ``src/steam_idle/i18n_remote_settings.py``; the lines that start with pcset_ are replaced and stand before the
fleet_ lines. ``tests/test_remote_settings.py`` fails when the files are out of date.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.i18n_remote_settings import PHONE_TEXTS  # noqa: E402

PHONE = ROOT / "mobile" / "shared" / "strings"


def lines(lang: str) -> list[str]:
    def ready(text: str) -> str:
        return text.replace("%", "%%").replace("{a}", "%1$s").replace("{b}", "%2$s")
    return [f"{name}\t{ready(text)}" for name, text in PHONE_TEXTS[lang].items()]


def phone() -> None:
    for lang in PHONE_TEXTS:
        path = PHONE / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("pcset_")]
        at = next(i for i, line in enumerate(keep) if line.startswith("fleet_"))
        path.write_text("\n".join([*keep[:at], *lines(lang), *keep[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
