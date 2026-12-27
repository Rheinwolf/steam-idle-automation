"""Texts without the leading emoji of the Tk version; no Qt in here, the phone remote needs it too."""
from __future__ import annotations

import unicodedata


def plain(text: str) -> str:
    """Label without the leading emoji the Tk version uses (Fluent shows real icons)."""
    text = (text or "").strip()
    while text and not (unicodedata.category(text[0])[0] == "L" or text[0].isdecimal() or text[0] in "([\"'„“«「") \
            or text[:1] == "ℹ":   # Unicode calls this one a letter
        text = text[1:].lstrip()
    return text


def title(text: str) -> str:
    """The name of an option as the settings page shows it."""
    text = plain(text).rstrip(":")
    return text[:1].upper() + text[1:]
