"""The personnel file: pages, year, saved pictures and the button on the statistics page."""
import datetime as dt
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, idle_review as ir, play_history as ph
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ME = "76561198000000001"


def at(year, month, day, hour=0):
    return int(time.mktime((year, month, day, hour, 0, 0, 0, 0, -1)))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtReviewTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import review_dialog, review_pages, window as qw
        self.rd, self.rp = review_dialog, review_pages
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root)
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)

        def at_once(_owner, work, done):
            done(work())

        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                      mock.patch.object(qw, "save_settings", lambda _s: None),
                      mock.patch.object(review_dialog, "in_background", at_once)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        for year in (2025, 2026):
            start = at(year, 12, 5, 20)
            ph.save(self.root, year, {"accounts": {ME: {"since": start, "idle": {f"{start}-10": start + 7200},
                                                        "free": {"5": start}}}, "names": {"10": "Alpha & Beta"}})
        self.s = Settings(language="en", steam_id=ME)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1300, 980)
        self.win.live.engine.games = [Game(10, "Alpha & Beta", achievements_total=4, achievements_unlocked=2)]
        self.addCleanup(self.win.deleteLater)

    def dialog(self, year=2026):
        dlg = self.rd.ReviewDialog(self.win, year)
        self.addCleanup(dlg.deleteLater)
        dlg.show()
        self.app.processEvents()
        return dlg

    def test_year_can_be_chosen(self):
        dlg = self.dialog(2025)
        self.assertEqual(dlg.pick.currentText(), "2025")
        self.assertEqual((dlg.view.review.year, dlg.view.review.machine, dlg.view.review.free), (2025, 7200, 1))
        dlg.pick.setCurrentIndex([dlg.pick.itemText(i) for i in range(dlg.pick.count())].index("2026"))
        self.assertEqual(dlg.view.review.year, 2026)

    def test_turning_pages_by_click_and_key(self):
        from PySide6.QtCore import QPoint, Qt
        from PySide6.QtTest import QTest
        view = self.dialog().view
        view.opts["review_animate"] = False
        frame = view._frame()
        scale = frame.width() / self.rp.W
        middle = self.rp.tab_rect(3).center()
        QTest.mouseClick(view, Qt.MouseButton.LeftButton,
                         pos=QPoint(round(frame.x() + middle.x() * scale), round(frame.y() + middle.y() * scale)))
        self.assertEqual(view.index, 3)
        QTest.keyClick(view, Qt.Key.Key_Right)
        QTest.keyClick(view, Qt.Key.Key_Right)
        self.assertEqual(view.index, 4)

    def test_the_turning_sheet_and_the_stamp(self):
        view = self.dialog().view
        view.go(4)
        self.assertIsNotNone(view.old)
        view.turn.setCurrentTime(100)
        view.grab()
        view.turn.setCurrentTime(self.rd.TURN_MS)
        self.app.processEvents()
        view._turned()
        self.assertIsNone(view.old)
        view.grab()

    def test_pictures_are_saved(self):
        dlg = self.dialog()
        with mock.patch.object(self.rd.QFileDialog, "getExistingDirectory", return_value=str(self.root)):
            dlg.save_all()
        self.assertEqual(len(list(self.root.glob("idle-review-2026-*.png"))), len(self.rp.PAGES))
        with mock.patch.object(self.rd.QFileDialog, "getSaveFileName", return_value=(str(self.root / "one"), "")):
            dlg.save_one()
        self.assertTrue((self.root / "one.png").stat().st_size > 10_000)

    def test_names_can_be_hidden(self):
        t, seen = Translator("en"), []
        review = ir.build(ph.load(self.root, ME), {}, 2026, at(2026, 12, 20), ir.DEFAULTS)
        real = self.rp.Artist.text
        with mock.patch.object(self.rp.Artist, "text", lambda a, box, text, *x, **k: (seen.append(text), real(a, box, text, *x, **k))[1]):
            self.rd.picture(t, review, ir.DEFAULTS, "duty")
            self.assertIn("Alpha & Beta", seen)
            seen.clear()
            self.rd.picture(t, review, {**ir.DEFAULTS, "review_names": False}, "duty")
            self.assertNotIn("Alpha & Beta", seen)

    def test_every_language_and_an_empty_year(self):
        full = ir.build(ph.load(self.root, ME), {10: {"a": at(2026, 3, 3)}}, 2026, at(2026, 12, 20), ir.DEFAULTS)
        empty = ir.build(ph.History(), {}, 2026, at(2026, 12, 20), ir.DEFAULTS)
        self.assertTrue(empty.empty)
        from PySide6.QtGui import QImage, QPainter
        image = QImage(300, 190, QImage.Format.Format_RGB32)
        for lang in LANGUAGE_NAMES:
            for review in (full, empty):
                for key in self.rp.PAGES:
                    p = QPainter(image)
                    p.scale(0.25, 0.25)
                    self.rp.draw(p, Translator(lang), review, {**ir.DEFAULTS, "review_humor": review is full}, key)
                    p.end()
        self.assertEqual(self.rd.spoken(Translator("en"), empty, ir.DEFAULTS), Translator("en")("rv_note_none"))

    def test_reminder_only_around_new_year(self):
        t = Translator("en")
        self.assertIn("2026", self.rd.reminder(t, self.s, dt.date(2026, 12, 28)))
        self.assertEqual(self.rd.reminder(t, self.s, dt.date(2026, 12, 1)), "")
        self.s.review_remind = False
        self.assertEqual(self.rd.reminder(t, self.s, dt.date(2026, 12, 28)), "")


if __name__ == "__main__":
    unittest.main()
