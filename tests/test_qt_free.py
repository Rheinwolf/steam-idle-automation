"""Free Packages page of the Qt window: list, filter panel, right-click menu and the tool windows."""
import importlib.util
import os
import sys
import time
import unittest
from unittest import mock

from steam_idle.config import Settings
from steam_idle.freepackages import (CLAIM_CLAIMING, CLAIM_OK, CLAIM_SKIPPED, SKIP_CAT_BASE_GAME, STATUS_TABS,
                                     VIEW_SORTS, FreeItem, SkippedEntry)
from steam_idle.i18n import TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class FreePageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import free_page, side_panel, tool_dialogs, window as qw
        self.fp, self.td = free_page, tool_dialogs
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(side_panel, "NARROW", 0)):      # small screens fold the panel, see test_qt_ui
            p.start()
            self.addCleanup(p.stop)
        self.s = Settings(language="en", free_sessionid="sid", free_steam_login_secure="1%7C%7Cx")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 820)
        self.posted = []
        mock.patch.object(self.win.live, "post", self.posted.append).start()
        self.addCleanup(mock.patch.stopall)
        self.page = self.win.free
        self.engine = self.page.free
        self.engine.imported = []
        self.win.show()
        self.win.switchTo(self.page)
        self.spin()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def fill(self):
        items = [FreeItem(appid=100 + i, subid=900 + i, name=f"Game {i}", achievements=i) for i in range(6)]
        items.append(FreeItem(name="Test it", playtest_of=77))
        self.engine.items, self.engine.total = items, 50
        self.engine.states = {items[0].key: (CLAIM_OK, "added"), items[1].key: (CLAIM_CLAIMING, "…"),
                              items[2].key: (CLAIM_SKIPPED, "costs money")}
        self.page.on_view(self.engine._build_view())
        return items

    def rows(self):
        return self.page.list.model.rows()

    def test_list_tabs_and_numbers(self):
        self.fill()
        self.assertEqual(len(self.rows()), 7)
        self.assertTrue(self.page.card_all.value.text().startswith("7 / "))
        counts = {"all": 7, "waiting": 5, "claimed": 1, "skipped": 1}
        for tab in STATUS_TABS:
            self.page.set_tab(tab)
            self.assertEqual(len(self.rows()), counts[tab], tab)
        self.assertEqual(self.fp.id_text(FreeItem(playtest_of=77)), "App 77")
        self.assertEqual(self.fp.store_url(FreeItem(subid=5)), "https://store.steampowered.com/sub/5/")
        self.assertTrue(all(self.page._state_text((None, code, "")) for code in self.fp.ROW_TEXTS))

    def test_hidden_page_does_not_draw(self):
        self.win.switchTo(self.win.log)
        self.spin()
        self.assertFalse(self.engine.visible)
        self.fill()
        self.assertEqual(len(self.rows()), 0)
        self.win.switchTo(self.page)
        self.spin()
        self.assertTrue(self.engine.visible)
        self.assertEqual(len(self.rows()), 7)

    def test_filters_change_the_settings(self):
        panel = self.page.panel
        demos = panel.checks["free_include_demos"]
        demos.box.setChecked(not self.s.free_include_demos)
        self.assertEqual(self.s.free_include_demos, demos.box.isChecked())
        panel.numbers["free_min_rating"].setValue(80)
        self.assertEqual(self.s.free_min_rating, 80)
        self.assertIn("80", panel.folds["refine"].hint.text())
        panel.reset_refine()
        self.assertEqual(self.s.free_min_rating, 0)
        self.assertTrue(panel.folds["refine"].hint.isHidden())
        panel.use_preset("no_demos")
        self.assertFalse(self.s.free_include_demos)
        self.assertFalse(demos.box.isChecked())
        self.assertEqual(VIEW_SORTS[self.page.sort.currentIndex()], self.s.free_sort_by)
        panel.open_fold("watch", True)
        self.assertIn("watch", self.s.qt_free_open)
        self.page.filter_btn.click()
        self.assertFalse(self.s.qt_free_panel)
        self.assertTrue(panel.isHidden())

    def test_order_and_shuffle(self):
        i = VIEW_SORTS.index("random")
        self.page.sort.setCurrentIndex(i)
        self.assertEqual(self.s.free_sort_by, "random")
        self.page._sort_chosen(i)
        before = len(self.posted)
        self.page._sort_chosen(i)       # picked again: shuffle once more
        self.assertEqual(len(self.posted), before + 1)

    def test_right_click_menu(self):
        items = self.fill()
        entry = (items[3], "waiting", "")
        texts = [a.text() for a in self.page.row_menu(entry).actions()]
        self.assertIn("Skip package", texts)
        skipped = SkippedEntry(items[3].key, "x", category=SKIP_CAT_BASE_GAME,
                               reason="needs the base game Foo (AppID 440), only through the Steam client")
        with mock.patch.object(self.engine, "skip_entry", lambda _key: skipped):
            self.assertEqual(self.page.client_app(items[3]), 440)
            texts = [a.text() for a in self.page.row_menu(entry).actions()]
        self.assertIn("Undo skip (retry later)", texts)
        self.assertIn("Add base game in Steam (client)", texts)

    def test_start_without_login_or_source_asks(self):
        with mock.patch.object(self.fp, "ask", return_value=True) as ask, \
                mock.patch.object(self.win.steam_login, "sign_in") as sign_in, mock.patch.object(self.fp, "tell") as tell:
            self.page._started("login")
            ask.assert_called_once()
            sign_in.assert_called_once()
            self.page._started("source")
            tell.assert_called_once()

    def test_login_is_not_restored_twice(self):
        """v1.8.1: Free Packages went on after an update and gets the login itself."""
        self.s.free_sessionid = self.s.free_steam_login_secure = ""
        with mock.patch("steam_idle.qt_ui.steam_login.in_background") as go, \
                mock.patch.object(self.engine, "saved_login", lambda: True):
            self.engine._set(claiming=True)
            self.win.steam_login.restore()
            go.assert_not_called()
            self.engine._set(claiming=False)
            self.win.steam_login.restore()
            go.assert_called_once()

    def test_tool_windows(self):
        td, win = self.td, self.win
        with mock.patch.object(td.lc, "fetch_free_licenses", lambda _s: [td.lc.FreeLicense(i, f"L{i}") for i in range(4)]), \
                mock.patch.object(td.lc, "apply_kinds", lambda found, _dir: setattr(found[0], "achievements", True)):
            lic = td.LicensesDialog(win, self.engine.session())
            td.show(lic)
            self.spin(0.3)
            lic.only_claimed.setChecked(False)
            self.assertEqual(len(lic.table.model.rows()), 4)
            lic.table.table.selectRow(0)            # has achievements: protected
            with mock.patch.object(td, "ask") as ask:
                lic.remove()
                ask.assert_not_called()
            with mock.patch.object(td, "ask", return_value=True), \
                    mock.patch.object(td.lc, "remove_free_license", return_value=(td.lc.REMOVE_OK, "")) as gone:
                lic.table.table.selectRow(1)
                lic.remove()
                self.spin(0.3)
                gone.assert_called_once()
            self.assertEqual([x.packageid for x in lic.all], [0, 2, 3])
        keys = td.KeysDialog(win, self.engine.session())
        td.show(keys)
        keys.text.setPlainText("my key: ABCDE-FGHIJ-KLMNO!")
        self.assertEqual(keys.keys(), ["ABCDE-FGHIJ-KLMNO"])
        answer = td.key_redeem.RedeemResult("ABCDE-FGHIJ-KLMNO", td.key_redeem.STATE_REDEEMED, 0, [(1, "Portal")])
        with mock.patch.object(td, "ask", return_value=True), mock.patch.object(td.key_redeem, "append_history"), \
                mock.patch.object(td.key_redeem, "redeem_key", return_value=answer):
            keys.start()
            self.spin(0.3)
        self.assertEqual([r.title for r in keys.table.model.rows()], ["Portal"])
        self.assertTrue(keys.start_btn.isEnabled())
        load = td.ReloadDialog(win)
        load.boxes["manual_skips"].box.setChecked(True)
        self.assertTrue(self.s.free_reload_manual_skips)
        with mock.patch.object(self.engine, "rescan") as rescan:
            load.go()
            self.assertEqual(set(rescan.call_args.kwargs), set(load.PARTS))
        paste = td.ImportDialog(win, [])
        paste.box.setPlainText("freePackages = [12, 13, 12]")
        paste.apply()
        self.assertEqual(self.engine.imported, [12, 13])
        wish = td.WishlistDialog(win)
        item = td.wishlist.WishItem(appid=5, name="Bargain", discount_pct=90, final_cents=100, original_cents=1000)
        from steam_idle.engine_extras import CardStatus, WishResult
        win.live.wishlist.emit(WishResult([item], []))
        self.assertEqual(len(wish.table.model.rows()), 1)
        self.assertIsNotNone(win.last_wishlist)
        from steam_idle import card_farming as cf
        from steam_idle.qt_ui import cards_dialog as cd
        cards = cd.CardsDialog(win)
        win.live.cards.emit(CardStatus(
            (cf.CardGame(10, "Ten", 3, 3.5), cf.CardGame(20, "Twenty", 1, 4.0)), frozenset({10}), on=True, minutes=95.0, now=2,
            progress={10: cf.Progress(since=18.0, next=12.0)},
            came=({"at": 1_700_000_000, "appid": 10, "name": "Ten", "card": "The Ace", "left": 3},)))
        self.assertFalse(cards.start_btn.isEnabled())
        self.assertTrue(cards.stop_btn.isEnabled())
        self.assertIn("1 h 35 min", cards.sum.text())
        columns = cards.table.model.columns
        self.assertEqual([columns[3].text(g) for g in cards.table.model.rows()], ["next card in about 12 min", "waiting"])
        self.assertEqual([r["card"] for r in cards.came.model.rows()], ["The Ace"])
        cards.boxes["cards_mode"].setCurrentIndex(cf.MODES.index(cf.OWN))
        self.assertEqual(self.s.cards_mode, cf.OWN)
        self.assertTrue(cards.boxes["cards_parallel"].isEnabled())
        self.assertFalse(cards.boxes["cards_sweep_hours"].isEnabled())
        for dialog in (lic, keys, wish, cards):
            dialog.reject()
        self.spin(0.4)

    def test_every_language_builds(self):
        from steam_idle.qt_ui.free_filters import FilterPanel, name_of
        for lang in TEXTS:
            t = Translator(lang)
            self.win.t = t
            panel = FilterPanel(self.page, self.win)
            self.assertTrue(all(f.head.text() for f in panel.folds.values()), lang)
            self.assertTrue(name_of(t, "free_view_sort_label"), lang)
            panel.deleteLater()


if __name__ == "__main__":
    unittest.main()
