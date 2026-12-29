"""What idling costs in electricity (v3.0.9): the sums, the settings, the files, the card and the phone's block."""
import datetime as dt
import importlib.util
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, power_cost as pc
from steam_idle.config import Settings
from steam_idle.i18n import area

TEXTS = area("power_cost").TEXTS

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HOUR = 3600.0


def at(*parts: int) -> float:
    return dt.datetime(*parts).timestamp()


def opts(**changes):
    return pc.options_from({"cost_watts": 100, "cost_price": 0.40, **changes})


NOW = at(2026, 12, 27, 18)          # a Sunday


class Sums(unittest.TestCase):
    def test_overlapping_games_share_one_pc(self):
        a = at(2026, 12, 27, 8)
        r = pc.compute([[(a, a + 2 * HOUR)], [(a + HOUR, a + 3 * HOUR)]], opts(), NOW)
        today = r.periods["today"]
        self.assertEqual((today.seconds, today.games), (3 * HOUR, 4 * HOUR))
        self.assertAlmostEqual(today.kwh, 0.3)
        self.assertAlmostEqual(today.cost, 0.12)
        self.assertAlmostEqual(r.per_thousand, 30.0)
        self.assertEqual(r.since, a)

    def test_periods_begin_at_midnight(self):
        night = at(2026, 12, 27) - HOUR
        r = pc.compute([[(at(2026, 11, 30, 23), at(2026, 12, 1, 1)), (at(2026, 12, 20, 23), at(2026, 12, 21, 1)),
                         (night, night + 2 * HOUR)], [(at(2025, 12, 31, 23), at(2026, 1, 1, 1))]], opts(), NOW)
        self.assertEqual({key: p.seconds / HOUR for key, p in r.periods.items()},
                         {"today": 1, "week": 3, "month": 5, "year": 7, "all": 8})
        self.assertEqual({key: p.games / HOUR for key, p in r.periods.items()},
                         {"today": 1, "week": 3, "month": 5, "year": 7, "all": 8})

    def test_a_run_never_reaches_into_the_future(self):
        r = pc.compute([[(NOW - HOUR, NOW + HOUR)], [(NOW + HOUR, NOW + 2 * HOUR)]], opts(), NOW)
        self.assertEqual(r.periods["all"].seconds, HOUR)

    def test_pc_that_is_on_anyway(self):
        day = [[(at(2026, 12, 25), at(2026, 12, 26))]]                      # a whole Friday
        always = pc.compute(day, opts(cost_anyway="always", cost_extra_watts=10), NOW).periods["all"]
        self.assertAlmostEqual(always.kwh, 0.24)
        hours = pc.compute(day, opts(cost_anyway="hours", cost_extra_watts=10, cost_from=8, cost_to=18), NOW).periods["all"]
        self.assertAlmostEqual(hours.kwh, 1.4 + 0.1)
        other_day = opts(cost_anyway="hours", cost_extra_watts=10, cost_from=8, cost_to=18, cost_days=[5, 6])
        self.assertAlmostEqual(pc.compute(day, other_day, NOW).periods["all"].kwh, 2.4)

    def test_night_price_over_midnight(self):
        run = [[(at(2026, 12, 25, 21, 30), at(2026, 12, 25, 22, 30))]]
        r = pc.compute(run, opts(cost_night=True, cost_night_price=0.20, cost_night_from=22, cost_night_to=6), NOW)
        self.assertAlmostEqual(r.periods["all"].cost, 0.05 * 0.40 + 0.05 * 0.20)

    def test_day_and_night(self):
        self.assertAlmostEqual(pc.around_the_clock(opts()), 0.1 * 24 * 30 * 0.40)
        self.assertAlmostEqual(pc.around_the_clock(opts(cost_night=True, cost_night_price=0, cost_night_from=22, cost_night_to=6)),
                               0.1 * 16 * 30 * 0.40)

    def test_little_time_gives_no_price_per_thousand(self):
        self.assertIsNone(pc.compute([[(NOW - 60, NOW)]], opts(), NOW).per_thousand)
        self.assertIsNone(pc.compute([], opts(), NOW).since)

    @unittest.skipUnless(hasattr(time, "tzset"), "the clock of the machine cannot be moved here")
    def test_day_with_25_hours_and_a_half_hour_zone(self):
        old = os.environ.get("TZ")

        def back():
            os.environ.pop("TZ", None)
            if old is not None:
                os.environ["TZ"] = old
            time.tzset()
        self.addCleanup(back)
        os.environ["TZ"] = "Europe/Berlin"
        time.tzset()
        run = [[(at(2026, 10, 25), at(2026, 10, 26))]]
        self.assertEqual(pc.compute(run, opts(), at(2026, 10, 25, 23, 59)).periods["today"].seconds, 25 * HOUR - 60)
        os.environ["TZ"] = "Asia/Kolkata"
        time.tzset()
        run = [[(at(2026, 12, 25, 21), at(2026, 12, 25, 23))]]
        r = pc.compute(run, opts(cost_night=True, cost_night_price=0, cost_night_from=22, cost_night_to=6), NOW)
        self.assertAlmostEqual(r.periods["all"].cost, 0.04)


class Options(unittest.TestCase):
    def test_defaults_match_the_settings(self):
        fresh = Settings()
        for key, value in pc.options_from({}).items():
            self.assertEqual(getattr(fresh, key), value, key)
        self.assertTrue(pc.typical(pc.options_from(fresh)))
        self.assertFalse(pc.typical(opts()))

    def test_nonsense_in_the_file(self):
        got = pc.options_from({"cost_on": "yes", "cost_watts": float("nan"), "cost_price": -3, "cost_from": 99, "cost_to": None,
                               "cost_currency": "GOLD", "cost_anyway": ["never"], "cost_days": [6, 0, 9, "1"], "cost_parts": "playtime"})
        self.assertEqual((got["cost_on"], got["cost_watts"], got["cost_price"], got["cost_from"], got["cost_to"]), (True, 60.0, 0.0, 23, 23))
        self.assertEqual((got["cost_currency"], got["cost_anyway"], got["cost_days"], got["cost_parts"]),
                         ("EUR", "never", [0, 6], ["playtime", "achievements"]))


class Files(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def write(self, year, accounts):
        (self.folder / f"play_history_{year}.json").write_text(json.dumps({"version": 1, "accounts": accounts}), encoding="utf-8")

    def test_all_accounts_and_only_the_chosen_parts(self):
        a = int(at(2026, 12, 27, 8))
        idle, ach = pc.KIND_OF["playtime"], pc.KIND_OF["achievements"]
        self.write(2026, {"1": {idle: {f"{a}-10": a + 3600}}, "2": {idle: {f"{a}-10": a + 7200}, ach: {f"{a + 7200}-20": a + 10800}},
                          "3": "broken", "4": {idle: {"x-y": 1, f"{a}-30": "late"}}})
        self.assertEqual(pc.report(self.folder, opts(), NOW).periods["all"].seconds, 3 * HOUR)
        self.assertEqual(pc.report(self.folder, opts(cost_parts=["playtime"]), NOW).periods["all"].games, 2 * HOUR)
        self.assertEqual(pc.report(self.folder, opts(cost_parts=[]), NOW).periods["all"].seconds, 0)

    def test_files_are_read_again_only_after_a_change(self):
        a, idle = int(at(2026, 12, 27, 8)), pc.KIND_OF["playtime"]
        self.write(2026, {"1": {idle: {f"{a}-10": a + 3600}}})
        with mock.patch.object(pc.safe_store, "read_json", wraps=pc.safe_store.read_json) as read:
            pc.read(self.folder), pc.read(self.folder)
            self.assertEqual(read.call_count, 1)
            self.write(2026, {"1": {idle: {f"{a}-10": a + 36000}}})
            os.utime(self.folder / "play_history_2026.json", (NOW, NOW))  # the clock of Windows files ticks too slowly for two writes in a row
            self.assertEqual(pc.read(self.folder), [[(a, a + 36000)]])

    def test_block_for_the_phone(self):
        self.assertIsNone(pc.document({"cost_on": False}, self.folder, NOW))
        doc = json.loads(json.dumps(pc.document(opts(cost_main="week"), self.folder, NOW)))
        self.assertEqual((doc["currency"], doc["main"], doc["typical"], doc["since"], doc["watts"], doc["price"], doc["extra_watts"], doc["per_thousand"]),
                         ("EUR", "week", False, 0, 100, 0.4, None, None))
        self.assertEqual(list(doc["periods"]), list(pc.PERIODS))
        self.assertEqual(pc.document(opts(cost_anyway="always"), self.folder, NOW)["extra_watts"], 5)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class Card(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import cost_view
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        self.folder = Path(tmp.name)
        cfg.set_data_dir(self.folder)
        self.addCleanup(cfg.set_data_dir, old)
        patch = mock.patch.object(cost_view, "in_background", lambda _o, work, done: done(work()))
        patch.start()
        self.addCleanup(patch.stop)
        self.win = mock.Mock(settings=Settings(language="de"), t=Translator("de"))
        self.card = cost_view.CostCard(self.win)
        self.addCleanup(self.card.deleteLater)

    def run_for(self, hours):
        end = int(time.time())
        (self.folder / f"play_history_{dt.date.today().year}.json").write_text(json.dumps(
            {"version": 1, "accounts": {"1": {pc.KIND_OF["playtime"]: {f"{end - hours * 3600}-10": end}}}}), encoding="utf-8")

    def test_nothing_recorded(self):
        self.card.refresh()
        self.assertEqual(self.card.amount.text(), "≈ 0,00 €")
        self.assertIn(TEXTS["de"]["cost_none"], self.card.note.text())
        self.assertIn(TEXTS["de"]["cost_typical"], self.card.note.text())

    def test_amount_and_own_values(self):
        self.run_for(100)
        s = self.win.settings
        s.cost_watts, s.cost_price, s.cost_currency, s.cost_main, s.cost_anyway = 150.0, 0.4, "CHF", "all", "always"
        s.cost_extra_watts = 100.0
        self.card.refresh()
        self.assertEqual(self.card.head.text(), TEXTS["de"]["cost_p_all"])
        self.assertEqual(self.card.amount.text(), "≈ 4,00 CHF")
        self.assertEqual([label.text() for label in self.card.cells["all"][1:]], ["≈ 4,00 CHF", "10,00 kWh", "100 h", "100 h"])
        note = self.card.note.text()
        self.assertNotIn(TEXTS["de"]["cost_typical"], note)
        for part in ("150 W", "0,4 CHF", "nur 100 W", "28,80 CHF", "40,00 CHF"):
            self.assertIn(part, note)

    def test_gear_opens_the_settings(self):
        self.card.gear.click()
        self.win.open_settings.assert_called_once_with("cost")

    def test_reads_only_while_it_can_be_seen(self):
        self.card.show()
        self.assertTrue(self.card.timer.isActive())
        self.card.hide()
        self.assertFalse(self.card.timer.isActive())


if __name__ == "__main__":
    unittest.main()
