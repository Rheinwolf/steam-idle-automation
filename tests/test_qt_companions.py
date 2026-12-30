"""The programs for the games in the window: the list, the page of one program, the menu of a game and the settings (v3.5.8)."""
import dataclasses
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, companion_run as run, companions as cp, config as cfg, play_history
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
NOW = 1_798_000_000
OBS = "/opt/obs/obs"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtCompanionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import companions_dialog, window as qw
        self.cd = companions_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.dialogs, self.yes, self.launched, self.missing = [], [], True, [], ""
        history = SimpleNamespace(runs={"idle": {}, "ach": {}}, since=0, log_from=0)
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None), (play_history, "load", lambda *_a: history),
                                   (companions_dialog, "in_background", lambda _w, work, done: done(work())), (companions_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (companions_dialog, "ask", lambda _w, text, *_a: self.said.append(text) or self.yes), (companions_dialog, "show", self.dialogs.append),
                                   (run, "there", lambda _p: self.missing), (run, "launch", lambda p: self.launched.append(p.file) or 0), (run, "FIND_SECONDS", 0),
                                   (run, "called", lambda _n: set()), (run, "born", lambda _p: None),
                                   (run, "running_now", lambda: [("Discord", "/opt/discord/Discord"), ("obs", OBS)])):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", hidden_games=[]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.games = [Game(10, "Alpha", 540), Game(20, "Beta", 60), Game(30, "Gamma & Co")]
        self.desk, self.now = engine.companions, NOW
        self.desk._clock, self.desk.post, self.desk._thread = lambda: self.now, lambda fn: fn(), lambda work: work()
        self.win.live.post = lambda fn: fn()
        self.win.live.call = lambda fn, _owner, done: done(fn())
        self.key = self.desk.put("", cp.Program(name="OBS", file=OBS, games=(10, 20)))

    def keep(self, d):
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.app.processEvents()
        return d

    def gone(self, d):
        """It fades away first."""
        end = time.monotonic() + 5
        while not d.closed and time.monotonic() < end:
            self.app.processEvents()
        return d.closed

    def dialog(self):
        self.dialogs.clear()
        self.cd.open_companions(self.win)
        return self.keep(self.dialogs.pop())

    def page(self, key="", p=cp.Program(), appid=0):
        return self.keep(self.cd.ProgramDialog(self.win, key, p, appid))

    def rows(self, d):
        return [tuple(c.text(r) for c in d.table.model.columns) for r in d.table.model.rows()]

    def test_the_list(self):
        d = self.dialog()
        self.assertEqual(self.rows(d), [("OBS", "Together with the game", "Alpha, Beta", "Close it politely", "ready")])
        self.desk.put("", cp.Program(name="Backup", file="/x/b.sh", when=cp.STOP, wait=20, never=(30,)))
        self.app.processEvents()
        self.assertEqual(self.rows(d)[0][:4], ("Backup", "After the game, 20 s later", "All games but Gamma & Co", ""))
        self.assertIn("2", d.sums.text())
        d.grab()

    def test_the_menu(self):
        d = self.dialog()
        labels = [a.text() for a in d.menu(d.table.model.rows()[0]).actions()]
        self.assertEqual(len(labels), 4)
        d.menu(d.table.model.rows()[0]).actions()[2].trigger()      # try it
        self.assertEqual((self.launched, self.desk.past[0].what), ([OBS], "started"))
        d.menu(d.table.model.rows()[0]).actions()[1].trigger()
        self.assertFalse(self.desk.view[self.key].on)
        self.yes = False
        d.menu(d.table.model.rows()[0]).actions()[3].trigger()
        self.assertEqual(len(self.desk.view), 1)
        self.yes = True
        d.menu(d.table.model.rows()[0]).actions()[3].trigger()
        self.assertEqual((len(self.desk.view), self.said[-1]), (0, 'Take "OBS" off this list? The program itself stays on your PC.'))
        self.assertEqual(self.rows(d), [])

    def test_the_page_stays_until_it_is_saved(self):
        """v3.6.2: what was typed is not thrown away when it cannot be taken."""
        d = self.page()
        d.file.setText("/opt/mods/mods")
        with mock.patch.object(cp, "PROGRAMS_MAX", 1):
            d.save()
        self.assertEqual((d.saved, d.save_btn.isEnabled(), len(self.said), len(self.desk.view)), (False, True, 1, 1))
        call = self.win.live.call
        self.win.live.call = lambda _fn, _owner, done: done(OSError("odd"))
        d.save()
        self.assertEqual((d.saved, self.said[-1]), (False, "OSError: odd"))
        self.win.live.call = call
        d.save()
        self.assertTrue(self.gone(d))
        self.assertEqual(len(self.desk.view), 2)

    def test_a_new_program(self):
        d = self.page()
        self.assertFalse(d.save_btn.isEnabled())
        d.file.setText("obs")
        self.assertFalse(d.save_btn.isEnabled())        # not a whole path
        self.assertEqual(d.status.text(), self.win.t("comp_whole_path"))
        d.file.setText("/opt/mods/mods")
        self.assertEqual((d.save_btn.isEnabled(), d.name.placeholderText(), d.status.text(), d.games.isVisible()), (True, "mods", "", False))
        d.scope.setCurrentIndex(2)
        d.ids = [30]
        d.told()
        self.assertEqual(d.games.text(), "All games but Gamma & Co")
        d.wait.setValue(30)
        d.end.setCurrentIndex(2)
        d.grab()
        d.save()
        p = next(p for p in self.desk.view.values() if p.name == "mods")
        self.assertEqual((p.file, p.games, p.never, p.wait, p.end, p.once), ("/opt/mods/mods", None, (30,), 30, cp.FORCE, True))
        self.assertTrue(self.gone(d))

    def test_change_one(self):
        d = self.page(self.key, self.desk.view[self.key])
        self.assertEqual((d.program(), d.scope_key), (self.desk.view[self.key], "only"))
        d.when.setCurrentIndex(1)
        self.assertFalse(d.end.isEnabled())
        d.scope.setCurrentIndex(0)
        d.save()
        p = self.desk.view[self.key]
        self.assertEqual((p.when, p.games, p.never, len(self.desk.view)), (cp.STOP, None, (), 1))

    def test_a_link_says_what_it_cannot(self):
        d = self.page()
        d.file.setText("discord://")
        self.assertEqual((d.status.text(), d.save_btn.isEnabled()), (self.win.t("comp_cannot_close"), True))
        d.process.setText("Discord")
        d.told()
        self.assertEqual(d.status.text(), "")

    def test_closing_asks_first(self):
        d = self.page()
        d.file.setText("/x/y")
        self.yes = False
        d.reject()
        self.assertFalse(d.closed)
        self.yes = True
        d.reject()
        self.assertTrue(self.gone(d))
        self.said.clear()
        d = self.page(self.key, self.desk.view[self.key])
        d.reject()
        self.assertEqual((self.said, self.gone(d)), ([], True))

    def test_from_what_is_running(self):
        d = self.keep(self.cd.RunningDialog(self.win, 20))
        self.assertEqual([r[0] for r in self.rows(d)], ["Discord", "obs"])
        d.search.setText("disc")
        self.assertEqual(len(self.rows(d)), 1)
        self.dialogs.clear()
        d.take(d.table.model.rows()[0])
        page = self.keep(self.dialogs[0])
        self.assertEqual((page.file.text(), page.name.text(), page.program().games), ("/opt/discord/Discord", "Discord", (20,)))

    def test_the_menu_of_a_game(self):
        menu = self.cd.menu(self.win, self.win, 30)
        self.assertEqual([a.text() for a in menu.actions()][0], "OBS")
        menu.actions()[0].trigger()
        self.assertEqual(self.desk.view[self.key].games, (10, 20, 30))
        self.cd.menu(self.win, self.win, 30).actions()[0].trigger()
        self.assertEqual(self.desk.view[self.key].games, (10, 20))

    def test_too_many(self):
        for i in range(cp.PROGRAMS_MAX - 1):
            self.desk.put("", cp.Program(name=str(i), file="/x"))
        d = self.page("", cp.Program(file="/x/y"))
        d.save()
        self.assertEqual(self.said, [self.win.t("comp_full", n=cp.PROGRAMS_MAX)])

    def test_the_history(self):
        self.desk.start_now(self.key)
        self.desk._note(self.key, 10, cp.STAYS)
        d = self.keep(self.cd.PastDialog(self.win))
        self.assertEqual([r[1:] for r in self.rows(d)], [("OBS", "Alpha", "did not want to close"), ("OBS", "", "started")])
        d.grab()
        self.desk.clear_past()
        self.app.processEvents()
        self.assertEqual(self.rows(d), [])

    def test_the_settings(self):
        self.win.open_settings("companions")
        self.app.processEvents()
        part = next(p for p in self.win.findChildren(self.cd.Companions))
        self.assertIn("Programs: 1", part.state.text())
        self.win.settings.comp_on = False
        self.desk.options_changed()
        self.app.processEvents()
        self.assertIn(self.win.t("comp_paused"), part.state.text())


if __name__ == "__main__":
    unittest.main()
