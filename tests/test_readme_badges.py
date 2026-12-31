"""The badges and pictures of the README (English + 21 translations).

shields.io draws them with live values from GitHub. What it cannot know, or what would break silently, is checked
here: the number of languages, the workflows they name, and that every language shows the same badges.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"^<!-- badges:start -->\n(.*?)\n<!-- badges:end -->$", re.M | re.S)
BADGE = re.compile(r"\[!\[([^\]]+)\]\((https://img\.shields\.io/[^)\s]+)\)\]\((https://github\.com/Rheinwolf/steam-idle-automation/[^)\s]+)\)")
TRANSLATIONS = sorted(p.parent for p in (ROOT / "docs" / "i18n").glob("*/README.md"))


def block(folder):
    found = BLOCK.findall((folder / "README.md").read_text(encoding="utf-8"))
    return found[0] if len(found) == 1 else None


class ReadmeBadgesTest(unittest.TestCase):
    def test_every_language_shows_the_same_badges(self):
        english = block(ROOT)
        self.assertTrue(english)
        for folder in TRANSLATIONS:
            with self.subTest(lang=folder.name):
                self.assertEqual(block(folder), english)

    def test_every_line_is_a_whole_badge_with_its_link(self):
        for line in filter(None, block(ROOT).splitlines()):
            with self.subTest(line=line):
                self.assertTrue(BADGE.fullmatch(line))

    def test_number_of_languages(self):
        dialects = [p for p in TRANSLATIONS if '"dialect_of"' in (ROOT / "languages" / f"{p.name}.json").read_text(encoding="utf-8")]      # not counted
        self.assertIn(f"/badge/Languages-{len(TRANSLATIONS) - len(dialects) + 1}-", block(ROOT))

    def test_named_workflows_exist(self):
        names = set(re.findall(r"[/]([\w-]+\.yml)", block(ROOT)))
        self.assertEqual(names, {"release.yml", "tests.yml"})
        for name in names:
            self.assertTrue((ROOT / ".github" / "workflows" / name).is_file(), name)

    def test_stable_follows_the_mark_of_github(self):
        # with sort=semver shields.io shows pre-releases as stable (seen on 2026-12-24)
        stable = [url for alt, url, _ in BADGE.findall(block(ROOT)) if alt.startswith("Stable")]
        self.assertEqual(len(stable), 3)
        self.assertFalse([url for url in stable if "semver" in url or "prerelease" in url])

    def test_every_language_has_its_own_pictures(self):
        scenes = {"playtime", "achievements", "free-packages", "statistics", "designs"}
        for folder in [ROOT, *TRANSLATIONS]:
            language = "en" if folder == ROOT else folder.name
            with self.subTest(language):
                text = (folder / "README.md").read_text(encoding="utf-8")
                pictures = [folder / src for src in re.findall(r'<img src="([^"]+)"', text)]
                self.assertEqual([p for p in pictures if not p.is_file()], [])
                self.assertIn(ROOT / "assets" / "icon.png", [p.resolve() for p in pictures])
                own = ROOT / "docs" / "screenshots" / language
                self.assertEqual({p.resolve() for p in pictures if p.suffix == ".webp"},
                                 {own / f"{scene}.webp" for scene in scenes})


if __name__ == "__main__":
    unittest.main()
