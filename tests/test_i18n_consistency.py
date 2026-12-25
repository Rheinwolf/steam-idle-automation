"""All interface languages carry the same keys and the same {placeholders}.

A missing key falls back silently to English, and a placeholder that is
missing or misspelled in one language raises KeyError at runtime – only for
users of that language. This test catches both before a release.
"""
import ast
import importlib
import re
import string
import unittest
from pathlib import Path

from steam_idle import i18n


def _fields(text: str) -> set[str]:
    names = set()
    for _, field, _, _ in string.Formatter().parse(text):
        if field is not None:
            names.add(re.split(r"[.\[!:]", field, maxsplit=1)[0])
    return names


# on purpose: the second file adds lines to the text of the first one
EXTENDED = {"ss_help"}


class I18nConsistencyTest(unittest.TestCase):
    def test_no_two_files_use_the_same_key(self):
        """v5.0.5: the last file wins, and the other text is gone without a sound. So "Paired phones" was
        called "Price history" for a while, and the Steam sign-in with the phone "Playlists"."""
        owner, twice = {}, []
        for path in sorted(Path(i18n.__file__).parent.glob("i18n_*.py")):
            texts = getattr(importlib.import_module(f"steam_idle.{path.stem}"), "TEXTS", None)
            for key, text in (texts or {}).get("en", {}).items():
                first, known = owner.setdefault(key, (path.stem, text))
                if known != text and key not in EXTENDED:       # the same text = one file hands on the other's table
                    twice.append(f"{key}: {first} and {path.stem}")
        self.assertGreater(len(owner), 1000)
        self.assertEqual(twice, [])

    def test_no_key_twice_in_one_table(self):
        for path in sorted(Path(i18n.__file__).parent.glob("i18n*.py")):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Dict):
                    keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
                    self.assertEqual(sorted({k for k in keys if keys.count(k) > 1}, key=str), [], f"{path.name}:{node.lineno}")

    def test_languages_listed_have_texts(self):
        for lang in i18n.LANGUAGE_NAMES:
            self.assertIn(lang, i18n.TEXTS, lang)

    def test_same_keys_everywhere(self):
        base = set(i18n.TEXTS["en"])
        for lang, texts in i18n.TEXTS.items():
            with self.subTest(lang=lang):
                self.assertEqual(sorted(base - set(texts)), [], f"missing in {lang}")
                self.assertEqual(sorted(set(texts) - base), [], f"only in {lang}")

    def test_same_placeholders_everywhere(self):
        en = i18n.TEXTS["en"]
        for lang, texts in i18n.TEXTS.items():
            for key, text in texts.items():
                if key not in en or not isinstance(text, str):
                    continue
                with self.subTest(lang=lang, key=key):
                    self.assertEqual(_fields(text), _fields(en[key]))

    def test_no_empty_texts(self):
        # A deliberately empty text (e.g. an icon-only column header) must be
        # empty in English too; an empty translation of a real text is a bug.
        en = i18n.TEXTS["en"]
        for lang, texts in i18n.TEXTS.items():
            for key, text in texts.items():
                if isinstance(text, str) and isinstance(en.get(key), str) and en[key].strip():
                    with self.subTest(lang=lang, key=key):
                        self.assertTrue(text.strip(), f"{lang}.{key} is empty")


if __name__ == "__main__":
    unittest.main()
