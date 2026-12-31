"""Another font every now and then, in the window (v3.6.6): it never disturbs, and there is always a way back."""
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

from steam_idle import config as cfg, font_shuffle as fsh, font_store as fs  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class Base(unittest.TestCase):
    LANGUAGE = "en"

    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import font_dice, font_use, fonts_dialog, window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)       # Windows holds a font that Qt has open
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        data, cache = cfg.DATA_DIR, cfg.CACHE_DIR
        cfg.set_data_dir(self.root / "data")
        cfg.set_cache_dir(str(self.root / "cache"))
        self.addCleanup(cfg.set_data_dir, data)
        self.addCleanup(cfg.set_cache_dir, str(cache))
        self.addCleanup(mock.patch.stopall)
        self.use, self.module = font_use, font_dice
        now = lambda _w, work, done: done(work())  # noqa: E731
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (fonts_dialog, "in_background", now), (font_dice, "in_background", now)):
            mock.patch.object(where, name, value).start()
        self.s = Settings(language=self.LANGUAGE)
        font_use.apply(self.s, self.LANGUAGE)
        self.win = qw.MainWindow(self.s, Translator(self.LANGUAGE))
        self.win.live.post = self.win.live.ask = self.win.live.load = lambda *_a, **_k: None
        self.win.show()
        self.dice = self.win.font_dice
        self.addCleanup(self.win.deleteLater)
        self.addCleanup(self.app.processEvents)
        self.addCleanup(lambda: (font_use.shuffled(None), font_use.apply(Settings(language="en"), "en")))
        self.usual = self.first()

    def first(self):
        from qfluentwidgets import qconfig
        return qconfig.get(qconfig.fontFamilies)[0]

    def on(self, **values):
        for key, value in values.items():
            setattr(self.s, key, value)
        self.dice.begin()
        self.win.set_option("font_shuffle", True)
        self.dice.roll()
        self.assertTrue(self.dice.names)

    def due(self):
        self.dice.state["last"] = 1.0
        self.before = dict(self.dice.state["now"])

    def stayed(self):
        return self.dice.state["now"] == self.before


class DiceTest(Base):
    def test_off_means_nothing_happens(self):
        self.dice.begin()
        self.dice.tick()
        self.dice.roll()
        self.assertEqual((self.dice.names, self.first(), self.dice._timer.isActive()), ([], self.usual, False))
        self.assertFalse(fsh._file().exists())

    def test_another_font_and_ones_own_choice_stays_written(self):
        self.win.set_option("qt_font", "Lora")
        self.on()
        self.assertEqual(self.s.qt_font, "Lora")
        self.assertEqual(self.first(), self.use.find(self.dice.names[0], []))
        self.assertNotEqual(self.first(), "Lora")
        self.dice.home()
        self.assertEqual((self.first(), self.s.font_shuffle, self.use.drawn()), ("Lora", False, {}))

    def test_every_way_back(self):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        for way in ("note", "key", "tray", "switch"):
            with self.subTest(way=way):
                self.on()
                self.assertNotEqual(self.first(), self.usual)
                if way == "note":
                    self.dice.bar.buttons["fonts_shuffle_back"].click()
                elif way == "key":
                    self.win.activateWindow()
                    QTest.qWaitForWindowActive(self.win, 3000)
                    QTest.keyClick(self.win, Qt.Key.Key_F, Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier)
                elif way == "tray":
                    self.win.background.act("font_back")
                else:
                    self.win.set_option("font_shuffle", False)
                self.assertEqual((self.first(), self.s.font_shuffle), (self.usual, False))
                self.assertIsNone(self.dice.bar)

    def test_the_way_back_can_be_read(self):
        self.on()
        for button in self.dice.bar.buttons.values():
            self.assertEqual(button.font().families(), self.use.USUAL)
        self.dice.bar.buttons["fonts_shuffle_next"].click()
        self.assertEqual(self.dice.bar.buttons["fonts_shuffle_back"].font().families(), self.use.USUAL)

    def test_only_when_it_is_due(self):
        self.on()
        self.before = dict(self.dice.state["now"])
        self.dice.tick()
        self.assertTrue(self.stayed())
        self.due()
        self.dice.tick()
        self.assertFalse(self.stayed())

    def test_waits_for_whoever_is_typing(self):
        from PySide6.QtWidgets import QApplication, QLineEdit
        self.on()
        box = QLineEdit("abc", self.win)
        with mock.patch.object(QApplication, "focusWidget", return_value=box):
            self.due()
            self.dice.tick()
            self.assertTrue(self.stayed())
            self.assertLessEqual(self.dice._timer.interval(), 1000 * self.module.BUSY_S)
            self.dice._typed_at -= self.module.STILL_S + 1          # the text has not changed for a while
            box.setText("abcd")
            self.dice.tick()
            self.assertTrue(self.stayed())
            self.dice._typed_at -= self.module.STILL_S + 1
            self.dice.tick()
        self.assertFalse(self.stayed())
        self.assertEqual((box.text(), box.cursorPosition()), ("abcd", 4))

    def test_waits_while_the_window_is_away_scrolls_or_asks(self):
        from PySide6.QtWidgets import QApplication, QWidget
        self.on()
        self.due()
        for where, name, value in ((self.win, "isMinimized", True), (self.win, "isVisible", False), (self.win, "_scrolling", True),
                                   (QApplication, "activePopupWidget", self.win), (QApplication, "activeModalWidget", QWidget())):
            with self.subTest(name=name), mock.patch.object(where, name, lambda *_a, v=value: v):
                self.dice.tick()
                self.assertTrue(self.stayed())
        self.dice.tick()
        self.assertFalse(self.stayed())

    def test_letters_alone_are_not_enough_for_hindi(self):
        font = next(f for f in fs.catalogue() if f.family == "Poppins")
        self.assertTrue(self.use.has_letters(font, "नमस्ते abc"))
        with mock.patch.object(self.use, "_rules", return_value={b"latn"}):
            self.assertFalse(self.use.has_letters(font, "नमस्ते abc"))
            self.assertTrue(self.use.has_letters(font, "abc"))
        self.assertFalse(self.use.has_letters(font, "日本"))

    def test_nothing_fits_says_so_once_and_leaves_everything(self):
        with mock.patch.object(self.use, "has_letters", return_value=False):
            self.dice.begin()
            self.win.set_option("font_shuffle", True)
            self.dice.tick()
            self.assertEqual((self.first(), self.dice.names), (self.usual, []))
            bar = self.dice.bar
            self.assertIsNotNone(bar)
            self.dice.tick()
            self.assertIs(self.dice.bar, bar)

    def test_a_folder_that_cannot_be_read_says_nothing_about_the_fonts(self):
        """v3.7.0: it said that no font fits and gave up for an hour."""
        self.dice.begin()
        with mock.patch.object(self.module, "in_background", lambda _w, _work, done: done(OSError("away"))):
            self.win.set_option("font_shuffle", True)
            self.dice.tick()
        self.assertEqual((self.dice.bar, self.dice.busy, self.dice.names), (None, False, []))
        # A minute, not an hour. The second on top is for the rounding: (now + 60) - now can be 60.00000000000006.
        self.assertLess(self.dice._none_until - time.monotonic(), self.module.LOOK_S + 1)
        self.assertTrue(self.dice._timer.isActive())
        self.dice._none_until = 0.0
        self.dice.tick()
        self.assertTrue(self.dice.names)

    def test_a_deleted_font_makes_room_for_the_next(self):
        self.on()
        before = self.dice.names
        self.dice.gone(["Some Other Font"])
        self.assertEqual(self.dice.names, before)
        self.dice.gone(before)
        self.assertTrue(self.dice.names)
        self.assertNotEqual(self.dice.names, before)

    def test_a_broken_or_missing_font_is_passed_over(self):
        folder = self.root / "mine"
        folder.mkdir()
        (folder / "broken.ttf").write_bytes(b"nope" * 90)
        shutil.copy(fs.files_in(fs.shipped() / "Bangers")[0], folder / "gone.ttf")
        self.on(font_shuffle_from="pc", font_folders=[str(folder)])
        state = {"now": {fs.TEXT: "Gone With The Wind"}, "files": [str(folder / "never.ttf")]}
        self.use.shuffled(state)
        self.use.apply(self.s, "en")
        self.assertEqual(self.first(), self.usual)

    def test_quiet_when_asked_to_be(self):
        self.on(font_shuffle_tell=False)
        self.assertIsNone(self.dice.bar)

    def test_every_start(self):
        self.on()
        self.dice.state["last"] = time.time()
        before = self.dice.state["now"]
        self.s.font_shuffle_start = True
        self.dice.begin()
        self.dice.tick()
        self.assertNotEqual(self.dice.state["now"], before)
        before = self.dice.state["now"]
        self.dice.tick()                        # … but only once
        self.assertEqual(self.dice.state["now"], before)

    def test_qt_does_not_collect_them(self):
        self.on()
        for _ in range(12):
            self.dice.roll()
        self.assertLessEqual(len(self.use._drawn_before), 2)

    def test_the_star_of_the_note(self):
        self.on()
        names = self.dice.names
        self.dice.bar.buttons["fonts_star"].click()
        self.assertEqual(self.s.font_favourites, names)
        self.win.set_option("font_shuffle_from", "favourites")
        self.dice.roll()
        self.assertEqual(self.dice.names, names)

    def test_tray_offers_it_only_while_it_is_on(self):
        def there():
            return any(action == "font_back" for _text, action in self.win.background.menu_spec())
        self.assertFalse(there())
        self.on()
        self.assertTrue(there())

    def test_a_change_is_quick(self):
        self.on()
        start = time.perf_counter()
        for _ in range(5):
            self.dice.roll()
        self.assertLess((time.perf_counter() - start) / 5, 1.5)


class DialogTest(Base):
    def setUp(self):
        super().setUp()
        from steam_idle.qt_ui import fonts_dialog
        self.dlg = fonts_dialog.open_fonts(self.win)
        self.addCleanup(self.dlg.done, 0)
        self.app.processEvents()

    def pick(self, family):
        self.dlg.table.select(lambda f: f.family == family)
        self.app.processEvents()
        self.dlg.show_one()

    def test_own_test_text(self):
        self.dlg.sample.setText("Ich bin ein Testtext")
        self.dlg._sampled()
        self.dlg.in_list.setChecked(True)
        self.assertEqual((self.s.font_sample, self.s.font_sample_list, self.dlg.previews.sample), ("Ich bin ein Testtext", True, "Ich bin ein Testtext"))
        self.pick("Lora")
        self.assertEqual(self.dlg.look.text(), "Ich bin ein Testtext")
        self.dlg.pixels.setValue(40)
        self.assertEqual((self.s.font_sample_size, self.dlg.look.font().pixelSize()), (40, 40))
        self.dlg.sample.setText("")
        self.dlg._sampled()
        self.assertEqual(self.dlg.previews.sample, "")

    def test_ready_texts(self):
        for action in self.dlg.sample_menu().actions():
            action.trigger()
            self.assertGreater(len(self.dlg.sample.text()), 10)
        self.dlg.sample_menu().actions()[0].trigger()
        self.dlg._sampled()
        self.assertEqual(self.s.font_sample, "")            # the usual sentence follows the language

    def test_stars(self):
        self.pick("Lora")
        self.dlg.star()
        self.assertEqual(self.s.font_favourites, ["Lora"])
        self.dlg.source.setCurrentIndex(self.dlg.source.count() - 1)
        self.assertEqual([f.family for f in self.dlg.table.model.rows()], ["Lora"])
        self.pick("Lora")
        self.dlg.star()
        self.assertEqual((self.s.font_favourites, self.dlg.table.model.rows()), ([], []))

    def test_the_shuffle_from_here(self):
        self.dice.begin()
        self.assertFalse(self.dlg.next_btn.isEnabled())
        self.dlg.shuffle.setChecked(True)
        self.dlg.every.setValue(20)
        self.dlg.unit.setCurrentIndex(0)
        self.dlg.next_btn.click()
        self.assertEqual((self.s.font_shuffle, self.s.font_shuffle_every, self.s.font_shuffle_unit), (True, 20, "minutes"))
        self.assertIn(self.dice.names[0], self.dlg.now.text())
        self.assertAlmostEqual(self.dice.next_time() - time.time(), 1200, delta=20)
        self.dlg.back_btn.click()
        self.assertEqual((self.first(), self.dlg.shuffle.isChecked(), self.dlg.now.text()), (self.usual, False, ""))

    def test_the_page_of_the_settings(self):
        """At the end of the settings: the way to this window, and the buttons of the shuffle once it is on."""
        page = self.win.settings_page
        page.open("fonts")
        parts = page.pages["fonts"].parts()
        self.assertFalse(parts["font_dice"].shown())
        self.win.set_option("font_shuffle", True)
        page.sync()
        self.assertTrue(parts["font_dice"].shown())
        self.assertEqual(parts["font_dice"].back.font().families(), self.use.USUAL)
        parts["font_dice"].next.click()
        self.assertIn(self.dice.names[0], parts["font_dice"].now.text())
        parts["font_dice"].back.click()
        page.sync()
        self.assertFalse(self.s.font_shuffle)
        self.assertFalse(parts["font_dice"].shown())
        page.open("look")
        page.look._open_fonts()
        self.assertEqual(page.current, "fonts")

    def test_choosing_one_ends_the_shuffle(self):
        self.on()
        self.pick("Lora")
        self.dlg.use()
        self.assertEqual((self.first(), self.s.font_shuffle), ("Lora", False))

    def test_the_test_text_is_drawn_in_every_script(self):
        from PySide6.QtCore import QRect, Qt
        from PySide6.QtGui import QColor, QImage, QPainter
        previews = self.use.Previews()
        for family, text in (("Lora", "Hamburg"), ("Noto Sans Arabic", "مرحبا"), ("Noto Sans Devanagari", "नमस्ते")):
            font = next(f for f in fs.catalogue() if f.family == family)
            previews.sample, picture = text, QImage(300, 40, QImage.Format.Format_ARGB32)
            picture.fill(Qt.GlobalColor.white)
            painter = QPainter(picture)
            previews.paint(painter, QRect(0, 0, 300, 40), font, QColor("black"))
            painter.end()
            self.assertGreater(sum(picture.pixelColor(x, y).lightness() < 120 for x in range(300) for y in range(40)), 60, family)


del Base

if __name__ == "__main__":
    unittest.main()
