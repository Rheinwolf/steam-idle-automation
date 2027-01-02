"""v4.0.2: when the phones hear of a new version of the program."""
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import note_bundle as nb, updater, version_news as vn  # noqa: E402
from steam_idle.config import Settings  # noqa: E402

HOUR = 3600.0
BEGIN = time.mktime((2027, 1, 2, 9, 0, 0, 0, 0, -1))


def release(version: str, unfinished: bool = False) -> updater.ReleaseInfo:
    return updater.ReleaseInfo(version=version, page_url="https://x", notes="", unfinished=unfinished, published="", assets={})


class VersionNewsTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.now, self.s = Path(folder.name), BEGIN, Settings()
        self.start()

    def start(self, current: str = "4.0.0") -> None:
        """Also a restart of the program."""
        self.bundle = nb.Bundle(lambda: self.s, lambda: self.folder, lambda: self.now)
        self.news = vn.VersionNews(self.bundle.options, lambda: self.folder, lambda: self.now, current)
        self.feed = nb.PhoneFeed(self.bundle, versions=self.news)
        self.now += 100

    def found(self, *versions: str) -> None:
        self.news.found([release(v) for v in versions])

    def look(self, wait: float = 0) -> list[list[str]]:
        self.now += wait
        before = self.feed.seq
        self.feed.observe({"free": {}, "active": []})
        self.events = [e for e in self.feed.newer(before) if e["kind"] == "version"]
        return [e["names"] for e in self.events]

    def test_first_at_once_then_together(self) -> None:
        self.found("4.0.1", "4.0.0", "3.9.9")
        self.assertEqual(self.look(), [["4.0.1"]])
        self.found("4.0.2", "4.0.1")
        self.assertEqual(self.look(HOUR), [])
        self.found("4.0.10", "4.0.2", "4.0.1")
        self.assertEqual(self.look(4 * HOUR), [])
        self.assertEqual(self.look(HOUR), [["4.0.10", "4.0.2"]])
        self.assertEqual(self.events[0]["count"], 2)
        self.found("4.0.10", "4.0.2")
        self.assertEqual(self.look(24 * HOUR), [])

    def test_once_a_day(self) -> None:
        self.s.nb_ver_way = "daily"
        self.found("4.0.1")
        self.assertEqual(self.look(HOUR), [])
        self.found("4.0.2")
        self.assertEqual(self.look(9 * HOUR), [["4.0.2", "4.0.1"]])

    def test_each_on_its_own(self) -> None:
        self.s.nb_ver_way = "each"
        self.found("4.0.2", "4.0.1")
        self.assertEqual(self.look(), [["4.0.1"], ["4.0.2"]])
        self.assertTrue(all(e["single"] for e in self.events))

    def test_waits_for_the_files(self) -> None:
        self.news.found([release("4.0.1", unfinished=True), release("nonsense"), release("")])
        self.assertEqual(self.look(), [])
        self.found("4.0.1")
        self.assertEqual(self.look(), [["4.0.1"]])

    def test_survives_the_restart_into_the_new_version(self) -> None:
        self.found("4.0.1")
        self.look()
        self.found("4.0.2")
        self.look(HOUR)
        self.start("4.0.2")
        self.assertEqual(self.look(), [["4.0.1"]])          # a new list: phones that were asleep get the last one again
        self.assertTrue(self.events[0]["again"])
        self.assertEqual(self.look(6 * HOUR), [["4.0.2"]])
        self.assertNotIn("again", self.events[0])
        self.start("4.0.2")
        self.assertEqual(self.look(13 * HOUR), [])          # too old to be told once more

    def test_after_a_downgrade_nothing_is_told_twice(self) -> None:
        self.found("4.0.1")
        self.look()
        self.now += 20 * HOUR
        self.start("3.9.0")
        self.found("4.0.1", "4.0.0")
        self.assertEqual(self.look(7 * HOUR), [])

    def test_old_news(self) -> None:
        self.s.nb_ver_way = "daily"
        self.found("4.0.1")
        self.assertEqual(self.look(8 * 24 * HOUR), [])
        self.assertEqual(self.look(24 * HOUR), [])

    def test_not_while_starting(self) -> None:
        self.now -= 90
        self.found("4.0.1")
        self.assertEqual(self.look(), [])
        self.assertEqual(self.look(90), [["4.0.1"]])

    def test_clock_set_back(self) -> None:
        self.found("4.0.1")
        self.look()
        self.now -= 48 * HOUR
        self.found("4.0.2")
        self.look()
        self.assertEqual(self.look(7 * HOUR), [["4.0.2"]])

    def test_broken_file(self) -> None:
        file = self.folder / vn.STATE_FILE_NAME
        for text in ("", "[]", "{}", '{"held": 1}', json.dumps({"known": None, "held": [[], 5, "x"], "last": [], "first": 0, "sent": 0})):
            with self.subTest(text):
                file.write_text(text, encoding="utf-8")
                self.start()
                self.assertEqual(self.look(), [])

    def test_options_reach_the_phone(self) -> None:
        answer = self.bundle.answer()
        self.assertEqual([answer[k] for k in ("ver_way", "ver_hours", "ver_hour")], ["pace", 6, 18])
        self.assertEqual(self.bundle.wish({"ver_way": "daily", "ver_hour": 99, "ver_hours": 0}), {"nb_ver_way": "daily", "nb_ver_hour": 23, "nb_ver_hours": 1})
        self.assertEqual(self.bundle.wish({"ver_way": "calm"}), {"nb_ver_way": "pace"})


if __name__ == "__main__":
    unittest.main()
