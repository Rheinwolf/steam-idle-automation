"""v3.6.0: the page that fetches and removes languages, the line in the settings, and the guide that switches over when a language arrives."""
import importlib.util
import os
import sys
import time
import unittest
from unittest import mock

from steam_idle import config, language_files as lf, language_store as store
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS, Translator
from steam_idle.qt_ui import settings_fields as sf
from test_language_store import BuiltProgram

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class LanguagesWindowTest(BuiltProgram):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        super().setUp()
        from steam_idle.qt_ui import part_languages as pl, window as qw
        self.pl, self.told = pl, []
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(config, "save_settings", lambda _s: None),
                  mock.patch.object(pl, "detect_language", lambda: "it"),
                  mock.patch.object(pl, "tell", lambda _win, text, **kw: self.told.append((text, kw.get("error", False))))):
            p.start()
            self.addCleanup(p.stop)
        self.s = Settings(language="en")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.desk = self.win.live.engine.languages
        self.desk.opener = self.web()
        self.desk.changed = self.win.live.engine._language_here      # the engine itself does not run here
        self.addCleanup(self.close)

    def close(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.pump(lambda: False, 0.05)

    def pump(self, until, seconds=5.0):
        end = time.monotonic() + seconds
        while not until() and time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.005)
        return until()

    def page(self):
        self.win.settings_page.open("languages")
        lf.rescan()
        parts = self.win.settings_page.pages["languages"].parts()
        self.win.settings_page.pages["languages"].sync()
        return parts["languages"]

    def states(self, box):
        return {code: box.state_text(code) for code in LANGUAGE_NAMES}

    def test_the_page_fetches_and_removes(self):
        box = self.page()
        here = self.states(box)
        self.assertEqual((here["en"], here["de"], here["fr"]), ("always there", "installed", "not installed"))
        box.table.select(lambda code: code in ("fr", "de"))
        box.fetch(box.table.selected())
        self.assertTrue(self.pump(lambda: not self.desk.busy and "now on this PC" in box.status.text()))
        self.assertEqual(self.asked[0].rsplit("/", 1)[-1], "fr.json")
        self.assertEqual(len(self.asked), 1, "German is there already")
        self.assertEqual(self.states(box)["fr"], "fetched later")
        box.table.select(lambda code: code in ("en", "de", "fr"))
        box.remove()
        self.assertIn("Deutsch, Français", box.status.text())
        self.assertIn("English is in use", box.status.text())
        self.assertEqual(lf.installed(), ["en"])

    def test_a_file_of_one_s_own(self):
        """v3.6.5: put into the folder while the program runs, it is on the page the next time, and nobody but its owner removes it."""
        path = self.data / "tlh.json"
        path.write_text('{"about": {"name": "tlhIngan Hol", "english": "Klingon"}, "texts": {"a": {"lang_title": "Hol"}}}', "utf-8")
        (self.data / "xx.json").write_text("{", "utf-8")
        box = self.page()
        self.assertEqual(self.states(box)["tlh"], "your own file")
        self.assertNotIn("xx", self.states(box))
        box.table.select(lambda code: code == "tlh")
        box.remove()
        self.assertIn("tlhIngan Hol", box.status.text())
        self.assertTrue(path.exists())
        with mock.patch.object(self.pl, "open_path") as opened:
            box.open_folder()
        opened.assert_called_once_with(self.data)
        path.unlink()
        lf.rescan()
        self.assertEqual((box.english("tlh"), box.english("de")), ("tlh", "German"))
        self.assertEqual(self.told, [])

    def test_the_window_speaks_a_language_nobody_knows(self):
        from steam_idle.qt_ui import guide_dialog, window as qw
        self.put(self.data, "tlh.json", {"lang_title": "Hol"}, name="tlhIngan Hol")
        win = qw.MainWindow(Settings(language="tlh"), Translator("tlh"))
        self.addCleanup(win.close)
        self.addCleanup(setattr, win, "_leaving", True)      # first: closing asks no question
        for page in win.findChildren(object):
            if hasattr(page, "sync") and page is not win:
                page.sync()
        self.assertEqual((win.t.language, win.t("lang_title"), win.t("lang_fetch")), ("tlh", "Hol", TEXTS["en"]["lang_fetch"]))
        self.assertTrue(guide_dialog)

    def test_nothing_picked(self):
        box = self.page()
        for press in (lambda: box.fetch(box.table.selected()), box.remove):
            box.status.setText("")
            press()
            self.assertEqual(box.status.text(), Translator("en")("lang_pick_first"))
        self.assertEqual(self.asked, [])

    def test_no_network(self):
        def broken(_request, timeout):
            raise OSError("no network")
        self.desk.opener = broken
        box = self.page()
        box.fetch(["fr"])
        self.assertTrue(self.pump(lambda: not self.desk.busy and "no connection" in box.status.text()))
        self.assertEqual(self.states(box)["fr"], "not installed")

    def test_the_line_in_the_settings(self):
        part = self.page()
        self.assertEqual(part.system.text(), "", "a language was picked by hand")
        self.s.language = ""
        part.sync()
        self.assertIn("Italiano", part.system.text())

    def test_dialects_have_a_list_of_their_own(self):
        """v3.6.6: behind all languages, never suggested, and without any of them nobody sees the list."""
        from steam_idle.i18n import language_files, language_from_locale
        self.page()
        dialects = self.win.settings_page.pages["languages"].parts()["dialects"]
        ours = dialects.codes()                 # v3.6.9: the program brings some along
        self.assertLessEqual({"bar", "nds", "gsw"}, set(ours))
        self.assertTrue(all(lf.dialect_of(code) == "de" for code in ours))
        (self.data / "pfl.json").write_text('{"about": {"name": "Pälzisch", "english": "Palatine", "dialect_of": "de", "locales": ["pfl"]}, '
                                            '"texts": {"a": {"lang_title": "Sprochn"}}}', "utf-8")
        box = self.page()
        self.assertEqual((dialects.codes(), dialects.shown(), dialects.isHidden()), (sorted([*ours, "pfl"], key=lambda c: LANGUAGE_NAMES[c].casefold()), True, False))
        self.assertFalse({*ours, "pfl"} & set(box.codes()))
        self.assertEqual(("pfl" if "pfl" in LANGUAGE_NAMES else "", lf.dialect_of("pfl"), lf.dialect_of("de"), lf.dialect_of("xx")), ("pfl", "de", "", ""))
        self.assertFalse({*ours, "pfl"} & {code for _prefix, code in language_files.prefixes()})
        self.assertNotEqual(language_from_locale("pfl_DE"), "pfl")
        choice = next(f for _s, f in sf.group("languages").items() if getattr(f, "key", "") == "language")
        self.assertIn("Dialect: Pälzisch", [sf.choice_text(self.win.t, text) for _value, text in choice.choices])
        dialects.table.select(lambda code: code == "pfl")
        dialects.remove()
        self.assertIn("Pälzisch is a file of yours", dialects.status.text())

    def test_the_picked_language_says_when_it_is_there(self):
        self.s.language = "fr"
        self.desk.chosen()
        self.assertTrue(self.pump(lambda: bool(self.told)))
        self.assertEqual(self.told, [(TEXTS["fr"]["language_restart"], False)])
        self.told.clear()
        self.pl.news(self.win, "it", "")
        self.assertEqual(self.told, [], "somebody else's language")
        store.remove("de", "fr")
        self.s.language = "de"
        self.pl.news(self.win, "de", "offline")
        self.assertTrue(self.told[0][1])


if __name__ == "__main__":
    unittest.main()
