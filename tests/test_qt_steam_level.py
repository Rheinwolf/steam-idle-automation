"""The Steam level in the window: lines, goal, the way to Steam's page, settings (v3.3.5)."""
import importlib.util
import os
import sys
import tempfile
import threading
import time
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, card_buy as cb, card_farming as cf, config as cfg, steam_level as sl
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.market import MarketError

from test_card_buy import ME, Fake

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtLevelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import steam_level_dialog, window as qw
        self.mod = steam_level_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        book = sl.Book()
        book.learn(sl.Standing(4, 400, 3, 300, 100), time.time() - 10 * 86400)
        book.learn(sl.Standing(5, 550, 1234, 300, 100, 10, 42), time.time())
        sl.save(cfg.DATA_DIR / sl.FILE, {ME: book})
        self.win = qw.MainWindow(Settings(language="en", steam_id=ME, lv_skip_drops=False), Translator("en"))
        self.win.resize(1300, 900)
        self.addCleanup(self.win.deleteLater)
        self.win.live.post = lambda fn: fn()
        self.level = self.win.live.engine.level
        self.jobs = []
        self.level.post = self.jobs.append
        self.steam = Fake()
        self.desk = cb.Desk(Path(tmp.name) / "buy.db", self.steam, lambda: self.win.settings)
        self.desk._pause = lambda _seconds: None
        self.addCleanup(self.desk.stop)
        self.level.cards.get = lambda: self.desk
        self.desk.changed = lambda: self.level.cards.changed()
        self.level.wake()
        self.work()
        self.web = mock.patch.object(self.mod, "webbrowser").start()

    def work(self):
        while self.level._thread is not None:
            self.level._thread.join(5)
            while self.jobs:
                self.jobs.pop(0)()
        self.app.processEvents()

    def dialog(self):
        dialog = self.mod.LevelDialog(self.win)
        self.addCleanup(lambda: dialog.closed or dialog.on_close())
        return dialog

    def settle(self, dialog):
        """The reading ends and the window hears about it."""
        self.desk.join()
        self.app.processEvents()
        dialog.refresh()

    def cells(self, dialog):
        return [[c.text(r) for c in dialog.table.model.columns] for r in dialog.table.model.rows()]

    def test_level_and_way(self):
        d = self.dialog()
        self.assertEqual(d.head.text(), "Level 5 · 550 XP · 50 XP to level 6")
        self.assertEqual(d.bar.value(), 500)
        self.assertIn("1,234 badges: 300 XP from cards, 100 XP from foil cards, 150 XP from everything else", d.lines.text())
        self.assertIn("+150 XP in 10 days, at this pace level 6 on ", d.lines.text())
        self.assertIn("have not been read yet", d.sum.text())
        self.assertFalse(d.cart_btn.isEnabled())
        d.price_btn.click()                 # the badges
        self.settle(d)
        self.assertIn("Sets without a known price: 3", d.sum.text())
        d.price_btn.click()                 # their cards
        self.settle(d)
        row = d.table.model.rows()[0]
        self.assertEqual((row.key, row.count, row.cost), ("30", 1, 10))
        self.assertEqual(self.cells(d)[0][:4], ["Never", "0 → 1", "+100", "1"])
        self.assertIn("In the list: 1, of which 0 without buying anything.", d.sum.text())
        d.open_badge(row)
        self.web.open.assert_called_once_with(f"https://steamcommunity.com/profiles/{ME}/gamecards/30/")

    def test_goal_and_budget(self):
        self.desk.load(), self.desk.join()
        self.desk.ask_prices(["10", "20"], 5), self.desk.join()
        d = self.dialog()
        self.assertTrue(d.own.isHidden())
        d.which.setCurrentIndex(sl.GOALS.index(sl.OWN))
        self.assertEqual((self.win.settings.lv_goal, d.own.isHidden()), ("own", False))
        d.own.setValue(9)
        d.refresh()
        self.assertEqual(self.win.settings.lv_own, 9)
        self.assertEqual([(r.key, r.count) for r in d.table.model.rows()], [("20", 2), ("10", 2)])
        d.most.setValue(0.2)
        self.assertEqual([(r.key, r.count) for r in d.table.model.rows()], [("20", 2)])
        self.assertIn("Your spending limit ends the list here.", d.sum.text())
        d.own.setValue(3)
        d.refresh()
        self.assertIn("Level 3 is reached.", d.sum.text())

    def test_steams_page_opens_only_after_a_yes(self):
        self.desk.load(), self.desk.join()
        self.desk.ask_prices(["10", "20"], 5), self.desk.join()
        d = self.dialog()
        with mock.patch.object(d, "preview", return_value=False) as asked:
            d.cart_btn.click()
        self.assertIn("Twenty: 1 × ", asked.call_args[0][1])
        self.web.open.assert_not_called()
        with mock.patch.object(d, "preview", return_value=True):
            d.cart_btn.click()
        self.assertIn("/market/multibuy", self.web.open.call_args[0][0])
        self.assertEqual(self.level.plan("tools").opened, ("20",))
        self.assertIn("Sets whose page at Steam was opened: 1.", d.sum.text())
        # the next click finds out first what was bought: the card is there now, so there is nothing left to buy
        self.steam.cards["20"] = ([cf.SetCard("A/B", 2), cf.SetCard("C (x)", 1)], (), 3)
        self.web.open.reset_mock()
        with mock.patch.object(d, "preview", return_value=True) as asked, mock.patch.object(self.mod, "tell") as told:
            d.cart_btn.click()
            self.settle(d)
        asked.assert_not_called()
        self.web.open.assert_not_called()
        told.assert_called_once()
        self.assertEqual([(r.key, r.cost) for r in d.table.model.rows()], [("20", 0)])

    def test_old_prices_are_read_again_first(self):
        self.desk.load(), self.desk.join()
        self.desk.ask_prices(["10", "20"], 5), self.desk.join()
        d = self.dialog()
        later = time.time() + 40 * 86400
        self.desk._clock = lambda: later
        d.refresh()
        self.assertFalse(d.table.model.rows()[0].current)
        self.steam.price = 12
        go, offers = threading.Event(), self.steam.offers       # Steam answers only after the look at the window (v3.3.9)
        self.addCleanup(go.set)
        self.steam.offers = lambda name: go.wait(20) and offers(name)
        with mock.patch.object(d, "preview", return_value=True) as asked:
            d.cart_btn.click()
            asked.assert_not_called()
            go.set()
            self.settle(d)
        self.assertIn("0.12", asked.call_args[0][1])
        self.web.open.assert_called_once()

    def test_without_a_login_the_level_is_still_there(self):
        self.level.cards.get = lambda: None
        d = self.dialog()
        self.assertIn("Level 5", d.head.text())
        self.assertIn("needs your sign-in at Steam's website", d.sum.text())
        self.assertFalse(d.price_btn.isEnabled() or d.cart_btn.isEnabled())

    def test_an_empty_list_says_why(self):
        """v3.7.5: an empty table without a word looked like a broken program."""
        self.desk.load(), self.desk.join()
        d = self.dialog()
        self.assertIn("No prices are known yet.", d.sum.text())
        self.desk.book.badges = {k: replace(b, level=5) for k, b in self.desk.book.badges.items() if not b.foil}
        d.refresh()
        self.assertEqual(d.table.model.rows(), [])
        self.assertIn("Right now there is no badge that only lacks cards.", d.sum.text())
        self.desk.book.badges = {k: replace(b, level=0, drops=2) for k, b in self.desk.book.badges.items()}
        self.win.settings.lv_skip_drops = True
        d.refresh()
        self.assertIn(f"still drop free cards: {len(self.desk.book.badges)}.", d.sum.text())
        self.assertNotIn("there is no badge", d.sum.text())

    def test_steams_new_page_is_named_as_the_reason(self):
        self.steam.badges = mock.Mock(side_effect=MarketError("changed"))
        d = self.dialog()
        d.price_btn.click()
        self.settle(d)
        self.assertIn("the page looks different now", d.status.text())

    def test_the_button_and_the_settings(self):
        dialog = self.mod.open_level(self.win)
        self.app.processEvents()
        dialog.open_options()
        self.app.processEvents()
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.settings_page)

    def test_every_language(self):
        self.desk.load(), self.desk.join()
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            text = self.mod.head_text(t, self.level) + "".join(self.mod.story(t, self.level, 10)) + self.mod.plan_text(t, self.level, self.level.plan("tools"))
            self.assertNotIn("{", text)
            self.assertNotIn("lv_", text)


if __name__ == "__main__":
    unittest.main()
