"""Remaining time in words, without a window."""
import unittest
from types import SimpleNamespace

from steam_idle import eta_text as et
from steam_idle.config import Settings
from steam_idle.eta import (EtaStats, FreeInflow, FreeLoad, ModeLoad, estimate_achievements_eta, estimate_free_eta,
                             estimate_playtime_eta)
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game


class EtaTextTests(unittest.TestCase):
    def test_every_language(self):
        s, stats = Settings(), EtaStats()
        games = [Game(i, f"G{i}") for i in range(1, 5)]
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            text = et.mode_text(t, estimate_playtime_eta(games, set(), s, None, False, stats), False)
            self.assertTrue(text.value.strip("–") and text.sub and text.why, lang)
            free, ach = FreeLoad(20.0, 7200.0, rate_per_hour=10.0), ModeLoad([60.0], [60.0] * 5, 4, 30.0)
            total = et.total_text(t, stats, free, ach, ModeLoad([3600.0], [3600.0] * 9, 2, 3600.0), 32, True)
            self.assertGreater(total.why.count("\n"), 5, lang)
            self.assertIn(t("total_mode_playtime"), total.sub)
            self.assertNotIn("{", total.why + total.sub + text.why)

    def test_nothing_and_endless(self):
        t, stats = Translator("en"), EtaStats()
        self.assertEqual(et.total_text(t, stats, None, None, None, 32, False), et.EtaText("–", t("total_eta_none_sub")))
        endless = et.total_text(t, stats, None, None, ModeLoad([1.0], [], 2, 1.0, endless=True), 32, True)
        self.assertEqual(endless.value, t("endless_label"))

    def test_standby(self):
        t = Translator("en")
        self.assertEqual(et.standby_text(t, True, 5).sub, t("standby_checking_now"))
        self.assertEqual(et.standby_text(t, False, None).sub, t("standby_manual_hint"))
        self.assertEqual(et.standby_text(t, False, 65).sub, t("standby_next_check", clock="0:01:05"))

    def test_inflow(self):
        self.assertIsNone(et.inflow_of(None, 1.0, 12.0))
        est = estimate_free_eta(100, Settings(), EtaStats(), running_now=True)
        self.assertGreater(et.inflow_of(est, 0.5, 9.0).count, 1)

    def test_both_times_for_the_phones(self):
        """v3.7.2: what is in the library now, and with everything Free Packages still brings."""
        s, stats = Settings(), EtaStats()
        games = [Game(i, f"G{i}") for i in range(1, 5)]
        more = FreeInflow(count=95.6, rate_per_hour=20.0)
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            est = estimate_playtime_eta(games, set(), s, None, False, stats, inflow=more)
            now, everything = et.phone_text(t, est), et.phone_all(t, est, more, 4, 8)
            self.assertEqual(now, et.phone_text(t, estimate_playtime_eta(games, set(), s, None, False, stats)), lang)
            self.assertTrue(everything["eta_all"].startswith("~") and everything["eta_all_sub"], lang)
            self.assertNotIn(everything["eta_all"], now[0], lang)
            self.assertEqual((everything["coming"], everything["progress_all"]), (96, round(4 / 104, 4)), lang)
        self.assertGreater(est.inflow_seconds, est.remaining_seconds)

    def test_nothing_to_come(self):
        t, stats = Translator("en"), EtaStats()
        est = estimate_playtime_eta([Game(1, "G")], set(), Settings(), None, False, stats)
        self.assertEqual(et.phone_all(t, est, None, 0, 1), {"eta_all": "", "eta_all_sub": "", "coming": 0, "progress_all": 0.0})

    def test_only_what_is_to_come_is_left(self):
        """Everything of today is done, the runner waits: the first time says so, the second one goes on."""
        t, more = Translator("en"), FreeInflow(count=30.0, rate_per_hour=20.0)
        snap = SimpleNamespace(running=[], pending=[], endless=False, later=set())
        for estimate in (estimate_playtime_eta, estimate_achievements_eta):
            est = estimate([], set(), Settings(), snap, True, EtaStats(), inflow=more)
            self.assertEqual(et.phone_text(t, est), (t("eta_done"), ""))
            if estimate is estimate_playtime_eta:
                self.assertTrue(et.phone_all(t, est, more, 5, 5)["eta_all"])


if __name__ == "__main__":
    unittest.main()
