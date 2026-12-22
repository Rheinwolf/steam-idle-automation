"""The page "Steam accounts" of the Qt window with a fake Steam."""
import importlib.util
import os
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steam_idle import cache_store, safe_store
from test_account_switch import A, B, C  # noqa: E402
import test_engine_accounts as base  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class WindowTest(base.Base):
    def test_table_switch_and_pages(self):
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import part_accounts, window as qw
        from steam_idle.qt_ui.live import QtEngine
        app = QApplication.instance() or QApplication([])
        self.settings.language, self.settings.name_filter, self.settings.max_parallel = "en", "portal", 7
        self.store._make_folder(B)
        safe_store.atomic_write_json(self.store.file(B, "settings.json"),
                                     {"settings": {"name_filter": "half", "max_parallel": 2}})
        with mock.patch.object(qw.MainWindow, "_begin", lambda _s: None), \
                mock.patch.object(QtEngine, "_load_library") as load, \
                mock.patch.object(part_accounts, "ask", return_value=True) as ask:
            win = qw.MainWindow(self.settings, Translator("en"))
            engine = win.live.engine
            try:
                win.show()
                win.open_settings("accounts")
                part = win.settings_page.pages["accounts"].parts()["accounts"]
                self.assertEqual([a.steam_id for a in part.accounts], [A, C, B])
                self.assertTrue(part.table.isColumnHidden(part_accounts.LOGIN))
                part.table.selectRow(1)
                self.assertFalse(part.switch_btn.isEnabled(), "not remembered")
                part.table.selectRow(0)
                self.assertFalse(part.lists_btn.isEnabled(), "already loaded")
                part.table.selectRow(2)
                win.set_option("max_parallel", 6)       # typed right before: still belongs to A
                part.switch_btn.click()
                self.assertEqual(ask.call_count, 1)
                dialog = win.account_dialog
                dialog.reject()
                self.assertIs(win.account_dialog, dialog, "Esc does not uncover the window")
                end = time.monotonic() + 20
                while win.account_dialog is not None and time.monotonic() < end:
                    app.processEvents()
                    while not engine.events.empty():
                        engine.events.get()()
                    if engine.account_busy:
                        engine._tick(time.monotonic())
                    time.sleep(0.01)
                app.processEvents()
                self.assertIsNone(win.account_dialog)
                self.assertEqual(self.client.calls, ["close", "start silent"])
                self.assertEqual((self.settings.steam_id, self.settings.name_filter), (B, "half"))
                self.assertEqual(win.overview.search.text(), "half", "the old search is not written back")
                self.assertEqual(win.overview.slots.value(), 2)
                self.assertTrue(load.called)
                self.assertEqual(part.owner, B)
                self.store.swap(B, A)
                win._changed.add("max_parallel")
                win._save()
                self.assertEqual((self.get("config.json")["steam_id"], self.get("config.json")["max_parallel"]), (A, 6))
                win._save_timer.stop()
            finally:
                engine.free.close()
                win._leaving = True
                win.close()
                win.deleteLater()
                app.processEvents()


if __name__ == "__main__":
    unittest.main()
