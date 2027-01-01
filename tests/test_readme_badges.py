"""The badges and pictures of the README (English + 23 translations).

shields.io draws them with live values from GitHub. What it cannot know, or what would break silently, is checked
here: the number of languages, the workflows they name, and that every language shows the same badges.
"""
import json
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


def pictures_of(page):
    return [(page.parent / src).resolve() for src in re.findall(r'<img src="([^"]+)"', page.read_text(encoding="utf-8"))]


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

    def test_badges_stand_in_their_rows(self):
        # an empty line starts a new row on GitHub; without it all badges run into one lump (v3.7.4 to v3.7.8)
        rows = [[BADGE.fullmatch(line)[1] for line in row.splitlines()] for row in block(ROOT).split("\n\n")]
        self.assertEqual(rows, [["Build", "Tests", "Updated", "Downloads", "License"], ["Languages", "Platforms", "Wiki"],
                                ["Stable", "Stable: released", "Stable: downloads"], ["Newest build", "Newest build: released", "Newest build: downloads"]])

    def test_number_of_languages(self):
        self.assertIn(f"/badge/Languages-{len(TRANSLATIONS) + 1}-", block(ROOT))

    def test_dialects_stand_only_in_the_readme_of_their_language(self):
        # v3.8.1: no row and no README of their own, but a short section that leads to the page in the wiki
        files = {p.stem: json.loads(p.read_text(encoding="utf-8"))["about"] for p in (ROOT / "languages").glob("*.json")}
        dialects = {code: about["dialect_of"] for code, about in files.items() if about.get("dialect_of")}
        self.assertTrue(dialects)
        self.assertEqual([p.name for p in (ROOT / "docs" / "i18n").iterdir() if p.name in dialects], [])
        for folder in [ROOT, *TRANSLATIONS]:
            language = "en" if folder == ROOT else folder.name
            page = (folder / "README.md").read_text(encoding="utf-8")
            with self.subTest(language):
                self.assertEqual(f"/wiki/{language}-Dialects)" in page, language in dialects.values())
                self.assertEqual({code for code in dialects if files[code]["name"] in page}, {code for code, parent in dialects.items() if parent == language})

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
        scenes = {"playtime", "achievements", "free-packages", "library", "friends", "statistics", "designs", "android", "iphone", "browser", "assistants"}
        for folder in [ROOT, *TRANSLATIONS]:
            language = "en" if folder == ROOT else folder.name
            with self.subTest(language):
                pictures = pictures_of(folder / "README.md")
                self.assertEqual([p for p in pictures if not p.is_file()], [])
                self.assertIn(ROOT / "assets" / "banner.avif", pictures)
                own = ROOT / "docs" / "screenshots" / language
                self.assertEqual({p for p in pictures if ROOT / "docs" / "screenshots" in p.parents}, {own / f"{scene}.webp" for scene in scenes})

    def test_banner_moves_in_every_browser(self):
        # still picture without animations, video for Safari (.mov: GitHub serves .mp4 as a download), animated AVIF for the rest
        for folder in [ROOT, *TRANSLATIONS]:
            with self.subTest(folder.name):
                page = (folder / "README.md").read_text(encoding="utf-8")
                banner = re.search(r'<h1 align="center"><picture>\n(.*?)</picture></h1>', page, re.S)[1]
                up = "" if folder == ROOT else "../../../"
                self.assertEqual(re.findall(r'<source (\S+?=".*?") srcset="(.*?)">', banner), [('media="(prefers-reduced-motion: reduce)"', f"{up}assets/banner.webp"),
                                                                                              ('type="video/quicktime"', f"{up}assets/banner.mov")])
                self.assertRegex(banner, r'alt="Steam Idle Automation\. [^"]{10,}"')
        for name, magic in (("banner.avif", b"ftypavis"), ("banner.mov", b"ftypqt  "), ("banner.webp", b"WEBP")):
            with self.subTest(name):
                self.assertIn(magic, (ROOT / "assets" / name).read_bytes()[:16])

    def test_history_has_the_same_stops_and_pictures_in_every_language(self):
        def stops(page):
            return re.findall(r"^## (\d+\.\d+\.\d+) · ", page.read_text(encoding="utf-8"), re.M)
        english = ROOT / "docs" / "HISTORY.md"
        self.assertGreater(len(stops(english)), 15)
        for page in [english, *sorted((ROOT / "docs" / "i18n").glob("*/HISTORY.md"))]:
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertEqual(stops(page), stops(english))
                self.assertEqual([p.stem for p in pictures_of(page)], [f"v{stop}" for stop in stops(page)])
                self.assertEqual([p for p in pictures_of(page) if not p.is_file()], [])


if __name__ == "__main__":
    unittest.main()
