"""The window of the dice "What do I play today?"."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, catalog as cat, config as cfg, dice_desk, game_dice as gd
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
GAMES = [Game(10, "Alpha", playtime_minutes=700), Game(11, "Beta"), Game(12, "Gamma", playtime_minutes=30), Game(13, "Delta")]


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtDiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import dice_dialog, window as qw
        self.dd = dice_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)      # Windows deletes no open file
        self.said, self.urls, self.waiting, self.hold = [], [], [], False

        def later(_owner, work, done):
            def go():
                try:
                    value = work()
                except Exception as exc:  # noqa: BLE001
                    value = exc
                done(value)
            self.waiting.append(go) if self.hold else go()

        self.store = {g.appid: cat.CatalogApp(kind=0, dv=cat.DETAILS_VERSION, rv_pct=60 + g.appid, tags=(9,), cats=(2,)) for g in GAMES}
        self.store_asked = []

        def load_store(_ids, known, **k):
            self.store_asked.append(len(known))
            k["on_progress"](1, 4)
            return {} if k["should_stop"]() else dict(self.store)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(dice_dialog, "in_background", later), mock.patch.object(dice_desk.cr, "load_store", load_store),
                  mock.patch.object(dice_desk, "find_steam_folder", lambda _p: None),
                  mock.patch.object(dice_desk, "find_folder", mock.Mock(side_effect=dice_desk.NoCollections("no"))),
                  mock.patch.object(dice_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                  mock.patch.object(dice_dialog.QDesktopServices, "openUrl", lambda url: self.urls.append(url.toString()))):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", dice_animate=False, pic_library=False)
        self.t = Translator("en")
        self.win = qw.MainWindow(self.s, self.t)
        self.win.resize(1280, 860)
        self.engine = self.win.live.engine
        self.engine.games = list(GAMES)
        self.engine._tags = mock.Mock()
        self.win.show()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def dialog(self):
        shown = []
        with mock.patch.object(self.dd, "show", shown.append):
            self.dd.open_dice(self.win)
        d = shown[0]
        d.desk.tags = lambda: mock.Mock(**{"is_due.return_value": False})
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.spin()
        return d

    def test_needs_the_games(self):
        self.engine.games = []
        self.dd.open_dice(self.win)
        self.assertEqual(self.said, [self.t("coll_need_games")])

    def test_button_only_where_playtime_is(self):
        from steam_idle.qt_ui import overview_page as op
        page = self.win.overview
        self.assertEqual(page.dice_btn.isVisibleTo(page), page.mode == op.PLAYTIME)

    def test_roll(self):
        d = self.dialog()
        self.assertIn("4", d.status.text())
        self.assertFalse(d.deeds.isVisible())
        d.roll()
        self.assertEqual(len(self.store_asked), 1)
        first = d.current
        self.assertIn(first, d.drawn)
        self.assertEqual(d.name.text(), first.name)
        self.assertIn(f"{60 + first.appid} % positive", d.facts.text())
        self.assertIn("Strategy", d.facts.text())
        self.assertEqual(self.s.dice_last, [first.appid])
        seen = {first.appid}
        for _i in range(3):
            d.roll()
            seen.add(d.current.appid)
        self.assertEqual(seen, {10, 11, 12, 13})             # nothing twice while others are left
        self.assertEqual(len(self.store_asked), 1)

    def test_several_at_once(self):
        from PySide6.QtWidgets import QPushButton
        self.s.dice_count = 3
        d = self.dialog()
        d.roll()
        self.assertEqual(len(d.drawn), 3)
        self.assertEqual(d.others_row.count(), 2)
        other = d.drawn[1]
        d.others.findChildren(QPushButton)[0].click()
        self.assertIs(d.current, other)
        self.assertEqual(len(self.s.dice_last), 3)

    def test_choices_are_saved_and_count(self):
        d = self.dialog()
        d.boxes["dice_state"].setCurrentIndex(gd.STATES.index("started"))
        d.boxes["dice_count"].setValue(2)
        d.boxes["dice_free"].box.setChecked(False)
        self.assertEqual((self.s.dice_state, self.s.dice_count, self.s.dice_free), ("started", 2, False))
        d.roll()
        self.assertEqual([g.appid for g in d.drawn], [10])
        self.s.dice_reviews = 100
        d.roll()
        self.assertEqual((d.drawn, d.current, d.status.text()), ([], None, self.t("dice_none")))

    def test_never_and_forget(self):
        d = self.dialog()
        d.roll()
        gone = d.current.appid
        d.never()
        self.assertEqual((self.s.dice_never, d.current), ([gone], None))
        for _i in range(8):
            d.roll()
            self.assertNotEqual(d.current.appid, gone)
        with mock.patch.object(d, "_pick", lambda _title, entries, chosen: self.assertEqual([entries[0][0], chosen], [gone, [gone]]) or []):
            d.edit_never()
        self.assertEqual(self.s.dice_never, [])
        d.forget()
        self.assertEqual(self.s.dice_last, [])
        self.assertFalse(d.forget_btn.isEnabled())

    def test_own_conditions(self):
        d = self.dialog()
        own = self.dd.OwnConds(self.win, d.text, d.opts)
        self.addCleanup(own.deleteLater)
        own.add({"f": "hours", "op": ">=", "v": 5})
        own.add({"f": "genre", "op": "is", "v": []})
        self.assertFalse(own.validate())
        self.assertIn("2", own.note.text())
        own.drop(own.lines[1])
        self.assertTrue(own.validate())
        with mock.patch.object(self.dd, "OwnConds", lambda *_a: mock.Mock(**{"exec.return_value": 1, "conds": own.conds,
                                                                              "match.currentIndex.return_value": 1})):
            d.edit_conds()
        self.assertEqual((self.s.dice_match, len(self.s.dice_conds)), ("any", 1))
        d.roll()
        self.assertEqual(d.current.appid, 10)

    def test_play_install_and_menu(self):
        d = self.dialog()
        d.roll()
        appid = d.current.appid
        d.play()
        d.desk._facts.installed.add(appid)
        d.play()
        self.assertEqual(self.urls, [f"steam://install/{appid}", f"steam://run/{appid}"])
        with mock.patch.object(self.win.live, "start_single") as start:
            d.menu().actions()[0].trigger()
        start.assert_called_once_with("playtime", appid)

    def test_stop_while_asking(self):
        d = self.dialog()
        self.hold = True
        d.roll()
        stop, busy = self.engine.stop_tools["dice"]
        self.assertTrue(busy())
        stop()
        self.waiting.pop(0)()
        self.assertFalse(busy())
        self.assertIsNone(d.current)
        self.assertEqual(self.s.dice_last, [])
        self.assertEqual(d.roll_btn.text(), self.t("dice_roll"))

    def test_the_die_tumbles(self):
        self.s.dice_animate = True
        with mock.patch.object(self.dd, "SPIN_MS", 160):
            d = self.dialog()
            d.roll()
            self.assertTrue(d.die.rolling)
            self.assertIsNone(d.current)
            for _ in range(100):                             # a busy machine takes longer than the 160 ms
                if not d.die.rolling and d.current is not None:
                    break
                self.spin(0.1)
        self.assertFalse(d.die.rolling)
        self.assertIsNotNone(d.current)
        self.assertTrue(d.roll_btn.isEnabled())

    def test_closing_while_asking(self):
        self.s.dice_animate = True
        d = self.dialog()
        self.hold = True
        d.roll()
        d.done(0)
        self.spin(0.3)
        self.waiting.pop(0)()                                # the answer comes to nobody
        self.assertEqual(self.s.dice_last, [])


if __name__ == "__main__":
    unittest.main()
