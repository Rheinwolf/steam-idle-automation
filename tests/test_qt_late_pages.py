"""v4.9.4: the window opens with the overview, the other pages are made later or when somebody opens them."""
import importlib.util
import time
import unittest
from unittest import mock

from steam_idle import handoff, start_order

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
if HAVE_QT:
    import test_qt_tools as tools

PAGES = ("settings", "free", "store", "inventory", "saves", "media", "stats", "chat")


class ChoiceTests(unittest.TestCase):
    def test_choice_and_limits(self):
        for value in start_order.PAGES:
            self.assertEqual(start_order.normalize_pages(value), value)
        for value in ("", None, 3, "later"):
            self.assertEqual(start_order.normalize_pages(value), "quiet")
        self.assertEqual([start_order.clamp("start_pages_seconds", v) for v in (-1, 5, 99, "x")], [0, 5, 30, 1])

    def test_age_of_the_program(self):
        age = handoff.process_age()
        self.assertTrue(age == -1.0 or 0 <= age < 36000, age)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class LatePagesTest(unittest.TestCase):
    if HAVE_QT:      # the window of test_qt_tools without its tests
        setUpClass = classmethod(lambda cls: tools.QtToolsTest.setUpClass.__func__(cls))
        setUp, tearDown, spin = (getattr(tools.QtToolsTest, n) for n in ("setUp", "tearDown", "spin"))

    def made(self):
        return {n for n in PAGES if self.win.pages.made(n) is not None}

    def names(self):
        view = self.win.stackedWidget.view
        return [view.widget(i).objectName() for i in range(view.count())]

    def again(self, **options):
        """A second window with other settings."""
        from steam_idle.qt_ui import window as qw
        for key, value in options.items():
            setattr(self.s, key, value)
        self.win.live.stop(wait=0)
        self.win.deleteLater()
        self.win = qw.MainWindow(self.s, self.t)
        self.win.show()

    def test_only_the_overview_at_first(self):
        self.assertEqual(self.made(), set())
        self.win.switchTo(self.win.overview)
        for key in ("qt_row_height", "qt_list_zoom", "qt_accent"):      # an option makes no page either
            self.win.set_option(key, getattr(self.s, key))
        self.assertFalse(self.win._scrolling())
        self.win._glow_targets()
        self.win._show_stats()
        self.assertEqual(self.made(), set())

    def test_a_click_makes_the_page_in_its_place(self):
        from steam_idle.qt_ui.late_pages import Slot
        win, view = self.win, self.win.stackedWidget.view
        before = self.names()
        win.navigationInterface.widget("store").click() if hasattr(
            win.navigationInterface.widget("store"), "click") else win.switchTo(win.pages.slot("store"))
        self.spin()
        self.assertEqual(self.made(), {"store"})
        self.assertIs(view.currentWidget(), win.store)
        self.assertNotIsInstance(win.store, Slot)
        self.assertEqual(self.names(), before)
        self.assertEqual([info.widget for info in view.aniInfos], [view.widget(i) for i in range(view.count())])
        self.assertIs(win.store, win.store)
        win.switchTo(win.overview)
        self.spin()
        self.assertIs(view.currentWidget(), win.overview)

    def test_every_page_can_be_opened(self):
        before = self.names()
        for name in PAGES:
            self.win.switchTo(self.win.pages.slot(name))
            self.spin()
            page = self.win.pages.made(name)
            self.assertIs(self.win.stackedWidget.currentWidget(), page, name)
            self.assertEqual(page.objectName(), name)
            self.assertTrue(page.isVisible(), name)
        self.assertEqual(self.names(), before)

    def test_the_page_on_the_screen_can_be_an_empty_place(self):
        win = self.win
        slot = win.pages.slot("media")
        win.stackedWidget.view.setCurrentIndex(win.stackedWidget.view.indexOf(slot))
        self.assertIs(win.media, win.stackedWidget.view.currentWidget())

    def test_the_store_page_gets_the_news_it_missed(self):
        from steam_idle.qt_ui.store_page import StorePage
        with mock.patch.object(StorePage, "on_catalog") as heard:
            _page = self.win.store
            heard.assert_not_called()
        self.again()
        self.win._catalog_news = news = object()
        with mock.patch.object(StorePage, "on_catalog") as heard:
            _page = self.win.store
            heard.assert_called_once_with(news)

    def look(self, seconds=2.0):
        """One look of the timer, that long after the last one."""
        late = self.win.pages
        late._still_since -= seconds
        late._look()

    def test_one_after_the_other_in_quiet_moments(self):
        late = self.win.pages
        late.begin()
        self.assertTrue(late._timer.isActive())
        late._timer.stop()
        for count in range(1, len(PAGES) + 1):
            self.look()
            self.assertEqual(len(self.made()), count)
        self.assertEqual(late.missing(), [])

    def test_somebody_at_work_is_left_alone(self):
        from PySide6.QtCore import QEvent
        late = self.win.pages
        late.begin()
        late._timer.stop()
        late._still_since -= 50
        late.eventFilter(None, QEvent(QEvent.Type.Wheel))
        late._look()
        self.assertEqual(self.made(), set())
        with mock.patch.object(self.win, "_scrolling", lambda: True):
            self.look()
        self.assertEqual(self.made(), set())
        late._still_since = time.monotonic()
        late._waiting_since -= 100                  # but not for ever
        late._look()
        self.assertEqual(len(self.made()), 1)

    def test_only_when_needed(self):
        self.s.start_pages = "needed"
        self.assertEqual(self.win.pages.missing(), ["inventory"])       # keeps its logbook on every page

    def test_all_before_the_window(self):
        self.again(start_pages="together")
        self.assertEqual(self.made(), set(PAGES))
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.overview)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QuickStylesTest(unittest.TestCase):
    def test_same_text_as_the_original(self):
        from PySide6.QtGui import QColor
        from PySide6.QtWidgets import QApplication
        from qfluentwidgets import FluentStyleSheet, Theme, setTheme, setThemeColor
        from qfluentwidgets.common.config import qconfig
        from steam_idle.qt_ui import quick_styles
        self.app = QApplication.instance() or QApplication([])
        old = qconfig.themeColor.value, qconfig.theme
        self.addCleanup(lambda: (setTheme(old[1]), setThemeColor(old[0])))
        seen = set()
        for theme in (Theme.LIGHT, Theme.DARK):
            setTheme(theme)
            for colour in ("#ff0000", "#00aa55"):
                setThemeColor(QColor(colour))
                path = FluentStyleSheet.BUTTON.path(theme)
                raw = quick_styles._read(path)
                self.assertEqual(quick_styles.read(path), raw)
                for _twice in range(2):
                    self.assertEqual(quick_styles.render(raw), quick_styles._render(raw))
                seen.add(quick_styles.render(raw))
        self.assertEqual(len(seen), 4)
        self.assertEqual(quick_styles.render("  "), "  ")


if __name__ == "__main__":
    unittest.main()
