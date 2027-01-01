"""All interface languages carry the same keys and the same {placeholders}.

A missing key falls back silently to English, and a placeholder that is missing or misspelled
in one language would leave that text in English – only for users of that language. This test
catches both before a release. The checks themselves are in ``packaging/languages.py``, so a
translator can run them without the tests.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "packaging"), str(ROOT / "src")]

import languages  # noqa: E402
from steam_idle import i18n, language_files  # noqa: E402


class I18nConsistencyTest(unittest.TestCase):
    def test_every_language_is_complete(self):
        """Same keys in the same areas, same placeholders, nothing empty, no key twice (v2.6.7: "Paired phones"
        was called "Price history" for a while, because two tables used the same key)."""
        self.assertGreater(len(i18n.TEXTS["en"]), 7000)
        self.assertEqual(languages.problems(), [])

    def test_dialects(self):
        """v3.6.9: complete like every language, behind all of them, and never picked by itself. v3.7.0: a system in one gets the language it belongs to."""
        rows = languages.catalog()
        dialects = [row for row in rows if row["dialect_of"]]
        self.assertEqual([row["code"] for row in dialects], languages.dialects())
        self.assertLessEqual({"bar", "nds", "gsw"}, set(languages.dialects()))
        self.assertEqual(rows[-len(dialects):], dialects)
        for code, parent in ((row["code"], row["dialect_of"]) for row in dialects):
            with self.subTest(code):
                self.assertIn(parent, languages.codes())
                self.assertEqual((i18n.language_from_locale(f"{code}_DE"), i18n.Translator(code).language), (parent, code))
                self.assertEqual((language_files.dialect_of(code), i18n.decimal_comma(code)), (parent, i18n.decimal_comma(parent)))
                self.assertTrue(set(languages.setup_locales(parent)) > {code}, "the Setup would speak English to a system in this dialect")
                own, whole = (languages.flat(languages.load(c)) for c in (code, parent))
                self.assertLess(sum(own.get(key) == text for key, text in whole.items()), len(whole) // 5, "is this a translation?")

    def test_no_texts_in_the_code_any_more(self):
        """v3.6.0: a new i18n_….py goes into the language files with: python packaging/languages.py fold"""
        self.assertEqual([p.name for p in (ROOT / "src" / "steam_idle").glob("i18n_*.py")], [])
        self.assertLess((ROOT / "src" / "steam_idle" / "i18n.py").stat().st_size, 10_000)

    def test_generated_files_are_fresh(self):
        self.assertEqual(languages.stale(), [], "run python packaging/languages.py write")

    def test_the_files_are_sorted(self):
        for code in languages.codes():
            areas = languages.load(code)
            self.assertEqual(list(areas), sorted(areas, key=languages.natural_key), code)
            for area, texts in areas.items():
                self.assertEqual(list(texts), sorted(texts, key=languages.natural_key), (code, area))

    def test_phone_texts_have_no_open_gap(self):
        for path in languages.STRINGS.glob("*.tsv"):
            for line in path.read_text(encoding="utf-8").splitlines():
                self.assertNotRegex(line.split("\t", 1)[-1], r"\{\w+\}", path.name)


class ToolTest(unittest.TestCase):
    """The checks find what they are for, and a new language needs a file, nothing else."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = languages.put_into(Path(self.tmp.name) / "languages", {"en", "de"})
        patch = mock.patch.object(languages, "FOLDER", self.folder)
        patch.start()
        self.addCleanup(patch.stop)

    def test_nothing_outside_the_folder(self):
        self.assertEqual(languages.file_of("de"), self.folder / "de.json")
        for name in ("../de", "../../src/de", "/etc/de"):
            with self.subTest(name=name), self.assertRaises(SystemExit):
                languages.file_of(name)
        with self.assertRaises(SystemExit):
            languages.main(["put", str(self.folder.parent / "elsewhere")])
        self.assertFalse((self.folder.parent / "elsewhere").exists())

    def test_all_kinds_of_mistakes(self):
        self.assertEqual(languages.problems(), [])
        areas = languages.load("de")
        area = areas["accounts"]
        del area["acc_add_hint"]
        area["acc_after"] = " "
        area["acc_confirm"] = area["acc_confirm"].replace("{name}", "{nam}")
        area["acc_new"] = "neu"
        areas["ai"]["acc_busy"] = "doppelt"
        languages.save("de", areas)
        found = "\n".join(languages.problems())
        for part in ("accounts.acc_add_hint is missing", "accounts.acc_after is empty", "accounts.acc_confirm has other placeholders",
                     "accounts.acc_new is not in English", "acc_busy (accounts and ai) is there twice"):
            self.assertIn(part, found)
        path = self.folder / "de.json"
        path.write_text(re.sub(r'("acc_after": .*\n)', r"\1\1", path.read_text("utf-8")), "utf-8")
        self.assertIn("de: acc_after is there twice", languages.problems())

    def test_a_new_language(self):
        with self.assertRaises(SystemExit):
            languages.main(["new", "de", "Deutsch", "German"])
        self.assertEqual(languages.main(["new", "hy", "Հայերեն", "Armenian"]), 0)
        self.assertEqual(languages.problems(), [])
        self.assertEqual([(row["code"], row["steam"], row["locales"]) for row in languages.catalog()][-1], ("hy", "armenian", ("hy", "armenian")))
        self.assertGreater(len(languages.still_english("hy")), 6000)        # all of it waits for a translation
        self.assertLess(len(languages.still_english("de")), 700)
        self.assertIn("languages\\hy.json", languages.setup_text())
        languages.save("hy", languages.load("hy"), {"name": "Deutsch", "english": "Armenian", "steam": "armenian", "colour": 1})
        self.assertEqual(languages.problems(), ["de: another language has the same name", "hy: another language has the same name",
                                                "hy: the first line does not say its locales", "hy: colour in the first line means nothing"])

    def test_a_module_is_taken_in(self):
        module = Path(self.tmp.name) / "i18n_sample.py"
        module.write_text("TEXTS = {}", "utf-8")
        texts = {"en": {"smp_title": "Font", "acc_after": "After:"}, "de": {"smp_title": "Schrift", "acc_after": "Danach:"}}
        with mock.patch.object(languages.importlib, "import_module", return_value=mock.Mock(TEXTS=texts)):
            self.assertEqual(languages.fold([module]), ["sample"])
        self.assertFalse(module.exists())
        self.assertEqual(languages.load("de")["sample"], {"acc_after": "Danach:", "smp_title": "Schrift"})
        self.assertNotIn("acc_after", languages.load("de")["accounts"])      # the newer one wins, as before
        self.assertEqual(languages.problems(), [])


if __name__ == "__main__":
    unittest.main()
