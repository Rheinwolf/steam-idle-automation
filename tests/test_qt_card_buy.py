"""Buy missing cards in the window and in the settings (v3.2.7), without asking Steam and without a browser."""
from __future__ import annotations

import time
import unittest
from unittest import mock

from steam_idle import card_buy as cb, config as cfg

from tests import test_qt_friends as base
from tests.test_card_buy import Fake


@unittest.skipUnless(base.HAVE_QT and base.HAVE_SCREEN, "needs PySide6 and a screen")
class CardBuyWindowTests(unittest.TestCase):
    setUpClass = base.FriendsWindowTests.__dict__["setUpClass"]

    def setUp(self) -> None:
        base.FriendsWindowTests.setUp(self)
        from steam_idle.qt_ui import card_buy_dialog
        self.cd, self.steam, self.opened, self.previews, self.yes = card_buy_dialog, Fake(), [], [], True
        for p in (mock.patch.object(card_buy_dialog, "show", lambda _d: None), mock.patch.object(card_buy_dialog, "cookies", lambda _w: True),
                  mock.patch.object(card_buy_dialog.webbrowser, "open", self.opened.append),
                  mock.patch.object(card_buy_dialog.CardBuyDialog, "preview", lambda _d, head, lines: self.previews.append((head, lines)) or self.yes)):
            p.start()
            self.addCleanup(p.stop)
        self.win.settings.buy_goal = "level"
        engine = self.win.live.engine
        engine.level.wake = lambda _look=False: None        # the level is asked at Steam, too
        self.buy = engine.card_buy.desk = cb.Desk(cfg.CACHE_DIR / cb.DOC_FILE, self.steam, lambda: self.win.settings, engine.rank_games)
        self.buy._pause = lambda _s: None
        self.buy.changed = lambda: engine.card_buy.changed()
        engine.card_buy._login = ("", "")
        self.addCleanup(self.buy.stop)

    def open(self):
        dialog = self.cd.open_card_buy(self.win)
        self.addCleanup(dialog.deleteLater)
        self.wait()
        return dialog

    def wait(self) -> None:
        for _ in range(3):              # the badges, the prices, and what follows from them
            end = time.monotonic() + 5
            while time.monotonic() < end and self.buy.running:
                self.app.processEvents()
                time.sleep(0.005)
            end = time.monotonic() + 0.3
            while time.monotonic() < end:
                self.app.processEvents()
                time.sleep(0.01)

    def keys(self, d) -> list[str]:
        return [r.key for r in d.table.model.rows()]

    def test_opens_reads_the_badges_and_asks_no_price(self):
        d = self.open()
        self.assertEqual((self.keys(d), self.steam.asked), (["20", "10"], ["badges"]))
        self.assertIn("2 sets, ? cards", d.sum.text())
        self.assertFalse(d.stop_btn.isEnabled())

    def test_opening_may_leave_steam_alone(self):
        self.win.settings.buy_open = False
        d = self.open()
        self.assertEqual((self.steam.asked, d.sum.text()), ([], self.win.t("buy_never")))
        self.assertFalse(d.cart_btn.isEnabled())

    def test_one_click_reads_prices_shows_the_list_and_opens_steam(self):
        d = self.open()
        d.cart_btn.click()
        self.wait()
        self.assertEqual((len(self.previews), len(self.opened)), (1, 1))
        head, lines = self.previews[0]
        self.assertIn("47 cards from 2 sets for about 5.45 EUR", head)
        self.assertIn("Ten: 4 × Card 1 ", lines)
        self.assertIn("Ten: 5 × Card 10 ", lines)
        self.assertTrue(self.opened[0].startswith(cb.PAGE_URL + "&items%5B%5D="))
        self.assertEqual(self.buy.suggested(), [], "opened just now")

    def test_no_means_no(self):
        self.yes = False
        d = self.open()
        d.cart()
        self.wait()
        self.assertEqual((len(self.previews), self.opened, d.queue), (1, [], []))

    def test_only_what_is_marked_and_its_cards(self):
        d = self.open()
        d.table.select(lambda r: r.key == "20")
        d.prices()
        self.wait()
        self.assertEqual([n.count for n in d.cards.model.rows()], [0, 2])
        self.assertIn("1 sets, 2 cards", d.sum.text())
        d.cart()
        self.wait()
        self.assertEqual((len(self.opened), "10" in self.steam.asked), (1, False))

    def test_several_pages_come_one_after_the_other(self):
        self.win.settings.buy_per_page = 5
        d = self.open()
        d.table.select(lambda r: r.key == "10")
        d.cart()
        self.wait()
        self.assertEqual((len(self.opened), len(d.queue)), (1, 1))
        self.assertIn("(2 of 2)", d.cart_btn.text())
        d.cart()
        self.assertEqual((len(set(self.opened)), d.queue, len(self.previews)), (2, [], 1))

    def test_stop_and_errors_open_nothing(self):
        from steam_idle import market as mk
        d = self.open()
        self.steam.fail = {"20": mk.MarketError("login")}
        d.cart()
        self.wait()
        self.assertEqual(self.opened, [])
        self.assertIn(self.win.t("mk_err_login"), d.status.text())

    def test_how_far_the_background_is_and_why_a_price_is_missing(self):
        """v3.9.8: the list says it itself, not only "price unknown"."""
        from steam_idle import card_round as cr
        d, t, r = self.open(), self.win.t, self.buy.round
        r.state = cr.RUN
        d.refresh()
        self.assertIn(t("buy_all_done", done=0, total=2), d.status.text())
        self.assertTrue(d.stop_btn.isEnabled())
        row = self.buy.rows()[0]
        self.assertEqual(self.cd.state_text(t, self.buy, row), t("buy_state_soon"))
        r.failed[row.key] = self.buy._clock()
        self.assertEqual(self.cd.state_text(t, self.buy, row), t("buy_state_failed"))
        d.stop_btn.click()
        self.assertEqual(r.state, cr.REST)
        self.wait()
        self.assertIn(t("buy_all_rest", button=t("buy_prices").replace("&", "")), d.status.text())
        d.prices()
        self.wait()
        self.assertFalse(r.rested, "asking for prices wakes it up")
        row = next(x for x in self.buy.rows() if x.ready)
        self.assertEqual(self.cd.state_text(t, self.buy, row), t("buy_state_ready"))
        later = self.buy._clock() + 7 * 3600
        self.buy._clock = lambda: later
        row = next(x for x in self.buy.rows() if x.key == row.key)
        self.assertTrue(row.ready, "an old price stays on the screen")
        self.assertEqual(self.cd.state_text(t, self.buy, row), t("buy_state_from", date=self.cd.day(self.buy.priced_at(row))))
        self.assertFalse(self.buy.current(row), "but never goes into the basket")

    def test_finish_sets_and_what_it_does_for_the_level(self):
        """v4.0.1"""
        d, t, level = self.open(), self.win.t, self.win.live.engine.level
        self.assertIn("All of them together give +700 XP for about ?.", d.gain.text())
        self.assertNotIn("Next Steam level", d.gain.text())
        d.boxes["buy_goal"].setCurrentIndex(0)
        self.assertEqual(self.win.settings.buy_goal, "set")
        d.prices()
        self.wait()
        self.assertEqual([r.pieces for r in d.table.model.rows()], [1, 5])
        level.with_more = lambda _place, xp: {"level": 57, "xp": 17340, "next": 58, "left": 1460, "badges": 15, "cost": 123, "reaches": 58}
        d.refresh()
        lines = d.gain.text().split("\n")
        self.assertEqual(lines[0], t("buy_gain_next", left="1,460", next=58, need=15, cost="1.23 EUR"))
        self.assertEqual(lines[1], t("buy_gain_all", sets=2, xp=200, cost="0.60 EUR") + " " + t("buy_gain_reach", level=58))
        self.assertEqual(lines[2], t("buy_gain_drops", cards=2, games=1) + " " + t("buy_gain_full", n=1, xp=100))
        level.with_more = lambda _place, _xp: {"level": 57, "xp": 17340, "next": 58, "left": 460, "badges": 5, "cost": None, "reaches": 57}
        d.boxes["buy_order"].setCurrentIndex(3)
        self.assertEqual(self.keys(d), ["10", "20"])
        self.assertIn(t("buy_gain_next_open", left=460, next=58, need=5), d.gain.text())

    def test_options_filter_at_once(self):
        d = self.open()
        d.boxes["buy_min_have"].setValue(0)
        self.assertEqual((self.win.settings.buy_min_have, self.keys(d)), (0, ["20", "30", "10"]))
        d.boxes["buy_min_hours"].setValue(5)
        self.assertEqual((self.keys(d), d.sum.text()), ([], self.win.t("buy_library")))

    def test_every_door(self):
        with mock.patch("steam_idle.qt_ui.inventory_page.open_card_buy") as door:
            self.win.inventory.buy_btn.click()
            door.assert_called_once_with(self.win)
        from steam_idle.qt_ui import settings_fields as sf
        group = next(g for g in sf.GROUPS if g.key == "buy")
        have = {i.key for s in group.sections for i in s.items if hasattr(i, "key")}
        self.assertEqual(set(cb.DEFAULTS) - have, {"buy_hours", "buy_all_days"}, "these two sit with the cache")


if __name__ == "__main__":
    unittest.main()
