"""v2.6.6: self-destruct mode in the Qt window and its engine, with real worker processes and a stand-in for Steam."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import autostart, config as cfg, real_games, self_destruct as sd, steam_state  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import Scheduler  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

ROOT = Path(__file__).resolve().parent.parent
CC = shutil.which("gcc") or shutil.which("cc")
COUNT = 40


@unittest.skipUnless(HAVE_QT and CC and sys.platform != "win32", "needs PySide6 and a C compiler")
class QtBoomTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])
        cls.lib_dir = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.lib_dir, True)
        cls.dll = str(cls.lib_dir / "fake.so")
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", cls.dll,
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    def setUp(self) -> None:
        self.tmp, old, old_cache, old_log = Path(tempfile.mkdtemp()), cfg.DATA_DIR, cfg.CACHE_DIR, cfg.LOG_FILE
        cfg.set_data_dir(self.tmp)
        cfg.set_cache_dir("")
        cfg.LOG_FILE = self.tmp / "logs" / "app.log"
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.addCleanup(setattr, cfg, "LOG_FILE", old_log)
        self.addCleanup(cfg.set_cache_dir, str(old_cache))
        self.addCleanup(cfg.set_data_dir, old)
        p = mock.patch("steam_idle.control.find_running", mock.Mock(return_value=None))
        p.start()
        self.addCleanup(p.stop)
        self.s = Settings(language="en", steam_path="/nope", catalog_cache=False, check_updates=False, update_mode="off",
                          max_parallel=8, boom_wave=20, boom_wave_pause=0.0, excluded=[1000], boom_phone=True)
        self.now = 5000.0

    def window(self):
        from steam_idle.qt_ui.window import MainWindow
        self.win = MainWindow(self.s, Translator("en"))
        self.engine = e = self.win.live.engine
        e.probe = lambda _path: steam_state.OK
        e.boom_steam_alive = lambda: True
        e._library_file = lambda: self.dll
        e._load_library = mock.Mock()
        e.games = [Game(1000 + i, f"Game {i}") for i in range(COUNT + 1)]       # 1000 is on the exclusion list
        e.boom_gate = sd.Gate(lambda: self.now)
        self.win.show()
        self.addCleanup(self._close)
        self.assertTrue(self.pump(10, lambda: self.win.live.running))
        return self.win

    def _close(self) -> None:
        self.win._leaving = True
        self.win.close()
        self.win.live.stop(wait=40)
        self.pump(0.2)

    def pump(self, seconds: float, until=lambda: False) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            if until():
                return True
            time.sleep(0.02)
        return until()

    def on_engine(self, fn):
        out: list = []
        self.win.live.post(lambda: out.append(fn()))
        self.assertTrue(self.pump(10, lambda: bool(out)))
        return out[0]

    def order(self, action: str, **body) -> dict:
        return self.on_engine(lambda: self.engine.remote_action(action, body))

    def play(self, *ids: int) -> list:
        self.on_engine(lambda: self.engine._run("playtime", Scheduler(
            [Game(i, f"g{i}") for i in ids], self.s, set(), log=lambda *_a: None, on_change=lambda *_a: None, dll=self.dll,
            slot_pool=self.engine.slot_pool, allow_achievements=False)))
        run = self.engine.runners["playtime"]
        self.assertTrue(self.pump(20, lambda: len(run.jobs) == len(ids)))
        return [j.process for j in run.jobs]

    def ignite(self) -> sd.SelfDestructRun:
        """As a phone does it: arm, wait, start."""
        armed = self.order("boom_arm")
        self.assertTrue(armed["ok"], armed)
        self.now += 121
        self.assertTrue(self.order("boom_start", token=armed["token"])["ok"])
        self.assertTrue(self.pump(60, lambda: self.engine.boom is not None and self.engine.boom.count()[0] == COUNT),
                        self.engine.boom_status())
        return self.engine.boom

    def over(self) -> None:
        self.assertTrue(self.pump(60, lambda: not self.engine.boom_phase), self.engine.boom_status())

    # -- the window -------------------------------------------------------------------------------------
    def test_the_button_stays_locked_until_the_timer_is_over(self) -> None:
        win = self.window()
        overview = win.overview
        overview.what.setCurrentIndex(overview.what.findData("@boom"))
        dialog = win.boom.dialog
        self.assertEqual((overview.what.currentData(), self.s.playlist_active), ("", ""))       # only opens the warning
        self.assertTrue(self.pump(10, lambda: bool(dialog.token)))
        self.assertIn(f"ENTIRE LIBRARY AT ONCE!! (For you: {COUNT} apps)", dialog.warning.text())
        self.assertIn("#d50000", dialog.warning.styleSheet())
        self.assertFalse(dialog.go.isEnabled())
        self.assertIn("2:00", dialog.state.text())
        self.now += 119
        self.pump(0.5)
        self.assertFalse(dialog.go.isEnabled())
        dialog.go.click()
        self.assertEqual(self.engine.boom_phase, "")
        self.now += 1.5
        self.assertTrue(self.pump(5, dialog.go.isEnabled))
        dialog.go.click()
        self.assertTrue(self.pump(60, lambda: self.engine.boom is not None and self.engine.boom.count()[0] == COUNT))
        self.assertTrue(self.pump(5, lambda: f"{COUNT} of {COUNT}" in win.boom.text.text() and win.boom.holder.isVisible()))
        self.assertTrue(dialog.end.isVisible() and not dialog.go.isVisible())
        if os.environ.get("BOOM_SHOTS"):
            win.grab().save(os.environ["BOOM_SHOTS"] + "/running.png")
        dialog.end.click()
        self.over()
        self.assertTrue(self.pump(5, lambda: not win.boom.holder.isVisible()))

    def test_closing_the_warning_throws_the_key_away(self) -> None:
        win = self.window()
        dialog = win.boom.open()
        self.assertTrue(self.pump(10, lambda: bool(dialog.token)))
        if os.environ.get("BOOM_SHOTS"):
            self.pump(0.6)
            win.grab().save(os.environ["BOOM_SHOTS"] + "/armed.png")
        token = dialog.token
        dialog.done(0)          # at once, not only when the window has faded away
        self.assertFalse(dialog.go.isEnabled())
        self.assertIsNone(self.engine.boom_gate.left(token))
        self.now += 121
        self.assertFalse(self.order("boom_start", token=token)["ok"])
        self.assertEqual(self.engine.boom_phase, "")

    # -- the engine --------------------------------------------------------------------------------------
    def test_a_phone_cannot_skip_the_timer(self) -> None:
        self.window()
        armed = self.order("boom_arm")
        self.assertEqual((armed["seconds"], armed["count"]), (120, COUNT))
        self.assertIn("safety timer", self.order("boom_start", token=armed["token"])["error"])
        self.assertFalse(self.order("boom_start")["ok"])
        self.assertFalse(self.order("boom_start", token="made up")["ok"])
        self.order("boom_cancel", token=armed["token"])
        self.now += 500
        self.assertFalse(self.order("boom_start", token=armed["token"])["ok"])
        self.assertEqual((self.engine.boom_phase, self.engine.runners), ("", {}))

    def test_no_phone_may_start_it_unless_the_pc_says_so(self) -> None:
        self.s.boom_phone = Settings().boom_phone           # as it comes: off, and that goes for admin phones too
        win = self.window()
        self.assertFalse(self.order_status()["phone"])
        for action in ("boom_arm", "boom_start"):
            got = self.order(action, phone="Admin phone", admin=True, role="admin", token="x")
            self.assertEqual((got["ok"], got["denied"]), (False, "boom_phone"))
            self.assertIn("Your PC lives on", got["error"])
        self.assertIsNone(self.engine.boom_phone_waits())
        self.assertTrue(self.on_engine(self.engine.boom_arm)["ok"])         # at the PC it works as before
        self.assertFalse(win.boom.holder.isVisible())
        for action in ("boom_cancel", "boom_stop"):
            self.assertTrue(self.order(action, token="x")["ok"], action)

    def test_the_pc_warns_when_a_phone_arms_it_and_can_say_no(self) -> None:
        win = self.window()
        win.background.system_note = note = mock.Mock()
        armed = self.order("boom_arm", phone="Pixel 8")
        self.assertTrue(self.pump(10, lambda: win.boom.holder.isVisible()))
        for part in ("ENTIRE LIBRARY AT ONCE", f"{COUNT} apps", "Pixel 8", "2:00"):
            self.assertIn(part, win.boom.text.text())
        if os.environ.get("BOOM_SHOTS"):
            win.grab().save(os.environ["BOOM_SHOTS"] + "/phone.png")
        self.now += 121
        self.assertTrue(self.pump(5, lambda: "any moment" in win.boom.text.text()))
        self.assertEqual(note.call_count, 1)
        win.boom.buttons["boom_defuse"].click()
        self.assertTrue(self.pump(5, lambda: not win.boom.holder.isVisible()))
        self.assertFalse(self.order("boom_start", token=armed["token"])["ok"])
        self.assertEqual(self.engine.boom_phase, "")

    def test_a_key_only_starts_what_its_warning_said(self) -> None:
        self.window()
        armed = self.order("boom_arm")
        self.assertEqual((armed["what"], armed["real"]), ("idle", 0))
        self.now += 121
        self.s.boom_what = "real"
        with mock.patch("steam_idle.real_games.installed", return_value={1001: self.tmp, 1002: self.tmp}):
            self.assertFalse(self.order("boom_start", token=armed["token"])["ok"])
            real = self.order("boom_arm")
            self.assertEqual((real["what"], real["count"], real["real"]), ("real", 2, 2))
            self.assertIn("ALL INSTALLED GAMES", self.engine.boom_warning(real))
        self.assertEqual(self.engine.boom_phase, "")

    def test_installed_games_go_to_steam_and_the_rest_idles(self) -> None:
        self.s.boom_what, self.s.boom_real_pause = "both", 0.0
        win, asked = self.window(), []
        dialog = win.boom.open()
        self.assertTrue(self.pump(10, dialog.real.isVisible))
        dialog.done(0)
        with mock.patch("steam_idle.real_games.installed", return_value={1001: self.tmp, 1002: self.tmp}), \
                mock.patch.multiple("steam_idle.real_games", LATE_SECONDS=0.0), \
                mock.patch.object(real_games.RealGames.__init__, "__kwdefaults__", {
                    **real_games.RealGames.__init__.__kwdefaults__, "start": lambda appid, _s: asked.append(appid),
                    "read": list, "flags": lambda: set(asked)}):
            armed = self.order("boom_arm")
            self.assertEqual((armed["count"], armed["real"]), (COUNT, 2))
            self.now += 121
            self.assertTrue(self.order("boom_start", token=armed["token"])["ok"])
            self.assertTrue(self.pump(60, lambda: self.engine.boom is not None and self.engine.boom.count()[0] == COUNT),
                            self.engine.boom_status())
            self.assertEqual((sorted(asked), len(self.engine.boom.jobs)), ([1001, 1002], COUNT - 2))
            self.order("boom_stop")
            self.over()

    def test_what_ran_before_ends_first_and_carries_on_afterwards(self) -> None:
        self.window()
        before = self.play(480, 570)
        run = self.ignite()
        self.assertTrue(all(p.poll() is not None for p in before))
        self.assertEqual(autostart.resume_modes(), ["playtime"])        # what a crash now would bring back: the normal run
        self.assertTrue(list((self.tmp / sd.BACKUPS).iterdir()))
        for action in ("playtime_start", "achievements_start", "game_toggle", "boom_arm"):
            self.assertFalse(self.order(action, confirm=True, appid=1001)["ok"], action)
        self.assertEqual(self.on_engine(lambda: self.engine.start_single("playtime", 1001)), self.win.t("boom_busy"))
        status = self.order_status()
        self.assertEqual((status["phase"], status["running"], status["count"]), ("running", COUNT, COUNT))
        self.engine._start_wanted = mock.Mock()
        self.order("boom_stop")
        self.over()
        self.assertEqual(self.engine.slot_pool.max_slots, 32)
        self.assertEqual(sd.read_report(run.box.path).end, "button")
        self.assertTrue(self.pump(10, lambda: self.engine._want == ["playtime"]))

    def order_status(self) -> dict:
        return self.on_engine(self.engine.remote_status)["boom"]

    def test_stop_everything_means_everything(self) -> None:
        self.window()
        self.play(480)
        self.ignite()
        self.s.stop_all_parts = ["free"]                    # even when games are not ticked
        self.on_engine(self.engine.stop_all)
        self.over()
        self.assertEqual((self.engine._want, autostart.resume_modes()), ([], []))

    def test_called_off_while_getting_ready(self) -> None:
        self.window()
        self.engine.probe = lambda _path: steam_state.NOT_RUNNING
        armed = self.order("boom_arm")
        self.now += 121
        self.assertTrue(self.order("boom_start", token=armed["token"])["ok"])
        self.assertEqual(self.engine.boom_phase, "clearing")
        self.on_engine(self.engine.stop_all)
        self.over()
        self.assertEqual(sd.files(self.tmp / "logs"), [])

    def test_no_backup_no_start(self) -> None:
        self.window()
        with mock.patch.object(sd, "backup", side_effect=OSError("disk full")):
            armed = self.order("boom_arm")
            self.now += 121
            self.order("boom_start", token=armed["token"])
            self.over()
        self.assertEqual((self.engine.runners, sd.files(self.tmp / "logs")), ({}, []))

    def test_without_steam_it_ends(self) -> None:
        self.window()
        run = self.ignite()
        self.engine.boom_steam_alive = lambda: False
        with mock.patch("steam_idle.engine_boom.STEAM_SECONDS", 0.1):
            self.engine._boom_watch.next = 0.0
            self.over()
        self.assertEqual(sd.read_report(run.box.path).end, "steam")

    def test_closing_the_program_is_no_crash(self) -> None:
        self.window()
        run = self.ignite()
        self.win._leaving = True
        self.win.close()
        self.win.live.stop(wait=60)
        self.assertFalse(run.jobs)
        self.assertFalse(sd.read_report(run.box.path).crashed)

    def test_after_a_crash_the_window_tells_the_story_and_starts_nothing(self) -> None:
        box = sd.BlackBox(self.tmp / "logs")
        box.note("SYSTEM", "Windows cores=8 pid=0")
        box.note("START", "total=812 wave=10")
        box.note("LAUNCH", "233/812 220 Half-Life 2")
        box.note("STATE", "running=231 starting=2 failed=0 waiting=579 ram_free=61 ram_total=16000")
        box.close()
        win = self.window()
        self.assertTrue(self.pump(10, lambda: win.boom.holder.isVisible()))
        for part in ("did not survive", "231 of 812", "61 MB", "Half-Life 2"):
            self.assertIn(part, win.boom.text.text())
        self.assertEqual((self.engine.boom_phase, self.engine._want), ("", []))
        self.assertTrue(self.order_status()["before"]["crashed"])
        win.boom.buttons["boom_seen"].click()
        self.assertTrue(self.pump(5, lambda: not win.boom.holder.isVisible()))
        self.assertTrue(sd.last_report(self.tmp / "logs").noted)


if __name__ == "__main__":
    unittest.main()
