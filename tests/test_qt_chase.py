"""The window of the catch-up calculator."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, chase, config as cfg
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
GAMES = [Game(10, "Buckshot Roulette", playtime_minutes=72000, recent_minutes=8400), Game(11, "Beta"), Game(12, "Borrowed", kind="family")]
FRIEND = "76561198000000002"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtChaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import chase_dialog, window as qw
        self.cd = chase_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)      # Windows deletes no open file
        self.said, self.answers = [], {}

        def at_once(_owner, work, done):
            done(work())

        def ask(_key, profile, appid):
            found = self.answers[profile]
            if isinstance(found, str):
                raise chase.NoAnswer(found)
            return found
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(chase_dialog, "in_background", at_once), mock.patch.object(chase, "ask_steam", ask),
                  mock.patch.object(chase_dialog, "tell", lambda _w, text, **_k: self.said.append(text))):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", api_key="k", skip_above_hours=2000)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 860)
        self.win.live.engine.games = list(GAMES)
        self.win.show()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        end = time.monotonic() + 0.05
        while time.monotonic() < end:
            self.app.processEvents()

    def dialog(self, appid=10):
        shown = []
        with mock.patch.object(self.cd, "show", shown.append):
            self.cd.open_chase(self.win, appid)
        self.addCleanup(lambda: shown[0].closed or shown[0].done(0))
        return shown[0]

    def type(self, d, text):
        d.input.setText(text)
        d.add()

    def cells(self, d, row=0):
        return [c.text(d.table.model.rows()[row]) for c in d.table.model.columns]

    def test_typed_hours(self):
        d = self.dialog()
        self.assertEqual(d.note.text(), d.t("chase_empty"))
        self.type(d, "Place 1 = 17.268; 13666; nonsense")
        self.assertEqual([r.hours for r in d.table.model.rows()], [17268, 13666])
        row = self.cells(d)
        self.assertEqual(row[:4], ["Place 1", "17,268 h", "+16,068 h", "pace unknown"])
        self.assertIn("1 y 305 d", row[4])
        self.assertEqual(row[5:], ["pace unknown", "never, the gap stays"])
        self.assertEqual(d.input.text(), "nonsense")
        self.assertIn("nonsense", d.status.text())
        self.assertIn("2,000 h", d.note.text())         # the target playtime would stop it before
        self.assertEqual(len(self.s.chase_rivals["10"]), 2)

    def test_a_public_profile(self):
        d = self.dialog()
        self.answers["some1"] = {"id": FRIEND, "hours": 1300.0, "weeks": 12.0}
        self.type(d, "https://steamcommunity.com/id/some1")
        row = self.cells(d)
        self.assertEqual((row[0], row[3]), ("some1", "12.0 h · last two weeks"))
        self.assertTrue(d.read_btn.isEnabled())
        self.assertIn("8 d 10 h", row[5])
        self.answers[FRIEND] = "hidden"
        d.read(d.saved())
        self.assertIn("some1: This profile hides", d.status.text())
        self.assertEqual(self.cells(d)[1], "1,300 h")

    def test_old_profiles_are_read_once(self):
        old = {"name": "F", "id": FRIEND, "day": None, "weeks": 0.0, "log": [[int(time.time()) - 90000, 100.0]]}
        self.s.chase_rivals = {"10": [old]}
        self.answers[FRIEND] = "offline"
        with mock.patch.object(chase, "ask_steam", side_effect=chase.NoAnswer("offline")) as ask:
            d = self.dialog()
            d.choose(11)
            d.choose(10)
        self.assertEqual(ask.call_count, 1)

    def test_edit_and_remove(self):
        d = self.dialog()
        self.type(d, "A = 1500; B = 1600")

        def fill(box):
            box.day_box.setText("25")
            self.assertFalse(box.validate())
            box.day_box.setText("0")
            box.name_box.setText("New")
            return box.validate()
        with mock.patch.object(self.cd.RivalBox, "exec", fill):
            d.edit(d.table.model.rows()[0])
        row = self.cells(d)
        self.assertEqual((row[0], row[3]), ("New", "0.0 h · typed in"))
        self.assertEqual(row[4], row[5])
        self.assertEqual(len(d.row_menu(d.rows[0]).actions()), 2)
        d.remove(d.rows[0])
        self.assertEqual([r.name for r in d.rows], ["A"])
        d.remove(d.rows[0])
        self.assertEqual(self.s.chase_rivals, {})

    def test_options(self):
        d = self.dialog()
        self.type(d, "A = 1500")
        d.pace.setCurrentIndex(chase.PACES.index("weeks"))
        self.assertIn("10.0 h a day", d.mine.text())
        self.assertTrue(d.pace_box.isHidden())
        d.checks["nonstop"].box.setChecked(False)
        self.assertTrue(d.table.table.isColumnHidden(6))
        self.assertNotIn("24 hours", d.note.text())
        self.assertEqual((self.s.chase_pace, self.s.chase_nonstop), ("weeks", False))

    def test_another_game(self):
        d = self.dialog(0)
        self.assertFalse(d.input.isEnabled())
        d._found("beta")
        self.assertEqual((d.title.text(), self.s.chase_game), ("Beta", 11))
        self.assertNotIn(12, d.games)                   # a borrowed game counts for its owner
        self.assertEqual(self.dialog(0).appid, 11)

    def test_from_the_statistics_page(self):
        from steam_idle.qt_ui import rank_view
        card = rank_view.RankCard(self.win)
        self.addCleanup(card.deleteLater)
        shown = []
        with mock.patch.object(self.cd, "show", shown.append):
            card.chase_btn.click()
        self.addCleanup(lambda: shown[0].done(0))
        self.assertIsInstance(shown[0], self.cd.ChaseDialog)

    def test_no_library(self):
        self.win.live.engine.games = []
        self.cd.open_chase(self.win)
        self.assertEqual(len(self.said), 1)


if __name__ == "__main__":
    unittest.main()
