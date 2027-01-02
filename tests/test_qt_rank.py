"""Rank hunter (v1.9.5): the card on the statistics page of the new window."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, rank_engine, rank_hunter as rh
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS
from steam_idle.library import Game
from test_rank_hunter import KEY, SID, shared_ladder

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtRankTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import rank_view, window as qw
        self.rv = rank_view
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _s: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(rank_view, "in_background", lambda _o, work, done: done(work()))):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.settings = Settings(language="de", steam_id=SID, skip_above_hours=0.0, hours_per_game=0.0)
        self.win = qw.MainWindow(self.settings, Translator("de"))
        self.win.resize(1280, 900)
        self.engine = self.win.live.engine
        self.engine.games = [Game(1, "A", playtime_minutes=10656 * 60, recent_minutes=8400 * 60)]
        self.win.show()
        self.win.switchTo(self.win.stats)
        self.card = self.win.stats.rank
        self.spin()

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def test_headline_without_ladder(self):
        self.assertEqual(self.card.total.text(), "10.656,000 h")
        self.assertEqual(self.card.until.text(), "Bis 20.000 h")
        self.assertEqual(self.card.clock.text(), "15 Tage · 13 h · 45 min · 36 s")
        self.assertEqual(self.card.days.text(), "= insgesamt 444,0 Tage")
        self.assertIn("600 h am Tag", self.card.pace.text())
        self.assertIn("still", self.card.pace.text())
        self.assertEqual(self.card.tiles["rank"].value.text(), TEXTS["de"]["rk_title_3"])
        self.assertFalse(self.card.tiles["world"].isVisible())
        self.assertFalse(self.card.ask_btn.isVisible())
        self.assertEqual(self.card.ladder.text(), "")                      # off: not a word about it, no link either
        self.assertFalse(self.card.link.isVisible())
        self.assertEqual(self.card.board.lines[1][1].text(), "20.000 h")

    def test_tile_below_shows_the_same_total(self):
        self.engine.games = [*self.engine.games, Game(2, "Lent", playtime_minutes=700 * 60, kind="family")]
        self.card.refresh()
        self.win.stats.render_stats()
        self.assertEqual(self.win.stats.cards["st_hours"].value.text(), "10.656,00 h")
        self.settings.rank_count_family = True
        self.card.refresh()
        self.assertEqual(self.win.stats.cards["st_hours"].value.text(), "11.356,00 h")

    def test_paid_games_only(self):
        from steam_idle import price_target
        self.engine.games = [*self.engine.games, Game(2, "Free", playtime_minutes=344 * 60)]
        self.card.choose("paid")
        self.card.refresh()
        self.assertEqual(self.card.total.text(), "11.000,000 h")            # no prices yet: the whole library
        self.assertEqual(self.card.no_prices.text(), TEXTS["de"]["rk_no_prices"])
        price_target.save_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME, {
            1: price_target.StorePrice(final=999, regular=999), 2: price_target.StorePrice(free=True)})
        self.card.refresh()
        self.assertEqual(self.card.total.text(), "10.656,000 h")
        self.assertEqual(self.card.head.text(), TEXTS["de"]["rank_view_paid"])
        self.assertFalse(self.card.no_prices.isVisible())
        self.assertEqual([[c.text() for c in line[:3]] for line in self.card.table.cells[1:]],
                         [["Gesamt", "11.000,000 h", "2"], ["Nur bezahlte Spiele", "10.656,000 h", "1"], ["Zählt für Steam", "–", "–"]])
        self.assertEqual(self.win.stats.cards["st_hours"].value.text(), "11.000,00 h")
        self.card.pick.items["all"].click()
        self.assertEqual((self.settings.rank_view, self.card.total.text()), ("all", "11.000,000 h"))
        self.settings.rank_table = False
        self.card.refresh()
        self.assertFalse(self.card.table.isVisible())

    def test_without_games_steam_is_learning_about(self):
        from steam_idle import profile_features as pf, rank_engine
        self.engine.games = [*self.engine.games, Game(2, "New", playtime_minutes=344 * 60)]
        self.settings.rank_decimals, self.settings.rank_split = 5, False
        self.card.choose("known")
        self.card.refresh()
        self.assertEqual(self.card.total.text(), "11.000,00000 h")          # nothing checked yet
        cache = pf.ProfileFeaturesCache(cfg.CACHE_DIR / rank_engine.PROFILE_FILE)
        cache.put(1, pf.FULL)
        cache.put(2, pf.LIMITED)
        cache.save()
        self.card.refresh()
        self.assertEqual((self.card.head.text(), self.card.total.text()), ("Zählt für Steam", "10.656,00000 h"))
        self.assertEqual(self.win.stats.cards["st_hours"].value.text(), "11.000,00 h")      # a small card stays short
        self.settings.rank_table = False
        self.card.refresh()
        self.assertFalse(self.card.no_prices.isVisible())

    def test_countdown_ticks_only_while_something_runs(self):
        before = self.card.clock.text()
        self.card._count(30)
        self.assertEqual(self.card.clock.text(), before)
        self.card._running = 32
        self.card._count(60)
        self.assertEqual(self.card.total.text(), "10.656,533 h")
        self.settings.rank_decimals = 5                     # the total follows the setting at once (v2.7.3)
        self.card._count(60)
        self.assertEqual((self.card.total.text(), self.card.fine.text()), ("10.656 h · 32 min · 00 s", "000 ms"))
        self.assertTrue(self.card.fast.isActive())
        self.settings.rank_split = False
        self.card._count(60)
        self.assertEqual((self.card.total.text(), self.card.fine.isVisible()), ("10.656,53333 h", False))
        self.assertFalse(self.card.fast.isActive())
        self.settings.rank_decimals, self.settings.rank_split = 20, True
        self.card._count(60)
        self.assertRegex(self.card.fine.text(), r"^000 ms · 000 µs · 000 ns · \d{3} ps · \d{3} fs · \d{3} as$")
        self.assertEqual(self.card.clock.text(), "15 Tage · 13 h · 44 min · 20 s")
        self.settings.rank_days = "split"
        self.card._count(60)
        self.assertEqual(self.card.days.text(), "= insgesamt 444 Tage · 00 h · 32 min · 00 s")
        self.settings.rank_days = "off"
        self.card._count(60)
        self.assertFalse(self.card.days.isVisible())
        self.card.hide()
        self.assertFalse(self.card.fast.isActive())

    def test_steps_and_ladder(self):
        s = self.settings
        s.rank_goal_mode, s.rank_ladder, s.ladder_key, s.rank_clock = "step", True, KEY, "days"
        self.engine.rank.save_ladder(SID, shared_ladder())
        self.card.refresh()
        self.spin()
        self.assertEqual(self.card.until.text(), "Bis 12.000 h")
        self.assertRegex(self.card.clock.text(), r"^\d+ Tage$")
        self.assertEqual(self.card.tiles["country"].value.text(), "#8.685")
        self.assertIn("(DE)", self.card.tiles["country"].heading.text())
        self.assertIn("#3  Near", [x[0] for x in self.card.board.shown.lines])
        self.assertTrue(self.card.ask_btn.isVisible())
        self.assertTrue(self.card.link.isVisible())         # a condition of their API
        self.assertEqual(self.card.link.getUrl().toString(), rh.LADDER_SITE)

    def places(self):
        return [x[0] for x in self.card.board.shown.lines]

    def test_shading_and_order_of_the_page(self):
        from PySide6.QtCore import QPoint
        stats, board = self.win.stats, self.card.board
        self.assertLess(stats.numbers.mapTo(self.win, QPoint(0, 0)).y(), self.card.mapTo(self.win, QPoint(0, 0)).y())

        shot = lambda: board.grab().toImage()       # noqa: E731
        self.settings.rank_stripes = "off"
        self.card.refresh()
        bare = shot()
        for way in ("rows", "columns", "both"):
            self.settings.rank_stripes = way
            self.card.refresh()
            self.assertNotEqual(shot(), bare, way)
        self.settings.rank_cards_first = False
        stats.hide()
        stats.show()
        self.spin()
        self.assertGreater(stats.numbers.mapTo(self.win, QPoint(0, 0)).y(), self.card.mapTo(self.win, QPoint(0, 0)).y())

    def test_places_below_the_named_players(self):
        s = self.settings
        s.rank_ladder, s.ladder_key = True, KEY
        now = int(time.time())
        best = tuple(rh.Player(str(i), "x", 100000.0 - 700 * i) for i in range(100))
        for day, hours, place in ((2, 9200, 8950), (1, 9956, 8817), (0, 10656, 8685)):
            self.engine.rank.save_ladder(SID, rh.Ladder(at=now - day * 86400, hours=hours, world=place * 23, region=place * 8,
                                                        country=place, code="DE", area="country", players=best))
        self.card.refresh()
        self.spin()
        self.assertEqual([x for x in self.places() if x[0] == "#" and "  " not in x], ["#8.650", "#8.600", "#8.550", "#8.500", "#8.450"])
        self.assertEqual(self.card.board.shown.lines[0][2], "35")
        self.assertIn("132", self.card.tiles["country"].sub.text())
        self.assertTrue(self.card.places_note.isVisible())
        if os.environ.get("RANK_SHOT"):
            self.card.grab().save(os.environ["RANK_SHOT"])
        self.assertTrue(self.card.area_pick.isVisible())    # v3.0.0: the other areas are there already
        self.card.area_pick.widget("world").click()
        self.spin()
        self.assertEqual((s.rank_ladder_area, self.places()[0]), ("world", "#199.000"))
        self.assertFalse(self.engine.rank.busy)
        self.card.area_pick.widget("country").click()
        self.spin()
        self.assertEqual(self.places()[0], "#8.650")
        s.rank_place_rows, s.rank_place_step = 2, 1
        self.card.refresh()
        self.assertEqual(self.places()[:2], ["#8.684", "#8.683"])
        self.assertEqual(sum(line[1].isVisible() for line in self.card.board.lines), len(self.places()) + 1)
        s.rank_places = False
        self.card.refresh()
        self.assertNotIn("#8.684", self.places())
        self.assertFalse(self.card.places_note.isVisible())

    def test_button_and_limit_below_the_places(self):
        """v3.0.0: ask again right where the numbers are, with what is in the way and the limit."""
        s, now = self.settings, time.time()
        s.rank_ladder, s.ladder_key = True, KEY
        keeper = self.engine.rank
        keeper.save_ladder(SID, shared_ladder())
        self.card.refresh()
        self.spin()
        self.assertEqual(self.card.ask_btn.text(), TEXTS["de"]["rk_ladder_btn"])
        self.assertEqual(self.card.again.text(), "Limit: 0 von 1.000 Anfragen in der letzten Stunde.")
        keeper._asked, keeper._ask_at = [now - 5] * 3, now + 900
        self.card.refresh()
        self.assertFalse(self.card.ask_btn.isEnabled())
        first, limit = self.card.again.text().split("\n")
        self.assertRegex(first, r"\d{1,2}:\d\d")
        self.assertEqual(limit, "Limit: 3 von 1.000 Anfragen in der letzten Stunde.")

    def test_patron(self):
        """v4.0.7: only the button that loads is left, and it sets nothing off."""
        s = self.settings
        s.rank_ladder, s.ladder_key = True, KEY
        self.card.refresh()
        self.assertTrue(self.card.load_btn.isVisible() and self.card.ask_btn.isVisible())
        self.assertFalse(self.card.all_btn.isVisible())                     # nobody is named yet
        s.rank_ladder_patron = True
        self.engine.rank.save_ladder(SID, shared_ladder())
        self.card.refresh()
        self.assertEqual([b.isVisible() for b in (self.card.load_btn, self.card.ask_btn, self.card.all_btn)], [True, False, True])
        with mock.patch.object(self.engine.rank, "fetch", return_value=True) as fetch:
            self.card.load_btn.click()
        self.assertIsNone(fetch.call_args.kwargs["refresh"])

    def test_whole_ranking(self):
        """v4.0.7: every name of the last answer, the own line, what is missing, and another area."""
        from steam_idle.qt_ui import ladder_dialog
        s, now = self.settings, time.time()
        s.rank_ladder, s.ladder_key, s.rank_ladder_patron, s.rank_ladder_area = True, KEY, True, "world"
        names = ("Nordlicht", "Kaffeekanne", "zzz", "Idle Hans", "Pixelpanda", "Frau Holle", "404 Schlaf", "Dauerläufer")
        world = tuple(rh.Player(str(76561190000000000 + n), f"{names[n % 8]} {n + 1}", 180000.0 - n * 120.5) for n in range(1000))
        home = (rh.Player("1", "A", 20000.0), rh.Player(SID, "Ich", 10000.0), rh.Player("3", "C", 9000.0))
        before = {p.steam_id: p.hours - 24 - n % 700 for n, p in enumerate(world) if n % 5}
        ladder = rh.Ladder(now, 10000.0, 199000, 0, 2, "DE", "world", world, now - 86400, before, others={"country": rh.Ladder(now, area="country", players=home)})
        self.engine.rank.save_ladder(SID, ladder)
        with mock.patch.object(ladder_dialog, "in_background", lambda _o, work, done: done(work())):
            d = ladder_dialog.open_ladder(self.win)
            self.spin()
            rows = d.table.model.rows()
            self.assertEqual((len(rows), rows[999].place), (1000, 1000))
            self.assertIn("1.000 Namen", d.status.text())
            self.assertIn("Bis Platz #1.000 fehlen dir", d.status.text())
            self.assertFalse(d.areas.widget("region").isVisible())
            if os.environ.get("RANK_SHOT"):
                self.spin(0.6)                                              # the window fades in
                self.win.grab().save(os.environ["RANK_SHOT"])
            d.search.setText("hans 4")
            self.assertTrue(0 < len(d.table.model.rows()) < 125)
            d.search.clear()
            d.areas.widget("country").click()
            rows = d.table.model.rows()
            self.assertEqual([(r.name, r.gap, r.me) for r in rows], [("A", 10000, False), ("Ich", 0, True), ("C", -1000, False)])
            self.assertEqual([c.text(rows[2]) for c in d.table.model.columns][:4], ["#3", "C", "9.000 h", "\u22121.000 h"])
            self.assertNotIn("fehlen", d.status.text())
            with mock.patch.object(ladder_dialog.webbrowser, "open") as opened:
                d.open_profile(rows[1])
            opened.assert_called_once_with(f"https://steamcommunity.com/profiles/{SID}")
            with mock.patch.object(self.engine.rank, "fetch", return_value=True) as fetch:
                d.load_btn.click()
            self.assertIsNone(fetch.call_args.kwargs["refresh"])
            d.done(0)
            self.spin()

    def test_steam_ladder_has_its_own_pace(self):
        """v3.0.0: every ten minutes from the last look, apart from the samples."""
        s, engine = self.settings, self.engine
        s.rank_ladder, s.ladder_key = True, KEY
        with mock.patch.object(rank_engine, "take_sample") as sample, mock.patch.object(rank_engine, "look_at_ladder") as look:
            def tick(now):
                engine._rank_tick(now)
                end = time.monotonic() + 5
                while engine._rank_writing and time.monotonic() < end:
                    time.sleep(0.01)
            engine._rank_next, engine._ladder_next = 1e9, 0.0
            tick(1000.0)
            self.assertEqual((sample.call_count, look.call_count), (0, 1))
            self.assertTrue(1000 < engine._ladder_next <= 1000 + rank_engine.LADDER_SECONDS)
            tick(1000.0 - 1)
            self.assertEqual(look.call_count, 1)
            s.rank_ladder, engine._rank_next = False, 0.0
            tick(2000.0)
            self.assertEqual((sample.call_count, look.call_count), (1, 1))

    def test_key_does_not_wait_ten_minutes(self):
        self.engine._ladder_next = 1e9
        self.win.set_option("ladder_key", KEY)
        self.assertEqual(self.engine._ladder_next, 0.0)

    def test_ask_and_errors(self):
        self.card.ask()
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.settings_page)
        self.settings.rank_ladder, self.settings.ladder_key = True, KEY
        self.engine.rank.error = "key"
        self.card.refresh()
        self.assertEqual(self.card.ladder.text(), TEXTS["de"]["rk_err_key"])

    def test_second_goal(self):
        from PySide6.QtWidgets import QBoxLayout
        self.assertEqual((self.card.far.head.text(), self.card.far.time.text()), ("Bis 100.000 h", "148 Tage · 21 h · 45 min · 36 s"))
        self.win.resize(1700, 900)
        self.spin()
        self.assertEqual(self.card.downs.direction(), QBoxLayout.Direction.LeftToRight)
        self.win.resize(900, 900)
        self.spin()
        self.assertEqual(self.card.downs.direction(), QBoxLayout.Direction.TopToBottom)
        for off in (0, 10000, 20000):                       # off, reached, the next goal anyway
            self.settings.rank_far_goal = off
            self.card.recount()
            self.assertFalse(self.card.far.isVisible(), off)

    def test_all_reached_and_off(self):
        self.settings.rank_goals = "5000"
        self.card.refresh()
        self.assertEqual(self.card.until.text(), TEXTS["de"]["rk_all_reached"])
        self.assertFalse(self.card.clock.isVisible())
        self.settings.rank_card = False
        self.win.switchTo(self.win.settings_page)
        self.win.switchTo(self.win.stats)
        self.spin()
        self.assertFalse(self.card.isVisible())


if __name__ == "__main__":
    unittest.main()
