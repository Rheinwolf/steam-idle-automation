"""v1.4.0: 17 interface languages – system language detection and language helpers."""

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import i18n  # noqa: E402
from steam_idle.i18n import (  # noqa: E402
    LANGUAGE_NAMES,
    TEXTS,
    Translator,
    decimal_comma,
    language_from_locale,
    steam_language,
)


class LocaleNameTests(unittest.TestCase):
    def test_posix_and_windows_names(self):
        cases = {
            "fr_FR": "fr", "French_France": "fr", "de_DE.UTF-8": "de", "German_Germany": "de",
            "es_ES": "es", "es": "es", "es_MX": "es-419", "es-419": "es-419", "Spanish_Mexico": "es-419", "Spanish_Spain": "es",
            "it_IT": "it", "pt_BR": "pt-BR", "pt": "pt-BR", "pt_PT": "pt-PT", "pt-AO": "pt-PT", "Portuguese_Brazil": "pt-BR",
            "Portuguese_Portugal": "pt-PT",
            "nl_BE": "nl", "pl_PL": "pl", "ru_RU": "ru", "uk_UA": "uk", "Ukrainian_Ukraine": "uk",
            "tr_TR": "tr", "ja_JP": "ja", "Japanese_Japan": "ja", "ko_KR": "ko", "ar_EG": "ar",
            "hi_IN": "hi", "Hindi_India": "hi", "en_US": "en", "English_United States": "en",
            "zh_CN": "zh-CN", "Chinese (Simplified)_China": "zh-CN", "zh-Hans": "zh-CN",
            "zh_TW": "zh-TW", "zh_HK": "zh-TW", "zh-Hant-TW": "zh-TW",
            "Chinese (Traditional)_Taiwan": "zh-TW",
        }
        for name, lang in cases.items():
            with self.subTest(name=name):
                self.assertEqual(language_from_locale(name), lang)

    def test_unknown_or_empty(self):
        for name in ("", None, "C", "C.UTF-8", "POSIX", "is_IS", "Icelandic_Iceland", "frisian"):
            with self.subTest(name=name):
                self.assertEqual(language_from_locale(name), "")

    def test_prefix_needs_word_boundary(self):
        # "hu" (Hungarian) must not become Hindi, "ar" must not catch "arn" etc.
        self.assertEqual(language_from_locale("hu_HU"), "hu")
        self.assertEqual(language_from_locale("arn_CL"), "")


class DetectTests(unittest.TestCase):
    def _detect(self, env, getlocale=(None, None), windows=""):
        with mock.patch.dict(os.environ, env, clear=True), \
             mock.patch.object(i18n.locale, "getlocale", return_value=getlocale), \
             mock.patch.object(i18n, "_windows_ui_locale", return_value=windows):
            return i18n.detect_language()

    def test_windows_ui_language_wins(self):
        self.assertEqual(self._detect({"LANG": "de_DE.UTF-8"}, windows="ja_JP"), "ja")

    def test_falls_back_to_locale_then_env(self):
        self.assertEqual(self._detect({}, getlocale=("ko_KR", "UTF-8")), "ko")
        self.assertEqual(self._detect({"LANG": "pl_PL.UTF-8"}), "pl")

    def test_unsupported_system_language_gives_english(self):
        self.assertEqual(self._detect({"LANG": "is_IS.UTF-8"}, getlocale=("is_IS", "UTF-8")), "en")

    def test_translator_auto_and_explicit(self):
        with mock.patch.object(i18n, "detect_language", return_value="fr"):
            self.assertEqual(Translator("").language, "fr")
            self.assertEqual(Translator("xx").language, "fr")
            self.assertEqual(Translator("tr").language, "tr")


class LanguageListTests(unittest.TestCase):
    def test_all_languages_have_texts(self):
        self.assertGreaterEqual(len(LANGUAGE_NAMES), 17)
        self.assertEqual(set(LANGUAGE_NAMES), set(TEXTS))

    def test_names_are_unique(self):
        self.assertEqual(len(set(LANGUAGE_NAMES.values())), len(LANGUAGE_NAMES))
        self.assertNotIn(i18n.AUTO_LANGUAGE_LABEL, LANGUAGE_NAMES.values())

    def test_weekday_lists_have_seven_entries(self):
        for lang in TEXTS:
            with self.subTest(lang=lang):
                self.assertEqual(len(Translator(lang)("schedule_days_short").split(",")), 7)

    def test_steam_language_and_decimal_comma(self):
        self.assertEqual(steam_language("zh-TW"), "tchinese")
        self.assertEqual(steam_language("pt-BR"), "brazilian")
        self.assertEqual(steam_language("hi"), "english")  # Steam has no Hindi
        self.assertEqual(steam_language("unknown"), "english")
        for lang in LANGUAGE_NAMES:
            self.assertTrue(steam_language(lang))
        self.assertTrue(decimal_comma("de"))
        self.assertFalse(decimal_comma("en"))
        self.assertFalse(decimal_comma("ja"))


class CapitalsTests(unittest.TestCase):
    def test_greek_drops_its_accents_and_keeps_the_dots(self):
        from steam_idle.plain_text import capitals
        self.assertEqual(capitals("Τρέχουν τώρα"), "ΤΡΕΧΟΥΝ ΤΩΡΑ")
        self.assertEqual(capitals("Προϋπόθεση, προΐσταμαι"), "ΠΡΟΫΠΟΘΕΣΗ, ΠΡΟΪΣΤΑΜΑΙ")

    def test_other_languages_keep_theirs(self):
        from steam_idle.plain_text import capitals
        for text in ("Läuft jetzt", "Terminé à l’été", "Běží teď", "Київ, йод", ""):
            self.assertEqual(capitals(text), text.upper())


if __name__ == "__main__":
    unittest.main()
