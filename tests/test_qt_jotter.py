"""The own notes in the window: the list, the page of one game and the settings (v3.5.5). Every game is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import beat_times, cache_store, config as cfg, jotter as jt, pile_desk as pk, play_history, shame_pile as sp
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID, NOW = str(STEAMID64_BASE + 7), 1_798_000_000


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtJotterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import jotter_dialog, window as qw
        self.jd = jotter_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.files, self.dialogs, self.yes = [], [], [], True
        history = SimpleNamespace(runs={"idle": {}, "ach": {}}, since=0, log_from=0)
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None), (play_history, "load", lambda *_a: history),
                                   (pk.PileDesk, "_played", lambda _self: {}), (beat_times, "load_cache", lambda _p: {}),
                                   (jotter_dialog, "in_background", lambda _w, work, done: done(work())), (jotter_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (jotter_dialog, "ask", lambda _w, text, *_a: self.said.append(text) or self.yes), (jotter_dialog, "show", self.dialogs.append),
                                   (jotter_dialog, "show_path", lambda _w, path: self.files.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, hidden_games=[]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.games = [Game(10, "Alpha", 540), Game(20, "Beta", 60), Game(30, "Gamma & Co")]
        self.desk, self.now = engine.jotter, NOW
        engine.pile.wake = lambda: None
        engine.pile.view = SimpleNamespace(loaded=True)
        engine.pile.rows = lambda _p: [SimpleNamespace(appid=10, state=sp.DONE, by_hand=True), SimpleNamespace(appid=20, state=sp.GOING, by_hand=False)]
        self.marks = []
        engine.pile.mark = lambda ids, state: self.marks.append((list(ids), state))
        self.desk._clock = lambda: self.now
        self.win.live.post = lambda fn: fn()
        self.win.live.call = lambda fn, _owner, done: done(fn())
        self.desk.write(10, {"text": "First line\nsecond", "rating": 83, "pin": True})
        self.desk.write(20, {"text": "Beta note"})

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
        return self.keep(self.jd.open_jotter(self.win))

    def page(self, appid):
        self.dialogs.clear()
        self.jd.open_note(self.win, appid)
        return self.keep(self.dialogs[0])

    def rows(self, d):
        return [tuple(c.text(r) for c in d.table.model.columns) for r in d.table.model.rows()]

    def test_the_list(self):
        d = self.dialog()
        self.assertEqual([r[:4] for r in self.rows(d)], [("📌 Alpha", "First line", "★★★★", "Finished ✋"), ("Beta", "Beta note", "", "Playing")])
        for i, want in enumerate((2, 1, 1, 0, 3)):
            d.shown.setCurrentIndex(i)
            self.assertEqual((len(self.rows(d)), d.shown.itemText(i).endswith(f"({want})")), (want, True))
            d.grab()
        d.search.setText("second")                      # also what is not in the first line
        self.assertEqual([r[0] for r in self.rows(d)], ["📌 Alpha"])
        self.win.settings.jot_scale = "hundred"
        self.desk.options_changed()
        self.app.processEvents()

    def test_write_a_note(self):
        d = self.page(30)
        self.assertFalse(d.state.isEnabled())
        self.assertFalse(d.clear_btn.isEnabled())
        d.insert_date()
        self.assertRegex(d.text.toPlainText(), r"^\d{4}-\d\d-\d\d: $")
        d.text.setPlainText("Boss at the bridge")
        d.rating.setCurrentIndex(7)
        d.grab()
        d.save()
        self.assertEqual(self.desk.view[30], jt.Note(NOW, "Gamma & Co", "Boss at the bridge", 70))
        self.assertTrue(self.gone(d))

    def test_only_what_was_changed_is_written(self):
        d = self.page(10)
        self.assertEqual((d.rating.currentText(), d.state.currentText(), d.fields(), d.new_state()), ("★★★★", "Finished", {}, None))
        d.pin.setChecked(False)
        d.save()
        self.assertEqual(self.desk.view[10].rating, 83)
        self.assertFalse(self.desk.view[10].pin)
        self.assertEqual(self.marks, [])

    def test_the_state_goes_to_the_pile(self):
        d = self.page(20)
        self.assertEqual((d.state.isEnabled(), d.state.currentIndex()), (True, 0))
        d.state.setCurrentIndex(3)
        d.save()
        self.assertEqual((self.marks, self.desk.view[20].at), ([([20], sp.MARKS[2])], NOW))

    def test_too_long(self):
        d = self.page(20)
        d.text.setPlainText("x" * (jt.TEXT_MAX + 1))
        self.assertFalse(d.save_btn.isEnabled())
        d.text.setPlainText("x" * jt.TEXT_MAX)
        self.assertTrue(d.save_btn.isEnabled())

    def test_somebody_else_was_faster(self):
        d = self.page(20)
        d.text.setPlainText("mine")
        self.now += 5
        self.desk.write(20, {"text": "from the phone"})
        d.save()
        self.assertEqual((self.said, self.desk.view[20].text, d.closed), ([self.win.t("jot_changed")], "from the phone", False))

    def test_the_other_pc_was_faster(self):
        """v3.5.7: nobody has read the file since; the words stay on the page."""
        d = self.page(20)
        d.text.setPlainText("mine")
        notes = jt.load(cfg.DATA_DIR / jt.FILE_NAME)
        notes["accounts"][SID]["20"] |= {"text": "other pc", "at": NOW + 9}
        jt.save(cfg.DATA_DIR / jt.FILE_NAME, notes, SID)
        d.save()
        self.assertEqual((self.said, d.closed, d.text.toPlainText(), d.save_btn.isEnabled()), ([self.win.t("jot_changed")], False, "mine", True))
        self.assertEqual(self.desk.view[20].text, "other pc")

    def test_another_account_in_between(self):
        d, new, li = self.page(20), self.page(30), self.dialog()        # game 30 has no note yet: nothing tells the two people apart
        d.text.setPlainText("mine"), new.text.setPlainText("mine")
        menu = li.menu(li.table.model.rows())
        self.win.settings.steam_id = str(STEAMID64_BASE + 8)
        self.desk.other_account()
        d.save(), new.save()
        d.clear()
        menu.actions()[-1].trigger()
        self.assertEqual((d.closed, new.closed, self.desk.view, self.marks), (False, False, {}, []))
        self.assertEqual(len(jt.load(cfg.DATA_DIR / jt.FILE_NAME)["accounts"][SID]), 2)

    def test_a_note_for_any_game(self):
        self.win.settings.hidden_games = [30]
        self.assertEqual(self.page(30).game.name, "Gamma & Co")
        self.dialogs.clear()
        self.jd.open_note(self.win, 77, "Not in the list")
        d = self.keep(self.dialogs[0])
        d.text.setPlainText("x")
        d.save()
        self.assertEqual(self.desk.view[77].name, "Not in the list")

    def test_closing_asks_first(self):
        d = self.page(20)
        d.text.setPlainText("mine")
        self.yes = False
        d.reject()
        self.assertFalse(d.closed)
        self.yes = True
        d.reject()
        self.assertTrue(self.gone(d))
        d = self.page(20)
        self.said.clear()
        d.reject()
        self.assertEqual((self.said, self.gone(d)), ([], True))

    def test_menu_and_clear(self):
        d = self.dialog()
        d.open_one()
        self.assertEqual(self.said, ["Select a game in the list first."])
        d.table.select(lambda r: True)
        rows = d.marked(d.table.model.rows()[0])
        menu = d.menu(rows)
        self.assertEqual(len(menu.actions()), 1)
        menu.actions()[0].trigger()
        self.app.processEvents()
        self.assertEqual((self.rows(d), all(n.empty for n in self.desk.view.values())), ([], True))
        self.assertIn(self.win.t("jot_empty"), d.sums.text())

    def test_export(self):
        d, target = self.dialog(), self.root / "x.csv"
        with mock.patch.object(self.jd.QFileDialog, "getSaveFileName", lambda *_a: (str(target), "")):
            d.export()
        text = target.read_text(encoding="utf-8-sig")
        self.assertIn("(1-100)", text)
        self.assertIn('"First line\nsecond"', text)
        self.assertIn("83", text)
        self.assertEqual(self.files, [target])

    def test_the_settings(self):
        self.win.open_settings("jotter")
        self.app.processEvents()
        part = next(p for p in self.win.findChildren(self.jd.Jotter))
        self.assertIn("2", part.state.text())
        self.desk.write(20, {"text": ""})
        self.app.processEvents()
        self.assertIn(self.win.t("jot_sum", n=1), part.state.text())


if __name__ == "__main__":
    unittest.main()
