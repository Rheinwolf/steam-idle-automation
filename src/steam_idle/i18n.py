"""User interface texts. They live in ``languages/<code>.json`` (see :mod:`language_files`), here is only what reads them."""

from __future__ import annotations

import locale
from collections.abc import Iterator, Mapping

from . import language_files
from .language_files import Area as area  # noqa: F401 - for tests and scripts

TEXTS = language_files.Texts()

# Shown in Settings in this order, each in its own language: what is in the folders and what can be fetched, see language_files.available().
LANGUAGE_NAMES = language_files.Names()

# Settings entry for "follow the system language" (config value "").
AUTO_LANGUAGE_LABEL = "Auto / System"


def language_from_locale(name: str) -> str:
    """Maps a locale name ("fr_FR", "French_France", "zh-Hant-TW" …) to a UI language; "" if none fits.

    Windows reports names such as "French_France" or "Chinese (Simplified)_China", others "fr_FR". The language files have both.
    """
    code = (name or "").strip().lower().replace("-", "_")
    return next((lang for prefix, lang in language_files.prefixes()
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
    """The language that is meant by the setting, installed or not. One that nobody knows any more counts as not set."""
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
    """``t("key")`` in the wanted language. As long as that one is not here (``wanted`` keeps it) in English, without English in any other.
    A dialect falls back on its own language first (v3.6.9)."""

    def __init__(self, language: str = "") -> None:
        self.wanted = wanted_language(language)
        self._mine: dict[str, str] = {}
        self.language = language_files.RESERVE
        for code in (self.wanted, language_files.dialect_of(self.wanted), language_files.RESERVE, *language_files.installed()):
            if mine := TEXTS.get(code):
                self._mine, self.language = mine, code
                break

    def __call__(self, key: str, **values) -> str:
        for texts in self._tables():
            if text := texts.get(key):
                try:
                    return text.format(**values) if values else text
                except (KeyError, IndexError, ValueError, AttributeError, TypeError):      # a file from another version: other placeholders
                    continue
        return self._elsewhere(key, values)

    def _tables(self) -> Iterator[Mapping[str, str]]:
        # when the file was removed, who speaks this language keeps it until the restart
        yield TEXTS.get(self.language) or self._mine
        if parent := language_files.dialect_of(self.language):
            yield TEXTS.get(parent) or {}
        yield TEXTS[language_files.RESERVE]

    @staticmethod
    def _elsewhere(key: str, values: dict) -> str:
        """Neither this language nor English has it: any other one, and at the very end the name of the text."""
        for code in language_files.installed():
            if text := (TEXTS.get(code) or {}).get(key):
                try:
                    return text.format(**values) if values else text
                except (KeyError, IndexError, ValueError, AttributeError, TypeError):
                    continue
        return key
