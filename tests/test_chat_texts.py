"""The texts of the messenger: complete in all languages."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import chat_options, i18n  # noqa: E402

i18n_chat = i18n.area("chat")


class TextTest(unittest.TestCase):
    def test_every_language_has_every_text_with_the_same_places(self) -> None:
        for key, row in i18n_chat.rows.items():
            self.assertEqual(len(row), len(i18n.LANGUAGE_NAMES), key)
            places = set(re.findall(r"\{\w+\}", row[0]))
            for lang, text in zip(i18n_chat.LANGS, row):
                self.assertTrue(text.strip(), (key, lang))
                self.assertEqual(set(re.findall(r"\{\w+\}", text)), places, (key, lang))
                self.assertEqual(i18n.TEXTS[lang][key], text)

    def test_every_choice_has_a_name(self) -> None:
        for key, (_best, allowed) in chat_options.CHOICES.items():
            for value in allowed:
                name = f"{key}_{value}" if key == "chat_note" else f"ch_burn_{value}" if key == "chat_burn" or not value else f"ch_day_{value}"
                self.assertIn(name, i18n_chat.rows)


if __name__ == "__main__":
    unittest.main()
