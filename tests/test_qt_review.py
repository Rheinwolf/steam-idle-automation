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

from steam_idle import cache_store, config as cfg, idle_review as ir, play_history as ph, steam_replay as sr
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ME = "76561198000000001"


def steam_says(year, **more):
    return sr.Replay(year, **{**dict(state=sr.READY, seconds=720000, sessions=321, games=48, new_games=12, achievements=588,
                                     streak=61, months=[3600 * n for n in range(12)], top=[(10, 360000), (99, 180000)]), **more})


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
                      mock.patch.object(review_dialog, "in_background", at_once),
                      mock.patch.object(sr, "fetch", lambda _sid, year, *_a: steam_says(year))):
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
        self.assertEqual(view.index, 4)
        for _ in range(3):
            QTest.keyClick(view, Qt.Key.Key_Right)
        self.assertEqual(view.pages[view.index], "replay")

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

    def seen(self, review, key, **opts):
        texts, real = [], self.rp.Artist.text
        with mock.patch.object(self.rp.Artist, "text", lambda a, box, text, *x, **k: (texts.append(text), real(a, box, text, *x, **k))[1]):
            self.rd.picture(Translator("en"), review, {**ir.DEFAULTS, **opts}, key)
        return texts

    def test_steam_replay_page(self):
        review = self.dialog().view.review
        self.assertEqual(review.replay.seconds, 720000)
        seen = self.seen(review, "replay")
        for text in ("200", "588", "48", "61", "Alpha & Beta", "App 99", "100 h", "This app"):
            self.assertIn(text, seen)
        plain = self.seen(review, "replay", review_names=False, review_steam_compare=False, review_steam_top=1,
                          review_steam_months=False)
        self.assertIn("Game 1", plain)
        for text in ("Alpha & Beta", "Game 2", "This app", "Hours per month, counted by Steam"):
            self.assertNotIn(text, plain)

    def test_steam_is_asked_once_per_year_and_never_when_switched_off(self):
        asked = []
        with mock.patch.object(sr, "fetch", lambda _sid, year, *_a: (asked.append(year), steam_says(year))[1]):
            dlg = self.dialog()
            dlg.pick.setCurrentIndex(dlg.pick.count() - 1)
            dlg.pick.setCurrentIndex(0)
            self.assertEqual(sorted(asked), sorted({2025, 2026, time.localtime().tm_year}))     # the running year is always in the list
            asked.clear()
            self.s.review_steam = False
            dlg = self.dialog()
        self.assertEqual(asked, [])
        self.assertNotIn("replay", dlg.view.pages)
        self.assertFalse(dlg.steam_btn.isVisible())
        dlg.view.go(9)
        self.assertEqual(dlg.view.pages[dlg.view.index], "letter")

    def test_no_replay_says_why_and_saves_no_picture_of_it(self):
        for state in (sr.SIGNIN, sr.NONE, sr.NETWORK, sr.CHANGED):
            with mock.patch.object(sr, "fetch", lambda _sid, year, *_a: sr.Replay(year, state)):
                dlg = self.dialog()
            self.assertIn(Translator("en")("rv_rp_" + state), self.seen(dlg.view.review, "replay"))
        with mock.patch.object(self.rd.QFileDialog, "getExistingDirectory", return_value=str(self.root)):
            dlg.save_all()
        self.assertEqual(list(self.root.glob("*replay.png")), [])

    def test_button_opens_steams_page(self):
        dlg = self.dialog()
        with mock.patch.object(self.rd.webbrowser, "open") as browser, \
                mock.patch.object(self.rd.QDesktopServices, "openUrl") as steam:
            dlg.steam_btn.click()
            browser.assert_called_once_with("https://store.steampowered.com/replay/2026")
            dlg.opts["review_steam_open"] = "steam"
            dlg.steam_btn.click()
            self.assertTrue(steam.call_args[0][0].toString().startswith("steam://openurl/"))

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
        full.replay = steam_says(2026)
        from PySide6.QtGui import QImage, QPainter
        image = QImage(300, 190, QImage.Format.Format_RGB32)
        for lang in LANGUAGE_NAMES:
            for review in (full, empty):
                for key in self.rp.PAGES:
                    p = QPainter(image)
                    p.scale(0.25, 0.25)
                    self.rp.draw(p, Translator(lang), review, {**ir.DEFAULTS, "review_humor": review is full}, key)
                    p.end()
        self.assertEqual(self.rd.spoken(Translator("en"), empty, {**ir.DEFAULTS, "review_steam": False}), Translator("en")("rv_note_none"))
        self.assertIn("200 hours in 48 games", self.rd.spoken(Translator("en"), full, ir.DEFAULTS))

    def test_reminder_only_around_new_year(self):
        t = Translator("en")
        self.assertIn("2026", self.rd.reminder(t, self.s, dt.date(2026, 12, 28)))
        self.assertEqual(self.rd.reminder(t, self.s, dt.date(2026, 12, 1)), "")
        self.s.review_remind = False
        self.assertEqual(self.rd.reminder(t, self.s, dt.date(2026, 12, 28)), "")


if __name__ == "__main__":
    unittest.main()
