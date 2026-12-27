"""Qt interface preview (PySide6 + QFluentWidgets).

The row logic and the GPU check run everywhere. The window tests need PySide6
and are skipped without it (the normal test matrix does not install Qt; the
"Qt preview" workflow does, on Windows, where the overlay check matters).
"""
import importlib.util
import os
import re
import sys
import unittest
from unittest import mock
from pathlib import Path

from steam_idle.library import KIND_APP, KIND_GAME
from steam_idle.qt_ui import gpu_guard
from steam_idle.progress import Row
from steam_idle.qt_ui.rows import JOB_TEXTS, ROW_TEXTS, STATE_COLORS, demo_games, progress_text, state_text

QT_DIR = Path(__file__).resolve().parents[1] / "src" / "steam_idle" / "qt_ui"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


class RowsTest(unittest.TestCase):
    def test_every_state_has_a_text(self):
        from steam_idle import progress
        from steam_idle.i18n import TEXTS
        states = {v for k, v in vars(progress).items() if k.startswith("ROW_")}
        self.assertEqual(set(ROW_TEXTS), states)
        self.assertLessEqual(set(STATE_COLORS), states)
        for key in (*ROW_TEXTS.values(), *JOB_TEXTS.values()):
            self.assertIn(key, TEXTS["en"])
        self.assertEqual(state_text(Row(1, "a", KIND_GAME, "running", 0, 0, "saving"), str), "state_saving")
        self.assertEqual(state_text(Row(1, "a", KIND_GAME, "open", 0, 0), str), "row_open")

    def test_progress_texts(self):
        def text(state="open", ach=False, **kw):
            endless, loading = kw.pop("endless", ""), kw.pop("loading", False)
            return progress_text(Row(1, "a", KIND_GAME, state, 1.0, 0.1, **kw), achievements=ach, endless=endless,
                                 loading=loading)
        self.assertEqual(text(target=12.0), "1.0 / 12 h")
        self.assertEqual(text(target=2.5), "1.0 / 2.5 h")
        self.assertEqual(text(), "1.0 h")
        self.assertEqual(text("running", endless="∞"), "∞")
        self.assertEqual(text(ach=True, unlocked=5, total_achievements=10), "5 / 10")
        self.assertEqual(text(ach=True, unlocked=8, total_achievements=10, protected=2), "8 / 10  (🔒 2)")
        self.assertEqual(text(ach=True), "?")
        self.assertEqual(text(ach=True, loading=True), "…")
        self.assertEqual(text("no_achievements", ach=True), "–")

    def test_demo_games_are_marked_and_stable(self):
        a, b = demo_games(500), demo_games(500)
        self.assertEqual([g.name for g in a], [g.name for g in b])
        self.assertTrue(all(g.name.startswith("[Test]") and g.appid >= 9_000_000 for g in a))
        self.assertEqual(len({g.appid for g in a}), 500)


class DesignTest(unittest.TestCase):
    def _settings(self, **kw):
        from steam_idle.config import Settings
        s = Settings()
        for key, value in kw.items():
            setattr(s, key, value)
        return s

    def test_designs_are_complete(self):
        from steam_idle.qt_ui import designs
        self.assertEqual(len(designs.BY_KEY), len(designs.DESIGNS))
        for d in designs.DESIGNS:
            for color in (*d.glow, d.accent, *(c for c in d.bg if c)):
                self.assertEqual(designs.valid_color(color, "x"), color)
        self.assertEqual(designs.get(self._settings(qt_design="gone")).key, "fluent")
        # a design with fixed brightness wins, the others follow the light/dark option
        self.assertEqual(designs.mode(self._settings(qt_design="ice", qt_theme="dark")), "light")
        self.assertEqual(designs.mode(self._settings(qt_design="custom", qt_theme="dark")), "dark")
        self.assertEqual(designs.background(self._settings(qt_design="custom", qt_bg1="nonsense"))[0], "#1d2233")

    def test_every_choice_has_a_text(self):
        from steam_idle.i18n import TEXTS
        from steam_idle.qt_ui import designs
        for lang, texts in TEXTS.items():
            for attr, keys in (("qt_glow", designs.GLOW_TARGETS), ("qt_glow_style", designs.GLOW_STYLES),
                               ("qt_glow_colors", designs.GLOW_COLORS)):
                for key in keys:
                    self.assertTrue(texts.get(f"{attr}_{key}"), f"{lang}: {attr}_{key}")

    def test_glow_colours(self):
        from steam_idle.qt_ui import designs
        for kind in designs.GLOW_COLORS:
            colors = designs.glow_palette(self._settings(qt_glow_colors=kind, qt_glow_c1="broken"))
            self.assertGreaterEqual(len(colors), 2)
            self.assertEqual(designs.palette_at(colors, 0.0), designs.palette_at(colors, 1.0))   # no seam
        head = designs.glow_color("comet", colors, 0.5, 0.5, 0.3)
        self.assertEqual(head, (*colors[0], 1.0))
        self.assertEqual(designs.glow_color("comet", colors, 0.6, 0.5, 0.3)[3], 0.0)   # nothing in front of it
        self.assertGreater(designs.glow_color("comet", colors, 0.4, 0.5, 0.3)[3], 0.0)


class GpuGuardTest(unittest.TestCase):
    def test_classifies_libraries(self):
        mods = ["kernel32.dll", "D3D11.dll", "dxgi.dll", "opengl32.dll", "Qt6Widgets.dll"]
        self.assertEqual(gpu_guard.gpu_render_modules(mods), ["opengl32.dll"])
        self.assertEqual(gpu_guard.system_graphics_modules(mods), ["d3d11.dll", "dxgi.dll"])
        # Qt6Gui links d3d11/d3d12/dxgi and qwindows links d3d9 – loaded, but no device
        self.assertEqual(gpu_guard.gpu_render_modules(["d3d9.dll", "d3d11.dll", "d3d12.dll", "dxgi.dll"]), [])
        # a created device pulls in the driver (or WARP without a GPU)
        self.assertEqual(gpu_guard.gpu_render_modules(["d3d11.dll", "nvwgf2umx.dll"]), ["nvwgf2umx.dll"])
        self.assertEqual(gpu_guard.gpu_render_modules(["d3d11.dll", "d3d10warp.dll"]), ["d3d10warp.dll"])

    def test_loaded_modules_works_here(self):
        mods = gpu_guard.loaded_modules()
        self.assertIsInstance(mods, list)
        if sys.platform == "win32" or sys.platform.startswith("linux"):
            self.assertTrue(mods)

    def test_render_backend_reports_rhi_override(self):
        old = os.environ.pop("QT_WIDGETS_RHI", None)
        try:
            self.assertEqual(gpu_guard.qt_render_backend(), "raster")
            os.environ["QT_WIDGETS_RHI"] = "1"
            self.assertTrue(gpu_guard.qt_render_backend().startswith("rhi"))
        finally:
            os.environ.pop("QT_WIDGETS_RHI", None)
            if old is not None:
                os.environ["QT_WIDGETS_RHI"] = old

    @unittest.skipUnless(sys.platform == "win32", "Direct3D only on Windows")
    def test_detector_sees_a_real_direct3d_device(self):
        """Positive control: once a Direct3D 11 device exists (GPU driver, or WARP on
        machines without a GPU), the guard must notice – otherwise its 'no GPU' is worthless."""
        import subprocess
        code = (
            "import ctypes, sys\n"
            "sys.path.insert(0, 'src')\n"
            "from steam_idle.qt_ui import gpu_guard\n"
            "assert not gpu_guard.gpu_render_modules(), gpu_guard.gpu_render_modules()\n"
            "d3d = ctypes.WinDLL('d3d11')\n"
            "dev = ctypes.c_void_p(); ctx = ctypes.c_void_p(); lvl = ctypes.c_uint()\n"
            "for driver in (1, 5):  # HARDWARE, then WARP\n"
            "    hr = d3d.D3D11CreateDevice(None, driver, None, 0, None, 0, 7,\n"
            "        ctypes.byref(dev), ctypes.byref(lvl), ctypes.byref(ctx))\n"
            "    if hr == 0: break\n"
            "print('HR', hr, 'GPU', ','.join(gpu_guard.gpu_render_modules()))\n"
        )
        root = Path(__file__).resolve().parents[1]
        out = subprocess.run([sys.executable, "-c", code], cwd=root, capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("HR 0", out.stdout)
        self.assertNotRegex(out.stdout.strip(), r"GPU $", "device created but the guard saw no driver library")

    def test_no_gpu_rendering_code_in_the_qt_interface(self):
        """Qt Quick/QML, OpenGL or WebEngine would draw through the GPU and wake up
        MSI Afterburner/RivaTuner again. The preview must stay pure Qt Widgets."""
        banned = re.compile(r"QtQuick|QtQml|QQuick|QQml|QOpenGL|QtOpenGL|QtWebEngine|QRhiWidget|QtGraphs|QtCharts|Qt3D")
        for path in QT_DIR.glob("*.py"):
            code = "\n".join(line for line in path.read_text(encoding="utf-8").splitlines()
                             if not line.lstrip().startswith("#"))
            code = re.sub(r'"""[\s\S]*?"""', "", code)   # docstrings explain why, they do not import
            self.assertIsNone(banned.search(code), f"{path.name}: {banned.search(code)}")

    def test_package_imports_without_qt(self):
        """The build's self-check imports every module of steam_idle; qt_ui itself must not need Qt."""
        text = (QT_DIR / "__init__.py").read_text(encoding="utf-8")
        self.assertNotIn("import PySide6", text)
        self.assertNotIn("from PySide6", text)


@unittest.skipUnless(HAVE_QT, "PySide6 + PySide6-Fluent-Widgets not installed")
class QtWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        for var in ("QT_WIDGETS_RHI", "QT_WIDGETS_RHI_BACKEND"):
            os.environ.pop(var, None)
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def _window(self, demo_rows=20000):
        from steam_idle.config import Settings
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window as qw

        settings = Settings()
        settings.qt_demo_rows = demo_rows
        settings.language = "de"
        win = qw.MainWindow(settings, Translator("de"))
        win._save = lambda: None   # never touch the real config.json from a test
        engine = win.live.engine
        engine._shutdown = lambda: None              # no eta_stats.json either
        engine._load_library = lambda *_a, **_k: setattr(engine, "games", []) or engine._emit("library", [])
        return win

    def _wait(self, cond, ms=15000):
        from PySide6.QtCore import QElapsedTimer
        timer = QElapsedTimer()
        timer.start()
        while not cond() and timer.elapsed() < ms:
            self.app.processEvents()
        return cond()

    def test_new_numbers_keep_the_selected_game(self):
        from PySide6.QtCore import Qt
        from steam_idle.qt_ui.models import COL_APPID, LibraryModel
        model = LibraryModel(str)
        from PySide6.QtCore import QPersistentModelIndex
        rows = [Row(i, f"g{i}", KIND_GAME, "open", 1.0, 0.0) for i in (1, 2, 3)]
        model.set_rows(rows)
        resets, moved, changed = [], [], []
        model.modelReset.connect(lambda: resets.append(1))
        model.layoutChanged.connect(lambda *_a: moved.append(1))
        model.dataChanged.connect(lambda *_a: changed.append(1))
        mark = QPersistentModelIndex(model.index(2, COL_APPID))
        model.set_rows([Row(i, f"g{i}", KIND_GAME, "running", 2.0, 0.5) for i in (1, 2, 3)])
        self.assertEqual((resets, moved, changed), ([], [], [1]))
        model.set_rows([Row(i, f"g{i}", KIND_GAME, "running", 2.0, 0.5) for i in (3, 1, 2)])   # one climbs up
        self.assertEqual((resets, moved), ([], [1]))
        self.assertEqual((mark.row(), mark.data()), (0, "3"))
        model.sort(COL_APPID, Qt.SortOrder.DescendingOrder)
        self.assertEqual([r.appid for r in model.rows()], [3, 2, 1])

    def test_big_table_filters_and_sorts(self):
        from PySide6.QtCore import Qt
        from steam_idle.qt_ui.models import COL_NAME, COL_PROGRESS, NO_SORT
        win = self._window(20000)
        win.show()
        page = win.overview
        self.assertTrue(self._wait(lambda: page.model.rowCount() >= 20000), "rows did not load")
        page.search.setText("Castle Castle 1")
        page.apply_search()
        self.assertGreater(page.model.rowCount(), 0)
        self.assertLess(page.model.rowCount(), 20000)
        page.search.setText("")
        page.apply_search()
        page.kind_boxes[KIND_APP].setChecked(False)
        kinds = {r.kind for r in page.model.rows()}
        self.assertNotIn(KIND_APP, kinds)
        self.assertIn(KIND_GAME, kinds)
        page.kind_boxes[KIND_APP].setChecked(True)
        page.set_mode("achievements")
        self.assertTrue(self._wait(lambda: page.model.achievements and page.model.rowCount()), "achievements view did not arrive")
        self.assertEqual(page.model.rowCount(), 20000)
        page.set_tab("done")
        # the first list may still be the one worked out ahead, while the name search above was on
        self.assertTrue(self._wait(lambda: page.model.rowCount()), "no finished games")
        self.assertTrue(all(r.state == "done" for r in page.model.rows()))
        page.set_tab("all")
        # one search box per column, sorting by a click, back to the order of the run
        page.column_search.box(COL_PROGRESS).setText("5..10")
        page.apply_search()
        self.assertTrue(page.model.rows())
        self.assertTrue(all(5 <= r.unlocked <= 10 for r in page.model.rows()))
        page.column_search.box(COL_PROGRESS).setText("")
        page.apply_search()
        page.table.sortByColumn(COL_NAME, Qt.SortOrder.DescendingOrder)
        names = [r.name.casefold() for r in page.model.rows()]
        self.assertEqual(names, sorted(names, reverse=True))
        page.table.horizontalHeader().setSortIndicator(NO_SORT, Qt.SortOrder.AscendingOrder)
        self.assertEqual(page.model.rows(), page.model.all_rows())
        # scrolling to the end only asks for the visible rows – must be instant
        page.table.scrollToBottom()
        self.app.processEvents()
        win._leaving = True     # no questions
        win.close()

    def test_options_apply(self):
        win = self._window(0)
        win.set_option("qt_list_zoom", 100)
        win.set_option("qt_row_height", 44)
        self.assertEqual(win.overview.table.verticalHeader().defaultSectionSize(), 44)
        win.set_option("qt_alt_rows", False)
        self.assertFalse(win.overview.table.alternatingRowColors())
        win.set_option("qt_theme", "light")
        win.set_option("qt_accent", "#ff8800")
        win.set_option("qt_font_scale", 120)
        win._leaving = True     # no questions
        win.close()

    def test_designs_apply(self):
        from steam_idle.qt_ui import designs
        from steam_idle.qt_ui.window import isDarkTheme
        win = self._window(0)
        win.show()
        for d in designs.DESIGNS:
            win.look._design_chosen(d.key)
            self.app.processEvents()
            if d.mode:
                self.assertEqual(isDarkTheme(), d.mode == "dark", d.key)
            if d.key != "custom":
                self.assertEqual(win.settings.qt_accent, d.accent)
        win.set_option("qt_bg1", "#ff0000")
        win.set_option("qt_bg2", "#ff0000")
        win.set_option("qt_glow", "off")
        self.app.processEvents()
        color = win.grab().toImage().pixelColor(3, 3)
        self.assertEqual((color.red(), color.green(), color.blue()), (255, 0, 0))
        win._leaving = True     # no questions
        win.close()

    def test_log_page(self):
        from steam_idle.debug_log import LOG_ALL, LOG_OFF, get_logger
        logger = get_logger()
        old = logger.level
        logger.set_level(LOG_ALL)
        try:
            win = self._window(0)
            page = win.log
            page.clear_view()
            logger.info("app", "Hello log")
            logger.warn("net", "careful")
            logger.debug("net", "tiny detail")
            text = page.box.toPlainText()
            self.assertIn("Hello log", text)
            self.assertIn("[WARN/net] careful", text)
            self.assertNotIn("tiny detail", text)
            page.show_debug.setChecked(True)
            self.assertIn("tiny detail", page.box.toPlainText())
            page.search.setText("CAREFUL")
            page.render_lines()
            self.assertEqual(len(page.box.toPlainText().splitlines()), 1)
            page.search.setText("")
            page.render_lines()
            # lines of the engine: only needed when the file log is off, otherwise they would show up twice
            page.ui_line("from the engine")
            self.assertNotIn("from the engine", page.box.toPlainText())
            logger.set_level(LOG_OFF)
            page.ui_line("from the engine")
            self.assertIn("from the engine", page.box.toPlainText())
            page.split_on.setChecked(False)
            self.assertEqual(win.settings.log_rotate_mb, 0)
            self.assertFalse(page.keep.isEnabled())
            win._leaving = True     # no questions
            win.close()
        finally:
            logger.set_level(old)

    def test_stats_page(self):
        win = self._window(800)
        win.show()
        self.assertTrue(self._wait(lambda: win.overview.model.rowCount() >= 800))
        win.switchTo(win.stats)
        self.assertTrue(self._wait(lambda: win.stats.last is not None))
        self.assertEqual(win.stats.cards["st_games"].value.text(), "800")
        self.assertGreater(win.stats.top_model.rowCount(), 0)
        self.assertEqual(sum(n for _k, n in win.stats.chart.buckets), 800)
        win.stats._show_values("closest")
        win.stats.grab()
        win._leaving = True     # no questions
        win.close()

    def test_running_light_only_repaints_its_frame(self):
        from PySide6.QtCore import QPoint
        win = self._window(3000)
        win.resize(1180, 780)
        win.show()
        page, glow = win.overview, win.glow
        self.assertTrue(self._wait(lambda: page.model.rowCount() >= 3000))
        for where, frames in (("window", 1), ("cards", 4), ("table", 1), ("all", 6)):
            win.set_option("qt_glow", where)
            self.assertTrue(glow.running)
            self.assertEqual(len(glow._targets), frames)
            area = sum(r.width() * r.height() for r in glow.mask())
            self.assertLess(area, 0.35 * win.width() * win.height(), where)
            self.assertFalse(glow.mask().contains(page.table.mapTo(win, QPoint(400, 200))))
        for style in ("loop", "comet", "pulse", "static"):
            win.set_option("qt_glow_style", style)
            glow.grab()
        win.set_option("qt_glow_style", "loop")
        win.set_option("qt_glow_only_active", False)   # a test window is not always in front
        # stands still while the list scrolls, goes on afterwards
        engine = page.table.scrollDelagate.verticalSmoothScroll.fixedStepScrollEngine
        engine.moving = True
        before = glow.phase
        glow.tick()
        self.assertEqual(glow.phase, before)
        engine.moving = False
        self.assertTrue(self._wait(lambda: glow.phase != before, 2000))
        win.set_option("qt_glow", "off")
        self.assertFalse(glow.running)
        self.assertFalse(glow.isVisible())
        win._leaving = True     # no questions
        win.close()

    def test_scroll_glide_is_short_and_ends(self):
        """Tobias: the list 'dragged behind' the wheel. One notch must finish within the
        configured glide and move exactly one notch, also at 144 Hz."""
        from PySide6.QtCore import QElapsedTimer, QPoint, QPointF, Qt
        from PySide6.QtGui import QWheelEvent
        from qfluentwidgets.common.smooth_scroll import SmoothMode
        from steam_idle.qt_ui import scrolling

        win = self._window(3000)
        win.resize(1000, 700)
        win.show()
        page = win.overview
        self.assertTrue(self._wait(lambda: page.model.rowCount() >= 3000))
        win.set_option("qt_scroll_fps", 144)
        vs = page.table.scrollDelagate.verticalSmoothScroll
        engine = vs.fixedStepScrollEngine
        self.assertIsInstance(engine, scrolling.GlideEngine)
        self.assertEqual((engine.fps, engine.duration, engine.acceleration), (144, 120, False))
        self.assertEqual(vs.smoothMode, SmoothMode.COSINE)
        bar = page.table.verticalScrollBar()
        bar.setValue(0)
        self.app.processEvents()
        pos = QPointF(200, 200)
        ev = QWheelEvent(pos, page.table.viewport().mapToGlobal(pos), QPoint(0, 0), QPoint(0, -120),
                         Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase,
                         False)
        row = page.table.verticalHeader().defaultSectionSize()
        took = []
        while len(took) < 3 and min(took, default=600) >= 600:     # a busy test machine may pause once: a slow glide is slow each time
            bar.setValue(0)
            timer = QElapsedTimer()
            timer.start()
            vs.wheelEvent(ev)
            self.assertGreater(bar.value(), 0)          # the first step comes at once
            self.assertTrue(self._wait(lambda: not engine.moving, 2000), "glide never finished")
            took.append(timer.elapsed())
            self.assertEqual(bar.value(), 3 * row)      # default: stop on whole rows (Tk feel), 3 rows per notch
        self.assertLess(min(took), 600)
        # two quick notches in a row still end exactly on a row
        vs.wheelEvent(ev)
        vs.wheelEvent(ev)
        self.assertTrue(self._wait(lambda: not engine.moving, 2000))
        self.assertEqual(bar.value(), 9 * row)
        # pixel mode: free position again
        win.set_option("qt_scroll_snap", "pixel")
        self.assertEqual(engine.snap_px, 0)
        # no glide + rows: Qt scrolls per item, exactly like the Tk table
        win.set_option("qt_scroll_snap", "row")
        win.set_option("qt_scroll_ms", 0)
        self.assertEqual(vs.smoothMode, SmoothMode.NO_SMOOTH)
        from PySide6.QtWidgets import QAbstractItemView
        self.assertEqual(page.table.verticalScrollMode(), QAbstractItemView.ScrollMode.ScrollPerItem)
        win._leaving = True     # no questions
        win.close()

    def test_panel_folds_in_a_narrow_window(self):
        """v1.7.0: a page too narrow for list and panel shows the list; the saved choice stays as it is."""
        from steam_idle.qt_ui import side_panel
        patcher = mock.patch.object(side_panel, "NARROW", 900)   # Windows makes no window wider than the screen
        patcher.start()
        self.addCleanup(patcher.stop)
        win = self._window(0)
        win.resize(1400, 800)
        win.show()
        page = win.free
        win.switchTo(page)
        page.filter_btn.setChecked(True)
        self._wait(lambda: page.panel.isVisible())
        win.resize(920, 640)
        self._wait(lambda: not page.panel.isVisible())
        self.assertFalse(page.filter_btn.isChecked())
        self.assertTrue(win.settings.qt_free_panel)
        page.filter_btn.click()             # wanted all the same
        self.assertTrue(page.panel.isVisible())
        page.filter_btn.click()
        win.resize(1400, 800)
        self.app.processEvents()
        win._leaving = True     # no questions
        win.close()

    def test_names_stay_readable_in_a_narrow_window(self):
        """v1.7.0: with all columns on, the name was squeezed to three letters; hidden buttons left gaps."""
        from steam_idle.qt_ui.models import COL_BEAT, COL_NAME, COL_OWNER, COL_PROGRESS, COL_STATE
        win = self._window(0)
        win.resize(900, 620)
        win.show()
        page = win.overview
        header = page.table.horizontalHeader()
        for col in (COL_BEAT, COL_OWNER):
            page.table.setColumnHidden(col, False)
        page.table.setColumnWidth(COL_PROGRESS, 230)
        self.app.processEvents()
        self.assertGreaterEqual(header.sectionSize(COL_NAME), 180)
        for col in (COL_BEAT, COL_OWNER):
            page.table.setColumnHidden(col, True)
        page.table.setColumnWidth(COL_PROGRESS, 60)
        page.table.setColumnWidth(COL_STATE, 90)
        self.app.processEvents()
        self.assertGreater(header.sectionSize(COL_NAME), 180)       # takes the rest again
        self.assertEqual(header.length(), page.table.viewport().width())
        win._leaving = True     # no questions
        win.close()

    def test_no_gpu_rendering_library_loaded(self):
        """MSI Afterburner/RivaTuner only appear for Direct3D/OpenGL/Vulkan rendering."""
        win = self._window(2000)
        win.show()
        self._wait(lambda: win.overview.model.rowCount() >= 2000)
        win.overview.table.scrollToBottom()
        self.app.processEvents()
        if sys.platform == "win32":
            self.assertEqual(gpu_guard.gpu_render_modules(), [],
                             "GPU rendering library loaded: " + ", ".join(gpu_guard.gpu_render_modules()))
        self.assertEqual(gpu_guard.qt_render_backend(), "raster")
        win._leaving = True     # no questions
        win.close()


if __name__ == "__main__":
    unittest.main()
