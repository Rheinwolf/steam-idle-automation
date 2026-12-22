"""The Screenshots & Workshop page of the Qt window. Every Steam folder here is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, media_library as ml, media_tools
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.savegames import STEAMID64_BASE
from tests.test_media_library import make_steam

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class MediaPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import media_page as mp, window as qw
        self.mp = mp
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam = make_steam(self.root / "steam")
        self.asked, self.answer, self.said, self.opened, self.running = [], True, [], [], False

        def ask(_win, text, _title=""):
            self.asked.append(text)
            return self.answer

        def at_once(_owner, work, done):
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001
                value = exc
            done(value)

        for target, name, value in (
                (qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                (mp, "in_background", at_once), (mp, "ask", ask),
                (mp, "tell", lambda _w, text, **_k: self.said.append(text)),
                (mp, "open_path", lambda p: self.opened.append(str(p))),
                (mp.webbrowser, "open", lambda url: self.opened.append(url)),
                (media_tools, "find_steam_folder", lambda _p: self.steam),
                (media_tools, "steam_is_running", lambda: self.running),
                (cfg, "CACHE_DIR", self.root / "cache")):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(cache_store.close_all)
        self.s = Settings(language="en", steam_id=str(STEAMID64_BASE + 7), shots_backup_dir=str(self.root / "zips"),
                          workshop_titles=False)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 820)
        self.win.live.engine.games = [SimpleNamespace(appid=220, name="Half-Life 2")]
        self.page = self.win.media
        self.win.show()
        self.win.switchTo(self.page)
        self.spin(0.4)

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def names(self):
        return [s.path.name for s in self.page.gallery.pictures.shots]

    def select(self, table, key):
        table.table.clearSelection()
        rows = [i for i, r in enumerate(table.model.rows()) if key(r)]
        for i in rows:
            table.table.selectRow(i)
        self.assertTrue(rows)

    def test_overview_filter_and_search(self):
        self.assertEqual([r.name for r in self.page.games.model.rows()], ["Half-Life 2", "My Emulator"])
        self.assertEqual(len(self.names()), 4)
        self.assertIn("4 pictures", self.page.status.text())
        self.select(self.page.games, lambda r: r.name == "My Emulator")
        self.assertEqual(len(self.names()), 1)
        self.page.games.table.clearSelection()
        self.page.search.setText("half 2025")
        self.assertEqual(self.names(), ["20250101000000_1.png"])
        self.page.search.setText("")
        self.page.panel.change("shots_show", "uploaded")
        self.assertEqual(self.names(), ["20260102030406_1.jpg"])

    def test_delete_asks_and_can_be_undone(self):
        self.page.delete()
        self.assertEqual(self.asked, [])        # nothing chosen
        self.select(self.page.games, lambda r: r.name == "Half-Life 2")
        self.answer = False
        self.page.delete()
        self.assertEqual((len(self.asked), len(self.page.report.shots)), (1, 4))
        self.answer = True
        self.page.delete()
        self.assertEqual(len(self.page.report.shots), 1)
        backup, = ml.list_backups(self.root / "zips")
        dialog = self.mp.BackupsDialog(self.win, self.page.tools, self.page.restore)
        dialog.table.table.selectRow(0)
        dialog.take()
        self.assertEqual(len(self.page.report.shots), 4)
        self.assertTrue(backup.path.exists())

    def test_steam_running_is_explained(self):
        self.running = True
        self.select(self.page.games, lambda r: r.name == "Half-Life 2")
        self.page.delete()
        self.assertIn("Steam is running", self.said[-1])
        self.assertFalse(self.page.busy)
        self.assertEqual(len(self.page.report.shots), 4)

    def test_add_encodes_real_pictures(self):
        from PySide6.QtGui import QColor, QImage
        picture = self.root / "in.png"
        image = QImage(800, 400, QImage.Format.Format_ARGB32)
        image.fill(QColor(0, 0, 0, 0))
        image.save(str(picture))
        (self.root / "text.png").write_text("no picture")
        self.s.shots_add_max_side = 400
        self.page.add_to("220", [picture, self.root / "text.png"])
        self.assertIn("1 pictures added", self.said[0])
        self.assertIn("text.png", self.said[-1])
        new = max(self.page.report.shots, key=lambda s: s.path.stat().st_mtime if s.width == 400 else 0)
        self.assertEqual((new.width, new.height, new.listed), (400, 200, True))
        self.assertEqual(QImage(str(new.path)).pixelColor(5, 5).red(), 255)     # transparent became white
        self.assertEqual(QImage(str(new.thumb)).width(), ml.THUMB_WIDTH)
        self.spin(0.3)
        self.assertFalse(self.page.gallery.pictures._pixmaps[str(new.path)].isNull())

    def test_export(self):
        self.page.games.table.selectAll()
        target = self.root / "x.zip"
        with mock.patch.object(self.mp.QFileDialog, "getSaveFileName", lambda *_a: (str(self.root / "x"), "")):
            self.page.export()
        self.assertTrue(target.exists())
        self.assertIn("4 pictures", self.said[-1])

    def test_workshop(self):
        self.page.set_tab("workshop")
        self.assertEqual(len(self.page.workshop.model.rows()), 5)
        self.assertIn("1 leftovers", self.page.status.text())
        self.select(self.page.workshop, lambda i: i.item == "1")
        for action in ("web", "steam", "subs", "folder"):
            self.page.act_item(action)
        self.assertEqual(self.opened[0], "https://steamcommunity.com/sharedfiles/filedetails/?id=1")
        self.assertTrue(self.opened[1].startswith("steam://"))
        self.assertTrue(self.opened[3].endswith("1"))
        moved = []
        with mock.patch.object(media_tools.storage, "move_to_trash", lambda p: (moved.append(p.name), (True, ""))[1]):
            self.page.clean()
        self.assertEqual((moved, len(self.asked)), (["555"], 1))

    def test_game_dialog_and_other_account(self):
        chosen = []
        dialog = self.mp.GameDialog(self.win, [("1", "Alpha"), ("2", "Beta")], chosen.append)
        dialog.search.setText("bet")
        dialog.take()
        self.assertEqual(chosen, ["2"])
        self.s.steam_id = str(STEAMID64_BASE + 8)
        self.page.forget()
        self.assertEqual(self.page.report.shots, [])


if __name__ == "__main__":
    unittest.main()
