"""v4.4.0: one button stops everything, the other also ends the program."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import handoff, stop_all as sa
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.i18n import TEXTS
from steam_idle.i18n_stop_all import LANGS, _ROWS
from steam_idle.library import Game

ROOT = Path(__file__).resolve().parent.parent
CC = shutil.which("gcc") or shutil.which("cc")
SHARED = json.loads((ROOT / "tests/fixtures/shared/stop_all.json").read_text(encoding="utf-8"))
FULL = sa.normalize_options({})


class RuleTests(unittest.TestCase):
    def test_shared_cases(self) -> None:
        self.assertEqual(FULL, SHARED["defaults"])
        for case in SHARED["normalize"]:
            self.assertEqual(sa.normalize_options(case["in"]), {**SHARED["defaults"], **case["out"]}, case["in"])

    def test_settings_have_the_same_defaults_and_survive_the_file(self) -> None:
        self.assertEqual(sa.options_from(Settings()), FULL)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(stop_all_hold="minutes", stop_all_parts=["scans", "free", "x"],
                                   stop_quit_wait_seconds=500), path)
            got = load_settings(path)
        self.assertEqual((got.stop_all_hold, got.stop_all_parts, got.stop_quit_wait_seconds),
                         ("minutes", ["free", "scans"], 120))

    def test_when_to_ask(self) -> None:
        self.assertEqual([sa.must_ask(w, r) for w in sa.ASKS for r in (False, True)],
                         [False, False, False, True, True, True])

    def test_rest_until_something_is_started_by_hand(self) -> None:
        hold = sa.Hold()
        hold.begin(["playtime", "free"], FULL, 100.0)
        self.assertTrue(hold.blocks("free"))
        self.assertFalse(hold.blocks("cards"))
        self.assertFalse(hold.over(10**9))
        self.assertFalse(hold.by_hand("cards"))
        self.assertTrue(hold.by_hand("playtime"))
        self.assertFalse(hold.active)

    def test_rest_for_minutes_and_no_rest(self) -> None:
        hold = sa.Hold()
        hold.begin(sa.PARTS, {**FULL, "stop_all_hold": "minutes", "stop_all_hold_minutes": 2}, 100.0)
        self.assertFalse(hold.over(219.0))
        self.assertTrue(hold.over(220.0))
        self.assertFalse(hold.over(221.0))      # told once
        hold.begin(sa.PARTS, {**FULL, "stop_all_hold": "none"}, 100.0)
        self.assertFalse(hold.active)

    def test_rest_goes_along_into_a_new_version(self) -> None:
        for mode, until in (("manual", float("inf")), ("minutes", 1000.0 + 3500.0)):
            hold, fresh = sa.Hold(), sa.Hold()
            hold.begin(["cards"], {**FULL, "stop_all_hold": mode}, 0.0)
            note = json.loads(json.dumps(hold.note(100.0)))
            self.assertTrue(fresh.restore(note, 1000.0))
            self.assertEqual((fresh.parts, fresh.until), (frozenset(["cards"]), until))
        for bad in (None, 5, {}, {"parts": "x", "seconds": 1}, {"parts": ["cards"], "seconds": "x"},
                    {"parts": ["cards"], "seconds": float("nan")}):
            self.assertFalse(sa.Hold().restore(bad, 0.0))

    def test_every_text_in_every_language(self) -> None:
        for key, row in _ROWS.items():
            self.assertEqual(len(row), len(LANGS), key)
            fields = {name for name in ("{n}", "{time}", "{parts}") if name in row[0]}
            for lang, text in zip(LANGS, row):
                self.assertTrue(text.strip(), (key, lang))
                self.assertEqual({f for f in ("{n}", "{time}", "{parts}") if f in text}, fields, (key, lang))
                self.assertEqual(TEXTS[lang][key], text)


@unittest.skipUnless(CC and sys.platform != "win32" and os.environ.get("DISPLAY"), "needs a C compiler and a display")
class ClassicWindowTests(unittest.TestCase):
    """The real window with real worker processes; only Steam itself is a small stand-in."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.lib_dir = Path(tempfile.mkdtemp())
        cls.dll = str(cls.lib_dir / "fake.so")
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", cls.dll,
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.lib_dir, ignore_errors=True)

    def setUp(self) -> None:
        import tkinter as tk
        import tkinter.messagebox as mb
        from steam_idle import app as app_mod, config as cfg
        self.cfg, self.tmp, self.old_dir = cfg, tempfile.mkdtemp(), cfg.DATA_DIR
        cfg.set_data_dir(Path(self.tmp))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.addCleanup(cfg.set_data_dir, self.old_dir)
        self.asked: list[str] = []
        for name in ("showerror", "showwarning", "showinfo", "askyesno"):
            p = mock.patch.object(mb, name, lambda *a, _q=name == "askyesno", **k: self.asked.append(a[1]) if _q else None)
            p.start()
            self.addCleanup(p.stop)
        p = mock.patch("steam_idle.control.find_running", return_value=None)
        self.find_running = p.start()
        self.addCleanup(p.stop)
        save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", language="en", api_key="",
                               catalog_cache=False, check_updates=False), cfg.CONFIG_FILE)
        self.root = tk.Tk()
        app_mod.apply_theme(self.root)
        self.app = app_mod.App(self.root)
        self.app._dll = lambda: self.dll
        self.gone = False
        real = self.app._finish_destroy

        def destroyed() -> None:
            self.gone = True
            real()
        self.app._finish_destroy = destroyed
        self.addCleanup(lambda: None if self.gone else self.app.on_close(defer_destroy_ms=0, ask=False))
        self.pump(0.3)

    def pump(self, seconds: float, until=lambda: False) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end and not self.gone:
            if until():
                return True
            self.root.update()
            time.sleep(0.02)
        return until()

    def play(self, *ids: int) -> list:
        self.app.settings.max_parallel = 8
        self.app._run_playtime(self.app._new_scheduler([Game(i, f"g{i}") for i in ids], self.dll, seconds=600))
        sched = self.app.playtime_scheduler
        self.assertTrue(self.pump(15, lambda: len(sched.jobs) == len(ids)))
        return [j.process for j in sched.jobs]

    def test_stop_everything_ends_the_games_and_keeps_the_window(self) -> None:
        from steam_idle import autostart
        games = self.play(480, 570)
        autostart.mark_running("playtime")
        farmer = SimpleNamespace(stop=mock.Mock(), running_appids=lambda: set())
        tool = mock.Mock()
        self.app._stop_tools["keys"] = (tool, lambda: False)
        self.app.card_farmer = farmer
        self.app._stop_buttons["stop"].invoke()
        self.app.card_farmer = None
        self.assertTrue(self.pump(25, lambda: self.app.playtime_scheduler is None))
        self.pump(1.0)
        self.assertTrue(all(p.poll() is not None for p in games))
        farmer.stop.assert_called()
        tool.assert_called_once()
        self.assertEqual(self.app.status.get(), "Everything has stopped.")
        self.assertIn("rest until you start", self.app._stop_bar_text.get())
        self.assertEqual(autostart.resume_modes(), [])
        self.assertEqual(self.asked, [])
        self.assertFalse(self.gone)

    def test_unticked_parts_and_new_starts_do_not_count_as_stopping(self) -> None:
        self.app.settings.stop_all_parts = ["free"]
        games = self.play(480)
        self.app._stop_all()
        self.assertEqual((self.app._stop_counts()["playtime"], self.app._stop_left()), (1, 0))
        self.assertIsNone(games[0].poll())
        self.app.settings.stop_all_parts = ["playtime"]
        self.app._stop_all()
        self.assertEqual(self.app._stop_left(), 1)
        self.app._stop_by_hand("playtime")
        self.assertEqual(self.app._stop_left(), 0)
        self.assertTrue(self.pump(25, lambda: self.app.playtime_scheduler is None))

    def test_schedule_stays_quiet_until_the_user_starts_something(self) -> None:
        started = []
        self.app._schedule_start = started.append
        self.app.settings.schedule_enabled = True
        self.app.settings.schedule_rules = [{"days": list(range(7)), "start": "00:00", "end": "24:00",
                                             "modes": ["playtime"], "enabled": True}]
        self.app.settings.schedule_modes = {"playtime": {"auto_start": True, "outside": "stop"}}
        self.app._stop_all()
        self.app._schedule_watcher.reset()
        self.app._schedule_first = True
        self.app._check_schedule(time.monotonic(), force=True)
        self.assertEqual(started, [])
        self.app._stop_by_hand("achievements")
        self.assertFalse(self.app._stop_hold.active)
        self.app._check_schedule(time.monotonic(), force=True)
        self.assertEqual(started, ["playtime"])

    def test_what_came_since_the_button_was_planned_listens_too(self) -> None:
        from steam_idle import collection_extras
        app, desk, look = self.app, SimpleNamespace(stop=mock.Mock(), busy="load"), mock.Mock(return_value=True)
        app.inventory_page.desk = desk
        self.assertEqual(app._stop_counts()["tools"], 1)
        app.settings.free_live = True
        app.settings.free_sessionid = app.settings.free_steam_login_secure = "x"
        app._run_free_watch, app._ff_playing_now, app._fl.look_now = mock.Mock(), lambda: False, look
        app._fl.next_at = 0.0
        restarted = []
        app._stop_all()
        desk.stop.assert_called_once()
        desk.busy = ""
        with mock.patch("steam_idle.free_live.env_disabled", return_value=False):
            app._fl.tick()
            app._fl_claim([SimpleNamespace(key="sub:1")])
            app.playtime_scheduler = SimpleNamespace(restart_games=lambda ids: restarted.append(ids) or 1)
            self.assertEqual(app._tripwire._restart([480]), 0)
            app.playtime_scheduler = None
            look.assert_not_called()
            app._run_free_watch.assert_not_called()
            app._stop_resume()
            app._fl.tick()
        look.assert_called_once()
        app._fl_claim([SimpleNamespace(key="sub:1")])
        app._run_free_watch.assert_called_once()
        self.assertEqual(restarted, [])
        app.inventory_page.desk = None

        run = collection_extras.Run({"proton": [1]})        # the preview must not ask again by itself
        extras = SimpleNamespace(tried={"beat": set(), "proton": set()}, errors={}, s=app.settings)
        run.halt()
        collection_extras.Extras.done(extras, run)
        self.assertEqual((run.stopped, extras.tried["proton"]), (True, {1}))

    def test_a_start_that_waits_for_the_library_is_called_off(self) -> None:
        waiting = []
        self.app._load_library = lambda then, **_kw: waiting.append(then)
        self.app._start_run = mock.Mock()
        self.app._autostart_resume(["playtime"])
        self.app._stop_all()
        waiting.pop()([])
        self.app._start_run.assert_not_called()
        self.app._remote_do("playtime_start", {})       # started again by hand
        self.assertFalse(self.app._stop_hold.active)
        waiting.pop()([])
        self.app._start_run.assert_called_once()

    def test_games_handed_over_by_the_old_version_are_stopped_too(self) -> None:
        stop_file = Path(tempfile.mkdtemp(prefix="steam_idle_")) / "stop_480"
        self.addCleanup(shutil.rmtree, stop_file.parent, True)
        sleeper = subprocess.Popen(["sleep", "60"])
        self.addCleanup(sleeper.kill)
        job = SimpleNamespace(mode="idle", pid=sleeper.pid, created=handoff.pid_created(sleeper.pid), stop_file=str(stop_file))
        self.app._handoff = SimpleNamespace(jobs=[job], jobs_for=lambda mode: [job] if mode == "idle" else [])
        self.app._takeover_running = {"playtime": 1}
        self.app._stop_all()
        self.assertEqual(stop_file.read_text(), "stop")
        self.assertEqual(self.app._takeover_count("playtime"), 0)
        self.assertEqual(self.app._stop_counts()["playtime"], 1)
        sleeper.kill()
        sleeper.wait()
        self.assertEqual(self.app._stop_counts()["playtime"], 0)

    def test_quit_ends_games_and_program_and_remembers_what_ran(self) -> None:
        from steam_idle import autostart
        games = self.play(480, 570)
        autostart.mark_running("playtime")
        server = SimpleNamespace(kind="server", call=mock.Mock())
        self.find_running.side_effect = [server, None]
        self.app._stop_buttons["quit"].invoke()
        self.assertEqual(self.app.remote_action("playtime_start", {})["ok"], False)
        self.pump(30)
        self.assertTrue(self.gone)
        self.assertTrue(all(p.poll() is not None for p in games))
        server.call.assert_called_once_with("quit")
        self.assertEqual(autostart.resume_modes(), ["playtime"])
        self.assertEqual(self.asked, [])        # neither our question nor the old "games are still running"

    def test_quit_right_now_does_not_wait(self) -> None:
        games = self.play(480)
        self.app.playtime_scheduler.stop = lambda wait=15.0: None       # a run that does not listen
        self.app._stop_all_quit()
        self.pump(0.5)
        self.assertFalse(self.gone)
        self.app._stop_finish()
        self.pump(5)
        self.assertTrue(self.gone)
        games[0].wait(5)

    def test_asks_only_when_wanted_and_no_means_no(self) -> None:
        self.app.settings.stop_all_ask = self.app.settings.stop_quit_ask = "always"
        self.app._stop_all()
        self.app._stop_all_quit()
        self.assertEqual(len(self.asked), 2)
        self.assertIn("nothing", self.asked[0])
        self.assertFalse(self.app._stop_hold.active or self.app._stop_quitting)

    def test_form_and_buttons_follow_the_options(self) -> None:
        app = self.app
        app.vars["stop_all_buttons"].set(app._stop_labels["stop_all_buttons"]["stop"])
        app.vars["stop_all_hold"].set(app._stop_labels["stop_all_hold"]["minutes"])
        app.vars["stop_all_hold_minutes"].set("oops")
        app.vars["stop_quit_wait_seconds"].set("30")
        app.vars["stop_part_scans"].set(False)
        app._stop_apply()
        s = app.settings
        self.assertEqual((s.stop_all_buttons, s.stop_all_hold, s.stop_all_hold_minutes, s.stop_quit_wait_seconds),
                         ("stop", "minutes", 60, 30))
        self.assertNotIn("scans", s.stop_all_parts)
        self.assertEqual([n for n, b in app._stop_buttons.items() if b.winfo_manager()], ["stop"])

    def test_menu_next_to_the_clock(self) -> None:
        actions = [item.action for item in self.app._tray_menu({}) if getattr(item, "action", "")]
        self.assertEqual(actions[-2:], ["stop_all", "stop_all_quit"])
        self.app._tray_action("stop_all")
        self.assertTrue(self.app._stop_hold.active)


if __name__ == "__main__":
    unittest.main()
