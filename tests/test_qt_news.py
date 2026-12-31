"""The news of the own games in the window and in the settings (v3.2.4), without asking Steam."""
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

from steam_idle import config as cfg, game_news as gn

from tests.test_game_news import DAY, answer, raw

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class NewsWindowTests(unittest.TestCase):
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
        from steam_idle.qt_ui import news_dialog, window
        self.nd = news_dialog
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(news_dialog, "show", lambda _d: None)):
            p.start()
            self.addCleanup(p.stop)
        self.win = window.MainWindow(cfg.Settings(language="en", pic_store_lists=False, pic_library=False), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.live.post = lambda fn: fn()
        self.desk = self.win.live.engine.news
        now = time.time()
        self.steam = {1: [raw("1", "Update 1 <b>x</b>", now - DAY, text="[p]Fixed <img src=x>[/p][list][*]one[/list]"), raw("2", "Hello", now - 2 * DAY)],
                      2: [raw("3", "Plans", now - 3 * DAY)]}
        self.desk._get = lambda url: answer(*self.steam.get(int(url.partition("appid=")[2].partition("&")[0]), ())) if "GetNews" in url else b""
        self.desk._rules = lambda s: {**gn.options_from(s), "gn_pause": 0}
        games = [SimpleNamespace(appid=1, name="Alpha", playtime_minutes=100, recent_minutes=60),
                 SimpleNamespace(appid=2, name="Beta", playtime_minutes=0, recent_minutes=0),
                 SimpleNamespace(appid=3, name="Quiet", playtime_minutes=0, recent_minutes=0)]
        self.desk._games, self.desk.post = lambda: games, lambda fn: fn()
        self.desk.start()
        self.wait()

    def wait(self, seconds: float = 0.6, dialog=None) -> None:
        end = time.monotonic() + 30
        while time.monotonic() < end and (self.desk.running or getattr(dialog, "asking", False)):
            self.app.processEvents()
            time.sleep(0.005)
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)

    def open(self, *what):
        dialog = self.nd.open_news(self.win, *what)
        self.addCleanup(dialog.deleteLater)
        self.wait(dialog=dialog)
        return dialog

    def ids(self, d) -> list[str]:
        return [r.post.gid for r in d.table.model.rows()]

    def test_list_views_and_reading_a_post(self):
        d = self.open()
        self.assertEqual(self.ids(d), ["1", "2", "3"])
        self.assertIn(self.win.t("gn_sum", n=3, unread=3), d.status.text())
        d.unread.box.setChecked(True)
        d.fill()
        d.table.table.setCurrentIndex(d.table.model.index(0, 0))
        self.wait()
        self.assertIn("Update 1 <b>x</b>", d.text.toPlainText(), "a title is text, not a page")
        self.assertIn("<img src=x>", d.text.toPlainText())
        self.assertEqual(self.ids(d), ["1", "2", "3"], "the open post stays although it is read now")
        self.assertEqual(self.desk.unread(), 2)
        d.table.table.setCurrentIndex(d.table.model.index(1, 0))
        self.wait()
        self.assertEqual(self.ids(d), ["2", "3"])
        self.assertEqual(d.open_row.post.gid, "2")
        d.unread.box.setChecked(False)
        d.set_view(gn.PATCH)
        self.assertEqual(self.ids(d), ["1"])
        d.read_all()
        self.assertEqual(self.desk.unread(), 0)
        self.assertFalse(d.all_btn.isEnabled())
        d.on_close()

    def test_star_hide_and_the_settings(self):
        d = self.open()
        rows = {r.post.gid: r for r in d.table.model.rows()}
        actions = {a.text(): a for a in d.post_menu(rows["3"]).menuActions()}
        actions[self.win.t("gn_star")].trigger()
        d.stars.box.setChecked(True)
        d.fill()
        self.assertEqual(self.ids(d), ["3"])
        self.desk.set_hidden(1, True)
        d.stars.box.setChecked(False)
        d.fill()
        self.assertEqual(self.ids(d), ["3"])
        self.desk.show_all()
        self.win.live.engine.settings.hidden_games = [2]            # v3.2.2: hidden in every list
        d.fill()
        self.assertEqual(self.ids(d), ["1", "2"])
        self.win.live.engine.settings.hidden_games = []
        self.desk.set_hidden(1, True)
        from steam_idle.qt_ui import settings_fields as sf
        self.assertIn("news", [g.key for g in sf.GROUPS])
        self.win.settings_page.open("news")
        self.wait(0.2)
        from steam_idle.qt_ui.part_news import GameNews
        part = self.win.settings_page.findChild(GameNews)
        self.assertIn(self.win.t("gn_hidden", n=1), part.state.text())
        part.show_btn.click()
        self.assertFalse(self.desk.is_hidden(1))

    def test_one_game(self):
        d = self.open(1, "Alpha")
        self.assertEqual(self.ids(d), ["1", "2"])
        self.assertTrue(d.table.table.isColumnHidden(1))
        d.read_all()
        self.assertEqual(self.desk.unread(), 1, "only this game")
        self.assertIn(self.win.t("gn_none"), self.open(3, "Quiet").status.text())


if __name__ == "__main__":
    unittest.main()
