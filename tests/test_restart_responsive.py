"""v3.9.9: after an update the window stays usable, shows the running games and opens on its monitor."""

import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, catalog, handoff, price_target, window_memory


class GentleLoadTests(unittest.TestCase):
    def setUp(self) -> None:
        cache_store.set_memory_only(False)
        cache_store.close_all()
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.path = self.dir / "steam_catalog.json"

    def tearDown(self) -> None:
        cache_store.close_all()
        cache_store.set_memory_only(False)
        self._tmp.cleanup()

    def test_gentle_load_reads_the_same_as_the_normal_one(self) -> None:
        doc = {"v": 2, "name": "Ä", "apps": {str(i): {"n": f"App {i}", "a": i % 7} for i in range(1500, 0, -1)},
               "counts": {str(i): i for i in range(1, 900)}, "odd": {"x": -5, "y": 1.5, "z": None, "10": "٣"}}
        cache_store.save(self.path, doc)
        normal = cache_store.load(self.path)
        gentle = cache_store.load(self.path, gentle=True)
        self.assertEqual(normal, doc)
        self.assertEqual(gentle, normal)
        self.assertEqual([list(v) for v in gentle.values() if isinstance(v, dict)],
                         [list(v) for v in normal.values() if isinstance(v, dict)])
        self.assertEqual(cache_store.load(self.dir / "missing.json", {"d": 1}, gentle=True), {"d": 1})

    def test_gentle_load_works_in_memory_mode(self) -> None:
        cache_store.set_memory_only(True)
        cache_store.save(self.path, {"apps": {"1": 2}})
        self.assertEqual(cache_store.load(self.path, gentle=True), {"apps": {"1": 2}})

    def test_load_entries_reads_only_the_wanted_ones(self) -> None:
        cache_store.save(self.path, {"prices": {str(i): {"p": i} for i in range(3000)}, "other": {"5": 1}})
        self.assertEqual(cache_store.load_entries(self.path, "prices", [5, "2999", 4711]),
                         {"5": {"p": 5}, "2999": {"p": 2999}})
        self.assertEqual(len(cache_store.load_entries(self.path, "prices", range(2500))), 2500)
        self.assertEqual(cache_store.load_entries(self.path, "prices", []), {})
        self.assertEqual(cache_store.load_entries(self.dir / "missing.json", "prices", [1]), {})

    def test_overview_still_lists_the_caches(self) -> None:
        cache_store.save(self.path, {"apps": {"1": 1, "2": 2}})
        self.assertIn("steam_catalog", " ".join(cache_store.info(self.dir)))

    def test_price_cache_for_own_games_only(self) -> None:
        path = self.dir / "price_cache.json"
        price_target.save_cache(path, {i: price_target.StorePrice(final=i, regular=i) for i in range(1, 50)})
        whole = price_target.load_cache(path)
        self.assertEqual(len(whole), 49)
        self.assertEqual(price_target.load_cache(path, [3, 7, 999]), {3: whole[3], 7: whole[7]})


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "No display available")
class RestartWindowTests(unittest.TestCase):
    def setUp(self) -> None:
        import tkinter as tk
        import tkinter.messagebox as mb
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings

        self._tmp = tempfile.TemporaryDirectory()
        self._cfg, self._dir = cfg, cfg.DATA_DIR
        for name in ("showerror", "showwarning", "showinfo", "askyesno", "askokcancel"):
            p = mock.patch.object(mb, name, lambda *a, **k: None)
            p.start()
            self.addCleanup(p.stop)
        cfg.set_data_dir(Path(self._tmp.name))
        save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", language="en",
                               check_updates=False), cfg.CONFIG_FILE)
        self.root = tk.Tk()
        apply_theme(self.root)
        self.app = App(self.root)

    def tearDown(self) -> None:
        self.root.update()
        self.root.destroy()
        cache_store.close_all()
        self._cfg.set_data_dir(self._dir)
        try:
            self._tmp.cleanup()
        except OSError:
            pass  # Windows: a background thread may still hold a file

    def _takeover(self, claimed: int = 2) -> None:
        jobs = [handoff.HandoffJob(mode="idle", appid=10 + i, name=f"G{i}", pid=1, created="1", stop_file="x",
                                   seconds=0, started_wall=0.0) for i in range(claimed)]
        data = handoff.Handoff("python", 1, time.time(), "3.9.6", jobs, ["playtime"])
        with mock.patch.object(sys, "argv", ["app", "--after-update", "99"]), \
                mock.patch.object(handoff, "load_app_handoff", return_value=data), \
                mock.patch("steam_idle.self_update.parse_after_update", return_value=(99, None)), \
                mock.patch.object(handoff, "same_process", return_value=True), \
                mock.patch.object(handoff, "claim_worker", return_value=True), \
                mock.patch.object(self.app, "_autostart_resume"):
            self.app._self_update_init()

    def test_games_of_the_old_version_are_shown_until_they_are_adopted(self) -> None:
        app = self.app
        self._takeover()
        self.assertIn("2", app.pill.cget("text"))
        self.assertIn("taken over", app.pill.cget("text"))
        self.assertTrue(app.card_vars["card_running"].get().startswith("2 / "))
        self.assertTrue(app.btn["start"].instate(["disabled"]))   # a second start would run the games twice
        app._end_takeover("playtime")
        self.assertEqual(app.pill.cget("text"), app.t("pill_idle"))
        self.assertTrue(app.btn["start"].instate(["!disabled"]))

    def test_the_login_is_not_restored_twice(self) -> None:
        """v4.2.4: Free Packages goes on after an update and gets the login that is not saved by itself."""
        from steam_idle import app as app_module
        app = self.app
        app.settings.free_sessionid = app.settings.free_steam_login_secure = ""
        with mock.patch.object(app_module, "refresh_steam_cookies_headless",
                               return_value=app_module.LoginCaptureResult(ok=False, reason="no")) as refresh:
            app.pipeline_active = True
            app._restore_login_from_profile()
            self.assertFalse(app._login_active)
            app.pipeline_active = False
            app._restore_login_from_profile()
            self.assertTrue(app._login_active)
            end = time.monotonic() + 10
            while app._login_active and time.monotonic() < end:
                self.root.update()
                time.sleep(0.01)
        self.assertEqual(refresh.call_count, 1)

    def test_nobody_is_asked_after_an_update(self) -> None:
        from steam_idle import app as app_module
        app = self.app
        app.settings.free_sessionid, app.settings.free_steam_login_secure = "sid", "secure"
        app.vars["free_sessionid"].set("sid")
        app.vars["free_steam_login_secure"].set("secure")
        app.vars["free_use_store_search"].set(False)
        with mock.patch.object(app_module.messagebox, "showwarning") as box:
            app._carry_on_free(handoff.free_note(None))
        box.assert_not_called()
        self.assertFalse(app.pipeline_active)

    def test_free_packages_let_an_update_through_and_go_on(self) -> None:
        """v4.2.3: it ran for days and every automatic update waited for its end."""
        from steam_idle import app as app_module
        app = self.app
        app.settings.free_sessionid, app.settings.free_steam_login_secure = "sid", "secure"
        app.vars["free_sessionid"].set("sid")
        app.vars["free_steam_login_secure"].set("secure")
        app.vars["free_cooldown_probe_enabled"].set(False)
        app._free_catalog_items = [app_module.FreeItem(appid=1, subid=2, name="One")]
        app._free_scan_complete = True
        batches = []
        looked = threading.Event()      # the limit only comes once "busy" was seen, also on a slow machine

        looked = threading.Event()      # the first batch lasts until the test has seen it at work

        def batch(*_a, **_kw):
            looked.wait(10)
            batches.append(time.time())
            looked.wait(10)
            return app_module.BatchClaimStats(rate_limited=True, rate_limit_reason="limit")

        def spin(check) -> bool:
            end = time.monotonic() + 10
            while time.monotonic() < end and not check():
                self.root.update()
                time.sleep(0.01)
            return bool(check())

        with mock.patch.object(app_module, "claim_free_batch", batch), \
                mock.patch.object(app_module, "verify_session", return_value=(True, "me")), \
                mock.patch.object(app, "_load_free_cache_for_current_filter"), \
                mock.patch.object(app, "_refresh_store_userdata"):
            app.on_start_pipeline()
            self.assertTrue(app._tied_up())                 # packages are being added: wait a moment
            looked.set()
            self.assertTrue(spin(lambda: app._free_rest))
            self.assertFalse(app._tied_up())                # Steam's limit: the good moment
            note = handoff.read_free_note(app._restart_extra())
            self.assertGreater(note["until"], time.time() + 60)
            self.assertEqual(note["reason"], "limit")
            app.pipeline_stop.set()
            self.assertTrue(spin(lambda: not app.pipeline_active))
            self.assertIsNone(app._free_note())

            before = len(batches)
            until = time.time() + 1.5
            app._carry_on_free({**note, "until": until, "claimed": 5})
            self.assertEqual(app._free_session_claimed, 5)
            self.assertAlmostEqual(app._free_rest["until"], until, places=2)
            self.assertTrue(spin(lambda: len(batches) > before))
            self.assertGreaterEqual(batches[-1], until - 0.1)
            app.pipeline_stop.set()
            self.assertTrue(spin(lambda: not app.pipeline_active))

    def test_without_an_update_nothing_changes(self) -> None:
        self.assertEqual(self.app._takeover_count("playtime"), 0)
        self.assertEqual(self.app.pill.cget("text"), self.app.t("pill_idle"))

    def test_catalog_is_read_in_a_thread_and_a_click_waits_for_it(self) -> None:
        app, real, threads = self.app, catalog.SteamCatalog, []
        app._catalog = app._catalog_loader = None

        def slow(path, gentle=False):
            threads.append(threading.current_thread() is threading.main_thread())
            time.sleep(0.2)
            return real(path)

        done = []
        with mock.patch.object(catalog, "SteamCatalog", slow):
            started = time.monotonic()
            app._load_catalog_async(lambda: done.append(1))
            self.assertLess(time.monotonic() - started, 0.15)   # the window goes on
            self.assertIsNotNone(app._ensure_catalog())
        self.assertEqual(threads, [False])   # read once, not in the window thread
        end = time.monotonic() + 3
        while not done and time.monotonic() < end:
            self.root.update()
            time.sleep(0.01)
        self.assertEqual(done, [1])

    def test_window_is_moved_before_it_is_maximized_and_corrected(self) -> None:
        app, calls = self.app, []
        with mock.patch.object(app.root, "geometry", lambda g=None: calls.append(g)), \
                mock.patch.object(app.root, "update_idletasks", lambda: calls.append("idle")), \
                mock.patch.object(app.root, "state", lambda s=None: calls.append(s)), \
                mock.patch("steam_idle.window_memory.on_other_monitor", side_effect=[False, True]):
            app._apply_zoomed((2000, 100, 1200, 800))
            self.assertEqual(calls, ["1200x800+2000+100", "idle", "zoomed", "idle"])
            calls.clear()
            app._apply_zoomed((2000, 100, 1200, 800))
        self.assertEqual(calls[-4:], ["normal", "1200x800+2000+100", "idle", "zoomed"])

    # -- v4.2.9: the update came while the window was minimized --------------------------------
    MAIN = window_memory.Monitor(0, 0, 3840, 2160, primary=True, name="main")
    RIGHT = window_memory.Monitor(3840, 103, 2560, 1440, name="right")

    def _save(self, state: str, back=None, spot=None) -> "window_memory.WindowState":
        app, saved = self.app, []
        app.settings.remember_window = True
        app._win_normal, app._win_spot = (4426, 103, 1202, 775), spot
        with mock.patch.object(app.root, "state", lambda s=None: state), \
                mock.patch.object(window_memory, "minimized_from_maximized", lambda _r: back), \
                mock.patch.object(window_memory, "list_monitors", lambda *_a: [self.MAIN, self.RIGHT]), \
                mock.patch.object(window_memory, "save", lambda _p, st: saved.append(st) or True):
            app._save_window_state()
        return saved[0]

    def test_minimized_window_is_remembered_the_way_it_comes_back(self) -> None:
        self.app._win_shown = "normal"
        self.assertEqual(self._save("iconic", back=True).state, "zoomed")      # Windows says so
        self.assertEqual(self._save("iconic", back=False).state, "normal")
        self.app._win_shown = "zoomed"
        self.assertEqual(self._save("iconic").state, "zoomed")                 # nobody says: as last seen
        self.assertEqual(self._save("iconic").monitor, "right")

    def test_maximized_window_moved_to_another_monitor_is_remembered_there(self) -> None:
        st = self._save("zoomed", spot=(0, 0, 3840, 2100))
        self.assertEqual((st.monitor, st.x, st.y, st.w, st.h), ("main", 586, 0, 1202, 775))
        self.assertEqual(self._save("zoomed", spot=(3840, 103, 2560, 1400)).monitor, "right")

    def test_small_window_is_moved_before_it_can_be_minimized(self) -> None:
        app, order = self.app, []
        app.settings.remember_window = True
        saved = window_memory.WindowState(4426, 103, 1202, 775, "normal", "right", [3840, 103, 2560, 1440])
        with mock.patch.object(window_memory, "load", lambda _p: saved), \
                mock.patch.object(window_memory, "list_monitors", lambda *_a: [self.MAIN, self.RIGHT]), \
                mock.patch.object(app.root, "geometry", lambda g=None: order.append(g)), \
                mock.patch.object(app.root, "after", lambda ms, f=None, *a: order.append((ms, f))):
            app._window_init()
        self.assertEqual(order, ["1202x775+4426+103", (50, app.root.update_idletasks)])

    def test_hiding_next_to_the_clock_saves_the_place_first(self) -> None:
        app, seen = self.app, []
        with mock.patch.object(app, "_save_window_state", lambda: seen.append(app._in_tray)), \
                mock.patch.object(app, "_tray_sync", lambda: None):
            app._tray_icon = None
            self.assertFalse(app._hide_to_tray())
        self.assertEqual(seen, [False])

    @unittest.skipUnless(sys.platform == "win32", "Windows only")
    def test_real_windows_window_minimized_while_maximized(self) -> None:  # pragma: no cover - Windows CI
        app = self.app
        app.settings.remember_window = True
        for state in ("zoomed", "normal"):
            app.root.deiconify()
            app.root.state(state)
            app.root.update()
            app.root.iconify()
            app.root.update()
            self.assertEqual(app.root.state(), "iconic")
            self.assertEqual(window_memory.minimized_from_maximized(app.root), state == "zoomed")
            self.assertEqual(app._window_state_name(), state)


if __name__ == "__main__":
    unittest.main()
