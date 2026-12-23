"""Good-morning report (v4.3.9): when it comes, what it counts, and what leaves the house."""
from __future__ import annotations

import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle import morning_report as mr, problems, safe_store
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.morning_desk import MorningDesk, account_of

START = dt.datetime(2026, 12, 21, 22, 0)        # a Monday evening


def game(name: str, hours: float, unlocked=None) -> mr.GameNow:
    return mr.GameNow(name, hours * 60, unlocked)


class WhenTest(unittest.TestCase):
    def test_time_of_the_day_and_being_late(self):
        o = mr.options_from({"morning_hour": 7, "morning_minute": 30, "morning_late_hours": 2})
        at = lambda h, m=0: dt.datetime(2026, 12, 22, h, m)  # noqa: E731
        self.assertEqual([mr.is_due(o, x) for x in (at(7, 29), at(7, 30), at(9, 30), at(9, 31))], [False, True, True, False])
        self.assertFalse(mr.is_due(o, at(8), "2026-12-22"))
        punctual = mr.options_from({"morning_late_hours": 0})
        self.assertEqual([mr.is_due(punctual, x) for x in (at(8, 9), at(8, 11))], [True, False])

    def test_only_on_chosen_days_and_never(self):
        o = mr.options_from({"morning_days": [5, 6]})
        self.assertFalse(mr.is_due(o, dt.datetime(2026, 12, 22, 8)))
        self.assertEqual(mr.next_time(o, dt.datetime(2026, 12, 22, 8)), dt.datetime(2026, 12, 26, 8))
        for off in ({"morning_enabled": False}, {"morning_days": []}):
            self.assertIsNone(mr.next_time(mr.options_from(off), START))

    def test_broken_options(self):
        o = mr.options_from({"morning_hour": "99", "morning_minute": "x", "morning_days": "daily", "morning_top": -3,
                             "morning_parts": ["hours", "nonsense"], "morning_enabled": "yes"})
        self.assertEqual((o["morning_hour"], o["morning_minute"], o["morning_top"]), (23, 0, 1))
        self.assertEqual((o["morning_days"], o["morning_parts"], o["morning_enabled"]), (list(range(7)), ["hours"], True))
        self.assertEqual(mr.options_from(Settings()), mr.options_from({}))


class DeskTest(unittest.TestCase):
    def setUp(self):
        problems.take()
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.file = Path(box.name) / mr.STATE_FILE
        self.clock, self.mono = START, 0.0
        self.games: dict | None = {1: game("Portal", 10, 5), 2: game("Half-Life", 3), 3: game("Doom", 1, 0)}
        self.claimed = frozenset({"a1", "s11"})
        self.running, self.busy, self.log, self.pc, self.phone = 32, False, [], [], []
        self.s = Settings(steam_id="76561190000000001")

    def desk(self, language="en", **settings):
        for key, value in settings.items():
            setattr(self.s, key, value)
        return MorningDesk(lambda: self.s, lambda: Translator(language), measure=lambda: mr.Now(self.games, self.running, 0, 7),
                           log=self.log.append, busy=lambda: self.busy, desktop=lambda *n: self.pc.append(n),
                           phone=lambda *n: self.phone.append(n), diary=mr.Diary(lambda: self.file, lambda: self.clock),
                           claimed=lambda: self.claimed)

    def later(self, desk, **delta):
        self.clock += dt.timedelta(**delta)
        self.mono += dt.timedelta(**delta).total_seconds()
        desk.tick(self.mono)

    def night(self):
        self.games = {1: game("Portal", 18, 9), 2: game("Half-Life", 7.5), 3: game("Doom", 1, 0), 4: game("Freebie", 0.5)}
        self.claimed |= {"a4", "s44", "s45"}

    def test_a_night(self):
        desk = self.desk()
        desk.tick(0)
        self.later(desk, hours=1)
        self.night()
        problems.note(problems.GAME, "Doom")
        problems.note(problems.STEAM)
        self.later(desk, hours=8, minutes=59)
        self.assertEqual(self.phone, [])
        self.later(desk, minutes=2)
        (title, text, short), = self.phone
        self.assertEqual(title, "Good morning! Since 2026-12-21 22:00:")
        for part in ("Playtime: +12.5 h (games: 2)", "Portal (+8 h), Half-Life (+4.5 h)", "New free games: 2 (Freebie)",
                     "New achievements: 4", "with an error: 1 (Doom)", "lost: 1×", "Running now: 32, still waiting: 7",
                     "Total playtime: 27 h"):
            self.assertIn(part, text)
        for name in ("Portal", "Half-Life", "Doom", "Freebie", self.s.steam_id):
            self.assertNotIn(name, short)
        self.assertIn("+12.5 h", short)
        self.assertEqual((self.pc, len(self.log)), ([], 1))
        # once a day, and the next one starts from zero
        self.later(desk, hours=1)
        self.assertEqual(len(self.phone), 1)
        self.later(desk, hours=23)
        self.assertIn("Playtime: +0 h (games: 0)", self.phone[1][1])
        self.assertIn("No errors", self.phone[1][1])
        self.assertIn("day off", self.phone[1][1])

    def test_a_restart_in_between_changes_nothing(self):
        desk = self.desk()
        desk.tick(0)
        problems.note(problems.GAME, "Doom")
        self.later(desk, hours=1)
        self.night()
        self.later(self.desk(), hours=9, minutes=1)
        self.assertIn("+12.5 h", self.phone[0][1])
        self.assertIn("error: 1", self.phone[0][1])
        self.later(self.desk(), minutes=5)
        self.assertEqual(len(self.phone), 1)

    def test_old_hours_of_a_new_game_are_not_last_nights_work(self):
        desk = self.desk()
        desk.tick(0)
        self.games[9] = game("Borrowed", 500, 80)
        self.later(desk, hours=1)
        self.games[2] = game("Half-Life", 3, 60)        # its achievements were only asked for now
        self.later(desk, hours=1)
        self.games[9] = game("Borrowed", 502, 81)
        self.later(desk, hours=8, minutes=1)
        self.assertIn("+2 h (games: 1)", self.phone[0][1])
        self.assertIn("New achievements: 1", self.phone[0][1])

    def test_steam_reports_less_or_the_game_is_gone(self):
        desk = self.desk()
        desk.tick(0)
        self.games = {1: game("Portal", 9, 2)}
        self.later(desk, hours=10, minutes=1)
        self.assertIn("+0 h", self.phone[0][1])
        self.assertIn("New achievements: 0", self.phone[0][1])

    def test_first_start_after_the_hour_waits_for_tomorrow(self):
        self.clock = dt.datetime(2026, 12, 22, 9, 0)
        desk = self.desk()
        desk.tick(0)
        self.later(desk, hours=1)
        self.assertEqual(self.phone, [])
        self.later(desk, hours=22, minutes=1)
        self.assertEqual(len(self.phone), 1)

    def test_library_still_loading_and_never_loading(self):
        desk = self.desk()
        desk.tick(0)
        self.busy = True
        self.later(desk, hours=10, minutes=1)
        self.assertEqual(self.phone, [])
        self.busy = False
        self.later(desk, minutes=1)
        self.assertEqual(len(self.phone), 1)
        before, self.games = self.games, None
        self.later(desk, hours=24)
        self.later(desk, minutes=16)
        self.assertIn("could not be loaded", self.phone[1][1])
        self.assertNotIn("Total", self.phone[1][1])
        self.games = {**before, 1: game("Portal", 30, 5)}       # the hours are not lost, they come later
        self.later(desk, hours=24)
        self.assertIn("+20 h", self.phone[2][1])

    def test_quiet_nights_and_channels(self):
        desk = self.desk(morning_skip_empty=True, morning_desktop=True, morning_phone=False)
        desk.tick(0)
        self.later(desk, hours=10, minutes=1)
        self.assertEqual((self.log, self.pc), ([], []))
        self.night()
        self.later(desk, hours=24)
        self.assertEqual((len(self.log), len(self.pc), self.phone), (1, 1, []))

    def test_accounts_stay_apart(self):
        desk = self.desk()
        desk.tick(0)
        self.s.steam_id = "76561190000000002"
        self.games = {1: game("Portal", 900)}
        self.later(desk, hours=1)
        self.later(desk, hours=9, minutes=1)
        self.assertIn("+0 h", self.phone[0][1])
        self.assertEqual(account_of(Settings()), "local")

    def test_preview_changes_nothing_and_a_broken_file_is_survived(self):
        desk = self.desk()
        desk.tick(0)
        self.night()
        self.assertIn("+12.5 h", desk.preview())
        self.later(desk, hours=10, minutes=1)
        self.assertIn("+12.5 h", self.phone[0][1])
        self.assertIn("Last report", desk.overview()[1])
        self.file.write_text('{"accounts": {"76561190000000001": {"since": "x", "minutes": [1], "report": {"until": 5, "top": 3}}}}')
        self.later(desk, hours=24)
        desk.preview()
        desk.overview()

    def test_switched_off_forgets_the_errors(self):
        desk = self.desk(morning_enabled=False)
        problems.note(problems.GAME, "Doom")
        desk.tick(0)
        self.assertEqual(problems.take(), [])
        self.assertFalse(self.file.exists())
        self.assertIn("No report", desk.overview()[0])

    def test_every_language_and_every_line(self):
        self.night()
        r = mr.Report(1, 2, 754.0, 2, (("A", 600.0), ("B", 154.0)), 6_000_000, True, 3, ("C",), 4,
                      {k: 2 for k in problems.KINDS}, ("D",), 32, 1, 5)
        opts = mr.options_from({})
        for lang in TEXTS:
            desk = self.desk(lang)
            for day in range(mr.JOKES):
                text = "\n".join(desk.lines(mr.Report(**{**{f: getattr(r, f) for f in r.__dataclass_fields__}, "until": 86400.0 * (day + 1)})))
                self.assertNotIn("{", text, lang)
            self.assertGreaterEqual(len(text.splitlines()), len(opts["morning_parts"]) + 4)
        self.assertIn("+12,6 h", "\n".join(self.desk("de").lines(r)))
        self.assertIn("100.000 h", "\n".join(self.desk("de").lines(r)))


class SharedNightTest(unittest.TestCase):
    def test_same_words_as_the_flutter_app(self):
        """The Flutter test reads the same file, so both programs tell the same night in the same words."""
        path = Path(__file__).parent / "fixtures" / "shared" / "morning_report.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        file = Path(box.name) / mr.STATE_FILE
        safe_store.atomic_write_json(file, {"accounts": {"1": {**data["page"], "since": START.timestamp()}}})
        diary = mr.Diary(lambda: file, lambda: dt.datetime(2026, 12, 22, 12))
        settings, now = Settings(**data["options"], steam_id="1"), data["now"]

        def lines(lang: str, names: bool = True, library: bool = True) -> list[str]:
            desk = MorningDesk(lambda: settings, lambda: Translator(lang), measure=lambda: None, log=print, diary=diary)
            games = {int(k): mr.GameNow(*v) for k, v in data["games"].items()} if library else None
            state = mr.Now(games, now["running"], now["unlocking"], now["waiting"], frozenset(now["claimed"]))
            return desk.lines(diary.compare("1", state), names=names)

        self.assertEqual({"de": lines("de"), "en": lines("en"), "fr": lines("fr"),
                          "en_without_names": lines("en", names=False),
                          "en_without_library": lines("en", library=False)}, data["expected"])


if __name__ == "__main__":
    unittest.main()
