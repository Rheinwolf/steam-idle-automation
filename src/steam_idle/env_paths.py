"""Paths that come from environment variables or a command line, checked in one place (v3.1.8)."""
from __future__ import annotations

import os
import re
import string
from pathlib import Path
from typing import Mapping, Optional

# How a full path starts here: "/", or a drive / a network share on Windows
_ROOTS = tuple(f"{d}:\\" for d in string.ascii_letters) + ("\\\\",) if os.name == "nt" else ("/",)
_ERE_SPECIAL = re.compile(r"[\\.\[\]{}()*+?^$|]")


def absolute(value: Optional[str]) -> str:
    """``value`` tidied up (no ``..``, no doubled separators) when it is a full path, else ``""``.

    A relative path would mean another folder every time, depending on where the program was started.
    """
    text = (value or "").strip()
    if text and "\x00" not in text:
        path = os.path.normpath(text)
        if path.startswith(_ROOTS):
            return path
    return ""


def folder(*names: str) -> str:
    """The first of these environment variables that holds a full path, else ``""``."""
    return next((path for path in (absolute(os.environ.get(name)) for name in names) if path), "")


def xdg_dir(name: str, *default: str, env: Optional[Mapping[str, str]] = None, home: Optional[str] = None) -> Path:
    """The folder in ``$name``, else ``~/default``.

    The XDG standard says to ignore a relative value. Followed blindly it would put settings and keys
    into whatever folder the program happened to be started from.
    """
    value = absolute((os.environ if env is None else env).get(name))
    return Path(value) if value else Path(home or Path.home()).joinpath(*default)


def appimage() -> str:
    """``$APPIMAGE`` when it is a real, absolute ``.AppImage`` file, else ``""``."""
    value = absolute(os.environ.get("APPIMAGE"))
    if value and value.lower().endswith(".appimage") and os.path.isfile(value):
        return value
    return ""


def ere_escape(text: str) -> str:
    """``text`` taken literally by tools that expect an extended regular expression (``pkill -f``)."""
    return _ERE_SPECIAL.sub(lambda m: "\\" + m[0], text)
