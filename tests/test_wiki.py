"""The wiki in docs/wiki/ (flat: <Page>.md + <lang>-<Page>.md): every page in all 41 languages, no broken wiki links.

Only <lang>-Dialects.md stands alone: a language with dialects explains them in its own words, no other language has that page."""

import json
import re
import unittest
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent / "docs" / "wiki"
LANGS = ["de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr",
         "ja", "zh-CN", "zh-TW", "ko", "ar", "hi", "id", "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga"]
# Markdown links without a scheme, anchor or file extension are wiki page links.
LINK = re.compile(r"\]\(([^)\s#:]+)(?:#[^)]*)?\)")


def with_dialects():
    """The languages that have dialects."""
    about = [json.loads(p.read_text(encoding="utf-8"))["about"] for p in (WIKI.parent.parent / "languages").glob("*.json")]
    return {row["dialect_of"] for row in about if row.get("dialect_of")}


def english_pages():
    """English pages are the files without a language prefix (flat wiki layout)."""
    prefixes = tuple(f"{lang}-" for lang in LANGS)
    return sorted(p.stem for p in WIKI.glob("*.md") if not p.stem.startswith(prefixes) and p.stem != "en-Dialects")


class WikiTest(unittest.TestCase):
    def test_english_pages_exist(self):
        pages = english_pages()
        for needed in ("Home", "_Sidebar", "_Footer", "Installation", "Settings-Reference"):
            self.assertIn(needed, pages)

    def test_every_page_translated(self):
        for lang in LANGS:
            for page in english_pages():
                if page.startswith("_"):
                    continue  # one sidebar and footer for the whole wiki
                path = WIKI / f"{lang}-{page}.md"
                with self.subTest(lang=lang, page=page):
                    self.assertTrue(path.is_file(), f"missing {path.relative_to(WIKI)}")
                    self.assertGreater(len(path.read_text(encoding="utf-8").strip()), 20)

    def test_no_extra_translated_pages(self):
        known = set(english_pages())
        for lang in LANGS:
            for path in WIKI.glob(f"{lang}-*.md"):
                base = path.stem[len(lang) + 1:]
                if base == "Dialects" or lang == "es" and base.startswith("419-"):
                    continue
                with self.subTest(file=str(path.relative_to(WIKI))):
                    self.assertIn(base, known, "translation without an English page")

    def test_exactly_the_languages_with_dialects_explain_them(self):
        self.assertEqual({p.stem.removesuffix("-Dialects") for p in WIKI.glob("*-Dialects.md")}, with_dialects())

    def test_flat_layout(self):
        # The wiki sync copies docs/wiki/*.md only: no sub folders.
        self.assertEqual([p for p in WIKI.iterdir() if p.is_dir()], [])

    def test_wiki_links_point_to_pages(self):
        names = {p.stem for p in WIKI.glob("*.md")}
        for path in WIKI.glob("*.md"):
            for target in LINK.findall(path.read_text(encoding="utf-8")):
                if "." in target or "/" in target:
                    continue  # file in the repository or external
                with self.subTest(file=str(path.relative_to(WIKI)), link=target):
                    self.assertIn(target, names)


if __name__ == "__main__":
    unittest.main()
