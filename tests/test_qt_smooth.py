"""Scrolling, tab changes and prepared rows of the Qt window (v1.7.2). No network."""
import importlib.util
import io
import os
import re
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from qt_box import on_a_box
from steam_idle import config as cfg, i18n
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.library import KIND_GAME
from steam_idle.progress import ACH_TABS, Row, achievement_tab_of
from steam_idle.safe_store import inside

i18n_qt_smooth = i18n.area("qt_smooth")

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
QT_DIR = Path(__file__).resolve().parents[1] / "src" / "steam_idle" / "qt_ui"


class SourceTest(unittest.TestCase):
    def test_no_tab_takes_the_click_as_its_name(self):
        """QFluentWidgets calls a tab's function with ``True``: with a default argument that became the tab."""
        for file in QT_DIR.glob("*.py"):
            for found in re.findall(r"\.addItem\([^\n]*lambda\s+\w+\s*=", file.read_text(encoding="utf-8")):
                self.fail(f"{file.name}: {found} – use common.add_tabs")

    def test_texts_in_every_language(self):
        for lang, texts in i18n_qt_smooth.TEXTS.items():
            self.assertEqual(set(texts), set(i18n_qt_smooth.TEXTS["en"]))
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(TEXTS[lang][key], text)

    def test_nonsense_in_the_file_becomes_the_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "config.json"
            for raw, wanted in (('"lots"', 256), ("5", 16), ("99999", 8192), ("128", 128)):
                file.write_text('{"qt_pic_memory_mb": %s}' % raw, encoding="utf-8")
                self.assertEqual(cfg.load_settings(file).qt_pic_memory_mb, wanted)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def pump(self, seconds, until=None):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not (until and until()):
            self.app.processEvents()
            time.sleep(0.002)


class GlideTest(QtCase):
    ROW = 30

    def setUp(self):
        from PySide6.QtWidgets import QScrollArea, QWidget
        from steam_idle.qt_ui import scrolling
        self.area, inside = QScrollArea(), QWidget()
        inside.resize(100, 30_000)
        self.area.setWidget(inside)
        self.area.resize(300, 600)
        self.area.show()
        self.addCleanup(self.area.deleteLater)
        self.now = 0.0
        self.engine = scrolling.GlideEngine(self.area, clock=lambda: self.now)
        self.bar = self.area.verticalScrollBar()
        self.set()

    def set(self, **kw):
        self.engine.configure(**{"enabled": True, "duration_ms": 120, "fps": 60, "acceleration": False,
                                 "snap_px": self.ROW, "rows_per_notch": 3, **kw})
        self.engine._timer.timeout.disconnect()          # the test plays the clock
        self.engine._timer.timeout.connect(lambda: None)

    def wheel(self, turn):
        from PySide6.QtCore import QPoint
        self.engine.handle(mock.Mock(angleDelta=lambda: QPoint(0, turn)))

    def frames(self, ms, step=16):
        for _ in range(int(ms / step)):
            self.now += step / 1000
            self.engine._frame()

    def test_a_notch_starts_at_once_and_ends_in_time(self):
        for style in ("direct", "soft"):
            self.set(style=style)
            self.bar.setValue(0)
            self.wheel(-120)
            self.assertTrue(self.engine.moving)
            self.assertGreater(self.bar.value(), 0)
            self.frames(200)
            self.assertFalse(self.engine.moving)
            self.assertEqual(self.bar.value(), 3 * self.ROW)

    def test_late_frames_do_not_make_it_longer(self):
        self.wheel(-120)
        self.frames(100, step=50)                        # the window was busy: only two frames
        self.assertGreater(self.bar.value(), 0.9 * 3 * self.ROW)

    def test_never_runs_past_the_target_or_back(self):
        for style in ("direct", "soft"):
            self.set(style=style)
            self.bar.setValue(0)
            self.wheel(-120)
            seen = [self.bar.value()]
            for _ in range(40):
                self.frames(8, step=8)
                seen.append(self.bar.value())
            self.assertEqual(seen, sorted(seen))
            self.assertEqual(seen[-1], 3 * self.ROW)

    def test_more_notches_move_the_target_of_the_same_glide(self):
        for _ in range(4):
            self.wheel(-120)
            self.frames(32)
        self.wheel(120)                                  # and one back
        self.frames(300)
        self.assertEqual(self.bar.value(), 9 * self.ROW)

    def test_acceleration_is_an_option(self):
        self.set(acceleration=True)
        for _ in range(10):
            self.wheel(-120)
        self.frames(400)
        self.assertGreater(self.bar.value(), 30 * self.ROW)
        self.assertEqual(self.bar.value() % self.ROW, 0)

    def test_fine_steps_follow_the_finger_and_then_snap(self):
        for _ in range(7):
            self.wheel(-10)
            self.frames(16)
        self.assertGreater(self.bar.value(), 0)
        self.frames(200)
        self.assertTrue(self.engine._settle.isActive())
        self.engine._settle.stop()
        self.engine._to_row()
        self.frames(200)
        self.assertEqual(self.bar.value(), 2 * self.ROW)
        self.set(snap_px=0)                              # pixel by pixel: nothing snaps
        self.wheel(-10)
        self.assertFalse(self.engine._settle.isActive())

    def test_fine_steps_without_a_glide_are_not_lost(self):
        self.set(enabled=False)
        for _ in range(120):
            self.wheel(-1)
        self.assertEqual(self.bar.value(), 3 * self.ROW)

    def test_the_scroll_bar_wins_over_the_glide(self):
        ended = []
        self.engine.stopped.connect(lambda: ended.append(1))
        self.wheel(-120)
        self.bar.setValue(5000)
        self.frames(100)
        self.assertEqual((self.bar.value(), self.engine.moving, ended), (5000, False, [1]))

    def test_ends_of_the_list(self):
        self.wheel(120)
        self.assertFalse(self.engine.moving)
        self.bar.setValue(self.bar.maximum() - 10)
        self.wheel(-120)
        self.frames(200)
        self.assertEqual((self.bar.value(), self.engine.moving), (self.bar.maximum(), False))


class WindowTest(QtCase):
    STATES = ("open", "done", "excluded", "waiting", "running", "no_achievements")

    def setUp(self):
        from steam_idle.qt_ui import window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda s: None),
                  mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name))):
            p.start()
            self.addCleanup(p.stop)
        self.asked = []
        self.win = qw.MainWindow(Settings(language="en"), Translator("en"))
        self.win.pictures._opener = self.net
        self.page = self.win.overview
        self.win.resize(1300, 850)
        self.win.show()
        self.rows = [Row(100 + i, f"Game {i:03}", KIND_GAME, self.STATES[i % 6], 1.0, 0.1) for i in range(300)]
        self.pump(0.05)

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.pump(0.05)

    def net(self, req, timeout=None):
        self.asked.append(req.full_url)
        raise urllib.error.HTTPError(req.full_url, 404, "no", {}, io.BytesIO())

    def click(self, item):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        QTest.mouseClick(item, Qt.MouseButton.LeftButton)

    def test_every_achievement_filter_shows_its_games_at_once(self):
        page = self.page
        self.click(self.win.mode_items["achievements"].itemWidget)
        self.assertEqual(page.mode, "achievements")
        self.pump(0.1)
        page.model.set_rows(self.rows, achievements=True)
        for tab in (*ACH_TABS, *reversed(ACH_TABS)):
            page.table.verticalScrollBar().setValue(400)
            self.click(page.tabs.items[tab])
            wanted = {r.appid for r in self.rows if tab == "all" or achievement_tab_of(r.state) == tab}
            self.assertEqual({r.appid for r in page.model.rows()}, wanted, tab)     # without waiting for anything
            self.assertEqual(page.table.verticalScrollBar().value(), 0)
        self.assertTrue(any(achievement_tab_of(r.state) == "open" for r in self.rows))

    def test_filters_of_the_free_page(self):
        from steam_idle.qt_ui.free_page import STATUS_TABS
        page = self.win.free
        self.win.switchTo(page)
        self.pump(0.4)
        seen = []
        for tab in reversed(STATUS_TABS):
            self.click(page.tabs.items[tab])
            seen.append(page.tab)
        self.assertEqual(seen, list(reversed(STATUS_TABS)))

    def test_direct_and_prepared_rows_look_alike(self):
        page, table = self.page, self.page.table
        page.model.set_rows(self.rows)
        self.pump(0.3)
        for step in (0, 7, 31, 200, 900, 3, 5000):
            table.verticalScrollBar().setValue(step)
            table.row_cache = True
            quick = self.picture()
            table.row_cache = False
            self.assert_alike(quick, self.picture(), step)
        table.row_cache = True

    def picture(self):
        """The rows as they are in the window, with the page behind them."""
        from PySide6.QtCore import QPoint, QRect
        view = self.page.table.viewport()
        return self.win.grab(QRect(view.mapTo(self.win, QPoint(0, 0)), view.size())).toImage()

    def assert_alike(self, a, b, where):
        self.assertEqual(a.size(), b.size())
        off = 0
        for x in range(0, a.width(), 5):
            for y in range(0, a.height(), 3):
                p, q = a.pixelColor(x, y), b.pixelColor(x, y)
                off += max(abs(p.red() - q.red()), abs(p.green() - q.green()), abs(p.blue() - q.blue())) > 40
        self.assertLess(off, 0.01 * (a.width() // 5) * (a.height() // 3), where)

    def test_prepared_rows_are_drawn_again_when_something_changes(self):
        from PySide6.QtCore import QPoint, Qt
        from PySide6.QtTest import QTest
        page, table = self.page, self.page.table
        page.model.set_rows(self.rows)
        self.pump(0.3)
        look = lambda: table.viewport().grab().toImage()   # noqa: E731

        def in_view():
            rows = set(range(table.rowAt(0), table.rowAt(table.viewport().height() - 1) + 1))
            self.assertGreater(len(rows), 2)
            return rows

        drawn = []
        real = type(table)._draw
        with mock.patch.object(type(table), "_draw", lambda s, p, m, row, *a: (drawn.append(row), real(s, p, m, row, *a))):
            before = look()
            drawn.clear()
            look()
            self.assertEqual(drawn, [])                    # nothing changed: only copied
            table.selectRow(2)
            marked = look()
            self.assertIn(2, drawn)
            self.assertLess(len(set(drawn)), 4)
            self.assertNotEqual(marked, before)
            drawn.clear()
            page.model.set_rows([Row(100, "Another name", KIND_GAME, "done", 9.0, 0.1), *self.rows[1:]])
            self.assertNotEqual(look(), marked)
            drawn.clear()
            self.win.set_option("qt_row_height", 44)
            look()
            self.assertLessEqual(in_view(), set(drawn))    # every row in view, however many fit
            drawn.clear()
            self.win.set_option("qt_theme", "dark" if self.win.settings.qt_theme != "dark" else "light")
            self.pump(0.4)
            look()
            self.assertLessEqual(in_view(), set(drawn))    # every row in view, however many fit
            # Windows 11 has the see-through Mica window, everywhere else the page is one solid colour
            self.assertEqual(table.ground().alpha(), 0 if self.win.isMicaEffectEnabled() else 255)
            drawn.clear()
            QTest.mouseMove(table.viewport(), QPoint(300, 100))
            self.win.set_option("qt_row_cache", False)
            look()
            self.assertEqual(drawn, [])
        self.assertFalse(table.row_cache)
        self.assertEqual(table.scrollDelagate.verticalSmoothScroll.orient, Qt.Orientation.Vertical)

    def test_other_view_is_there_before_the_engine_answers(self):
        """The engine can be busy for seconds; the list known last is shown right away."""
        from steam_idle.qt_ui.live import Snapshot
        import dataclasses
        page = self.page
        calls = []
        page.win.live.ask = mock.Mock(side_effect=lambda *a, **k: calls.append(a))
        fields = {f.name for f in dataclasses.fields(Snapshot)}
        self.assertIn("mode", fields)
        shown = []
        with mock.patch.object(page, "_show", side_effect=lambda snap: shown.append(snap.mode)):
            page._views = {"playtime": self.snapshot("playtime"), "achievements": self.snapshot("achievements")}
            self.click(self.win.mode_items["achievements"].itemWidget)
            self.click(self.win.mode_items["playtime"].itemWidget)
        self.assertEqual(shown, ["achievements", "playtime"])

    def test_the_old_list_goes_when_the_new_one_is_late(self):
        """v1.7.9: the playtime list stayed while the engine was busy, as if the click had done nothing."""
        from steam_idle.progress import LibraryView
        from steam_idle.qt_ui.live import EtaText, RunState, Snapshot
        page, asked = self.page, []
        page.win.live.ask = asked.append

        def snap(mode, on=False):
            view = LibraryView(self.rows, 0.5, len(self.rows), 10)
            values = dict(mode=mode, view=view, playtime=RunState(on=on, active=7 * on), achievements=RunState(),
                          eta=EtaText("–"), loaded=True, loading=False)
            return Snapshot(**values)
        page.win.live.snapshot.emit(snap("playtime", on=True))
        self.assertEqual(self.win.mode_items["playtime"].text().rsplit(" ", 1)[-1], "7")
        page.table.verticalScrollBar().setValue(40 * page.table.verticalHeader().defaultSectionSize())
        self.click(self.win.mode_items["achievements"].itemWidget)
        self.assertEqual((page.mode, page.model.rowCount(), page.title.text()), ("achievements", 0, "Achievements"))
        self.assertTrue(page.run_buttons["achievements"].isVisible() and not page.run_buttons["playtime"].isVisible())
        asked.clear()
        page._second()                          # the first answer got lost: it asks again
        self.assertEqual(asked, ["achievements"])
        page.win.live.snapshot.emit(snap("achievements", on=True))
        self.assertEqual(page.model.rowCount(), len(self.rows))
        self.click(self.win.mode_items["playtime"].itemWidget)
        self.assertEqual(page.table.rowAt(1), 40)       # where the list was left
        self.assertTrue(page.run_buttons["playtime"].on)

    def test_every_job_has_its_own_entry(self):
        win, items = self.win, self.win.navigationInterface.panel.items
        for key in ("playtime", "achievements", "freePage", win.stats.objectName(), win.log.objectName()):
            win.open_page(key if key != "freePage" else win.free.objectName())
            self.pump(0.02)
            wanted = key if key != "freePage" else win.free.objectName()
            self.assertEqual(win.page_key(), wanted)
            self.assertIs(win.navigationInterface.panel.currentItem(), items[wanted].widget)
        self.assertNotIn("overview", items)

    def test_menu_shows_its_names_while_there_is_room(self):
        panel = self.win.navigationInterface.panel
        self.win.NAV_WIDE = 980         # Windows makes no window larger than its screen: GitHub's has 1024 x 768
        self.win.navigationInterface.setMinimumExpandWidth(980)
        self.win.resize(1010, 700)
        self.pump(2, lambda: panel.width() > 200)
        self.assertGreater(panel.width(), 200)
        self.win.resize(920, 700)
        self.pump(3, lambda: panel.width() < 60)
        self.assertLess(panel.width(), 60)
        self.assertTrue(self.win.settings.qt_nav_open)
        self.win.resize(1010, 700)
        self.pump(3, lambda: panel.width() > 200)
        self.assertGreater(panel.width(), 200)
        self.click(panel.menuButton)            # closed by hand: it stays closed
        self.assertFalse(self.win.settings.qt_nav_open)
        self.pump(3, lambda: panel.width() < 60)
        self.win.resize(1020, 700)
        self.pump(0.2)
        self.assertLess(panel.width(), 60)

    def test_zoom_of_the_lists(self):
        from PySide6.QtCore import QPoint, QPointF, Qt
        from PySide6.QtGui import QWheelEvent
        page, table = self.page, self.page.table
        self.win.set_option("qt_zoom_snap", False)                 # even steps; the fitting ones: test_list_size
        page.model.set_rows(self.rows)
        self.pump(0.05)
        head = table.verticalHeader()
        self.assertEqual(head.defaultSectionSize(), 34)             # 30 x 115 %
        table.verticalScrollBar().setValue(50 * 34)
        wide = table.columnWidth(1), self.win.free.table.columnWidth(2)
        for turn in (60, 60, 120):                                  # two halves of a notch and a whole one
            table.scrollDelagate.eventFilter(table.viewport(), QWheelEvent(
                QPointF(50, 50), QPointF(50, 50), QPoint(), QPoint(0, turn), Qt.MouseButton.NoButton,
                Qt.KeyboardModifier.ControlModifier, Qt.ScrollPhase.NoScrollPhase, False))
        self.assertEqual(self.win.settings.qt_list_zoom, 130)
        self.assertEqual((head.defaultSectionSize(), table.rowAt(1)), (39, 50))
        self.assertGreater(table.columnWidth(1), wide[0])
        self.assertGreater(self.win.free.table.columnWidth(2), wide[1])
        self.assertEqual((page.zoom_bar.value.text(), self.win.look.list_zoom.value()), ("130 %", 130))
        self.click(page.zoom_bar.less)
        self.assertEqual(self.win.settings.qt_list_zoom, 120)
        self.click(page.zoom_bar.value)
        self.assertEqual(self.win.settings.qt_list_zoom, 115)
        self.assertEqual((table.columnWidth(1), self.win.free.table.columnWidth(2)), wide)
        for _i in range(30):
            self.win.zoom_lists(1)
        self.assertEqual(self.win.settings.qt_list_zoom, 250)
        self.assertFalse(page.zoom_bar.more.isEnabled())

    def test_search_boxes_stand_above_their_columns(self):
        page = self.page
        self.win.set_option("beat_column", True)
        for mode in ("achievements", "playtime"):
            self.win.show_mode(mode)
            page.model.set_rows(self.rows[: 200 if mode == "playtime" else 300], achievements=mode != "playtime")
            page._show_extra_columns()
            self.pump(0.1)
            header = page.table.horizontalHeader()
            for col, box in zip(page.column_search.columns, page.column_search.boxes):
                if not header.isSectionHidden(col):
                    left = header.mapTo(page, header.rect().topLeft()).x() + header.sectionViewportPosition(col)
                    self.assertLessEqual(abs(box.mapTo(page, box.rect().topLeft()).x() - left), 4, (mode, col))

    def test_low_window_keeps_room_for_the_list(self):
        """Also what remains of a screen when the whole window is zoomed to 150 %."""
        page = self.page
        box = on_a_box(self.win, page, 850, 550)
        self.pump(0.2)
        self.assertGreater(page.table.viewport().height(), 90)
        for card in page.cards:
            self.assertGreaterEqual(card.value.height(), card.value.sizeHint().height())
        self.assertFalse(page.column_search.isVisible() or page.title.isVisible())
        box.resize(1250, 800)
        self.pump(0.2)
        self.assertTrue(page.column_search.isVisible() and page.title.isVisible())

    def test_zoom_of_the_window(self):
        from steam_idle.qt_ui import window as qw
        from steam_idle.qt_ui.main import ZOOM_MARK, set_window_zoom
        env = {}
        set_window_zoom(150, env)
        self.assertEqual(env, {"QT_SCALE_FACTOR": "1.5", ZOOM_MARK: "1"})
        set_window_zoom(100, env)               # inherited from the window before the restart
        self.assertEqual(env, {})
        env = {"QT_SCALE_FACTOR": "2"}          # set by the user in the system
        set_window_zoom(100, env)
        self.assertEqual(env, {"QT_SCALE_FACTOR": "2"})
        set_window_zoom("rubbish", env)
        self.assertEqual(env, {"QT_SCALE_FACTOR": "2"})
        self.win.updates.restart = mock.Mock()
        with mock.patch.object(qw, "ask", return_value=False):
            self.win.zoom_window(125)
        self.win.updates.restart.assert_not_called()
        self.assertEqual(self.win.settings.qt_ui_zoom, 125)
        with mock.patch.object(qw, "ask", return_value=True):
            self.win.zoom_window(150)
        self.win.updates.restart.assert_called_once()

    @staticmethod
    def snapshot(mode):
        import dataclasses
        from steam_idle.qt_ui.live import Snapshot
        values = {f.name: mock.MagicMock() for f in dataclasses.fields(Snapshot)
                  if f.default is dataclasses.MISSING and f.default_factory is dataclasses.MISSING}
        return Snapshot(**{**values, "mode": mode})

    def test_pictures_of_the_whole_library_are_read_ahead(self):
        from PySide6.QtGui import QColor, QImage
        folder = Path(inside(cfg.CACHE_DIR, "cover_cache"))
        folder.mkdir()
        image = QImage(460, 215, QImage.Format.Format_RGB32)
        image.fill(QColor("#ff0000"))
        for row in self.rows:
            if row.appid not in (150, 151):
                image.save(inside(folder, f"{row.appid}.jpg"), "JPG")
        damaged = Path(inside(folder, "151.jpg"))
        damaged.write_bytes(b"\xff\xd8 broken " * 60)
        pics, ids = self.win.pictures, [r.appid for r in self.rows]
        pics._fill_timer.setInterval(10)
        self.page.model.set_rows(self.rows)
        self.pump(0.05)
        pics.library(ids)
        self.pump(10, lambda: sum(pics.get(a) is not None for a in ids) == 298)
        self.assertEqual(sum(pics.get(a) is not None for a in ids), 298)
        self.pump(5, lambda: any("/150/" in u or "150" in u for u in self.asked))
        self.assertTrue(any("150" in u for u in self.asked), self.asked[:4])         # fetched quietly
        self.assertFalse(any("/120/" in u for u in self.asked))                      # those on the disk are not
        self.assertFalse(damaged.exists())                                           # damaged: fetched anew

    def test_read_ahead_options(self):
        pics = self.win.pictures
        self.win.set_option("qt_pic_prefetch", False)
        self.win.set_option("qt_pic_preload", False)
        with mock.patch.object(pics._reader, "rest") as rest:
            pics.library(r.appid for r in self.rows)
            self.pump(0.6)
        rest.assert_not_called()
        self.assertFalse(pics._fill_timer.isActive())
        small = pics.room
        self.win.set_option("qt_pic_memory_mb", 1024)
        self.assertGreater(pics.room, small)


del QtCase          # only the base of the two above


if __name__ == "__main__":
    unittest.main()
