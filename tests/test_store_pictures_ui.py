"""Both windows of the store picture archive (v4.1.7): settings block, question before the start, lists. No network."""
import gc
import importlib.util
import os
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, store_pictures as sp
from steam_idle.catalog import CatalogApp
from steam_idle.config import Settings
from steam_idle.engine_pictures import estimate_text, state_text
from steam_idle.i18n import TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ASK = sp.Estimate(count=1000, have=0, average=42_000, sample=40, seconds=120, free=900 * sp.GB)


class WordsTest(unittest.TestCase):
    def test_every_state_and_question_in_every_language(self):
        states = [sp.OFF, sp.PAUSED, sp.RUNNING, sp.PLANNING, sp.DONE, sp.W_CATALOG_OFF, sp.W_CATALOG, sp.W_BUSY,
                  sp.W_HOURS, sp.W_PLAYING, sp.W_STEAM, sp.W_OFFLINE, sp.W_DISK, sp.W_CAP, sp.W_OTHER, sp.W_MOVING,
                  sp.W_ERROR]
        for lang in TEXTS:
            t = Translator(lang)
            for state in states:
                text = state_text(t, sp.Status(state=state, done=5, total=10, rate=2.0, detail="why"))
                self.assertTrue(text and "spic_" not in text and "{" not in text, f"{lang} {state}: {text}")
            for estimate in (ASK, sp.Estimate(error=sp.W_CATALOG_OFF), sp.Estimate(error=sp.W_STEAM, detail="HTTP 429"),
                             sp.Estimate(error=sp.W_CATALOG), sp.Estimate()):
                text, _ = estimate_text(t, estimate, Settings())
                self.assertTrue("spic_" not in text and "{" not in text, f"{lang}: {text}")

    def test_what_is_asked(self):
        t, s = Translator("en"), Settings()
        text, question = estimate_text(t, ASK, s)
        self.assertTrue(question and "1,000" in text and "40" in text)
        tight, _ = estimate_text(t, sp.Estimate(count=1000, average=42_000, sample=40, seconds=120, free=2 * sp.GB), s)
        self.assertTrue(tight.startswith(t("spic_tight", free=5)))
        self.assertTrue(estimate_text(t, sp.Estimate(error=sp.W_CATALOG_OFF), s)[1])
        text, question = estimate_text(t, sp.Estimate(error=sp.W_OFFLINE, detail="HTTP 500"), s)
        self.assertTrue(not question and "HTTP 500" in text, text)      # the real reason, no "next try at"
        self.assertIn("(gaierror)", state_text(t, sp.Status(state=sp.W_OFFLINE, detail="gaierror")))
        self.assertEqual(estimate_text(t, sp.Estimate(have=5), s), (t("spic_nothing"), False))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import part_store_pictures as psp, window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name).resolve()
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda s: None),
                  mock.patch.object(cfg, "save_settings", lambda s: None),
                  mock.patch.object(cfg, "CACHE_DIR", self.dir)):
            p.start()
            self.addCleanup(p.stop)
        self.psp, self.s = psp, Settings(language="en")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.archive = self.win.live.engine.store_pictures
        self.win.pictures._opener = mock.Mock(side_effect=OSError("no net in tests"))
        self.win.resize(1300, 850)
        self.win.show()

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.archive.close()
        self.pump(0.05)

    def pump(self, seconds, until=None):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not (until and until()):
            self.app.processEvents()
            time.sleep(0.005)

    def part(self):
        self.win.switchTo(self.win.settings_page)
        self.win.settings_page.open("cache")
        self.pump(0.1)
        return self.win.settings_page.pages["cache"].parts()["store_pictures"]

    def shown(self, part):
        return [n for n in ("start", "pause", "go_on", "off", "remove") if not getattr(part, n).isHidden()]

    def test_start_asks_first_then_pause_and_off(self):
        part, t = self.part(), self.win.t
        self.assertEqual(self.shown(part), ["start"])
        with mock.patch.object(self.archive, "estimate", return_value=ASK), \
                mock.patch.object(self.psp, "ask", return_value=False) as ask:
            part.start.click()
            self.assertEqual(part.state.text(), t("spic_measuring"))
            self.pump(3, lambda: ask.called)
            self.assertIn("1,000", ask.call_args.args[1])
            self.assertFalse(self.s.spic_on, "a no is a no")
            ask.return_value = True
            part.start.click()
            self.pump(3, lambda: self.s.spic_on)
        self.assertTrue(self.s.spic_on)
        self.assertEqual(self.shown(part), ["pause", "off"])
        part.pause.click()
        self.assertTrue(self.s.spic_paused)
        self.assertEqual(self.shown(part), ["go_on", "off"])
        part.go_on.click()
        part.off.click()
        self.assertEqual((self.s.spic_on, self.s.spic_paused), (False, False))

    def test_without_the_catalog_it_asks_for_it(self):
        part = self.part()
        jobs = self.win.live.engine.events
        with mock.patch.object(self.psp, "ask", return_value=True) as ask, mock.patch.object(self.psp, "tell") as tell:
            part.start.click()

            def turn():
                while not jobs.empty():
                    jobs.get()()
                return tell.called
            self.pump(3, turn)
            self.assertEqual(ask.call_args.args[1], self.win.t("spic_need_catalog"))
            self.assertEqual(tell.call_args.args[1], self.win.t("catalog_need_key"))
        self.assertFalse(self.s.spic_on)

    def test_delete_asks_and_empties_the_file(self):
        put(self.archive.archive, {7: b"x" * 500})
        self.archive.count()
        part = self.part()
        self.pump(2, lambda: "remove" in self.shown(part))
        with mock.patch.object(self.psp, "ask", return_value=False) as ask:
            part.remove.click()
            self.assertTrue(self.archive.has(7))
            ask.return_value = True
            part.remove.click()
            self.pump(3, lambda: self.archive.status.files == 0)
        self.assertFalse(self.archive.has(7))

    def test_folder(self):
        part = self.part()
        self.s.spic_folder = str(self.dir / "big")          # v4.2.6: chosen in the overview of all folders
        part.sync()
        self.assertEqual(part.path.text(), str(self.dir / "big"))

    def test_lists_show_the_archive_without_the_net(self):
        from PySide6.QtCore import QBuffer
        from PySide6.QtGui import QColor, QImage
        image = QImage(460, 215, QImage.Format.Format_RGB32)
        image.fill(QColor("#ff0000"))
        buffer = QBuffer()
        buffer.open(QBuffer.OpenModeFlag.WriteOnly)
        image.save(buffer, "PNG")
        put(self.archive.archive, {4711: bytes(buffer.data().data())})
        pictures = self.win.pictures
        pictures.want([4711])
        self.pump(3, lambda: pictures.get(4711) is not None)
        self.assertIsNotNone(pictures.get(4711))
        pictures._opener.assert_not_called()


def put(archive, pictures):
    archive.put([(appid, blob, "v1", 1) for appid, blob in pictures.items()], (), (), 1)


class ClassicTest(unittest.TestCase):
    def test_form_and_orders(self):
        try:
            import tkinter as tk
            from tkinter import ttk
            root = tk.Tk()
        except Exception as exc:  # noqa: BLE001 - no Tk or no screen
            self.skipTest(str(exc))
        self.addCleanup(gc.collect)          # see tests/test_qt_family.py
        self.addCleanup(root.destroy)
        import queue
        from steam_idle import store_pictures_ui as ui
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        folder = mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name).resolve())
        folder.start()
        self.addCleanup(folder.stop)

        class Window(ui.StorePicturesMixin):
            _stop_holds = staticmethod(lambda _part: False)

            def __init__(self) -> None:
                self.root, self.t, self.settings = root, Translator("en"), Settings()
                self.vars, self._settings_groups, self.games = {}, {}, None
                self.events, self.lines, self.saves = queue.Queue(), [], 0
                self._append = self.log = self.lines.append
                self._catalog = types.SimpleNamespace(apps={1: CatalogApp(name="a", kind=0, coming_soon=False)})
                self.pipeline_active, self.card_farmer = False, None
                self.slot_pool = types.SimpleNamespace(active_appids=set)
                self._spic_init()
                self.store_pictures.tick = lambda: None       # nothing is loaded here
                self._build_store_pictures_group(ttk.Frame(root))

            def _idle_runners(self) -> list:
                return []

            def _load_catalog_async(self) -> None:
                pass

            def _save_settings(self, _s=None) -> None:
                self.saves += 1

            def _refresh_cache_overview(self) -> None:
                self.table_read = True

            def turn(self, until) -> None:
                end = time.monotonic() + 5
                while time.monotonic() < end and not until():
                    try:
                        self.events.get(timeout=0.02)[1]()
                    except queue.Empty:
                        pass

        w = Window()
        self.addCleanup(w._spic_close)
        s = w.settings
        w._spic_apply()
        self.assertEqual(s, Settings(), "only looking must not change anything")
        w.vars["spic_size"].set(w.t("spic_size_large"))
        w.vars["spic_min_reviews"].set("nonsense")
        w.vars["spic_parallel"].set("99")
        w.vars["spic_demos"].set(not sp.DEFAULTS["spic_demos"])
        w._spic_apply()
        self.assertEqual((s.spic_size, s.spic_min_reviews, s.spic_parallel, s.spic_demos),
                         ("large", 0, 16, not sp.DEFAULTS["spic_demos"]))
        with mock.patch.object(w.store_pictures, "estimate", return_value=ASK), \
                mock.patch.object(ui.messagebox, "askyesno", return_value=False) as ask:
            w._spic_measure()
            w.turn(lambda: ask.called)
            self.assertIn("1,000", ask.call_args.args[1])
            self.assertFalse(s.spic_on)
            ask.return_value = True
            w._spic_measure()
            w.turn(lambda: s.spic_on)
        self.assertTrue(s.spic_on)
        w._spic_buttons["pause"].invoke()
        self.assertTrue(s.spic_paused)
        self.assertTrue(w._spic_buttons["pause"].instate(["disabled"]))
        put(w.store_pictures.archive, {7: b"x" * 500})
        w.store_pictures.count()
        w._spic_show()
        with mock.patch.object(ui.messagebox, "askyesno", return_value=True):
            w._spic_buttons["delete"].invoke()
            w.turn(lambda: bool(w.lines))
        self.assertEqual(w.lines, [w.t("spic_deleted")])
        self.assertTrue(w.table_read, "the pictures are a row of the cache table")
        self.assertFalse(s.spic_on or w.store_pictures.has(7))


if __name__ == "__main__":
    unittest.main()
