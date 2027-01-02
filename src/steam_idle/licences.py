"""The folder ``licenses`` of a finished program (v4.1.9): the licence of every part in it.

The source code is MIT. The finished PC program contains PySide6-Fluent-Widgets and is therefore passed on under the GPLv3,
which asks for its text to travel along. packaging/licences.py puts the folder together when a package is built.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

FOLDER = "licenses"
OVERVIEW = "README.txt"
PAGE = "https://github.com/Rheinwolf/steam-idle-automation#license"


def folder() -> Optional[Path]:
    """Next to the program, or inside it (one-file .exe, Mac). None = started from the source."""
    if not getattr(sys, "frozen", False):
        return None
    places = (Path(sys.executable).resolve().parent / FOLDER, Path(getattr(sys, "_MEIPASS", "")) / FOLDER)
    return next((p for p in places if (p / OVERVIEW).is_file()), None)
