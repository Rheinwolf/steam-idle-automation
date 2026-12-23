"""v4.4.7: window and overview first, the rest one by one; a start before a restart is not lost."""

import os
import struct
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import community_login, family, library, start_order
from steam_idle.library import Game
from steam_idle.start_order import StartOrder, Step


def settings(**kw):
    return SimpleNamespace(**{"start_order": "staged", "start_wait_seconds": 3, "start_pause_seconds": 2,
                              "start_limit_seconds": 90, **kw})


class OrderTests(unittest.TestCase):
    def order(self, s, busy=()):
        self.now, self.ran, self.busy = 100.0, [], set(busy)

        def step(name):
            return Step(name, lambda: self.ran.append(name), lambda: name in self.busy)
        return StartOrder(s, [step("login"), step("catalog"), step("profile")], clock=lambda: self.now)

    def at(self, order, second, ready=True):
        self.now = 100.0 + second
        order.tick(ready)
        return list(self.ran)

    def test_one_after_the_other_with_pauses(self):
        o = self.order(settings(), busy={"login"})
        self.assertEqual(self.at(o, 10, ready=False), [])
        self.assertEqual(self.at(o, 20), [])                       # overview is there: 3 s pause
        self.assertEqual(self.at(o, 23), ["login"])
        self.assertTrue(o.holds("catalog"))
        self.assertFalse(o.holds("login"))
        self.assertEqual(self.at(o, 40), ["login"])                 # still busy
        self.busy.clear()
        self.assertEqual(self.at(o, 41), ["login"])
        self.assertEqual(self.at(o, 43), ["login", "catalog"])
        self.at(o, 44)
        self.assertEqual(self.at(o, 46), ["login", "catalog", "profile"])
        self.at(o, 47)
        self.assertTrue(o.done)

    def test_goes_on_without_the_overview_and_past_a_hanging_part(self):
        o = self.order(settings(start_wait_seconds=0, start_pause_seconds=0), busy={"login"})
        self.assertEqual(self.at(o, 89, ready=False), [])
        self.assertEqual(self.at(o, 90, ready=False), ["login"])
        self.assertEqual(self.at(o, 149, ready=False), ["login"])
        self.assertEqual(self.at(o, 151, ready=False), ["login", "catalog"])

    def test_everything_at_once(self):
        o = self.order(settings(start_order="together"))
        self.assertEqual(self.at(o, 0, ready=False), ["login", "catalog", "profile"])
        self.assertTrue(o.done)

    def test_a_broken_part_does_not_stop_the_next(self):
        ran = []
        o = StartOrder(settings(start_order="together"), [Step("a", lambda: 1 / 0), Step("b", lambda: ran.append(1))])
        o.tick(True)
        self.assertEqual(ran, [1])

    def test_settings_are_checked(self):
        import json
        from steam_idle.config import load_settings
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "config.json"
            path.write_text(json.dumps({"start_order": "x", "start_wait_seconds": 999, "start_pause_seconds": "y",
                                        "start_limit_seconds": 1}), encoding="utf-8")
            got = load_settings(path)
        self.assertEqual((got.start_order, got.start_wait_seconds, got.start_pause_seconds, got.start_limit_seconds),
                         ("staged", 120, 2, 10))
        self.assertEqual(start_order.clamp("start_wait_seconds", "7,5"), 7)


class LoginTests(unittest.TestCase):
    STORE = "76561190000000001||" + ".".join(("e30", "eyJhdWQiOlsid2ViOnN0b3JlIl19", "x"))   # aud: web:store

    def setUp(self):
        community_login.forget()
        self.addCleanup(community_login.forget)

    def test_nobody_waits_for_the_invisible_browser(self):
        fetch = mock.Mock(return_value="")
        with community_login.without_browser() as skipped:
            self.assertEqual(community_login.secure_for(self.STORE, fetch), self.STORE)
            self.assertTrue(skipped())
        fetch.assert_not_called()
        community_login.secure_for(self.STORE, fetch)
        fetch.assert_called_once()
        with community_login.without_browser() as skipped:       # tried a moment ago: no need to ask again
            community_login.secure_for(self.STORE, fetch)
            self.assertFalse(skipped())

    def test_the_library_keeps_the_known_family_and_asks_later(self):
        later, share = mock.Mock(), mock.Mock()

        def refresh(*_a, **_k):
            community_login.secure_for(self.STORE, mock.Mock(side_effect=AssertionError("browser")))
            return family.DENIED, share
        s = SimpleNamespace()
        with mock.patch.object(family, "refresh", refresh), mock.patch.object(family, "options_from", lambda _s: {}), \
                mock.patch.object(family, "apply_to_library", lambda games, sh, *_a: [games, sh]), \
                mock.patch.object(family, "set_current") as current:
            self.assertEqual(family.library_hook(s, Path("."), None, later=later)("7", [], set()), [[], share])
        later.assert_called_once()
        current.assert_called_once_with(family.MEMBER, share)


class ProtectedTests(unittest.TestCase):
    @staticmethod
    def schema(appid, field):
        def sub(name, body):
            return b"\x00" + name + b"\x00" + body + b"\x08"
        bit = b"\x01name\x00ACH\x00" + field
        return sub(str(appid).encode(), sub(b"stats", sub(b"1", sub(b"bits", sub(b"0", bit))))) + b"\x08"

    def test_quick_look_finds_the_same_as_the_parser(self):
        fields = [b"", *(b"\x02permission\x00" + struct.pack("<i", n) for n in (0, 1, 2, 3, 4, 5, 8, 32, 33, 256, 258)),
                  *(b"\x01permission\x00" + n + b"\x00" for n in (b"0", b"1", b"2", b"12", b"30"))]
        with tempfile.TemporaryDirectory() as d:
            stats = Path(d) / "appcache" / "stats"
            stats.mkdir(parents=True)
            want = {}
            for appid, field in enumerate(fields, 10):
                blob = self.schema(appid, field)
                (stats / f"UserGameStatsSchema_{appid}.bin").write_bytes(blob)
                names, total = library.parse_protected_achievements(blob, appid)
                self.assertEqual(total, 1)
                if names:
                    want[appid] = 1
            self.assertEqual(library.read_protected_counts(Path(d)), want)
            self.assertGreater(len(want), 5)


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "No display available")
class WindowTests(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        import tkinter.messagebox as mb
        from steam_idle import app as app_mod, config as cfg
        from steam_idle.config import Settings, save_settings
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.release = threading.Event()
        self.reads = 0

        def fetch(*_a, **_k):
            self.reads += 1
            self.release.wait(10)
            return [Game(10, "Ten", 5, True, "game")]
        for target, name, value in (
                *((mb, n, lambda *a, **k: None) for n in ("showerror", "showwarning", "showinfo")),
                (app_mod, "fetch_library", fetch), (app_mod, "fetch_achievement_progress", lambda *a, **k: {}),
                (app_mod.App, "_dll", lambda _s: "dll"), (app_mod.App, "_new_scheduler", mock.Mock()),
                (app_mod.App, "_run_playtime", mock.Mock()),
                (app_mod.App, "_maybe_start_catalog", mock.Mock()),
                (app_mod.App, "_restore_login_from_profile", mock.Mock())):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        save_settings(Settings(language="en"))
        self.root = tk.Tk()
        app_mod.apply_theme(self.root)
        self.app = app_mod.App(self.root)
        self.addCleanup(self._close)

    def _close(self):
        import gc
        self.release.set()
        self.pump(lambda: not self.app.loading)
        self.app._closing = True
        self.root.destroy()
        del self.app
        gc.collect()

    def pump(self, until, seconds=8.0):
        end = time.monotonic() + seconds
        while not until() and time.monotonic() < end:
            self.root.update()
            time.sleep(0.01)
        return until()

    def test_a_start_that_waits_for_the_library_is_a_wish(self):
        app = self.app
        app.on_start()
        self.assertEqual(list(app._start_wishes), ["playtime"])     # what _restart_with hands over
        self.release.set()
        self.assertTrue(self.pump(lambda: app._run_playtime.called))
        self.assertEqual(app._start_wishes, {})

    def test_stop_everything_calls_the_wish_off(self):
        app = self.app
        app.on_start()
        app._stop_all(ask=False)
        self.assertEqual(app._start_wishes, {})                     # the next version does not start it either
        self.release.set()
        self.assertTrue(self.pump(lambda: not app.loading))
        self.pump(lambda: False, 0.3)
        app._run_playtime.assert_not_called()

    def test_background_loops_wait_until_the_news_are_drawn(self):
        from steam_idle import give_way
        self.addCleanup(give_way.window_rests)
        seen = []
        self.app.events.put(("call", lambda: seen.append(give_way._working)))
        self.assertTrue(self.pump(lambda: seen))
        self.assertEqual(seen, [True])
        self.assertTrue(self.pump(lambda: not give_way._working))

    def test_a_closing_window_starts_nothing(self):
        app = self.app
        app.on_start()
        app._closing_for_update = True
        self.release.set()
        self.assertTrue(self.pump(lambda: not app.loading))
        self.pump(lambda: False, 0.3)
        app._run_playtime.assert_not_called()
        self.assertEqual(list(app._start_wishes), ["playtime"])

    def test_a_fresh_library_is_not_read_twice(self):
        app = self.app
        self.release.set()
        self.assertTrue(self.pump(lambda: app.games is not None and not app.loading))
        app._start_when_loaded("playtime", "dll", fresh_is_enough=True)
        self.assertTrue(app._run_playtime.called)
        self.assertEqual(self.reads, 1)

    def test_the_rest_waits_for_the_overview(self):
        app = self.app
        app.settings.start_wait_seconds = app.settings.start_pause_seconds = 0
        self.pump(lambda: False, 1.5)
        app._restore_login_from_profile.assert_not_called()
        app._maybe_start_catalog.assert_not_called()
        self.release.set()
        self.assertTrue(self.pump(lambda: app._start_order.done, 12))
        app._restore_login_from_profile.assert_called_once()
        self.assertTrue(app._maybe_start_catalog.called)

    def test_the_settings_page_is_laid_out_when_it_opens(self):
        app = self.app
        self.pump(lambda: bool(app._settings_width))
        self.assertGreater(app._settings_width, 0)
        app.tabs.select(app.settings_tab)
        self.assertTrue(self.pump(lambda: app._settings_width == 0 and app._settings_ncols > 0))

    def test_options_are_saved(self):
        from steam_idle.config import load_settings
        app = self.app
        app.vars["start_order"].set(app._so_labels["together"])
        app.vars["start_wait_seconds"].set("11")
        app._so_changed()
        got = load_settings()
        self.assertEqual((got.start_order, got.start_wait_seconds), ("together", 11))


if __name__ == "__main__":
    unittest.main()
