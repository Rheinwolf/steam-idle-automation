"""v3.6.3: no language is half there. The places are in packaging/language_complete.py."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "packaging"), str(ROOT / "src")]
import language_complete as complete  # noqa: E402
import languages  # noqa: E402


class CompleteTest(unittest.TestCase):
    def test_every_language_is_everywhere(self):
        for code in languages.codes():
            with self.subTest(language=code):
                self.assertEqual(complete.gaps(code)[:20], [], "python packaging/language_complete.py " + code)

    def test_a_new_language_with_nothing_but_a_line_in_the_catalog_is_red_in_every_place(self):
        rows = [*languages.catalog(), {"code": "xx", "name": "Xxish", "english": "Xxish"}]
        with mock.patch.object(languages, "catalog", return_value=rows), \
                mock.patch.object(complete, "texts", return_value=["xx: in the catalog, but there is no languages/xx.json"]):
            for place, look in complete.PLACES.items():
                with self.subTest(place=place):
                    self.assertTrue(look("xx"))

    def test_a_dialect_needs_no_readme_wiki_or_change_logs_but_everything_else(self):
        self.assertEqual(languages.dialects(), ["bar", "nds", "gsw"])
        self.assertEqual(set(complete.PLACES) - complete.places_of("bar"), {"github", "pictures", "privacy", "wiki", "change log window", "discord"})
        self.assertNotIn("dialect page", complete.places_of("de"))
        self.assertEqual(languages.areas_of("de") - languages.areas_of("bar"), {languages.SETUP_AREA})
        rows = [*languages.catalog(), {"code": "xx", "name": "Xxish", "english": "Xxish", "dialect_of": "de"}]
        with mock.patch.object(languages, "catalog", return_value=rows), \
                mock.patch.object(complete, "texts", return_value=["xx: in the catalog, but there is no languages/xx.json"]):
            for place in complete.places_of("xx"):
                with self.subTest(place=place):
                    self.assertTrue(complete.PLACES[place]("xx"))

    def test_a_forgotten_english_sentence_is_found(self):
        page = ROOT / "docs" / "wiki" / "Playtime.md"
        self.assertTrue(complete.translated(page, page))
        self.assertEqual(complete.translated(page, ROOT / "docs" / "wiki" / "ur-Playtime.md"), [])


if __name__ == "__main__":
    unittest.main()
