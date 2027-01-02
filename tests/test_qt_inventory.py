"""The Inventory page of the Qt window, with a desk that never asks Steam."""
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

from steam_idle import cache_store, inventory as inv, market as mk, sale_pace as sp
from steam_idle.config import Settings
from steam_idle.i18n import Translator

from tests.test_inventory import make_desk

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
LOGIN = "76561197960265729%7C%7Cx"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class InventoryPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import inventory_page, window as qw
        self.ip = inventory_page
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = tmp.name
        self.told, self.opened, self.answer = [], [], True
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(inventory_page, "tell", lambda _w, text, **_k: self.told.append(text)),
                  mock.patch.object(inventory_page, "ask", lambda *_a: self.answer),
                  mock.patch.object(inventory_page.webbrowser, "open", self.opened.append),
                  mock.patch.object(inv, "open_desk", self.open_desk)):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", free_sessionid="sid", free_steam_login_secure=LOGIN)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1500, 950)
        self.page = self.win.inventory
        self.win.show()
        self.win.switchTo(self.page)
        self.wait()

    def open_desk(self, settings, _t, *, changed, allowed):
        if not settings().free_sessionid:
            return None
        desk, self.client, _s = make_desk(self.dir)
        desk._options, desk.changed, desk.allowed = settings, changed, allowed
        return desk

    def test_the_way_to_the_login_when_the_community_does_not_know_it(self):
        """v2.3.6: signed in at the store only; the red line alone did not say where to click."""
        self.assertFalse(self.page.login_row.isVisible())

        def refuse():
            raise mk.MarketError("login")
        with mock.patch.object(self.page.desk.client, "wallet", refuse):
            self.page.desk.load()
            self.wait()
        self.assertTrue(self.page.login_row.isVisible())
        self.page.desk.load()
        self.wait()
        self.assertFalse(self.page.login_row.isVisible())

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.12):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def wait(self):
        if self.page.desk is not None:
            self.page.desk.join()
        self.spin(0.3)

    def until(self, ready):
        """Answers from a thread take longer on a busy machine."""
        end = time.monotonic() + 15
        while not ready() and time.monotonic() < end:
            self.spin(0.05)

    def price(self, cents=50):
        for i in self.page.desk.items:
            if i.marketable:
                self.page.desk.book.put(i.market_key, self.page.desk.currency, mk.Price(cents, cents, 10, time.time()))
        self.page.refresh()

    def names(self):
        return [i.name for i in self.page.items.model.rows()]

    def test_loads_when_opened_and_counts(self):
        self.assertEqual(len(self.names()), 8)
        self.assertFalse(self.page.login_row.isVisible())
        self.assertEqual(self.page.card_sell.value.text(), "9")
        self.price()
        self.assertIn("EUR", self.page.card_value.value.text())

    def test_prices_stay_visible_when_they_are_old(self):
        """v2.3.8: contents, prices and history stay; an old price is grey, not gone."""
        self.price()
        self.page.desk.book.put(self.page.desk.items[0].market_key, self.page.desk.currency,
                                mk.Price(70, 70, 1, time.time() - 90 * 86400))
        self.page.refresh()
        self.assertTrue(self.page.desk.is_old(self.page.desk.items[0]))
        self.assertIn("EUR", self.page.card_value.value.text())

    def test_hidden_lists_are_not_filled_while_something_loads(self):
        """v2.4.2: every answer of Steam filled all lists again, also behind another page."""
        page, desk = self.page, self.page.desk
        self.win.switchTo(self.win.settings_page)
        self.spin(0.3)
        with mock.patch.object(page, "refresh") as fill:
            desk.busy = "history"
            desk.changed()
            self.spin(0.2)
            self.assertFalse(page._soon.isActive())
            desk.busy = ""                          # done: the last state counts
            desk.changed()
            self.assertTrue(page._soon.isActive())
            fill.assert_not_called()

    # -- v2.4.0: the logbook ---------------------------------------------------------------------------
    def test_the_logbook_is_switched_on_and_shows_what_changed(self):
        page = self.page
        page.set_view("log")
        self.wait()
        self.assertTrue(page.log.start.isVisible())
        self.assertFalse(page.log.stack.isVisible())
        page.log.start.click()                      # writes the list of now, without asking Steam again
        asked = len(self.client.sent)
        self.wait()
        self.until(lambda: self.s.inventory_log_keep == "all")
        self.assertEqual(self.s.inventory_log_keep, "all")
        self.assertEqual(len(self.client.sent), asked)
        page.refresh()
        self.wait()
        self.until(lambda: not page.log.start.isVisible())
        self.assertFalse(page.log.start.isVisible())
        lines = len({i.market_key for i in page.desk.items})
        self.until(lambda: len(page.log.changes.model.rows()) == lines)
        self.assertEqual(len(page.log.changes.model.rows()), lines)
        with mock.patch.object(self.client, "inventory", lambda *_a, **_k: []):
            page.desk.load()
            self.wait()
        page.refresh()
        self.wait()
        self.until(lambda: len(page.log.changes.model.rows()) > lines)
        self.assertEqual(sum(e.what == "gone" for e in page.log.changes.model.rows()), lines)
        page.log.kinds.setCurrentIndex(2)           # only prices
        self.assertEqual(page.log.changes.model.rows(), [])
        page.log.mode.setCurrentIndex(1)            # today everything is gone, yesterday nothing was known
        self.assertEqual(page.log.state.model.rows(), [])
        self.assertTrue(page.log.day.isVisible())
        self.assertFalse(page.log.span.isVisible())

    def test_one_thing(self):
        self.price()
        self.s.inventory_log_keep = "all"
        self.page.desk.note_log()
        item = next(i for i in self.page.desk.items if i.marketable)
        self.page.show_log(item.market_key, item.name)
        self.wait()
        page = self.page.one
        self.until(lambda: page.table.model.rows())
        self.assertIn("EUR", page.numbers.text())
        self.assertEqual(len(page.table.model.rows()), 1)
        page.keep.setCurrentIndex(inv.il.ITEM_KEEPS.index("7"))
        self.wait()
        self.until(lambda: self.s.inventory_log_items)
        self.assertEqual(self.s.inventory_log_items, {item.market_key: "7"})
        page.keep.setCurrentIndex(0)
        self.wait()
        self.until(lambda: not self.s.inventory_log_items)
        self.assertEqual(self.s.inventory_log_items, {})
        page.pick(3)
        self.assertEqual(self.s.inventory_chart_days, 3)
        page.reject()

    def test_a_shorter_time_asks_before_lines_are_lost(self):
        page, il = self.page, inv.il
        self.s.inventory_log_keep = "all"
        things = {i.market_key: il.Thing(i.name, i.game, i.game_appid, i.count) for i in page.desk.items}
        for days in (100, 90):
            page.desk.logbook.note(page.desk.client.steamid, things, 3, il.Rules(0), time.time() - days * il.DAY)
            things = {k: replace(v, count=v.count + 1) for k, v in things.items()}
        self.answer = False
        self.win.open_settings("cache", "inv_log")
        box = self.win.settings_page.pages["cache"].rows()["inventory_log_keep"].control
        box.setCurrentIndex(il.KEEPS.index("30"))
        self.wait()
        self.assertEqual(self.s.inventory_log_keep, "all")
        self.until(lambda: box.currentIndex() == il.KEEPS.index("all"))
        self.assertEqual(box.currentIndex(), il.KEEPS.index("all"))
        self.answer = True
        page.panel.change("inventory_log_keep", "30")
        self.wait()
        self.until(lambda: self.s.inventory_log_keep == "30")
        self.assertEqual(self.s.inventory_log_keep, "30")

    def test_the_settings_lead_to_the_history(self):
        """v2.4.3: its options stand among the cache settings, with buttons that go to the list itself."""
        self.win.open_settings("cache", "inv_log")
        cache = self.win.settings_page.pages["cache"]
        part = cache.parts()["inventory_log"]
        self.assertEqual(part.state.text(), self.win.t("il_off"))
        with mock.patch.object(self.page, "note_log") as note:
            cache.rows()["inventory_log_keep"].control.setCurrentIndex(inv.il.KEEPS.index("all"))
        note.assert_called_once_with()
        self.assertEqual((self.s.inventory_log_keep, part.state.text()), ("all", ""))
        with mock.patch.object(self.page, "load") as load:
            part._read()
        load.assert_called_once_with()
        self.assertEqual(self.page.view, "log")
        self.page.log.options.click()
        self.assertIs(self.win.settings_page.stack.currentWidget(), cache)

    def test_the_inventory_is_read_by_itself(self):
        page, engine = self.page, self.win.live.engine
        with mock.patch.object(page.desk, "load") as load:
            self.s.inventory_update_days = 0
            page.read_for_log()                     # switched off
            self.wait()
            load.assert_not_called()
            self.s.inventory_log_keep = "all"
            engine.hold.parts = frozenset({"tools"})        # "Stop everything" holds
            page.read_for_log()
            self.wait()
            load.assert_not_called()
            engine.hold.parts = frozenset()
            page.read_for_log()
            self.wait()
            self.until(lambda: load.called)
            load.assert_called_once_with(prices=False)
            page.read_for_log()                     # the next try only after an hour
            self.wait()
            load.assert_called_once()
            page._log_after = 0.0
            page.desk.note_log()                    # just read
            page.read_for_log()
            self.wait()
            load.assert_called_once()

    def test_contents_and_prices_are_updated_by_themselves(self):
        page = self.page
        self.assertEqual(self.s.inventory_update_days, 1)
        self.assertTrue(page.desk.update_due())         # loaded, but the prices were never asked for
        with mock.patch.object(page.desk, "load") as load:
            page.read_for_log()
            self.wait()
            self.until(lambda: load.called)
            load.assert_called_once_with(prices=True)
        page.desk.load(prices=True)
        self.wait()
        self.assertFalse(page.desk.update_due())
        now = time.time()
        for days, later, due in ((1, 0.9, False), (1, 1.1, True), (7, 1.1, False), (7, 7.1, True), (0, 99, False)):
            self.s.inventory_update_days = days
            with mock.patch.object(inv.time, "time", lambda: now + later * 86400):  # noqa: B023
                self.assertEqual(page.desk.update_due(), due, (days, later))
        self.s.inventory_update_days, page.desk.items = 1, []       # never without somebody having opened it
        self.assertFalse(page.desk.update_due())

    def test_history_worth_and_market_views(self):
        self.price()
        day = int(time.time() // 86400)
        self.client.history = lambda _key: {"ecurrency": 3, "prices": [
            {"time": (day - n) * 86400, "price_median": 2.0 - n / 100, "purchases": 3} for n in range(60)]}
        self.page.load_history()
        self.wait()
        item = next(i for i in self.page.desk.items if i.marketable)
        self.assertEqual(self.page.desk.trend(item).month, 18)
        self.page.show_history(item.market_key, item.name)
        self.spin()
        self.assertEqual(len(self.page.prices.history.days), 60)
        self.assertIn("EUR", self.page.prices.numbers.text())
        self.page.prices.reject()
        self.page.desk.load()
        self.wait()
        self.page.set_view("worth")
        self.assertEqual(len(self.page.worth.days), 1)
        self.assertIn("EUR", self.page.worth.numbers.text())
        self.page.set_view("market")
        self.spin()
        self.assertTrue(self.page.market.run_btn.isVisible())
        self.assertFalse(self.page.panel.isVisible())       # it only filters the inventory
        self.assertFalse(self.page.market.pause_btn.isVisible())
        self.page.set_view("items")
        self.assertEqual(self.page.panel.isVisible(), self.page.filter_btn.isChecked())

    def test_filter_views_and_columns(self):
        self.page.set_view("games")
        rows = self.page.games.model.rows()
        self.assertEqual(len(rows), 5)
        self.page.games.activated.emit(next(x for x in rows if x.name == "Counter-Strike 2"))
        self.assertEqual((self.page.view, len(self.names())), ("items", 3))
        self.assertEqual(self.s.inventory_filter, {"game": "Counter-Strike 2"})
        self.page.panel.change("state", "locked")
        self.assertEqual(self.names(), ["Service Medal"])
        self.page.panel.reset()
        self.assertEqual((len(self.names()), self.page.panel.game.currentIndex()), (8, 0))
        self.page.panel.ticks["inventory_columns"]["gems"].setChecked(False)
        self.assertTrue(self.page.table.isColumnHidden(inv.COLUMNS.index("gems")))

    def test_nothing_is_sold_without_a_yes(self):
        self.price()
        with mock.patch.object(self.ip.PlanDialog, "exec", lambda _d: False):
            self.page.sell_all()        # the question to switch it on gets a yes, the list a no
            self.wait()
        self.assertTrue(self.s.market_sell_enabled)
        self.assertFalse([x for x in self.client.sent if x[0] == "sell"])

    def test_switched_off_stays_off_with_a_no(self):
        self.answer = False
        self.page.sell_all()
        self.wait()
        self.assertFalse(self.s.market_sell_enabled)
        self.assertIsNone(self.page.desk.take_plan())

    def test_sells_exactly_what_is_shown(self):
        self.price()
        self.page.panel.change("game", "Counter-Strike 2")
        self.page.items.search.box(0).setText("glove")
        self.spin(0.3)
        self.assertEqual(self.names(), ["Glove Case"])
        shown = []

        def yes(dialog):
            shown.append(dialog.box.toPlainText())
            return True
        with mock.patch.object(self.ip.PlanDialog, "exec", yes):
            self.page.sell_all()
            self.wait()
            self.wait()
        self.assertIn("3 × Glove Case", shown[0])
        self.assertEqual([x[1] for x in self.client.sent if x[0] == "sell"], ["901", "902", "903"])
        self.page.set_view("sold")
        self.assertEqual(len(self.page.sold.model.rows()), 3)
        self.assertIn("3 pieces", self.page.status.text())

    def test_the_speed_is_chosen_before_the_sale(self):
        """v3.2.5: speed and order stand above the list, and the list is what is sent."""
        self.price()
        seen = {}

        def yes(dialog):
            self.assertIsInstance(dialog, self.ip.SaleDialog)
            seen["list"], seen["ten"] = dialog.box.toPlainText(), dialog.takes.text()
            dialog.pace.quick[60].click()
            self.assertEqual(dialog.pace.box.value(), 60)
            seen["minute"] = dialog.takes.text()
            dialog.order.setCurrentIndex(sp.ORDERS.index("cheap"))
            seen["cheap"], seen["first"] = dialog.box.toPlainText(), [x.price for x in dialog.plan.lines]
            return False
        with mock.patch.object(self.ip.PlanDialog, "exec", yes):
            self.page.sell_all()
            self.wait()
        self.assertEqual((self.s.market_sell_pause, self.s.market_sell_order), (60.0, "cheap"))
        self.assertNotEqual(seen["ten"], seen["minute"])
        self.assertEqual(sorted(seen["list"].splitlines()), sorted(seen["cheap"].splitlines()))
        self.assertEqual(seen["first"], sorted(seen["first"]))
        self.assertFalse([x for x in self.client.sent if x[0] == "sell"])

    def test_a_running_sale_is_paused_slowed_down_and_seen_by_the_phones(self):
        self.price()
        gate, engine, bar = threading.Event(), self.win.live.engine, self.page.sale
        self.addCleanup(gate.set)
        self.page.desk._sleep = lambda _s: gate.wait(20)
        self.assertTrue(bar.isHidden())
        self.assertIsNone(engine.remote_status()["sale"])
        with mock.patch.object(self.ip.PlanDialog, "exec", lambda _d: True):
            self.page.sell_all()
            self.until(lambda: bar.isVisible() and self.page.desk.sale_state()["done"] == 1 and "1 of" in bar.line.text())
        self.assertIn("1 of", bar.line.text())
        bar.hold_btn.click()
        self.assertTrue(engine.remote_status()["sale"]["held"])
        self.assertIn("paused", bar.line.text())
        self.assertTrue(engine._sale_action("sale_go_on", {})["ok"])
        self.assertFalse(self.page.desk.sale_state()["held"])
        bar.pace.quick[30].click()
        self.assertEqual((self.s.market_sell_pause, engine.remote_status()["sale"]["pause"]), (30.0, 30.0))
        self.assertTrue(engine._sale_action("sale_stop", {})["ok"])
        gate.set()
        self.wait()
        self.assertEqual(len([x for x in self.client.sent if x[0] == "sell"]), 1)
        self.until(bar.isHidden)
        self.assertTrue(bar.isHidden())
        self.assertIsNone(engine.remote_status()["sale"])

    def test_protect_and_never_sell(self):
        self.page.items.select(lambda i: i.name == "Glove Case")
        self.page.protect()
        self.assertEqual(self.s.inventory_protect, ["730:Glove Case"])
        item = next(i for i in self.page.desk.items if i.name == "Glove Case")
        self.assertEqual(self.page._state(item), "protected")
        self.s.inventory_double = "protect"
        self.page.activate(item)
        self.assertEqual(self.s.inventory_protect, [])
        self.page.never_sell({730})
        self.assertEqual(self.s.market_exclude, "730")
        self.page.panel.change("game", "Counter-Strike 2")
        self.page.sell_all()
        self.assertEqual(self.told[-1], self.win.t("inv_nothing"))

    def test_menu_market_and_file(self):
        item = next(i for i in self.page.desk.items if i.name == "Glove Case")
        self.page.activate(item)
        self.assertEqual(self.opened, ["https://steamcommunity.com/market/listings/730/Glove%20Case"])
        self.assertGreaterEqual(len(self.page.row_menu(item).actions()), 6)
        target = Path(self.dir) / "out.csv"
        with mock.patch.object(self.ip, "show_path", lambda *_a: None):
            self.page.write_csv(target)
            self.spin(0.4)
        self.assertEqual(len(target.read_text(encoding="utf-8-sig").splitlines()), 9)

    def test_badges_on_the_same_desk(self):
        desk = self.page.desk
        self.page.open_market("badges")
        self.wait()
        self.assertIs(self.page.dialog.desk, desk)
        self.assertTrue(desk.careful)
        self.assertEqual(len(self.page.dialog.badges.model.rows()), 2)
        self.page.dialog.close()
        self.page.dialog.done(0)
        self.spin(0.4)
        self.assertFalse(desk.careful)
        desk.load()
        self.wait()
        self.assertEqual(len(self.names()), 8)

    def test_another_account_and_no_login(self):
        self.s.free_sessionid = ""
        self.page.forget()
        self.assertEqual(self.names(), [])
        self.assertTrue(self.page.login_row.isVisible())
        self.page.load()
        self.assertEqual(self.told[-1], self.win.t("free_need_cookies"))

    def test_renewed_login_keeps_the_list(self):
        desk, before = self.page.desk, self.client
        self.s.free_sessionid = "new"
        self.assertIs(self.page.open_desk(), desk)
        self.assertIsNot(desk.client, before)
        self.assertEqual(len(desk.items), 8)


if __name__ == "__main__":
    unittest.main()
