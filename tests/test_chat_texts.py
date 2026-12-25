"""The texts of the messenger: complete in all languages, and the phone apps have the newest ones."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "packaging"), str(ROOT / "src")]

import chat_l10n  # noqa: E402
from steam_idle import chat_options, i18n, i18n_chat  # noqa: E402


class TextTest(unittest.TestCase):
    def test_every_language_has_every_text_with_the_same_places(self) -> None:
        for key, row in i18n_chat._ROWS.items():
            self.assertEqual(len(row), 17, key)
            places = set(re.findall(r"\{\w+\}", row[0]))
            for lang, text in zip(i18n_chat.LANGS, row):
                self.assertTrue(text.strip(), (key, lang))
                self.assertEqual(set(re.findall(r"\{\w+\}", text)), places, (key, lang))
                self.assertEqual(i18n.TEXTS[lang][key], text)

    def test_phones_are_up_to_date(self) -> None:
        for lang in i18n_chat.LANGS:
            there = (chat_l10n.PHONE / f"{lang}.tsv").read_text(encoding="utf-8").splitlines()
            mine = [line for line in there if line.startswith(chat_l10n.OWN)]
            self.assertEqual(mine, chat_l10n.lines(lang), f"{lang}: run packaging/chat_l10n.py")

    def test_every_choice_has_a_name(self) -> None:
        for key, (_best, allowed) in chat_options.CHOICES.items():
            for value in allowed:
                name = f"{key}_{value}" if key == "chat_note" else f"ch_burn_{value}" if key == "chat_burn" or not value else f"ch_day_{value}"
                self.assertIn(name, i18n_chat._ROWS)


if __name__ == "__main__":
    unittest.main()
