"""The roadmap (docs/ROADMAP.md, and its translations; until v3.7.3 in the README) must stay complete.

The roadmaps of languages that are not in LANGS may begin with the version that brought them and link to the English roadmap for the rest.

Tobias asked on 2026-12-20 that the roadmap is always up to date: every
released version is listed, in every language, and the newest row is the
version in VERSION. A pull request that bumps the version without adding the
roadmap row fails here.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENGLISH = ROOT / "docs" / "ROADMAP.md"
LANGS = "de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga".split()
LATER = sorted(p.parent.name for p in (ROOT / "docs" / "i18n").glob("*/ROADMAP.md") if p.parent.name not in LANGS)
ROW = re.compile(r"^\| (\d+\.\d+\.\d+) \| (.+) \| ✅ \|$", re.M)


def key(version):
    return tuple(int(x) for x in version.split("."))


def roadmap(path):
    return [m.group(1) for m in ROW.finditer(path.read_text(encoding="utf-8"))]


def changelog_versions():
    found = set()
    for name in ("CHANGELOG.md", "docs/CHANGELOG-Python.md", "docs/CHANGELOG-Flutter.md", "docs/CHANGELOG-Mobile.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        found |= set(re.findall(r"^## \[(\d+\.\d+\.\d+)\]", text, re.M))
    return found


class RoadmapTest(unittest.TestCase):
    def files(self):
        return [ENGLISH] + [ROOT / "docs" / "i18n" / l / "ROADMAP.md" for l in LANGS]

    def test_later_languages_list_everything_since_their_first_version(self):
        english = roadmap(ENGLISH)
        for lang in LATER:
            with self.subTest(lang=lang):
                path = ROOT / "docs" / "i18n" / lang / "ROADMAP.md"
                rows = roadmap(path)
                self.assertTrue(rows)
                self.assertEqual(rows, english[english.index(rows[0]):])
                self.assertIn("](../../ROADMAP.md)", path.read_text(encoding="utf-8"))

    def test_newest_row_is_the_current_version(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        for path in self.files():
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertEqual(roadmap(path)[-1], version)

    def test_rows_are_in_order_without_duplicates(self):
        for path in self.files():
            with self.subTest(path=str(path.relative_to(ROOT))):
                rows = roadmap(path)
                self.assertEqual(rows, sorted(set(rows), key=key))

    def test_every_released_version_is_listed(self):
        released = changelog_versions()
        self.assertGreater(len(released), 100)
        for path in self.files():
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertEqual(sorted(released - set(roadmap(path)), key=key), [])

    def test_translations_list_the_same_versions(self):
        english = roadmap(ENGLISH)
        for lang in LANGS:
            with self.subTest(lang=lang):
                self.assertEqual(roadmap(ROOT / "docs" / "i18n" / lang / "ROADMAP.md"), english)

    def test_every_readme_leads_there(self):
        for path in self.files():
            readme = ROOT / "README.md" if path == ENGLISH else path.with_name("README.md")
            with self.subTest(path=str(readme.relative_to(ROOT))):
                self.assertIn("](docs/ROADMAP.md)" if path == ENGLISH else "](ROADMAP.md)", readme.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
