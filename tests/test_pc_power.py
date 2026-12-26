"""Keep the PC awake, put it to sleep afterwards (v5.1.7). No test touches the PC: the system is a stand-in."""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, pc_power as pp, pc_power_os as pos
from steam_idle.i18n import Translator
from steam_idle.pc_power import BUSY, COUNT, ENDING, HIBERNATE, NONE, PAUSED, SCHEDULE, SHUTDOWN, SLEEP, STANDBY, TEST, WAIT

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


class FakePower(pos.Power):
    def __init__(self) -> None:
        super().__init__()
        self.can, self.idle, self.level, self.film = {SLEEP, HIBERNATE, SHUTDOWN}, 100_000.0, None, False
        self.did: list[str] = []
        self.keeps: list[tuple[bool, bool]] = []
        self.error = ""

    def _keep(self, system, display):
        self.keeps.append((system, display))

    def actions(self):
        return frozenset(self.can)

    def idle_seconds(self):
        return self.idle

    def battery(self):
        return self.level

    def _others(self):
        assert self.held == (False, False), "the own request must be put aside"
        return self.film

    def do(self, action):
        if self.error:
            raise pos.PowerError(self.error)
        self.did.append(action)


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.s, self.power, self.work = cfg.Settings(language="en"), FakePower(), {}
        self.now, self.hour, self.playing = 1000.0, 23, False
        self.logs, self.phone, self.desktop = [], [], []
        self.desk = pp.PowerDesk(
            lambda: self.s, lambda: Translator("en"), work=lambda: self.work, playing=lambda: self.playing,
            save=lambda **kw: [setattr(self.s, k, v) for k, v in kw.items()], log=self.logs.append,
            desktop=lambda *n: self.desktop.append(n), phone=lambda *n: self.phone.append(n),
            power=self.power, clock=lambda: self.now, hour=lambda: self.hour, spawn=lambda fn: fn())

    def run_for(self, seconds: int = 1) -> None:
        for _ in range(seconds):
            self.now += 1
            self.desk.tick(self.now)

    def finish(self, part: str = "playtime") -> None:
        self.work = {part: BUSY}
        self.run_for(2)
        self.work = {}
        self.run_for(1)


class AwakeTests(Base):
    def test_only_while_it_works(self):
        self.run_for()
        self.assertEqual(self.power.held, (False, False))
        self.work = {"playtime": BUSY}
        self.run_for(3)
        self.assertEqual(self.power.held, (True, False))
        self.work = {}
        self.run_for()
        self.assertEqual(self.power.held, (False, False))
        self.assertEqual(len(self.power.keeps), 2)       # the system is only told about changes

    def test_states_and_options(self):
        for state, option, base in ((PAUSED, "awake_paused", True), (SCHEDULE, "awake_paused", True), (STANDBY, "awake_standby", False)):
            self.work = {"free": state}
            self.run_for()
            self.assertEqual(self.power.held[0], base, state)
            setattr(self.s, option, not base)
            self.run_for()
            self.assertEqual(self.power.held[0], not base, state)
            setattr(self.s, option, base)
        self.work = {"cards": BUSY}
        self.s.awake_display = True
        self.run_for()
        self.assertEqual(self.power.held, (True, True))
        self.s.awake_parts = ["playtime"]
        self.run_for()
        self.assertEqual(self.power.held, (False, False))
        self.s.awake_parts, self.s.awake_on = list(pp.PARTS), False
        self.run_for()
        self.assertFalse(self.power.held[0])

    def test_battery(self):
        self.work, self.power.level = {"playtime": BUSY}, 80
        self.run_for()
        self.assertFalse(self.power.held[0])
        self.assertTrue(self.desk.view.battery)
        self.s.awake_battery = True
        self.desk.options_changed()
        self.run_for()
        self.assertTrue(self.power.held[0])
        self.power.level = 29
        self.run_for(31)
        self.assertFalse(self.power.held[0])

    def test_rest_lets_go(self):
        self.finish_action = self.s.after_action = SLEEP
        self.work = {"playtime": BUSY}
        self.run_for()
        self.desk.rest()
        self.assertEqual(self.power.held, (False, False))
        self.assertEqual(self.power.did, [])


class AfterTests(Base):
    def setUp(self) -> None:
        super().setUp()
        self.s.after_action = SHUTDOWN

    def test_off_by_default(self):
        self.assertEqual(cfg.Settings().after_action, NONE)
        self.s.after_action = NONE
        self.finish()
        self.run_for(5000)
        self.assertEqual(self.power.did, [])
        self.assertEqual(self.desk.view.phase, "")

    def test_countdown_then_once(self):
        self.finish()
        self.assertEqual(self.desk.view.phase, COUNT)
        self.assertTrue(self.power.held[0])         # must not doze off on the way
        self.run_for(119)
        self.assertEqual(self.power.did, [])
        self.run_for(2)
        self.assertEqual(self.power.did, [SHUTDOWN])
        self.assertEqual(self.s.after_action, NONE)
        self.assertEqual(self.power.held, (False, False))
        self.finish()
        self.run_for(500)
        self.assertEqual(self.power.did, [SHUTDOWN])
        self.assertEqual((len(self.phone), len(self.desktop)), (1, 1))
        self.assertIn("Shut down in 2:00", self.phone[0][1])
        self.assertIn("Stop everything", self.phone[0][1])

    def test_repeat(self):
        self.s.after_repeat = True
        for n in (1, 2):
            self.finish()
            self.run_for(121)
            self.assertEqual(len(self.power.did), n)

    def test_nothing_ran_nothing_happens(self):
        for state in (PAUSED, STANDBY, TEST):
            self.work = {"playtime": state}
            self.run_for(5)
            self.work = {}
            self.run_for(300)
        self.assertEqual(self.power.did, [])

    def test_stopped_by_hand(self):
        self.work = {"playtime": BUSY}
        self.run_for(2)
        self.work = {"playtime": ENDING}
        self.run_for(2)
        self.work = {}
        self.run_for(300)
        self.assertEqual(self.power.did, [])
        self.work = {"playtime": BUSY}      # so quick that nobody saw it ending
        self.run_for(2)
        self.desk.stopped("playtime")
        self.work = {}
        self.run_for(300)
        self.assertEqual(self.power.did, [])

    def test_all_parts_have_to_finish(self):
        self.work = {"playtime": BUSY, "cards": PAUSED}
        self.run_for(2)
        self.work = {"cards": PAUSED}
        self.run_for(300)
        self.assertEqual(self.power.did, [])
        self.s.after_parts = ["playtime"]
        self.run_for(300)
        self.assertEqual(self.power.did, [SHUTDOWN])

    def test_self_destruct_and_test_run_are_always_in_the_way(self):
        self.s.after_parts = ["cards"]
        self.work = {"cards": BUSY}
        self.run_for()
        self.work = {"playtime": TEST}
        self.run_for(300)
        self.assertEqual(self.power.did, [])

    def test_standby_counts_as_finished(self):
        self.work = {"playtime": BUSY}
        self.run_for()
        self.work = {"playtime": STANDBY}
        self.run_for(130)
        self.assertEqual(self.power.did, [SHUTDOWN])

    def test_schedule(self):
        for wanted, did in ((False, []), (True, [SHUTDOWN])):
            self.s.after_schedule, self.s.after_action = wanted, SHUTDOWN
            self.work = {"playtime": BUSY}
            self.run_for(2)
            self.desk.plan_stops("playtime")
            self.work = {"playtime": ENDING}
            self.run_for(2)
            self.desk.stopped("playtime")
            self.work = {}
            self.run_for(130)
            self.assertEqual(self.power.did, did)
        self.s.after_action = SHUTDOWN
        self.work = {"playtime": BUSY}
        self.run_for()
        self.work = {"playtime": SCHEDULE}
        self.run_for(130)
        self.assertEqual(len(self.power.did), 2)

    def test_somebody_is_there(self):
        self.power.idle = 60.0
        self.finish()
        self.assertEqual((self.desk.view.phase, self.desk.view.why), (WAIT, pp.WHY_INPUT))
        self.assertAlmostEqual(self.desk.view.until, self.now + 540)
        self.power.idle = 601.0
        self.run_for(60)
        self.assertEqual(self.desk.view.phase, COUNT)
        self.power.idle = 0.5                       # the mouse moves during the countdown
        self.run_for(500)
        self.assertEqual((self.desk.view.phase, self.power.did), (WAIT, []))
        self.power.idle = 601.0
        self.run_for(119)
        self.assertEqual(self.power.did, [])        # and it begins from the start
        self.run_for(3)
        self.assertEqual(self.power.did, [SHUTDOWN])
        self.assertEqual(len(self.phone), 1)

    def test_unknown_idle_counts_from_the_end(self):
        self.power.idle = None
        self.finish()
        self.run_for(599)
        self.assertEqual(self.desk.view.phase, WAIT)
        self.run_for(2)
        self.assertEqual(self.desk.view.phase, COUNT)

    def test_other_reasons_to_wait(self):
        self.s.after_window, self.hour = True, 12
        self.finish()
        self.assertEqual(self.desk.view.why, pp.WHY_HOURS)
        self.hour, self.playing = 3, True
        self.run_for(6)
        self.assertEqual(self.desk.view.why, pp.WHY_GAME)
        self.playing, self.power.film = False, True
        self.run_for(20)
        self.assertEqual(self.desk.view.why, pp.WHY_OTHER)
        self.power.film = False
        self.run_for(11)
        self.assertEqual(self.desk.view.phase, COUNT)

    def test_buttons(self):
        self.finish()
        self.desk.cancel()
        self.run_for(500)
        self.assertEqual((self.power.did, self.s.after_action), ([], SHUTDOWN))
        self.finish()
        self.desk.snooze()
        self.run_for(30 * 60 - 2)
        self.assertEqual(self.desk.view.why, pp.WHY_SNOOZE)
        self.run_for(3)
        self.assertEqual(self.desk.view.phase, COUNT)
        self.desk.now()
        self.assertEqual(self.power.did, [SHUTDOWN])
        self.desk.now()                             # a second click
        self.assertEqual(self.power.did, [SHUTDOWN])

    def test_starts_again(self):
        self.finish()
        self.work = {"free": BUSY}
        self.run_for()
        self.assertEqual(self.desk.view.phase, "")
        self.work = {}
        self.run_for()
        self.assertEqual(self.desk.view.phase, COUNT)

    def test_option_changes_meanwhile(self):
        self.finish()
        self.run_for(100)
        self.s.after_action = SLEEP
        self.run_for(100)
        self.assertEqual(self.power.did, [])
        self.run_for(30)
        self.assertEqual(self.power.did, [SLEEP])
        self.s.after_action = SLEEP
        self.finish()
        self.s.after_action = NONE
        self.run_for(300)
        self.assertEqual(self.power.did, [SLEEP])

    def test_only_counts_when_the_window_is_there(self):
        self.desk.window = True
        self.finish()
        self.run_for(1000)
        self.assertEqual((self.desk.view.phase, self.desk.view.until, self.power.did), (COUNT, 0.0, []))
        self.desk.seen()
        self.run_for(120)
        self.assertEqual(self.power.did, [])
        self.run_for(1)
        self.assertEqual(self.power.did, [SHUTDOWN])

    def test_the_pc_slept_meanwhile(self):
        self.finish()
        self.run_for(60)
        self.now += 3 * 3600
        self.run_for(1)
        self.assertEqual((self.power.did, self.desk.view.phase, self.desk.view.why), ([], WAIT, pp.WHY_INPUT))

    def test_cannot_and_error(self):
        self.power.can = {SLEEP}
        self.finish()
        self.assertEqual(self.desk.view.phase, "")
        self.assertIn("cannot do that: Shut down", self.logs[-1])
        self.power.can, self.power.error = {SHUTDOWN}, "Access denied"
        self.finish()
        self.run_for(121)
        self.assertIn("Access denied", self.logs[-1])


class OptionTests(unittest.TestCase):
    def test_checked(self):
        s = cfg.Settings()
        self.assertEqual(pp.options_from(s), pp.options_from({}))
        got = pp.options_from({"after_action": "format c:", "after_countdown": 1, "after_idle_minutes": "x", "awake_on": "no",
                               "awake_parts": ["cards", "nonsense"], "after_from": 99})
        self.assertEqual((got["after_action"], got["after_countdown"], got["after_idle_minutes"], got["awake_on"], got["awake_parts"],
                          got["after_from"]), (NONE, 30, 10, True, ["cards"], 23))

    def test_hours(self):
        self.assertEqual([h for h in range(24) if pp.in_hours(h, 22, 2)], [0, 1, 22, 23])
        self.assertEqual([h for h in range(24) if pp.in_hours(h, 1, 3)], [1, 2])
        self.assertTrue(pp.in_hours(5, 4, 4))

    def test_clock(self):
        self.assertEqual([pp.clock(x) for x in (-1, 0.2, 65, 3700)], ["0:00", "0:01", "1:05", "1:01:40"])


class SystemTests(unittest.TestCase):
    def test_windows_capabilities(self):
        caps = bytearray(80)
        self.assertEqual(pos.windows_actions(bytes(caps)), {SHUTDOWN})
        caps[5] = caps[6] = 1
        self.assertEqual(pos.windows_actions(bytes(caps)), {SHUTDOWN, SLEEP})     # hibernation has no file: off
        caps[8] = 1
        self.assertEqual(pos.windows_actions(bytes(caps)), {SHUTDOWN, SLEEP, HIBERNATE})
        caps = bytearray(80)
        caps[20] = 1
        self.assertIn(SLEEP, pos.windows_actions(bytes(caps)))
        self.assertEqual(pos.windows_actions(b""), {SHUTDOWN})

    def test_linux_answers(self):
        row = '{"type":"a(ssssuu)","data":[[["%s","Firefox","film","%s",1000,42]]]}'
        self.assertTrue(pos.linux_others(row % ("idle:sleep", "block")))
        self.assertFalse(pos.linux_others(row % ("sleep", "delay")))
        self.assertFalse(pos.linux_others(row % ("handle-lid-switch", "block")))
        self.assertFalse(pos.linux_others(row % ("idle", "block"), ours=[42]))
        self.assertFalse(pos.linux_others("nonsense"))
        with tempfile.TemporaryDirectory() as folder:
            def supply(name: str, **values: str) -> None:
                (Path(folder) / name).mkdir(exist_ok=True)
                for key, value in values.items():
                    (Path(folder) / name / key).write_text(value + "\n", encoding="utf-8")
            supply("mouse", type="Battery", scope="Device", status="Discharging", capacity="5")
            self.assertIsNone(pos.linux_battery(Path(folder)))
            supply("BAT0", type="Battery", status="Discharging", capacity="61")
            self.assertEqual(pos.linux_battery(Path(folder)), 61)
            supply("AC", type="Mains", online="1")
            self.assertIsNone(pos.linux_battery(Path(folder)))
            self.assertIsNone(pos.linux_battery(Path(folder) / "nowhere"))

    def test_mac_answers(self):
        text = ("Assertion status system-wide:\n   PreventUserIdleSystemSleep    1\nListed by owning process:\n"
                "   pid 88(powerd): [0x1] 00:01:00 PreventUserIdleSystemSleep named: \"Powerd\"\n"
                "   pid 99(caffeinate): [0x2] 00:01:00 PreventUserIdleSystemSleep named: \"caffeinate\"\n")
        self.assertFalse(pos.mac_others(text))
        self.assertTrue(pos.mac_others(text + "   pid 7(VLC): [0x3] 00:00:02 NoDisplaySleepAssertion named: \"film\"\n"))

    @unittest.skipIf(os.name == "nt", "small helpers only exist on Linux and Mac")
    def test_helper_goes_with_the_request(self):
        class Cat(pos.HelperPower):
            def _commands(self, display):
                return [["cat"], ["/nowhere/tool"]]
        power = Cat()
        power.keep(True)
        proc = power._helpers[0]
        self.assertIsNone(proc.poll())
        power.keep(True)
        self.assertIs(power._helpers[0], proc)
        power.close()
        self.assertIsNotNone(proc.poll())

    def test_never_forces(self):
        """Neither /f nor a wait of Windows' own (which would mean /f), no poweroff behind the back of open programs."""
        with mock.patch.object(pos, "order") as order:
            win = pos.WindowsPower.__new__(pos.WindowsPower)
            with mock.patch.object(pos.WindowsPower, "actions", return_value=frozenset({SHUTDOWN})), \
                    mock.patch.object(pos.WindowsPower, "_system", return_value=r"C:\Windows\system32"):
                win.do(SHUTDOWN)
            self.assertEqual(order.call_args[0][0], [r"C:\Windows\system32\shutdown.exe", "/s", "/t", "0"])
            with mock.patch.dict(os.environ, {"DISPLAY": ":0", "XDG_CURRENT_DESKTOP": "XFCE"}):
                with self.assertRaises(pos.PowerError):
                    pos.LinuxPower().do(SHUTDOWN)
            self.assertEqual(order.call_count, 1)

    def test_errors_of_tools(self):
        with self.assertRaises(pos.PowerError):
            pos.order(["/nowhere/tool"])
        with self.assertRaisesRegex(pos.PowerError, "nope"):
            pos.order([sys.executable, "-c", "import sys; print('nope', file=sys.stderr); sys.exit(3)"])
        self.assertIsNone(pos.tool(["/nowhere/tool"]))
        with mock.patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired("x", 1)):
            pos.order(["x"])            # the PC slept meanwhile

    def test_hands_off(self):
        with mock.patch.dict(os.environ, {"STEAM_IDLE_NO_POWER": "1"}):
            self.assertIs(type(pos.current()), pos.Power)

    def test_this_system_answers(self):
        """The real questions, without changing anything but the request to stay awake."""
        with mock.patch.dict(os.environ):
            os.environ.pop("STEAM_IDLE_NO_POWER", None)
            power = pos.current()
        try:
            self.assertLessEqual(power.actions(), {SLEEP, HIBERNATE, SHUTDOWN})
            idle, level = power.idle_seconds(), power.battery()
            self.assertTrue(idle is None or idle >= 0)
            self.assertTrue(level is None or 0 <= level <= 100)
            power.keep(True)
            self.assertIsInstance(power.others(), bool)
            self.assertEqual(power.held, (True, False))
            if os.name == "nt":
                self.assertIn(SHUTDOWN, power.actions())
                self.assertIsNotNone(idle)
        finally:
            power.close()

    @unittest.skipUnless(os.name == "nt", "Windows")
    def test_windows_takes_the_request(self):
        power = pos.WindowsPower()
        power.keep(True)
        try:
            self.assertTrue(power._others())        # asked without putting the own request aside
            self.assertTrue((Path(power._system()) / "shutdown.exe").is_file())
        finally:
            power.close()


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))


def runner(**kw):
    stop = mock.Mock()
    stop.is_set.return_value = kw.pop("stopping", False)
    waits = kw.pop("waits", False)
    return types.SimpleNamespace(**{"fixed_seconds": None, "is_paused": False, "_stop": stop, "jobs": [],
                                    "is_alive": lambda: True, "completed": {}, "unlocked": 0,
                                    "snapshot": lambda: types.SimpleNamespace(waiting_for_games=waits, completed={},
                                                                              completed_unlocked={}, known_totals={})} | kw)


class EngineTests(Folder):
    def setUp(self) -> None:
        super().setUp()
        from steam_idle.headless import Engine, Options
        self.engine = Engine(Options(modes=()), echo=lambda _line: None)
        self.engine.power.power = self.power = FakePower()

    def test_states(self):
        e = self.engine
        self.assertEqual(e._power_work(), {})
        e._want = ["achievements"]
        e.runners["playtime"] = runner()
        self.assertEqual(e._power_work(), {"playtime": BUSY, "achievements": PAUSED})
        for run, state in ((runner(waits=True), STANDBY), (runner(stopping=True), ENDING), (runner(fixed_seconds=120), TEST),
                           (runner(is_paused=True), PAUSED)):
            e.runners["playtime"] = run
            self.assertEqual(e._power_work()["playtime"], state)
        e._schedule_paused = {"playtime"}
        self.assertEqual(e._power_work()["playtime"], SCHEDULE)
        e._steam_down = True
        self.assertEqual(e._power_work()["playtime"], PAUSED)
        with mock.patch.object(type(e), "boom_phase", "live"):
            self.assertEqual(e._power_work()["playtime"], TEST)

    def test_reap_tells_who_ended_it(self):
        e, seen = self.engine, []
        e.power.stopped = seen.append
        for stopping in (False, True):
            e.runners["playtime"] = runner(stopping=stopping, is_alive=lambda: False)
            e._reap()
        self.assertEqual(seen, ["playtime"])

    def test_saves_and_reloads(self):
        e = self.engine
        e._push_save(after_action=SLEEP, after_countdown=45)
        e.reload_settings()
        self.assertEqual((e.settings.after_action, e.settings.after_countdown), (SLEEP, 45))
        e.power.desktop = mock.Mock()
        e.power._spawn = lambda fn: fn()
        e.runners["playtime"] = runner()
        e.power.tick(1.0)
        e.runners.clear()
        with mock.patch.object(e, "_power_playing", return_value=False):
            for n in range(2, 60):
                e.power.tick(float(n))
        self.assertEqual(self.power.did, [SLEEP])
        self.assertEqual(cfg.load_settings().after_action, NONE)

    def test_remote_and_ai_cannot_start_it(self):
        from steam_idle import ai_server, remote_server
        for module in (ai_server, remote_server):
            text = Path(module.__file__).read_text(encoding="utf-8")
            self.assertNotIn("after_action", text)
            self.assertNotIn("pc_power", text)


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class WindowTests(Folder):
    @classmethod
    def setUpClass(cls) -> None:
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        super().setUp()
        from steam_idle.qt_ui import window
        quiet = mock.patch.object(window.MainWindow, "_begin", lambda _self: None)
        quiet.start()
        self.addCleanup(quiet.stop)
        self.win = window.MainWindow(cfg.Settings(language="en", after_action=SLEEP), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.addCleanup(self.win.power.close)
        self.win.live.post = lambda fn: fn()
        self.engine = self.win.live.engine
        self.desk = self.engine.power
        self.desk.power = self.power = FakePower()
        self.desk.desktop = self.desk.phone = mock.Mock()
        self.desk._spawn = lambda fn: fn()
        self.desk._playing = lambda: False
        self.work: dict[str, str] = {}
        self.desk._work = lambda: self.work
        self.now = time.monotonic()

    def tick(self, n: int = 1) -> None:
        for _ in range(n):
            self.now += 1
            self.desk.tick(self.now)
            self.app.processEvents()

    def finish(self) -> None:
        self.work = {"playtime": BUSY}
        self.tick()
        self.work = {}
        self.tick()

    def test_countdown_window(self):
        self.finish()
        dialog = self.win.power.dialog
        self.assertTrue(dialog.isVisible())             # although the program's window was never shown
        self.assertIsNone(dialog.parent())
        self.assertEqual(dialog.next.text(), "Sleep in")
        self.tick()
        self.assertGreater(self.desk.view.until, 0)     # the window has reported
        dialog.refresh()
        self.assertRegex(dialog.big.text(), r"^[12]:\d\d$")
        dialog.stay.click()
        self.assertFalse(dialog.isVisible())
        self.tick(300)
        self.assertEqual(self.power.did, [])

    def test_escape_later_and_now(self):
        self.finish()
        self.win.power.dialog.reject()
        self.assertEqual(self.desk.view.phase, "")
        self.finish()
        self.desk._clock = lambda: self.now
        self.win.power.dialog.later.click()
        self.assertEqual((self.desk.view.why, self.win.power.dialog.isVisible()), (pp.WHY_SNOOZE, False))
        self.tick(30 * 60 + 1)
        self.assertTrue(self.win.power.dialog.isVisible())      # back by itself
        self.win.power.dialog.go.click()
        self.assertEqual(self.power.did, [SLEEP])
        self.tick()
        self.assertFalse(self.win.power.dialog.isVisible())
        self.assertEqual(self.win.settings.after_action, NONE)

    def test_mouse_pauses_the_window(self):
        self.finish()
        self.power.idle = 0.0
        self.tick()
        dialog = self.win.power.dialog
        self.assertTrue(dialog.isVisible())
        self.assertIn("until nobody uses the PC", dialog.why.text())
        self.assertEqual(dialog.next.text(), "Next: Sleep")

    def test_settings(self):
        from steam_idle.qt_ui import settings_fields as sf
        group = sf.GROUPS["power"] if isinstance(sf.GROUPS, dict) else next(g for g in sf.GROUPS if g.key == "power")
        keys = {item.key for _s, item in group.items() if isinstance(item, sf.Field)}
        self.assertEqual(keys, set(pp.options_from({})))
        page = self.win.pages.get("settings")
        self.assertIsNotNone(page)

    def test_stop_everything_cancels(self):
        self.finish()
        self.engine.stop_all()
        self.assertEqual(self.desk.view.phase, "")
        self.tick(300)
        self.assertEqual(self.power.did, [])

    def test_free_and_cards(self):
        del self.desk._work
        self.desk._work = self.engine._power_work
        free = self.engine.free
        free._set(claiming=True)
        self.assertEqual(self.engine._power_work(), {"free": BUSY})
        self.tick()
        free.claim_stop.set()
        self.assertEqual(self.engine._power_work(), {"free": ENDING})
        free._set(claiming=False)
        self.tick(130)
        self.assertEqual(self.power.did, [])
        farmer = types.SimpleNamespace(stopping=False, running_appids=lambda: set(), todo=[])
        self.engine.runners["cards"] = types.SimpleNamespace(is_alive=lambda: True, farmer=farmer, is_paused=False)
        self.assertEqual(self.engine._power_work(), {"cards": BUSY})
        farmer.stopping = True
        self.assertEqual(self.engine._power_work(), {"cards": ENDING})
        self.engine.runners.clear()


if __name__ == "__main__":
    unittest.main()
