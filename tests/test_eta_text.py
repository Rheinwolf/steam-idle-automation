"""Remaining time in words, without a window."""
import unittest

from steam_idle import eta_text as et
from steam_idle.config import Settings
from steam_idle.eta import EtaStats, FreeLoad, ModeLoad, estimate_free_eta, estimate_playtime_eta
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


if __name__ == "__main__":
    unittest.main()
