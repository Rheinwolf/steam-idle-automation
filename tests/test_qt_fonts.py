"""The fonts in the window (v3.6.1): the dialog, changing without a restart, and that no letter becomes an empty box."""
import importlib.util
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, font_store as fs  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtFontsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import font_use, fonts_dialog, window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)       # Windows holds a font that Qt has open
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        data, cache = cfg.DATA_DIR, cfg.CACHE_DIR
        cfg.set_data_dir(self.root / "data")
        cfg.set_cache_dir(str(self.root / "cache"))
        self.addCleanup(cfg.set_data_dir, data)
        self.addCleanup(cfg.set_cache_dir, str(cache))
        self.addCleanup(mock.patch.stopall)
        self.use, self.saved = font_use, []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", self.saved.append),
                                   (fonts_dialog, "in_background", lambda _w, work, done: done(work()))):
            mock.patch.object(where, name, value).start()
        self.mine = self.root / "mine" / "display"
        self.mine.mkdir(parents=True)
        shutil.copy(fs.files_in(fs.shipped() / "Bangers")[0], self.mine)
        self.s = Settings(language="en")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.live.post = self.win.live.ask = self.win.live.load = lambda *_a, **_k: None
        self.addCleanup(self.win.deleteLater)
        self.addCleanup(self.app.processEvents)
        self.addCleanup(lambda: font_use.apply(Settings(language="en"), "en"))
        self.dlg = fonts_dialog.open_fonts(self.win)
        self.addCleanup(self.dlg.done, 0)
        self.wait(lambda: bool(self.dlg.table.model.rows()))

    def wait(self, done):
        end = time.monotonic() + 20
        while not done() and time.monotonic() < end:
            self.app.processEvents()
        self.assertTrue(done())

    def pick(self, family):
        self.dlg.table.select(lambda f: f.family == family)
        self.app.processEvents()
        self.assertEqual([f.family for f in self.dlg.picked()], [family])

    def first(self):
        from qfluentwidgets import qconfig
        return qconfig.get(qconfig.fontFamilies)[0]

    def test_a_font_on_an_unplugged_drive_stays_chosen(self):
        gone = str(self.root / "stick" / "Fancy.ttf")
        self.s.qt_font_title, self.s.qt_font_files = "Fancy", [gone]
        self.pick("Lora")
        self.dlg.use()
        self.assertEqual((self.s.qt_font, self.s.qt_font_files), ("Lora", [gone]))

    def test_an_older_round_of_reading_is_ignored(self):
        from steam_idle.qt_ui import fonts_dialog
        late = []
        with mock.patch.object(fonts_dialog, "in_background", lambda _w, work, done: late.append((work, done))):
            self.dlg.set_folders([str(self.root / "mine")])
            self.dlg.set_folders([])
        for work, done in reversed(late):
            done(work())
        self.assertEqual([f.family for f in self.dlg.own], [])

    def test_use_and_back_to_the_usual(self):
        from qfluentwidgets import BodyLabel, TitleLabel
        usual, text, title = self.first(), BodyLabel("x", self.win), TitleLabel("x", self.win)
        self.pick("Lora")
        self.dlg.use()
        self.assertEqual((self.s.qt_font, self.first(), text.font().families()[0], title.font().families()[0]), ("Lora",) * 4)
        self.wait(lambda: bool(self.saved))         # written a moment later, on a busy computer not at once
        self.dlg.role.setCurrentIndex(fs.ROLES.index(fs.TITLE))
        self.pick("Orbitron")
        self.dlg.use()
        self.assertEqual((title.font().families()[0], text.font().families()[0], TitleLabel("y", self.win).font().families()[0]),
                         ("Orbitron", "Lora", "Orbitron"))
        self.dlg.role.setCurrentIndex(fs.ROLES.index(fs.TEXT))
        self.dlg.use_usual()
        self.assertEqual((self.s.qt_font, self.first()), ("", usual))

    def test_own_folder_is_remembered_by_its_file(self):
        with mock.patch.object(self.win, "font_dir", create=True):
            self.dlg.set_folders([str(self.mine.parent)])
        self.wait(lambda: bool(self.dlg.own))
        self.assertEqual((self.s.font_folders, [f.family for f in self.dlg.own]), ([str(self.mine.parent)], ["Bangers"]))
        self.assertEqual(self.use.find("Bangers", [str(self.mine / "Bangers-Regular.ttf")]), "Bangers")

    def test_load_uses_the_catalogue_and_says_what_went_wrong(self):
        self.pick("Abel")
        with mock.patch.object(fs, "load", side_effect=fs.Failed("fonts_no_net")) as load:
            self.dlg.load()
        self.assertEqual(load.call_args.args[0].family, "Abel")
        self.assertEqual(self.s.qt_font, "")

    def test_search_and_the_filters(self):
        self.dlg.search.setText("mono fira")
        self.dlg.fill()
        self.assertEqual([f.family for f in self.dlg.table.model.rows()], ["Fira Mono"])

    def test_no_empty_boxes(self):
        """A font for Latin letters still leaves Arabic, Hindi, Japanese … to one that has them."""
        from PySide6.QtGui import QFont, QTextLayout
        self.s.qt_font = "Bebas Neue"
        for language, text in (("ar", "وقت"), ("hi", "समय"), ("ru", "время")):
            with self.subTest(language):
                self.use.apply(self.s, language)
                font = QFont()
                font.setFamilies(self.use.qconfig.get(self.use.qconfig.fontFamilies))
                layout = QTextLayout(text, font)
                layout.beginLayout()
                layout.createLine()
                layout.endLayout()
                self.assertTrue(all(i for run in layout.glyphRuns() for i in run.glyphIndexes()))

    def test_change_from_the_phone(self):
        self.win.set_option(fs.TEXT, "Lora")
        self.assertEqual(self.first(), "Lora")
        self.win.set_option(fs.TEXT, "Does not exist")
        self.assertNotEqual(self.first(), "Does not exist")


if __name__ == "__main__":
    unittest.main()
