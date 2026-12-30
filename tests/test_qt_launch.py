"""Steam's launch options in the window: the dialog and the settings (v3.5.0). Steam's folder is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, launch_options as lo
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)
EMPTY = '"UserLocalConfigStore"\n{\n\t"Software"\n\t{\n\t\t"Valve"\n\t\t{\n\t\t\t"Steam"\n\t\t\t{\n\t\t\t\t"apps"\n\t\t\t\t{\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t}\n}\n'


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtLaunchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import launch_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.path = lo.config_path(self.root / "Steam", 7)
        self.path.parent.mkdir(parents=True)
        self.path.write_text(lo.edit(EMPTY, {10: "-novid", 30: "-a -A"}), encoding="utf-8")
        self.said, self.shown = [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (launch_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (launch_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (launch_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        mock.patch("steam_idle.save_tools.find_steam_folder", lambda _path: self.root / "Steam").start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, lo_wait=0), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma")]
        self.desk, self.jobs, self.closed = engine.launch, [], True
        self.desk.post, self.desk.closed, self.desk.platform = self.jobs.append, lambda: self.closed, "linux"
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import launch_dialog
        with mock.patch.object(launch_dialog, "show", lambda _d: None):
            d = launch_dialog.open_launch(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    @staticmethod
    def rows(table):
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def pick(self, d, key):
        from steam_idle.qt_ui.launch_dialog import LISTS
        d.shown.setCurrentIndex(list(LISTS).index(key))

    def test_the_lists(self):
        d = self.dialog()
        self.assertEqual(self.rows(d.table), [("Alpha", "-novid", "", "100.0"), ("Gamma", "-a -A", "a word stands there twice", "0.0")])
        self.assertIn("2 of 3 games", d.sums.text())
        self.assertTrue(d.write_btn.isHidden() and d.back_btn.isHidden())
        self.pick(d, "all")
        self.assertEqual(len(self.rows(d.table)), 3)
        d.search.setText("novid")
        self.assertEqual([r[0] for r in self.rows(d.table)], ["Alpha"])
        d.search.setText("20")
        self.assertEqual([r[0] for r in self.rows(d.table)], ["Beta"])

    def test_change_write_and_undo(self):
        d = self.dialog()
        self.pick(d, "all")
        d.change([10, 20], lo.ADD, "-x")
        self.assertEqual(self.rows(d.table)[0][1:3], ("-novid", "will be: -novid -x"))
        self.assertFalse(d.write_btn.isHidden())
        d.write_btn.click()
        self.run_jobs()
        self.assertEqual(lo.read_file(self.path), {10: "-novid -x", 20: "-x", 30: "-a -A"})
        self.assertTrue(d.write_btn.isHidden())
        self.pick(d, "history")
        self.assertIs(d.pages.currentWidget(), d.log)
        self.assertEqual(sorted(r[1:] for r in self.rows(d.log)), [("Alpha", "-novid", "-novid -x", "by this program"), ("Beta", "–", "-x", "by this program")])
        d.undo(self.desk.view.history)
        self.assertEqual(dict(self.desk.view.planned), {10: "-novid", 20: ""})

    def test_the_menu(self):
        d = self.dialog()
        rows = d.table.model.rows()
        texts = [a.text() for a in d.menu(rows[:1]).menuActions()]
        for want in ("Edit …", "Add something …", "Take something out …", "Save as a template"):
            self.assertIn(want, texts)
        d.keep_templates(["-one", " -one ", "-two"])
        self.assertEqual(self.win.settings.lo_templates, ["-one", "-two"])
        d.open_menu()
        self.assertEqual(len(self.said), 1)

    def test_the_question(self):
        from steam_idle.qt_ui import launch_dialog as qd
        d = self.dialog()

        def answer(question):
            self.assertEqual(question.box.text(), "-novid")
            question._take(3)
            self.assertEqual(question.box.text(), "gamemoderun %command% -novid")
            question.box.setText('gamemoderun "')
            self.assertIn("%command% is missing", question.hint.text())
            self.assertIn("quotation mark", question.hint.text())
            question.box.setText("-new")
            self.assertEqual(question.hint.text(), " ")
            return 1
        with mock.patch.object(qd.OptionsQuestion, "exec", answer):
            d.edit(d.table.model.rows()[:1])
        self.assertEqual(dict(self.desk.view.planned), {10: "-new"})

    def test_an_empty_answer_for_several_games_changes_nothing(self):
        """v3.5.1: the line is empty because the games have different launch options; OK removed them all."""
        from steam_idle.qt_ui import launch_dialog as qd
        d = self.dialog()
        with mock.patch.object(qd.OptionsQuestion, "exec", lambda _q: 1):
            d.edit(d.table.model.rows())
        self.assertEqual(dict(self.desk.view.planned), {})

    def test_before_the_library_is_there(self):
        """v3.5.1: the window did not open at all then."""
        self.win.live.engine.games = None
        self.assertEqual([r[1] for r in self.rows(self.dialog().table)], ["-novid", "-a -A"])

    def test_lost_ones_and_the_table(self):
        d = self.dialog()
        self.path.write_text(EMPTY, encoding="utf-8")
        self.desk.start()
        self.run_jobs()
        self.assertFalse(d.back_btn.isHidden())
        d.back_btn.click()
        self.assertEqual(dict(self.desk.view.planned), {10: "-novid", 30: "-a -A"})
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.launch_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("Alpha", target.read_text(encoding="utf-8-sig"))

    def test_the_settings(self):
        from steam_idle.qt_ui.launch_dialog import Launch
        self.win.open_settings("launch")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Launch)[0]
        self.assertIn("not been read yet", part.state.text())
        part.look.click()
        self.run_jobs()
        self.assertIn("2 of 3 games", part.state.text())
        self.assertTrue(part.write.isHidden())


if __name__ == "__main__":
    unittest.main()
