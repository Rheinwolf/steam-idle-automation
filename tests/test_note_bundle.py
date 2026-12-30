"""One message in the phone app instead of many (note_bundle.py)."""
from __future__ import annotations

import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import note_bundle as nb  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, area  # noqa: E402

TEXTS = area("note_bundle").TEXTS

BEGIN = dt.datetime(2026, 12, 26, 12, 0).timestamp()


class BundleTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.now, self.s = Path(folder.name), BEGIN, Settings()
        self.start()

    def start(self) -> None:
        """Also a restart of the program."""
        self.bundle = nb.Bundle(lambda: self.s, lambda: self.folder, lambda: self.now)
        self.feed, self.claimed = nb.PhoneFeed(self.bundle), 0
        self.look()

    def look(self, wait: float = 0, new: int = 0, free: bool = True, games: tuple = (), waiting: int = 1) -> list[dict]:
        self.now += wait
        self.claimed += new
        return self.feed.observe({"free": {"running": free, "claimed_session": self.claimed, "waiting": waiting},
                                  "active": [{"mode": "playtime", "appid": a, "name": n, "progress": 1.0} for a, n in games]})

    def claim(self, *names: str) -> list[dict]:
        for name in names:
            self.bundle.claimed(name)
        return self.look(5, len(names))

    def test_29_packages_are_one_message(self) -> None:
        self.now += 100
        for i in range(29):
            self.assertEqual(self.claim(f"P{i}"), [])
        self.assertEqual(self.look(4 * 60), [])
        (e,) = self.look(60)
        self.assertEqual((e["kind"], e["count"], e["total"]), ("free_claimed", 29, 29))
        self.assertEqual(e["names"], ["P0", "P1", "P2", "P3", "P4"])
        self.assertEqual(self.feed.since(0)["events"], [e])
        self.assertEqual(self.look(3600), [])
        self.assertFalse((self.folder / nb.STATE_FILE_NAME).exists())

    def test_calm_never_waits_longer_than_the_most(self) -> None:
        got = [e for i in range(20) for e in self.look(4 * 60, 1)]
        self.assertEqual([e["count"] for e in got], [16])           # claimed at minute 4 to 64, told after 60 minutes
        self.s.nb_quiet_minutes, self.s.nb_max_minutes = 30, 5      # contradictory: the rest wins
        self.look(3600)
        self.assertEqual(self.look(0, 1), [])
        self.assertEqual(self.look(10 * 60), [])
        self.assertEqual(len(self.look(20 * 60)), 1)

    def test_every_hour_and_once_a_day(self) -> None:
        self.s.nb_way = "every"
        self.assertEqual(self.look(100, 2), [])
        self.assertEqual(self.look(59 * 60), [])
        self.assertEqual([e["count"] for e in self.look(60, 1)], [3])
        self.s.nb_way = "daily"
        self.assertEqual(self.look(60, 1), [])
        self.assertEqual(self.look(4 * 3600), [])
        self.assertEqual([e["count"] for e in self.look(BEGIN + 6 * 3600 - self.now)], [1])     # 18:00
        self.assertEqual(self.look(1, 1), [])
        self.assertEqual(self.look(23 * 3600), [])
        self.assertEqual(len(self.look(3600)), 1)

    def test_last_packages_come_before_all_done(self) -> None:
        self.now += 100
        self.claim("A")
        self.bundle.claimed("B")
        got = self.look(5, 1, free=False, waiting=0)
        self.assertEqual([e["kind"] for e in got], ["free_claimed", "free_finished"])
        self.assertEqual((got[0]["count"], got[0]["names"]), (2, ["A", "B"]))
        self.assertLess(got[0]["seq"], got[1]["seq"])
        self.look(5)
        self.s.nb_way = "daily"                                     # whoever wants one a day gets one a day
        self.claim("C")
        self.assertEqual([e["kind"] for e in self.look(5, free=False)], ["free_stopped"])

    def test_restart_loses_nothing(self) -> None:
        self.claim("A", "B")
        self.now += 7200
        self.start()
        self.assertEqual(self.look(30), [])                         # the phones find the PC again first
        (e,) = self.look(31)
        self.assertEqual((e["count"], e["names"]), (2, ["A", "B"]))
        (self.folder / nb.STATE_FILE_NAME).write_text('{"free": {"first": "x"}, "game": 3}', encoding="utf-8")
        self.start()
        self.assertEqual(self.look(7200), [])

    def test_games_keep_their_sentence_for_older_apps(self) -> None:
        self.look(100, games=((1, "A"), (2, "B"), (3, "C")))
        self.assertEqual(self.look(5, games=((3, "C"),)), [])
        (e,) = self.look(300, games=((3, "C"),))
        self.assertEqual((e["kind"], e["count"], e["name"], e["names"]), ("game_finished", 2, "A, B", ["A", "B"]))
        self.look(5)
        (e,) = self.look(300)
        self.assertEqual((e["name"], e["appid"], "count" in e), ("C", 3, False))
        self.s.nb_names = 0
        self.look(5, games=((1, "A"), (2, "B")))
        self.look(5)
        (e,) = self.look(300)
        self.assertEqual((e["name"], e["names"]), ("🎮 × 2", []))

    def test_off_and_kinds(self) -> None:
        self.s.nb_names = 1
        self.look(100, 1)
        self.s.nb_way = "each"                                      # what waits goes out as well
        self.assertEqual([e["count"] for e in self.look(5)], [1])
        self.assertTrue(self.feed.since(0)["single"])
        before = self.feed.seq
        self.claim("A", "B")                                        # found in one look, still two messages
        self.assertEqual([(e["count"], e["names"]) for e in self.feed.newer(before)], [(1, ["A"]), (1, ["B"])])
        self.s.nb_way, self.s.nb_kinds = "calm", ["game"]
        self.assertNotIn("single", self.feed.since(0))
        self.assertEqual(len(self.claim("A")), 1)

    def test_other_news_only_when_chosen(self) -> None:
        self.now += 100
        self.assertTrue(self.feed.emit("notice", title="T", text="x"))
        self.s.nb_kinds = ["other"]
        for text in ("x", "y", "x"):
            self.assertEqual(self.feed.emit("notice", title="T", text=text), {})
        self.assertTrue(self.feed.at_once("notice", title="T", text="test"))
        self.assertTrue(self.feed.emit("chat", to={"a"}, text="hello"))
        self.assertTrue(self.feed.emit("notice", to={"a"}, text="only you"))
        (e,) = self.look(300)
        self.assertEqual((e["title"], e["text"]), ("T", "• x\n• y"))

    def test_names_do_not_drift(self) -> None:
        self.now += 100
        self.bundle.claimed("counted by nobody")
        self.claim("A")
        self.claim("B")
        self.assertEqual(self.look(300)[0]["names"], ["A", "B"])

    def test_clock_set_back(self) -> None:
        self.look(100, 1)
        self.now -= 86400
        self.look()
        self.assertEqual(len(self.look(300)), 1)


class OptionTests(unittest.TestCase):
    def test_settings_and_defaults_agree(self) -> None:
        self.assertEqual(nb.options_from(Settings()), nb.options_from({}))

    def test_nonsense(self) -> None:
        o = nb.options_from({"nb_kinds": "free", "nb_way": 3, "nb_hour": 99, "nb_names": None, "nb_quiet_minutes": 0})
        self.assertEqual((o["nb_kinds"], o["nb_way"], o["nb_hour"], o["nb_names"], o["nb_quiet_minutes"]),
                         (["free", "game"], "calm", 23, 5, 1))
        self.assertEqual(nb.options_from({"nb_kinds": []})["nb_kinds"], [])

    def test_a_phone_changes_only_what_it_may(self) -> None:
        s = Settings(nb_hour=7)
        bundle = nb.Bundle(lambda: s, lambda: Path(tempfile.gettempdir()) / "sia-nowhere")
        self.assertEqual(bundle.answer()["way"], "calm")
        self.assertEqual(bundle.wish({"action": "notify_when", "way": "daily", "hour": 99, "remote_token": "x"}), {"nb_way": "daily", "nb_hour": 23})
        self.assertEqual(bundle.wish({"way": "nonsense"}), {"nb_way": "calm"})
        self.assertEqual(bundle.wish({}), {})

    def test_texts_in_all_languages(self) -> None:
        self.assertEqual(len(TEXTS), len(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual(texts.keys(), TEXTS["en"].keys(), lang)
            self.assertTrue(all(texts.values()), lang)


if __name__ == "__main__":
    unittest.main()
