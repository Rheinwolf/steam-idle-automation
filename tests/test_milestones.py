"""The party at a goal (v3.0.7): once per goal, never twice, never for a total that only looks bigger."""
from __future__ import annotations

import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, folder_merge, folder_move, i18n, milestones as ms, outlets, rank_hunter as rh
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.milestone_desk import MilestoneDesk, days_text, message

texts = i18n.area("milestones")

ME = "76561197960287930"
NOON = dt.datetime(2026, 12, 30, 12, 0).timestamp()
NIGHT = dt.datetime(2026, 12, 30, 23, 30).timestamp()
HOUR = 3600.0
OPTS, RANK = ms.options_from({}), rh.options_from({})
BASIS = ms.basis(OPTS, RANK, True)


def book(high: float, at: float = NOON) -> ms.Book:
    return ms.Book(BASIS, high, at)


def look(b: ms.Book, total: float, now: float, samples=(), opts=OPTS, basis: str = BASIS, games: int = 900) -> bool:
    return b.look(total, games, ms.goals(total, opts, RANK), opts, basis, samples, now)


class RulesTest(unittest.TestCase):
    def test_a_goal_is_celebrated_when_the_total_passes_it(self) -> None:
        b = book(19_990)
        self.assertFalse(look(b, 19_999.9, NOON + HOUR / 2))
        self.assertTrue(look(b, 20_000.2, NOON + HOUR))
        self.assertEqual([(r.hours, r.at, r.games) for r in b.waiting], [(20_000, NOON + HOUR, 900)])
        self.assertEqual(b.take().hours, 20_000)
        self.assertIsNone(b.take())

    def test_never_twice(self) -> None:
        b = book(19_990)
        look(b, 20_001, NOON + HOUR)
        b.take()
        for total in (20_002, 19_000, 20_003):          # a game left the account and came back
            self.assertFalse(look(b, total, NOON + 2 * HOUR))
        self.assertFalse(look(b, 20_004, NOON + 3 * HOUR, basis="another"))
        self.assertFalse(look(ms.Book.from_dict(json.loads(json.dumps(b.to_dict()))), 20_005, NOON + 4 * HOUR))
        self.assertEqual(b.waiting, [])

    def test_what_was_behind_before_is_only_written_down(self) -> None:
        b = ms.Book()
        self.assertTrue(look(b, 25_000, NOON))
        self.assertEqual([(r.hours, r.at, r.told) for r in b.rows], [(20_000, 0, True)])
        opts = ms.options_from({"party_goals": "20k; 24k; 26k"})
        self.assertTrue(look(b, 25_001, NOON + HOUR, opts=opts))        # a new goal that is already behind
        self.assertEqual(b.waiting, [])
        look(b, 26_001, NOON + 40 * HOUR, opts=opts)
        self.assertEqual([r.hours for r in b.waiting], [26_000])

    def test_a_party_is_made_up_for(self) -> None:
        """The update came a day after the 20,000 hours."""
        samples = [(NOON - 26 * HOUR, 19_990), (NOON - 25 * HOUR, 20_010), (NOON - HOUR, 20_700)]
        b = ms.Book()
        look(b, 20_730, NOON, samples)
        self.assertEqual([r.hours for r in b.waiting], [20_000])
        self.assertAlmostEqual(b.rows[0].at, NOON - 25.5 * HOUR)
        for days, told in ((1, True), (0, True), (2, False)):
            b = ms.Book()
            look(b, 20_730, NOON, samples, ms.options_from({"party_late_days": days}))
            self.assertEqual(b.rows[0].told, told, days)
            self.assertGreater(b.rows[0].at, 0)

    def test_a_library_that_was_read_differently_is_no_playtime(self) -> None:
        b = book(3_000)
        look(b, 25_000, NOON + 300)
        self.assertEqual(b.waiting, [])
        self.assertEqual(ms.passed_at([(NOON, 3_000), (NOON + HOUR, 25_000)], 20_000), 0)
        b = book(19_950)
        look(b, 20_010, NOON + 300)             # a Steam Deck was offline for a weekend
        self.assertEqual(len(b.waiting), 1)
        b, paid = book(19_950), ms.options_from({"party_view": "paid"})
        look(b, 20_010, NOON + 300, opts=paid)  # a price arrived
        self.assertEqual(b.waiting, [])

    def test_after_days_without_the_program(self) -> None:
        b = book(18_000)
        look(b, 20_300, NOON + 72 * HOUR)
        self.assertEqual(len(b.waiting), 1)

    def test_another_basis_starts_over(self) -> None:
        b = book(19_000)
        look(b, 21_000, NOON + 80 * HOUR, basis="another")
        self.assertEqual((b.waiting, b.basis, b.high), ([], "another", 21_000))
        look(b, 5_000, NOON + 81 * HOUR)
        self.assertEqual(b.high, 5_000)

    def test_one_party_for_several_goals(self) -> None:
        opts = ms.options_from({"party_goals": "19000; Halfway = 20000; 20k; 20001"})
        b = book(18_990)
        look(b, 20_050, NOON + 48 * HOUR, opts=opts)
        self.assertEqual(b.take().hours, 20_001)
        self.assertEqual((b.waiting, [r.name for r in b.rows]), ([], ["", "Halfway", ""]))

    def test_goals_of_the_countdown(self) -> None:
        rank = rh.options_from({"rank_goals": "Friend = 30k", "rank_goal_mode": "step", "rank_step_hours": 5000, "rank_step_rows": 1, "rank_far_goal": 90_000})

        def hours(source: str) -> list[float]:
            return [g.hours for g in ms.goals(16_000, ms.options_from({"party_source": source}), rank)]
        self.assertEqual(hours("own"), [20_000])
        self.assertEqual(hours("countdown"), [15_000, 20_000, 30_000, 90_000])
        self.assertEqual(hours("both"), [15_000, 20_000, 30_000, 90_000])

    def test_switched_off_forgets_nothing(self) -> None:
        b = book(19_999)
        look(b, 20_001, NOON + HOUR, opts=ms.options_from({"party_on": False}))
        self.assertEqual((len(b.rows), b.waiting), (1, []))

    def test_options(self) -> None:
        self.assertEqual(ms.options_from(cfg.Settings()), ms.DEFAULTS)
        bad = ms.options_from({"party_on": 1, "party_show": "loud", "party_quiet_from": 99, "party_late_days": "x", "party_pic_name": "  A \n B " + "c" * 99})
        self.assertEqual((bad["party_on"], bad["party_show"], bad["party_quiet_from"], bad["party_late_days"]), (True, "note", 23, 7))
        self.assertEqual((bad["party_pic_name"][:5], len(bad["party_pic_name"])), ("A B c", ms.NAME_MAX))
        self.assertTrue(rh.goals_ok(ms.DEFAULTS["party_goals"]))

    def test_quiet_hours(self) -> None:
        self.assertEqual([h for h in range(24) if ms.quiet_at(OPTS, h)], [0, 1, 2, 3, 4, 5, 6, 7, 22, 23])
        self.assertFalse(ms.quiet_at(ms.options_from({"party_quiet": False}), 23))
        self.assertTrue(ms.allowed(OPTS, False, NOON))
        self.assertFalse(ms.allowed(OPTS, True, NOON))
        self.assertFalse(ms.allowed(OPTS, False, NIGHT))

    def test_looks_more_often_shortly_before(self) -> None:
        goal = [rh.Goal(20_000.0)]
        self.assertEqual(ms.next_look(15_000, 32, goal), ms.LOOK_MAX)
        self.assertAlmostEqual(ms.next_look(19_999.5, 30, goal), 60)
        self.assertEqual(ms.next_look(19_999.999, 32, goal), ms.LOOK_MIN)
        self.assertEqual(ms.next_look(19_999.999, 0, goal), ms.LOOK_MAX)
        self.assertEqual(ms.next_look(20_001, 32, goal), ms.LOOK_MAX)

    def test_a_broken_file_is_no_problem(self) -> None:
        for raw in (None, [], {"high": "x", "reached": 3}, {"reached": {"1": 5, "2": {"hours": -1}, "3": {"hours": True}}}):
            self.assertEqual(ms.Book.from_dict(raw).rows, [])

    def test_two_folders_become_one(self) -> None:
        a, b = book(20_010), book(21_000)
        a.reached["20000"] = ms.Reached(20_000, at=NOON, total=20_000.1, told=True)
        b.reached["20000"] = ms.Reached(20_000, at=NOON + HOUR, told=False)
        b.reached["21000"] = ms.Reached(21_000, at=NOON, told=False)
        both = folder_merge.merge_json(ms.FILE, {ME: a.to_dict(), "1": a.to_dict()}, {ME: b.to_dict()}, True)
        merged = ms.Book.from_dict(both[ME])
        self.assertEqual([(r.hours, r.told, r.at) for r in merged.rows], [(21_000, False, NOON), (20_000, True, NOON)])
        self.assertEqual((merged.high, set(both)), (21_000, {ME, "1"}))
        self.assertTrue(folder_move._DATA_FILE.fullmatch(ms.FILE))

    def test_texts(self) -> None:
        self.assertEqual(set(texts.TEXTS), set(i18n.TEXTS))
        row = ms.Reached(20_000)
        for lang in texts.TEXTS:
            title, text = message(Translator(lang), row, OPTS)
            self.assertIn("20", title + text, lang)
            self.assertNotIn("{", title + text)
        de = Translator("de")
        self.assertEqual(days_text(de, 20_000), "833,3 Tage")
        self.assertEqual(days_text(de, 24_000), "1.000 Tage")
        self.assertEqual(message(de, ms.Reached(50_000, "Halbzeit"), ms.options_from({"party_humor": False})),
                         ("Halbzeit (50.000 h) geschafft!", "Deine Gesamtspielzeit hat 50.000 h erreicht. Das sind 2.083,3 Tage am Stück."))
        self.assertIn("party", outlets.DEFAULT_KINDS)


class DeskTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        patch = mock.patch.object(cfg, "DATA_DIR", Path(folder.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.settings = cfg.Settings(steam_id=ME, api_key="k", language="de")
        self.minutes, self.playing, self.now, self.said = 19_990 * 60, False, NOON, []
        self.desk = self.make()

    def make(self) -> MilestoneDesk:
        note = lambda kind: lambda *a: self.said.append((kind, *a))   # noqa: E731
        self.queue: list = []
        return MilestoneDesk(
            lambda: self.settings, lambda: Translator("de"), keeper=rh.Keeper(lambda: cfg.DATA_DIR / rh.FILE),
            games=lambda: [Game(1, "A", self.minutes), Game(2, "B", 0)], running=lambda: frozenset({1}), ready=lambda: True,
            playing=lambda: self.playing, log=note("log"), post=self.queue.append, party=note("party"), changed=lambda: None,
            phone=note("phone"), out=note("out"), clock=lambda: self.now)

    def look(self, hours: float) -> list[str]:
        """One look an hour later; what was said."""
        self.minutes, self.now, self.said = int(hours * 60), self.now + HOUR, []
        self.desk.options_changed()
        with mock.patch("threading.Thread") as thread:
            self.desk.tick(self.now)
            thread.call_args.kwargs["target"]()
        for step in self.queue:
            step()
        self.queue.clear()
        return [kind for kind, *_ in self.said]

    def test_party(self) -> None:
        self.assertEqual(self.look(19_990), [])
        self.assertEqual(self.look(20_001), ["log", "party", "phone", "out"])
        self.assertEqual(self.said[1][1].games, 1)
        self.assertIn("20.000 h geschafft!", self.said[2][1])
        self.assertEqual(self.look(20_010), [])
        self.desk = self.make()             # a restart
        self.assertEqual(self.look(20_020), [])
        self.assertEqual([r.hours for r in self.desk.rows], [20_000])

    def test_what_the_phone_shows(self) -> None:
        self.look(19_990)
        self.assertIsNone(self.desk.for_phone())
        self.playing = True
        self.look(20_001)
        self.assertIsNone(self.desk.for_phone())        # a party that waits is no news yet
        self.playing = False
        self.look(20_002)
        block = self.desk.for_phone()
        assert block is not None
        self.assertEqual([(row["hours"], "told" in row) for row in block["reached"]], [(20_000, False)])
        self.assertEqual(set(block["picture"]), {"form", "look", "name", "date", "days", "games"})
        json.dumps(block)
        self.settings.party_on = False
        self.assertIsNone(self.desk.for_phone())

    def test_waits_while_the_person_plays_and_over_a_restart(self) -> None:
        self.look(19_990)
        self.playing = True
        self.assertEqual(self.look(20_001), [])
        self.assertFalse(self.desk.rows[0].told)
        self.desk, self.playing = self.make(), False
        self.assertEqual(self.look(20_010), ["log", "party", "phone", "out"])
        self.assertEqual(self.look(20_020), [])

    def test_waits_at_night(self) -> None:
        self.look(19_990)
        self.now = NIGHT
        self.assertEqual(self.look(20_001), [])
        self.now = NIGHT + 11 * HOUR
        self.assertIn("party", self.look(20_100))

    def test_ways_that_are_off(self) -> None:
        self.settings.party_show, self.settings.party_phone = "off", False
        self.look(19_990)
        self.assertEqual(self.look(20_001), ["log", "out"])

    def test_nothing_is_said_when_it_cannot_be_written_down(self) -> None:
        self.look(19_990)
        with mock.patch.object(ms, "save", side_effect=OSError):
            self.assertEqual(self.look(20_001), [])
        self.assertIn("party", self.look(20_002))

    def test_an_option_changed_while_it_looked(self) -> None:
        self.look(19_990)
        self.minutes = 20_001 * 60
        self.desk.options_changed()
        with mock.patch("threading.Thread") as thread:
            self.desk.tick(self.now)
        self.settings.party_on = False
        self.desk.options_changed()
        thread.call_args.kwargs["target"]()
        self.queue.pop()()
        self.assertEqual((self.said, self.desk.rows), ([], ()))


if __name__ == "__main__":
    unittest.main()
