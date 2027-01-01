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


def capitals(text: str) -> str:
    """Text in capitals. Greek drops its accents there: ΤΡΕΧΟΥΝ ΤΩΡΑ, not ΤΡΈΧΟΥΝ ΤΏΡΑ."""
    out: list[str] = []
    for letter in unicodedata.normalize("NFC", text or ""):
        parts = unicodedata.normalize("NFD", letter)
        if "\u0370" <= parts[0] <= "\u03ff" and "\u0301" in parts:
            letter = unicodedata.normalize("NFC", parts.replace("\u0301", ""))
        out.append(letter)
    return "".join(out).upper()
