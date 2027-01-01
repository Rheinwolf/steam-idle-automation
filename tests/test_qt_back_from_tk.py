"""v3.8.5: twelve small things the window of before v2.2.8 could do and the Qt window could not."""
import importlib.util
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, free_claimer as fc, headless, plans  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.freepackages import FreeItem  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class WindowCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import window as qw
        self.qw, self.save = qw, mock.Mock()
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", self.save)):
            p.start()
            self.addCleanup(p.stop)
        self.t = Translator("en")
        self.s = Settings(language="en", free_sessionid="sid", free_steam_login_secure="1%7C%7Cx", steam_path="/nope")
        self.win = qw.MainWindow(self.s, self.t)
        self.engine = self.win.live.engine
        self.lines = []
        p = mock.patch.object(self.engine, "_show", lambda text, *_a: self.lines.append(text))
        p.start()
        self.addCleanup(p.stop)
        self.addCleanup(self.close)
        self.win.resize(1280, 820)
        self.win.show()
        self.spin()

    def close(self):
        self.save.side_effect = None
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05, until=lambda: False):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not until():
            self.app.processEvents()
        return until()

    # 1
    def test_the_login_profile_is_only_deleted_after_a_yes(self):
        from steam_idle.qt_ui import steam_login as sl
        folder = Path(self.enterContext(tempfile.TemporaryDirectory())) / "profile"
        login, asked = self.win.steam_login, mock.Mock(return_value=False)
        with mock.patch.object(cfg, "LOGIN_PROFILE_DIR", folder), mock.patch.object(sl, "ask", asked):
            login.forget_profile()
            asked.assert_not_called()
            self.assertEqual(login.text, self.t("free_clear_profile_none"))
            folder.mkdir()
            login.forget_profile()
            self.assertEqual(asked.call_args.args[1], self.t("free_clear_profile_confirm"))
            self.assertTrue(folder.is_dir())
            asked.return_value = True
            login.forget_profile()
            self.assertFalse(folder.exists())

    # 2
    def test_a_failed_save_is_told_until_it_works(self):
        notices, name = self.win.updates.notices, self.qw.SAVE_NOTE
        self.save.side_effect = PermissionError("no")
        text = self.t("save_failed", file="config.json", error="PermissionError")
        self.win._save()
        self.assertTrue(name in notices._todo)
        self.win._write(by_itself=True)
        self.win._save()
        self.assertEqual(self.lines.count(text), 1)
        self.assertTrue(self.win._write_again.isActive())
        self.save.side_effect = None
        self.win._write(by_itself=True)
        self.assertNotIn(name, notices._todo)
        self.assertFalse(self.win._write_again.isActive())

    def test_without_a_window_it_is_told_once_a_minute(self):
        show = self.lines
        for _ in range(3):
            headless.Engine._save_failed(self.engine, "config.json", PermissionError("no"))
        headless.Engine._save_failed(self.engine, "done.json", OSError("full"))
        self.assertEqual(show, [self.t("save_failed", file="config.json", error="PermissionError"),
                                self.t("save_failed", file="done.json", error="OSError")])

    # 3
    def test_standby_is_told_once_each_time(self):
        run = SimpleNamespace(is_waiting_for_games=False)
        with mock.patch.dict(self.engine.runners, {"playtime": run}, clear=True):
            for waiting in (False, True, True, False, True):
                run.is_waiting_for_games = waiting
                self.engine._note_standby()
        self.assertEqual(self.lines, [self.t("standby_entered_playtime")] * 2)

    # 4
    def test_a_start_that_waits_says_why(self):
        engine = self.engine
        for what, key in (("price", "start_waits_for_prices"), ("beat", "start_waits_for_beat"), ("", None)):
            self.lines.clear()
            engine._wait_told = False
            with mock.patch.object(engine, "loading", True), mock.patch.object(engine, "_want", ["playtime"]), \
                    mock.patch.object(plans, "missing", lambda _s, w=what: w):
                engine._say_wait()
                engine._say_wait()
            self.assertEqual(self.lines, [self.t(key)] if key else [])

    # 5
    def test_deleting_the_catalog_mentions_the_half_hour(self):
        from steam_idle.qt_ui import part_cache as pc
        part = SimpleNamespace(doc="steam_catalog", win=self.win, t=self.t, _empty=mock.Mock(), page=None)
        with mock.patch.object(pc, "ask", mock.Mock(return_value=True)) as ask:
            pc.CacheTable._delete(part)
            self.assertIn("half an hour", ask.call_args.args[1])
            part.doc = "profile_features_cache"
            pc.CacheTable._delete(part)
            self.assertNotIn("half an hour", ask.call_args.args[1])
        self.assertEqual([c.args[0] for c in part._empty.call_args_list], [["steam_catalog"], ["profile_features_cache"]])

    # 6
    def test_switch_for_the_store_search(self):
        page, free = self.win.free, self.win.free.free
        box = page.panel.store
        self.assertTrue(free.store_search)
        box.changed.emit(False)
        self.assertFalse(free.store_search)
        self.assertEqual(box.toolTip(), self.t("free_use_store_search_hint"))

    # 7
    def test_log_lines_about_options(self):
        engine = self.engine
        with mock.patch.object(engine, "order_changed"):
            self.s.playtime_order, self.s.ai_enabled, self.s.ai_control = "random", True, True
            engine.options_changed({"playtime_order", "ai_control"})
        self.assertIn(self.t("ai_log_control_on"), self.lines)
        self.assertTrue(any(line.startswith(self.t("pt_order_changed", order="")[:12]) for line in self.lines), self.lines)

    # 8, 9, 10
    def test_explaining_texts_are_back(self):
        from steam_idle.qt_ui import settings_fields as sf
        overview = self.win.overview
        self.assertEqual({b.toolTip() for b in overview.run_buttons.values()}, {self.t("start_hint"), self.t("start_hint_ach")})
        self.win.saves.set_tab("backups")
        self.assertEqual(self.win.saves.about.text(), self.t("save_hint"))
        self.win.saves.set_tab("games")
        self.assertEqual(self.win.saves.about.text(), self.t("svt_hint"))
        field = next(f for g in sf.GROUPS for s in g.sections for f in s.items if getattr(f, "key", "") == "close_action")
        with mock.patch("PySide6.QtWidgets.QSystemTrayIcon.isSystemTrayAvailable", lambda: False):
            self.assertEqual(field.hint_now(), "close_action_hint_notray")
        with mock.patch("PySide6.QtWidgets.QSystemTrayIcon.isSystemTrayAvailable", lambda: True):
            self.assertEqual(field.hint_now(), "close_action_hint")

    def test_tray_overview_has_its_hint(self):
        from steam_idle.qt_ui.background import TrayPanel
        panel = TrayPanel(self.win.background)
        self.addCleanup(panel.deleteLater)
        self.assertEqual(panel.hint.text(), self.t("tray_panel_hint"))
        panel.adjustSize()
        self.assertGreaterEqual(panel.hint.height(), panel.hint.heightForWidth(panel.hint.width()))

    # 12
    def test_which_rows_are_on_the_screen(self):
        page, free = self.win.free, self.win.free.free
        self.win.switchTo(page)
        free.items = [FreeItem(appid=100 + i, subid=9000 + i, name=f"Game {i}") for i in range(1500)]
        free.total = 1500
        page.on_view(free._build_view())
        self.assertTrue(self.spin(3, lambda: "1,500" in page.range.text()), page.range.text())
        first = page.range.text()
        self.assertTrue(first.startswith("Rows 1–"), first)
        page.table.verticalScrollBar().setValue(page.table.verticalScrollBar().maximum())
        self.assertTrue(self.spin(3, lambda: page.range.text() != first and page.range.text().count("1,500") == 2), page.range.text())
        free.items = []
        page.on_view(free._build_view())
        self.assertTrue(self.spin(3, lambda: not page.range.text()))


class ClaimerTest(unittest.TestCase):
    def test_what_is_missing(self):
        self.assertEqual(plans.missing(Settings()), "")
        self.assertFalse(plans.waits(Settings()))

    def test_stopping_is_told_once(self):
        lines, free = [], SimpleNamespace(claiming=True, t=Translator("en"), claim_stop=threading.Event(), rest=None,
                                          _set=lambda **_k: None, log=lambda text: lines.append(text))
        for _ in range(2):
            fc.ClaimMixin.stop_claiming(free)
        self.assertEqual(lines, [Translator("en")("stopping_free")])


if __name__ == "__main__":
    unittest.main()
