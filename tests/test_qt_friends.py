"""The comparison with friends in the window and in the settings (v3.1.2), without asking Steam."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, friend_hours as fh

from tests.test_friend_hours import ANNA, BEN, CARL, ME, Fake, played

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class FriendsWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import friends_dialog, window
        self.fd, self.steam = friends_dialog, Fake()
        self.steam.shelves[ME] = played(a10=10, a20=2)
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(friends_dialog, "show", lambda _d: None),
                  mock.patch.object(fh.Client, "_get", side_effect=AssertionError("asked Steam"))):
            p.start()
            self.addCleanup(p.stop)
        settings = cfg.Settings(language="en", steam_id=ME, api_key="key", fc_pause=0, pic_store_lists=False, pic_library=False)
        self.win = window.MainWindow(settings, Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.desk = self.win.live.engine.friends.desk = fh.Desk(cfg.CACHE_DIR / fh.DOC_FILE, ME, lambda: self.win.settings, client=self.steam)
        self.addCleanup(self.desk.stop)

    def open(self):
        dialog = self.fd.open_friends(self.win)
        self.addCleanup(dialog.deleteLater)
        self.wait()
        return dialog

    def wait(self) -> None:
        end = time.monotonic() + 5
        while time.monotonic() < end and self.desk.running:
            self.app.processEvents()
            time.sleep(0.005)
        end = time.monotonic() + 0.4
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)

    def test_opens_reads_and_ranks(self):
        d = self.open()
        rows = d.people.model.rows()
        self.assertEqual([(r.name, r.place) for r in rows], [("Anna", 1), ("You", 2), ("Ben", 0), ("Carl", 0)])
        self.assertIn("Anna", d.line.text())
        self.assertFalse(d.stop_btn.isEnabled())
        self.assertEqual(self.steam.asked, ["list", ME, ANNA, BEN])
        d.on_close()
        self.open()
        self.assertEqual(len(self.steam.asked), 4, "still fresh")

    def test_opening_may_leave_steam_alone(self):
        self.win.settings.fc_open = False
        d = self.open()
        self.assertEqual((self.steam.asked, d.people.model.rows()[:1]), ([], []))
        self.assertEqual(d.status.text(), self.win.t("fc_never"))

    def test_one_friend_and_game_by_game(self):
        d = self.open()
        d.people.activated.emit(d.people.model.rows()[0])
        self.assertEqual((d.view, d.friend, d.who.currentText()), (fh.TOGETHER, ANNA, "Anna"))
        self.assertEqual([(g.name, g.ahead) for g in d.shared.model.rows()], [("Ten", -600)])
        self.assertEqual(d.shared.model.columns[self.fd.THEIRS].title, "Anna")
        d.who.setCurrentIndex(d.who.findData(CARL))
        self.assertEqual((d.friend, d.shared.model.rows()), (CARL, []))
        self.assertIn("Carl", d.line.text())
        d.set_view(fh.GAMES)
        self.assertEqual([(g.name, g.place, g.owners) for g in d.games.model.rows()], [("Ten", 2, 2)])
        self.assertFalse(d.who.isVisibleTo(d))

    def test_measure_is_kept_and_people_can_be_hidden(self):
        d = self.open()
        d.by.setCurrentIndex(1)
        self.assertEqual(self.win.settings.fc_by, "recent")
        d.hide_person(ANNA)
        self.assertEqual(self.win.settings.fc_hidden, [ANNA])
        self.assertNotIn("Anna", [r.name for r in d.people.model.rows()])

    def test_menu_of_a_person(self):
        d = self.open()
        me = next(r for r in d.people.model.rows() if r.me)
        self.assertEqual(len(d.person_menu(d.people.model.rows()[0]).actions()), 4)
        self.assertEqual(len(d.person_menu(me).actions()), 2)

    def test_an_error_is_told_in_words(self):
        from steam_idle.market import MarketError
        self.steam.fail = {ME: MarketError("limit")}
        self.assertIn(self.win.t("mk_err_limit"), self.open().status.text())

    def test_running_games_move_the_own_hours(self):
        d = self.open()
        self.desk._live = lambda: [SimpleNamespace(appid=10, playtime_minutes=21 * 60)]
        d.fill()
        self.assertTrue(d.people.model.rows()[0].me)

    def test_another_account_gets_its_own_desk(self):
        self.open()
        self.win.settings.steam_id = BEN
        desk = self.fd.desk_of(self.win)
        self.assertEqual((desk.me, desk.friends()), (BEN, []))
        self.win.settings.steam_id = ""
        self.assertIsNone(self.fd.desk_of(self.win))

    def test_settings_page_and_button(self):
        from steam_idle.qt_ui import settings_fields as sf
        group = next(g for g in sf.GROUPS if g.key == "friends")
        keys = {f.key for s in group.sections for f in s.items if hasattr(f, "key")}
        cache = {f.key for g in sf.GROUPS if g.key == "cache" for s in g.sections for f in s.items if hasattr(f, "key")}
        self.assertEqual(set(fh.DEFAULTS) - {"fc_hidden", "fc_hours"}, {k for k in keys if k.startswith("fc_")})
        self.assertIn("fc_hours", cache)
        self.win.open_settings("friends")
        self.app.processEvents()


if __name__ == "__main__":
    unittest.main()
