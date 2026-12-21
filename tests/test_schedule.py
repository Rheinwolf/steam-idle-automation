import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import schedule as sc  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402

MON = dt.datetime(2026, 12, 21)  # a Monday


def at(day_offset: int, hh: int, mm: int = 0) -> dt.datetime:
    return MON + dt.timedelta(days=day_offset, hours=hh, minutes=mm)


def rule(**kw):
    base = {"action": "allow", "days": list(range(7)), "start": "22:00", "end": "08:00",
            "modes": ["playtime"]}
    base.update(kw)
    return sc.normalize_rule(base)


class ParseTests(unittest.TestCase):
    def test_times(self):
        self.assertEqual(sc.parse_time("7"), "07:00")
        self.assertEqual(sc.parse_time("22:30"), "22:30")
        self.assertEqual(sc.parse_time("25:00", "01:00"), "01:00")
        self.assertEqual(sc.parse_time("abc"), "00:00")

    def test_dates(self):
        self.assertEqual(sc.parse_date("2026-12-22"), dt.datetime(2026, 12, 22))
        self.assertEqual(sc.parse_date("2026-12-22", end_of_day=True), dt.datetime(2026, 12, 23))
        self.assertEqual(sc.parse_date("2026-12-22 20:00"), dt.datetime(2026, 12, 22, 20))
        self.assertIsNone(sc.parse_date("2026-02-30"))
        self.assertIsNone(sc.parse_date(""))

    def test_normalize_rule_cleans_everything(self):
        r = sc.normalize_rule({"action": "nope", "days": [9, 1, 1, "x", 0], "start": "x",
                               "modes": ["cards", "bogus"], "max_parallel": 99, "date_until": "bad"})
        self.assertEqual(r["action"], "allow")
        self.assertEqual(r["days"], [0, 1])
        self.assertEqual(r["modes"], ["cards"])
        self.assertEqual(r["max_parallel"], 32)
        self.assertEqual(r["date_until"], "")
        self.assertIsNone(sc.normalize_rule("nope"))

    def test_mode_options_free_cannot_pause(self):
        opts = sc.normalize_mode_options({"free": {"outside": "pause", "auto_start": True},
                                          "playtime": {"outside": "ignore"}})
        self.assertEqual(opts["free"]["outside"], "stop")
        self.assertTrue(opts["free"]["auto_start"])
        self.assertEqual(opts["playtime"]["outside"], "ignore")
        self.assertEqual(opts["achievements"]["outside"], "pause")


class EvaluationTests(unittest.TestCase):
    def test_no_rules_means_always(self):
        self.assertTrue(sc.is_allowed([], "playtime", at(0, 12)))

    def test_overnight_window(self):
        rules = [rule()]
        self.assertTrue(sc.is_allowed(rules, "playtime", at(0, 23)))
        self.assertTrue(sc.is_allowed(rules, "playtime", at(1, 7, 59)))
        self.assertFalse(sc.is_allowed(rules, "playtime", at(1, 8)))
        self.assertFalse(sc.is_allowed(rules, "playtime", at(0, 12)))
        # other modes are not touched by this rule
        self.assertTrue(sc.is_allowed(rules, "cards", at(0, 12)))

    def test_overnight_belongs_to_start_day(self):
        rules = [rule(days=[4])]  # Friday night only
        self.assertTrue(sc.is_allowed(rules, "playtime", at(4, 23)))   # Fri 23:00
        self.assertTrue(sc.is_allowed(rules, "playtime", at(5, 3)))    # Sat 03:00
        self.assertFalse(sc.is_allowed(rules, "playtime", at(5, 23)))  # Sat 23:00
        self.assertFalse(sc.is_allowed(rules, "playtime", at(4, 3)))   # Fri 03:00 belongs to Thursday

    def test_whole_day_and_disabled(self):
        rules = [rule(days=[5, 6], start="00:00", end="00:00")]
        self.assertTrue(sc.is_allowed(rules, "playtime", at(5, 12)))
        self.assertFalse(sc.is_allowed(rules, "playtime", at(0, 12)))
        rules[0]["enabled"] = False
        self.assertTrue(sc.is_allowed(rules, "playtime", at(0, 12)))

    def test_block_beats_allow(self):
        rules = [rule(start="00:00", end="00:00"), rule(action="block", start="18:00", end="23:00")]
        self.assertTrue(sc.is_allowed(rules, "playtime", at(0, 12)))
        self.assertFalse(sc.is_allowed(rules, "playtime", at(0, 19)))
        self.assertEqual(sc.matching_rule(rules, "playtime", at(0, 19))["action"], "block")

    def test_only_block_rules(self):
        rules = [rule(action="block", days=[0, 1, 2, 3, 4], start="09:00", end="17:00")]
        self.assertFalse(sc.is_allowed(rules, "playtime", at(0, 10)))
        self.assertTrue(sc.is_allowed(rules, "playtime", at(5, 10)))

    def test_date_range_expires(self):
        rules = [rule(date_until="2026-12-22 20:00")]
        self.assertFalse(sc.is_allowed(rules, "playtime", at(0, 12)))
        # after the end the rule no longer counts -> no allow rules -> free
        self.assertTrue(sc.is_allowed(rules, "playtime", at(1, 21)))
        rules = [rule(date_from="2026-12-24")]
        self.assertTrue(sc.is_allowed(rules, "playtime", at(0, 12)))
        self.assertFalse(sc.is_allowed(rules, "playtime", at(3, 12)))

    def test_parallel_limit(self):
        rules = [rule(max_parallel=10), rule(start="23:00", end="02:00", max_parallel=4)]
        self.assertEqual(sc.parallel_limit(rules, "playtime", at(0, 22, 30)), 10)
        self.assertEqual(sc.parallel_limit(rules, "playtime", at(0, 23, 30)), 4)
        self.assertEqual(sc.parallel_limit(rules, "playtime", at(0, 12)), 0)

    def test_next_change(self):
        rules = [rule()]
        self.assertEqual(sc.next_change(rules, "playtime", at(0, 12)), at(0, 22))
        self.assertEqual(sc.next_change(rules, "playtime", at(0, 23)), at(1, 8))
        self.assertIsNone(sc.next_change([], "playtime", at(0, 12)))
        rules = [rule(start="00:00", end="00:00", date_until="2026-12-22 20:00")]
        self.assertIsNone(sc.next_change(rules, "playtime", at(0, 12)))  # allowed now and after

    def test_watcher_reports_changes_only(self):
        w = sc.ScheduleWatcher()
        rules = [rule()]
        self.assertEqual(w.check(rules, at(0, 21)), [])
        self.assertEqual(w.check(rules, at(0, 21, 30)), [])
        self.assertEqual(w.check(rules, at(0, 22)), [("playtime", "allowed")])
        self.assertEqual(w.check(rules, at(1, 8)), [("playtime", "blocked")])
        w.reset()
        self.assertIn(("playtime", "blocked"), w.check(rules, at(1, 9), report_start=True))

    def test_describe(self):
        names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        text = sc.describe_rule(rule(days=[0, 1, 2, 3, 4, 6], max_parallel=3), names,
                                {"playtime": "Playtime"}, {"parallel": "max {n}"})
        self.assertEqual(text, "Mon–Fri, Sun · 22:00–08:00 · Playtime · max 3")

    def test_presets_are_valid(self):
        for name, tmpl in sc.PRESETS.items():
            self.assertIsNotNone(sc.normalize_rule(dict(tmpl, name=name)))


class SchedulerCapTests(unittest.TestCase):
    def test_cap_lowers_parallel_limit(self):
        from types import SimpleNamespace
        from steam_idle.scheduler import MODE_IDLE, Scheduler
        fake = SimpleNamespace(settings=Settings(max_parallel=30), mode=MODE_IDLE, schedule_cap=0)
        self.assertEqual(Scheduler.parallel_limit.fget(fake), 30)
        fake.schedule_cap = 4
        self.assertEqual(Scheduler.parallel_limit.fget(fake), 4)
        fake.schedule_cap = 50
        self.assertEqual(Scheduler.parallel_limit.fget(fake), 30)


class ConfigTests(unittest.TestCase):
    def test_settings_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            s = Settings()
            self.assertFalse(s.schedule_enabled)
            s.schedule_enabled = True
            s.schedule_rules = [{"name": "Nachts", "days": [0, 9], "start": "22", "end": "8",
                                 "modes": ["playtime", "x"]}]
            s.schedule_modes = {"free": {"outside": "pause", "auto_start": True}}
            save_settings(s, path)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn("schedule_rules", data)
            back = load_settings(path)
            self.assertTrue(back.schedule_enabled)
            self.assertEqual(back.schedule_rules[0]["start"], "22:00")
            self.assertEqual(back.schedule_rules[0]["days"], [0])
            self.assertEqual(back.schedule_rules[0]["modes"], ["playtime"])
            self.assertEqual(back.schedule_modes["free"]["outside"], "stop")
            self.assertTrue(back.schedule_modes["free"]["auto_start"])


if __name__ == "__main__":
    unittest.main()
