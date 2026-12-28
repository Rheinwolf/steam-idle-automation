"""The window stays quick, running games are green, a click on nothing takes the mark off (v2.0.7). No network."""
import time
import unittest
from unittest import mock

import test_qt_smooth
from steam_idle.library import KIND_GAME
from steam_idle.progress import Row

HAVE_QT = test_qt_smooth.HAVE_QT
STATES = ("open", "done", "running", "waiting")


class WindowCase(test_qt_smooth.WindowTest.__base__):
    """The window of test_qt_smooth without its tests."""
    setUp, tearDown = test_qt_smooth.WindowTest.setUp, test_qt_smooth.WindowTest.tearDown
    net, STATES = test_qt_smooth.WindowTest.net, test_qt_smooth.WindowTest.STATES

    def fill(self, count=60, achievements=False):
        rows = [Row(100 + i, f"Game {i:04}", KIND_GAME, STATES[i % 4], 1.0, 1.0 if i % 8 == 2 else 0.4)
                for i in range(count)]
        self.page.model.set_rows(rows, achievements=achievements)
        self.pump(0.1)
        return rows


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class ClickAwayTest(WindowCase):
    def lists(self):
        from PySide6.QtCore import Qt
        from PySide6.QtWidgets import QAbstractItemView, QHeaderView
        for view in self.win.findChildren(QAbstractItemView):
            if view.selectionMode() != QAbstractItemView.SelectionMode.NoSelection:
                if not isinstance(view, QHeaderView) and not view.window().windowType() == Qt.WindowType.Popup:
                    yield view

    def test_every_list_has_it(self):
        """A new list without it fails here."""
        from steam_idle.qt_ui import settings_fields
        from steam_idle.qt_ui.click_away import ClickAway
        self.win.pages.make_all()                     # they come later, see late_pages.py
        page = self.win.settings_page
        for key in (g.key for g in settings_fields.GROUPS if g.key != page.LOOK):
            page.group_page(key).finish()
        menus = {id(page.menu), id(self.win.chat.list)}     # there one entry always is the open one
        missing, found = [], 0
        for view in self.lists():
            if id(view) not in menus:
                found += 1
                if view.findChild(ClickAway) is None:
                    missing.append((type(view).__name__, type(view.parent()).__name__))
        self.assertGreaterEqual(found, 8)
        self.assertEqual(missing, [])

    def press(self, widget, at):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, at)

    def test_empty_space_around_and_below(self):
        from PySide6.QtCore import QPoint
        self.fill(3)
        table = self.page.table
        body = table.viewport()
        below = QPoint(60, body.height() - 5)
        self.assertFalse(table.indexAt(below).isValid())
        for widget, at in ((body, below), (self.page, QPoint(3, 3)), (self.page.render_label, QPoint(2, 2))):
            table.selectRow(1)
            self.assertTrue(table.selectionModel().hasSelection())
            self.press(widget, at)
            self.assertFalse(table.selectionModel().hasSelection(), widget)
            self.assertFalse(table.currentIndex().isValid())
            self.assertEqual(set(table.delegate.selectedRows), set())

    def test_an_entry_and_the_buttons_keep_the_mark(self):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        self.fill(30)
        table = self.page.table
        self.press(table.viewport(), table.visualRect(table.model().index(2, 1)).center())
        self.assertEqual({i.row() for i in table.selectionModel().selectedRows()}, {2})
        self.press(self.page.zoom_bar.more, self.page.zoom_bar.more.rect().center())
        self.assertTrue(table.selectionModel().hasSelection())
        self.fill(3)
        table.selectRow(1)
        spot = table.viewport().rect().bottomLeft()
        QTest.mouseClick(table.viewport(), Qt.MouseButton.RightButton, Qt.KeyboardModifier.NoModifier, spot)
        self.assertTrue(table.selectionModel().hasSelection())


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class LiveRowsTest(WindowCase):
    def is_green(self, row):
        """More green than red and blue in the background of the row, away from text and bar."""
        table = self.page.table
        box = table.visualRect(table.model().index(row, 1))
        shot = table.viewport().grab().toImage()
        ratio = shot.devicePixelRatio()          # 1.5 on a screen set to 150 %
        c = shot.pixelColor(int((box.right() - 3) * ratio), int((box.top() + 4) * ratio))
        self.color = f"{c.name()} on {table.ground().name()}"
        return c.green() > c.red() + 4 and c.green() > c.blue() + 4

    def check(self):
        table, rows = self.page.table, self.page.model.rows()
        first, last = table.rowAt(1) + 1, table.rowAt(table.viewport().height() - 1) - 1
        self.assertGreater(last - first, 2)        # GitHub's Windows machines have a small screen; whole rows only since v3.0.5
        for row in range(first, last):
            self.assertEqual(self.is_green(row), rows[row].state == "running", (row, rows[row].state, self.color))

    def faded(self):
        """The new theme fades in, on a busy test machine for longer: a colour in between says nothing."""
        seen, still = None, 0
        for _ in range(200):
            self.pump(0.05)
            now = self.page.table.ground().rgba()
            still = still + 1 if now == seen else 0
            seen = now
            if still == 6:
                return
        self.fail(f"the theme never stopped changing: {seen:x}")

    def test_all_running_games_are_green(self):
        from PySide6.QtCore import Qt
        for look in ("dark", "light"):
            self.win.set_option("qt_theme", look)
            self.faded()
            self.fill(200)
            self.check()
            self.page.table.verticalScrollBar().setValue(70 * 34)
            self.pump(0.1)
            self.check()
            self.page.model.sort(1, Qt.SortOrder.DescendingOrder)
            self.pump(0.1)
            self.check()
            self.page.model.sort(-1, Qt.SortOrder.AscendingOrder)

    def test_a_game_that_starts_turns_green_and_only_its_row_is_drawn(self):
        rows = self.fill(200)
        table = self.page.table
        table.viewport().repaint()
        drawn = []
        real = table._draw

        def draw(painter, model, row, *args):
            drawn.append(row)
            real(painter, model, row, *args)
        with mock.patch.object(table, "_draw", draw):
            again = list(rows)
            self.page.model.set_rows(again)
            table.viewport().repaint()
            self.assertEqual(drawn, [])                          # nothing differs, nothing is drawn
            again[4] = Row(rows[4].appid, rows[4].name, KIND_GAME, "running", 1.0, 0.5)
            self.page.model.set_rows(again)
            table.viewport().repaint()
        self.assertEqual(drawn, [4])
        self.assertTrue(self.is_green(4))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QuickTest(WindowCase):
    def test_the_graphics_check_never_runs_in_the_window(self):
        import threading
        from steam_idle.qt_ui import gpu_guard
        seen = []

        def look():
            seen.append(threading.current_thread())
            return ["nvwgf2umx.dll"]
        self.page._next_gpu = 0.0
        with mock.patch.object(gpu_guard, "gpu_render_modules", look):
            for _i in range(5):
                self.page._look_for_gpu()
            self.pump(3, lambda: "nvwgf2umx" in self.page.render_label.text())
        self.assertIn("nvwgf2umx", self.page.render_label.text())
        self.assertEqual(len(seen), 1)
        self.assertIsNot(seen[0], threading.main_thread())

    def test_changing_the_view_of_a_large_library(self):
        """3,654 games as in the report. The classic window needs up to a second; that is the limit here too."""
        self.fill(3654)
        worst = 0.0
        for i in range(6):
            mode = ("achievements", "playtime")[i % 2]
            start = time.perf_counter()
            self.win.show_mode(mode)
            self.fill_quick(3654, mode)
            self.page.table.viewport().repaint()
            worst = max(worst, time.perf_counter() - start)
        self.assertLess(worst, 1.0)

    def fill_quick(self, count, mode):
        rows = [Row(100 + i, f"Game {i:04}", KIND_GAME, STATES[i % 4], 1.0, 0.4) for i in range(count)]
        self.page.model.set_rows(rows, achievements=mode == "achievements")

    def test_a_design_changes_in_one_round(self):
        """The screen follows at once, pages nobody sees follow in slices or when they are opened."""
        for page in (self.win.free, self.win.stats, self.win.overview):
            self.win.switchTo(page)
            self.pump(0.1)
        rounds = []
        real = self.win.restyler.run
        with mock.patch.object(self.win.restyler, "run", lambda: (rounds.append(1), real())):
            self.win.restyler._first.timeout.disconnect()
            self.win.restyler._first.timeout.connect(lambda: self.win.restyler.run())
            self.win.set_option("qt_theme", "light")
            self.win.set_option("qt_accent", "#ff0000")
            self.pump(0.05)
            self.assertEqual(len(rounds), 1)
        self.assertGreater(self.win.restyler.waiting, 0)
        from PySide6.QtWidgets import QWidget

        def behind():       # only this window: those of earlier tests may still be waiting to be deleted
            return [w for w in self.win.findChildren(QWidget) if w.property("dirty-qss")]
        self.assertTrue(behind())
        self.pump(20, lambda: not behind())
        self.assertEqual(behind(), [])

    def test_no_style_sheet_above_all_pages(self):
        """One there makes Qt style every widget of the program again, 1.5 s in one go."""
        for page in (self.win.free, self.win.overview):
            self.win.switchTo(page)
            self.pump(0.05)
            self.win.restyler.run()
            self.assertEqual(self.win.stackedWidget.styleSheet(), "")

    def test_a_large_group_of_options_comes_in_parts(self):
        from steam_idle.qt_ui import settings_page as sp
        page = self.win.settings_page
        self.win.switchTo(page)
        with mock.patch.object(sp, "BUILD_S", 0.0):
            page.open("achievements")
            shown = page.stack.currentWidget()
            self.assertIsNotNone(shown.unmade)
            self.assertEqual(len(shown.cards), 1)
            self.pump(10, lambda: shown.unmade is None)
        self.assertGreater(len(shown.cards), 1)
        self.assertGreater(len(shown.rows()), 5)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class GlowTest(WindowCase):
    def light(self, **options):
        for key, value in {"qt_glow": "window", "qt_glow_style": "comet", "qt_glow_seconds": 60,
                           "qt_glow_only_active": False, **options}.items():
            self.win.set_option(key, value)
        self.pump(0.3)
        return self.win.glow

    def test_the_menu_is_not_painted_for_every_picture(self):
        glow = self.light()
        glow._timer.stop()
        glow.tick()
        self.pump(0.1)
        frames, grounds = glow.frames, glow.grounds
        painted = []
        panel = self.win.navigationInterface.panel
        with mock.patch.object(type(panel), "paintEvent", lambda _s, _e: painted.append(1)):
            for _i in range(30):
                glow.tick()
                self.app.processEvents()
        self.assertGreater(glow.frames - frames, 20)
        self.assertLessEqual(glow.grounds - grounds, 8)
        self.assertLessEqual(len(painted), 8)

    def test_a_slow_comet_moves_evenly(self):
        """It used to jump from one step to the next: 60 s for a lap looked like a ratchet."""
        from steam_idle.qt_ui.glow import Tape
        for reverse in (False, True):
            glow = self.light(qt_glow_reverse=reverse)
            glow._timer.stop()
            seen = []
            real = Tape.paint

            def paint(tape, painter, rect, offset, seen=seen):
                seen.append((offset, tape.length))
                real(tape, painter, rect, offset)
            with mock.patch.object(Tape, "paint", paint), mock.patch.object(
                    glow, "_clock", mock.Mock(restart=lambda: 14)):
                glow.phase = 0.5
                for _i in range(40):
                    glow.tick()
                    glow.repaint()
            offsets = [o for o, _l in seen]
            steps = [b - a for a, b in zip(offsets, offsets[1:]) if b != a]
            length = seen[0][1]
            even = length * 0.014 / 60
            self.assertGreater(len(steps), 20)
            self.assertLessEqual(max(map(abs, steps)), even + 1)
            self.assertTrue(all((s < 0) == reverse for s in steps))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class LikeTheClassicWindowTest(WindowCase):
    """Small habits of the old window that were missing here."""

    def marked(self):
        table = self.page.table
        return {table.model().rows()[i.row()].name for i in table.selectionModel().selectedRows()}

    def test_the_mark_stays_on_its_game(self):
        rows = self.fill(200)
        table = self.page.table
        table.selectRow(42)
        self.page.model.set_filter(needle="4")
        self.assertEqual(self.marked(), {"Game 0042"})
        self.assertEqual(table.model().rows()[table.currentIndex().row()].name, "Game 0042")
        self.page.model.set_filter(needle="")
        self.assertEqual(self.marked(), {"Game 0042"})
        self.page.model.set_rows(rows[10:])
        self.assertEqual(self.marked(), {"Game 0042"})
        self.assertEqual(set(table.delegate.selectedRows), {32})
        self.page.model.set_rows(rows[:10])
        self.assertEqual(self.marked(), set())

    def test_enter_opens_the_marked_game(self):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        from steam_idle.qt_ui import overview_page
        self.fill(20)
        table = self.page.table
        with mock.patch.object(overview_page.webbrowser, "open") as opened:
            QTest.keyClick(table, Qt.Key.Key_Return)
            opened.assert_not_called()
            table.selectRow(3)
            QTest.keyClick(table, Qt.Key.Key_Return)
        opened.assert_called_once_with("https://store.steampowered.com/app/103/")

    def test_the_menu_says_why_a_game_waits_and_copying_answers(self):
        from steam_idle.qt_ui import overview_page
        row = self.fill(4)[0]
        with mock.patch.object(overview_page.licence, "tip", lambda *_a: "Licence is missing"):
            action = self.page.game_menu(row).actions()[0]
        self.assertEqual((action.text(), action.isEnabled()), ("Licence is missing", False))
        with mock.patch.object(overview_page, "tell") as told:
            self.page._copy("100")
        self.assertIn("100", told.call_args.args[1])


if __name__ == "__main__":
    unittest.main()
