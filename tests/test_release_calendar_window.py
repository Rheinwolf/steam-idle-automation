"""The release calendar in the window, the settings and the server mode (v2.8.1), without asking Steam."""
from __future__ import annotations

import datetime as dt
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, release_calendar as rc
from steam_idle.headless import Engine, Options

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


def noon(days: int) -> float:
    return dt.datetime.combine(dt.date.today() + dt.timedelta(days=days), dt.time(12)).timestamp()


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        blocked = mock.patch.object(rc, "look", side_effect=AssertionError("asked Steam"))
        blocked.start()
        self.addCleanup(blocked.stop)
        m = rc.Memory(Path(tmp.name) / rc.STATE_FILE)
        m.steam_id, m.checked, m.good, m.wished = "1", time.time(), time.time(), 4
        # The year of tomorrow: on 31 December the end of this year would come before "tomorrow".
        year_end = dt.datetime((dt.date.today() + dt.timedelta(days=1)).year, 12, 31, 8, tzinfo=dt.timezone.utc).timestamp()
        for e in (rc.Entry(11, "Close & near", rc.DAY, noon(1)), rc.Entry(12, "Same day", rc.DAY, noon(1), early=True),
                  rc.Entry(13, "This year", rc.YEAR, year_end), rc.Entry(14, "Out", rc.DAY, noon(-2), coming=False)):
            m.entries[e.appid] = e
        m.save()


class ServerTests(Folder):
    def test_server_mode_tells_and_keeps_names_from_ntfy(self):
        engine = Engine(Options(modes=()), echo=lambda _line: None)
        engine.settings.cal_from_hour = 0
        engine.settings.push_names = False
        engine.outlets.send = mock.Mock()
        engine.phone_push.notice = mock.Mock()
        engine.releases.tick(0.0)
        self.assertEqual(engine.releases.view.dated, 2)
        engine.releases.tick(100.0)
        self.assertEqual(engine.outlets.send.call_args[0][0], "release")
        self.assertNotIn("Same day", engine.phone_push.notice.call_args[0][1])
        self.assertIn("Same day", engine.outlets.send.call_args[0][2])


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class WindowTests(Folder):
    @classmethod
    def setUpClass(cls) -> None:
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        super().setUp()
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window
        quiet = mock.patch.object(window.MainWindow, "_begin", lambda _self: None)
        quiet.start()
        self.addCleanup(quiet.stop)
        self.win = window.MainWindow(cfg.Settings(language="en", pic_store_lists=False, pic_library=False), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.live.post = lambda fn: fn()
        self.desk = self.win.live.engine.releases
        self.desk.tick(0.0)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import releases_dialog as rd
        dialog = rd.ReleasesDialog(self.win)
        self.addCleanup(dialog.deleteLater)
        return rd, dialog

    def test_month(self):
        rd, dialog = self.dialog()
        grid, tomorrow = dialog.grid, dt.date.today() + dt.timedelta(days=1)
        dialog.month = rd.month_of(tomorrow)
        dialog.fill_month()
        self.assertEqual([r.entry.name for r in grid.days[tomorrow]], ["Close & near", "Same day"])
        self.assertIn("Same day", grid.accessibleName())
        self.assertIn("This year", dialog.rough.text())
        dialog.month = rd.month_of(dt.date.today())
        dialog.fill_month()
        grid.resize(900, 500)
        self.assertFalse(grid.grab().isNull())
        everything = [r for _spot, rows in grid._spots for r in rows]
        self.assertTrue(everything)
        spot, rows = grid._spots[-1]
        self.assertEqual(grid.rows_at(spot.center()), rows)
        before = dialog.month
        dialog.go(1)
        self.assertEqual(dialog.month, rd.month_of(before, 1))
        dialog.go(None)
        self.assertEqual(dialog.month, before)
        self.assertEqual(len(dialog.day_menu(list(self.desk.view.rows[:2])).menuActions()), 0)
        dialog.done(0)
        self.desk.mute([11], True)          # a closed page hears nothing any more

    def test_weeks_of_a_month(self):
        from steam_idle.i18n import Translator
        rd, dialog = self.dialog()
        grid = dialog.grid
        for month, start, weeks, first in ((dt.date(2027, 2, 1), 0, 4, dt.date(2027, 2, 1)), (dt.date(2027, 2, 1), 6, 5, dt.date(2027, 1, 31)),
                                           (dt.date(2027, 5, 1), 0, 6, dt.date(2027, 4, 26))):
            grid.show_month(month, [], start)
            self.assertEqual((grid.weeks, grid.dates()[0]), (weeks, first))
        self.assertEqual(rd.month_of(dt.date(2026, 12, 31), 1), dt.date(2027, 1, 1))
        self.assertEqual(rd.month_of(dt.date(2026, 1, 31), -1), dt.date(2025, 12, 1))
        self.assertEqual((rd.week_start("monday"), rd.week_start("sunday")), (0, 6))
        self.assertIn(rd.week_start("auto"), range(7))
        self.assertEqual(rd.Words(Translator("de")).month(dt.date(2027, 3, 1)), "März 2027")
        self.assertEqual(rd.Words(Translator("ja")).month(dt.date(2027, 3, 1)), "2027年3月")

    def test_list_and_mute(self):
        rd, dialog = self.dialog()
        dialog.set_view("list")
        rows = dialog.table.model.rows()
        self.assertEqual([r.entry.name for r in rows], ["Close & near", "Same day", "This year", "Out"])
        self.assertEqual([dialog.words.countdown(r) for r in rows], ["tomorrow", "tomorrow", "", "is out"])
        self.assertEqual(dialog.words.state(rows[1]), "Early Access")
        self.assertIn("3 still to come, 2 with an exact day", dialog.status.text())
        with mock.patch.object(rd.webbrowser, "open") as opened:
            dialog.game_menu(rows[0]).actions()
            dialog.table.activated.emit(rows[0])
        opened.assert_called_once_with("https://store.steampowered.com/app/11/")
        self.desk.mute([11], True)
        self.app.processEvents()
        self.assertEqual(dialog.words.state(dialog.table.model.rows()[0]), "muted")

    def test_calendar_file(self):
        from steam_idle.qt_ui import releases_dialog as rd
        path = self.dir / "x.ics"
        with mock.patch.object(rd.QFileDialog, "getSaveFileName", return_value=(str(path), "")), mock.patch.object(rd, "tell") as told:
            rd.save_dates(self.win)
        self.assertEqual(path.read_bytes().count(b"BEGIN:VEVENT\r\n"), 2)
        self.assertIn("2 dates", told.call_args[0][1])
        with mock.patch.object(rd.QFileDialog, "getSaveFileName", return_value=("", "")), mock.patch.object(rd, "tell") as told:
            rd.save_dates(self.win)
        told.assert_not_called()

    def test_settings_and_ways_in(self):
        from steam_idle.qt_ui import releases_dialog as rd, settings_fields as sf, wish_dialog
        group = next(g for g in sf.GROUPS if g.key == "releases")
        shown = {i.key for _section, i in group.items() if isinstance(i, sf.Field)}
        self.assertEqual(shown, set(rc.options_from({})))
        self.win.settings_page.open("releases")
        for _ in range(50):
            self.app.processEvents()
            time.sleep(0.01)
        self.win.set_option("cal_early", False)
        self.win.live.engine.options_changed({"cal_early"})
        self.assertEqual(len(self.desk.view.rows), 3)
        wishes = wish_dialog.WishlistDialog(self.win)
        with mock.patch.object(rd, "open_releases") as opened:
            wishes.open_calendar()
        opened.assert_called_once_with(self.win)

    def test_stopping(self):
        engine = self.win.live.engine
        self.assertEqual(engine.stop_counts()["events"], 0)
        with mock.patch.object(type(self.desk), "running", True):
            self.assertEqual(engine.stop_counts()["events"], 1)


if __name__ == "__main__":
    unittest.main()
