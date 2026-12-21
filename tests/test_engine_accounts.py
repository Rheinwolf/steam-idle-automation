"""Changing the Steam account behind the Qt window: order, locks, following another app."""
import importlib.util
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steam_idle import account_switch as acc, config as cfg, engine_accounts as ea, safe_store
from steam_idle.engine_extras import CARDS, ExtrasMixin
from steam_idle.engine_lifecycle import LifecycleMixin
from steam_idle.free_engine import FreeEngine
from steam_idle.headless import Engine, Options
from test_account_switch import A, B, C, Base as Files  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


class PlainEngine(ea.AccountsMixin, LifecycleMixin, ExtrasMixin, Engine):
    """The engine of the window without Qt; the library never really loads."""

    def __init__(self, settings):
        super().__init__(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None,
                         probe=lambda *_a: "ready")
        self.settings = settings
        self._protected_retry, self._new_games, self.news, self.loads = set(), {}, [], []
        self.listeners.append(lambda kind, data: self.news.append(data) if kind == "account" else None)
        self._accounts_init()
        self._lifecycle_init()
        self.free = FreeEngine(settings, tr=lambda: self.t, log=lambda _t: None, emit=lambda *_a: None)
        self._extras_init()

    def _load_library(self, then=None, **_kw):
        self.loads.append(then)

    def step(self):
        while not self.events.empty():
            self.events.get()()
        self._reap()
        self._reap_cards()
        self._accounts_tick()

    def until_free(self, seconds=15.0):
        end = time.monotonic() + seconds
        while self.account_busy and time.monotonic() < end:
            self.step()
            time.sleep(0.01)


class Run:
    """A run of games that needs a moment to stop."""
    jobs = ()
    fixed_seconds = None
    unlocked = 0
    is_paused = False

    def __init__(self):
        self._stop = threading.Event()
        self.alive = True

    def stop(self):
        self._stop.set()

    def is_alive(self):
        return self.alive

    def snapshot(self):
        return mock.Mock(completed={}, completed_unlocked={}, known_totals={})


class Base(Files):
    def setUp(self):
        super().setUp()
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(self.data)
        for p in (mock.patch.object(ea, "find_steam_folder", lambda *_a: self.steam),
                  mock.patch.object(acc, "SteamClient", lambda *_a: self.client)):
            p.start()
            self.addCleanup(p.stop)
        self.settings = cfg.load_settings()

    def make(self):
        engine = PlainEngine(self.settings)
        self.addCleanup(engine.free.close)
        return engine


class SwitchTest(Base):
    def test_waits_for_the_games_then_changes_everything(self):
        e = self.make()
        run = e.runners["playtime"] = Run()
        self.settings.max_parallel = 7
        e.switch_account(B)
        self.assertTrue(e.account_busy and e.free.held and run._stop.wait(5))
        e.step()
        self.assertEqual(self.client.calls, [], "Steam stays open while a game still runs")
        self.assertEqual(e.start_cards(), e.t("acc_busy"))
        self.assertEqual(e.free.start_claiming(), "busy")
        self.assertFalse(e.free.scan())
        run.alive = False
        e.until_free()
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.assertEqual((e.settings.steam_id, e.settings.api_key, e.done), (B, "", set()))
        self.assertIs(e.settings, self.settings)
        self.assertFalse(e.free.held)
        last = e.news[-1]
        self.assertTrue(last.done and last.good and last.changed)
        self.assertEqual(e.steam, "unknown", "Steam is asked again before anything starts")
        e.loads[-1]([])
        self.assertEqual(e._want, [], "nothing starts by itself")
        e.done.add(730)
        e.switch_account(A, lists_only=True)
        e.until_free()
        self.assertEqual((e.done, e.settings.api_key, e.settings.max_parallel), ({1, 2}, "KEY-A", 7))
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.assertFalse(e.account_moved())

    def test_carries_on_when_wanted(self):
        self.settings.account_after = "same"
        e = self.make()
        run = e.runners["playtime"] = Run()
        test = e.runners["achievements"] = Run()
        test.fixed_seconds = 120
        run.alive = test.alive = False
        e.switch_account(B)
        e.until_free()
        e.loads[-1]([])
        self.assertEqual(e._want, ["playtime"], "a two-minute test is not carried on")

    def test_nothing_changes_when_something_hangs(self):
        e = self.make()
        e.runners[CARDS] = mock.Mock(is_alive=lambda: True)
        with mock.patch.object(ea, "STOP_SECONDS", 0.0):
            e.switch_account(B)
        e.step()
        self.assertFalse(e.account_busy or e.free.held or e.news[-1].good or e.news[-1].changed)
        self.assertEqual(e.settings.steam_id, A)
        self.assert_untouched()

    def test_waits_for_the_window_too(self):
        e, busy = self.make(), [True]
        e.switch_account(B, True, lambda: busy[0])
        e.step()
        self.assertEqual(e.settings.steam_id, A)
        busy[0] = False
        e.until_free()
        self.assertEqual(e.settings.steam_id, B)

    def test_failures(self):
        e = self.make()
        e.switch_account("76561190000000000")
        self.assertFalse(e.account_busy or e.news[-1].good)
        e.switch_account(C)         # its login is not remembered
        e.until_free()
        self.assertFalse(e.account_busy or e.free.held or e.news[-1].good or e.news[-1].changed)
        self.assertEqual((e.settings.steam_id, e.done), (A, {1, 2}))
        self.assert_untouched()

    def test_follows_another_app(self):
        self.store.set_active(A)
        e = self.make()
        run = e.runners["playtime"] = Run()
        e._check_account(100.0)
        self.assertFalse(run._stop.is_set())
        self.store.swap(A, B)
        self.assertTrue(e.account_moved(), "the window must not write the old settings now")
        e._check_account(111.0)
        self.assertTrue(run._stop.wait(5) and e.free.held)
        self.assertEqual(e.settings.steam_id, A)
        e.runners.clear()
        e._check_account(122.0)
        self.assertEqual((e.settings.steam_id, e.done, len(e.loads)), (B, set(), 1))
        self.assertFalse(e.account_moved() or e.free.held)
        self.assertTrue(e.news[-1].changed)

    def test_other_app_changes_its_mind(self):
        self.store.set_active(A)
        e = self.make()
        e.runners["playtime"] = Run()
        self.store.swap(A, B)
        e._check_account(100.0)
        self.assertTrue(e.free.held)
        self.store.swap(B, A)
        e._check_account(111.0)
        self.assertFalse(e.free.held)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class WindowTest(Base):
    def test_table_switch_and_pages(self):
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
