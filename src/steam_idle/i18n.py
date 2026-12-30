"""User interface texts. They live in ``languages/<code>.json`` (v3.6.0, see :mod:`language_files`), here is only what reads them."""

from __future__ import annotations

import locale

from . import language_files
from .language_files import Area as area  # noqa: F401 - for tests and scripts

TEXTS = language_files.Texts()

# Shown in Settings in this order, each in its own language. Not every one has to be installed, see language_files.available().
LANGUAGE_NAMES = {code: language.name for code, language in language_files.catalog().items()}

# Settings entry for "follow the system language" (config value "").
AUTO_LANGUAGE_LABEL = "Auto / System"

# Windows reports names such as "French_France" or "Chinese (Simplified)_China"; POSIX reports "fr_FR". The catalog has both.
# The longest one first: "zh_tw" before "zh".
_LOCALE_PREFIXES = sorted(((prefix.lower().replace("-", "_"), code) for code, language in language_files.catalog().items()
                           for prefix in language.locales), key=lambda row: -len(row[0]))


def language_from_locale(name: str) -> str:
    """Maps a locale name ("fr_FR", "French_France", "zh-Hant-TW" …) to a UI language; "" if none fits."""
    code = (name or "").strip().lower().replace("-", "_")
    return next((lang for prefix, lang in _LOCALE_PREFIXES
                 if code.startswith(prefix) and (len(code) == len(prefix) or not code[len(prefix)].isalpha())), "")


def _windows_ui_locale() -> str:
    try:
        import ctypes  # noqa: PLC0415

        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()  # type: ignore[attr-defined]
        return locale.windows_locale.get(lang_id, "")
    except Exception:  # noqa: BLE001 - not Windows or no access
        return ""


def detect_language() -> str:
    """System language if the app has it (installed or not), otherwise English."""
    candidates = [_windows_ui_locale()]
    try:
        candidates.append(locale.getlocale()[0] or "")
    except ValueError:
        pass
    import os  # noqa: PLC0415

    candidates += [os.environ.get(k, "") for k in ("LC_ALL", "LC_MESSAGES", "LANG")]
    for name in candidates:
        lang = language_from_locale(name)
        if lang:
            return lang
    return language_files.RESERVE


def wanted_language(setting: str = "") -> str:
    """The language that is meant by the setting, installed or not."""
    return setting if setting in LANGUAGE_NAMES else detect_language()


# Languages a phone has asked for and the PC does not have; :mod:`language_store` fetches them.
MISSED: set[str] = set()


def phone_language(lang: str, own: str) -> str:
    """The language for an answer to a phone: its own one if it is installed, else that of the program (setting ``own``)."""
    if lang in LANGUAGE_NAMES:
        if language_files.available(lang):
            return lang
        MISSED.add(lang)
    return own


def decimal_comma(lang: str) -> bool:
    """Languages that write 1,5 instead of 1.5 (and 1.000 instead of 1,000)."""
    language = language_files.catalog().get(lang)
    return bool(language and language.decimal_comma)


def right_to_left(lang: str) -> bool:
    language = language_files.catalog().get(lang)
    return bool(language and language.right_to_left)


def steam_language(lang: str) -> str:
    """Steam's own language names for ?l= / store requests. Steam has no Hindi."""
    language = language_files.catalog().get(lang)
    return language.steam if language else "english"


class Translator:
    """``t("key")`` in the wanted language; in English as long as that one is not installed (``wanted`` keeps it)."""

    def __init__(self, language: str = "") -> None:
        self.wanted = wanted_language(language)
        self._mine: dict[str, str] = {}
        try:
            self._mine = TEXTS[self.wanted]
            self.language = self.wanted
        except KeyError:
            self.language = language_files.RESERVE

    def __call__(self, key: str, **values) -> str:
        try:
            text = TEXTS[self.language].get(key)
        except KeyError:                # the file was removed; who speaks this language keeps it until the restart
            text = self._mine.get(key)
        if text and self.language != language_files.RESERVE and values:
            try:
                return text.format(**values)
            except (KeyError, IndexError, ValueError):      # a file from another version: other placeholders
                text = None
        text = text or TEXTS[language_files.RESERVE][key]
        return text.format(**values) if values else text
