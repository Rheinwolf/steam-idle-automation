"""Mods from the Steam Workshop in the window: the dialog and the settings (v3.5.9). Steam is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.remote_mods import SHOWN
from steam_idle.savegames import STEAMID64_BASE

try:
    from test_mods import GONE, HERO, SKIN, WIRE, Steam, said
except ImportError:
    from tests.test_mods import GONE, HERO, SKIN, WIRE, Steam, said

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtModsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import mods_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.shown, self.web, self.folders = [], [], [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (mods_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (mods_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (mods_dialog, "show_path", lambda _w, path: self.shown.append(path)),
                                   (mods_dialog, "open_path", lambda path: self.folders.append(Path(path))),
                                   (mods_dialog.webbrowser, "open", self.web.append)):
            mock.patch.object(where, name, value).start()
        self.steam = Steam(self.root / "steam")
        self.steam.says[WIRE] = said("Wire", 200)
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, api_key="x" * 32, steam_path=str(self.root / "steam"), mods_dir=str(self.root / "copies"), mods_free_mb=0), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000)]
        self.desk, self.jobs = engine.mods, []
        self.desk.post, self.desk._web = self.jobs.append, self.steam.web
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import mods_dialog
        with mock.patch.object(mods_dialog, "show", lambda _d: None):
            d = mods_dialog.open_mods(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def names(self, d):
        return [r.name for r in d.table.model.rows()]

    def test_the_list(self):
        d = self.dialog()                   # opening it asks Steam
        self.assertEqual(self.names(d)[0], "Wire")
        self.assertEqual(len(self.names(d)), 4)
        first = [c.text(d.table.model.rows()[0]) for c in d.table.model.columns]
        self.assertEqual(first[1], "Alpha")
        self.assertTrue(all(first))
        for key, names in (("waits", ["Wire"]), ("gone", []), ("open", ["Wire", "Hero", "PAC3", "Skin"])):
            d.shown.setCurrentIndex(SHOWN.index(key))
            self.assertEqual(self.names(d), names, key)
            self.assertEqual(bool(d.status.text()), not names)
        d.shown.setCurrentIndex(0)
        d.search.setText("beta")
        self.assertEqual(self.names(d), ["Hero", "Skin"])
        d.search.setText(SKIN)
        self.assertEqual(self.names(d), ["Skin"])

    def test_copy_all_and_one(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        row = next(r for r in d.table.model.rows() if r.item == HERO)
        actions = d.menu(row).actions()
        self.assertEqual(len(actions), 5)
        actions[0].trigger()
        self.assertFalse(d.stop_btn.isHidden())
        self.run_jobs()
        self.assertEqual(sum(1 for p in (self.root / "copies").rglob("*") if p.is_file()), 1)
        d.copy()
        self.run_jobs()
        self.assertEqual(sum(1 for p in (self.root / "copies").rglob("*") if p.is_file()), 4)
        self.assertIn("copied", d.state.text())
        actions = d.menu(next(r for r in d.table.model.rows() if r.item == HERO)).actions()
        self.assertEqual(len(actions), 6)
        for a in actions[1:]:
            a.trigger()
        self.assertEqual(self.web, [f"https://steamcommunity.com/sharedfiles/filedetails/?id={HERO}", f"https://steamcommunity.com/sharedfiles/filedetails/changelog/{HERO}", f"steam://url/CommunityFilePage/{HERO}"])
        self.assertEqual(self.folders, [self.desk.folder(HERO), self.desk.copy_folder(HERO)])

    def test_a_mod_that_is_gone(self):
        d = self.dialog()
        self.steam.says[SKIN] = GONE
        d.look()
        self.run_jobs()
        row = d.table.model.rows()[0]
        self.assertEqual((row.item, row.state), (SKIN, "gone"))
        self.assertEqual(len(d.menu(row).actions()), 3)          # no changelog and no page in Steam any more

    def test_export_and_busy(self):
        d = self.dialog()
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.mods_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn(f"?id={WIRE}", target.read_text(encoding="utf-8-sig"))
        self.desk.blocked = lambda: True
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.mods_dialog import Mods
        self.win.open_settings("mods")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Mods)[0]
        self.assertIn(str(self.root / "copies"), part.state.text())
        part.look.click()
        self.assertFalse(part.now.isEnabled())
        self.run_jobs()
        self.assertTrue(part.now.isEnabled())
        self.assertIn("4 mods", part.state.text())
        with mock.patch.object(part, "pick_folder", lambda *_a: str(self.root / "else")):
            part.pick()
        self.assertEqual((self.win.settings.mods_dir, str(self.root / "else") in part.state.text()), (str(self.root / "else"), True))
        part.open()
        self.assertEqual(self.folders, [self.root / "else"])

    def test_every_language_opens(self):
        from steam_idle.i18n import LANGUAGE_NAMES
        self.desk.start()
        self.run_jobs()
        for lang in LANGUAGE_NAMES:
            self.win.t = self.win.live.engine.t = Translator(lang)
            d = self.dialog()
            self.assertEqual(len(self.names(d)), 4, lang)
            d.done(0)


if __name__ == "__main__":
    unittest.main()
