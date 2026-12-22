import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import card_farming as cf  # noqa: E402
from steam_idle import play_detect as pd  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import Scheduler  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")

REGISTRY_VDF = '''"Registry"
{
	"HKCU"
	{
		"Software"
		{
			"Valve"
			{
				"Steam"
				{
					"RunningAppID"		"0"
					"apps"
					{
						"440"
						{
							"Running"		"1"
							"Updating"		"0"
						}
						"570"
						{
							"Running"		"0"
						}
						"431960"
						{
							"Running"		"1"
						}
					}
				}
			}
		}
	}
}
'''


class RegistryTests(unittest.TestCase):
    def test_parse_registry_vdf(self):
        self.assertEqual(pd.parse_registry_vdf(REGISTRY_VDF), {440, 431960})
        self.assertEqual(pd.parse_registry_vdf("nothing"), set())

    def test_linux_reader_uses_home(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / ".steam").mkdir()
            (Path(tmp) / ".steam" / "registry.vdf").write_text(REGISTRY_VDF, encoding="utf-8")
            self.assertEqual(pd.running_appids_linux(Path(tmp)), {440, 431960})
            self.assertEqual(pd.running_appids_linux(Path(tmp) / "missing"), set())

    def test_parse_ignore_list(self):
        self.assertEqual(pd.parse_ignore_list("440, 12 ;x 440"), [12, 440])


class DetectorTests(unittest.TestCase):
    def test_pause_and_resume(self):
        running = {431960}  # ignored by default
        clock = [0.0]
        det = pd.PlayDetector(reader=lambda: set(running), clock=lambda: clock[0])
        self.assertEqual(det.check({10}), ("", set()))
        running.add(10)  # our own idled game
        self.assertEqual(det.check({10}), ("", set()))
        running.add(500)  # the person starts a game
        self.assertEqual(det.check({10}), ("pause", {500}))
        self.assertEqual(det.check({10}), ("", {500}))
        running.discard(500)
        self.assertEqual(det.check(set()), ("", set()))  # first quiet check
        self.assertEqual(det.check(set()), ("resume", set()))
        self.assertFalse(det.paused)

    def test_recently_own_game_is_not_yours(self):
        clock = [0.0]
        det = pd.PlayDetector(reader=lambda: {10}, clock=lambda: clock[0])
        det.check({10})
        clock[0] = 30  # our worker stopped, Steam still shows Running=1
        self.assertEqual(det.check(set()), ("", set()))
        clock[0] = 30 + pd.OWN_GRACE_SECONDS + 1
        self.assertEqual(det.check(set()), ("pause", {10}))

    def test_extra_ignored(self):
        det = pd.PlayDetector(ignored=[777], reader=lambda: {777})
        self.assertEqual(det.check(set()), ("", set()))


class _FakeJob:
    def __init__(self):
        self.stopped = False

    def running(self):
        return not self.stopped

    def request_stop(self):
        self.stopped = True


class CardFarmerPauseTests(unittest.TestCase):
    def test_pause_stops_farmed_games(self):
        released, events = [], []
        farmer = cf.CardFarmer(lambda: [cf.CardGame(1, "A", 3)], lambda g: _FakeJob(),
                               lambda g: released.append(g.appid), lambda kind, *a: events.append(kind),
                               sleep=lambda s: None)
        self.assertTrue(farmer.run_round())
        self.assertEqual(set(farmer.jobs), {1})
        steps = [0]

        def sleep(_s):
            steps[0] += 1
            if steps[0] == 3:
                farmer.stop()

        farmer.sleep = sleep
        farmer.set_paused(True)
        farmer._wait()
        self.assertEqual(released, [1])
        self.assertEqual(farmer.jobs, {})


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class SchedulerPauseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.dll = cls.tmp / "fake_legacy.so"
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", str(cls.dll),
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _wait_for(self, cond, timeout=20):
        end = time.monotonic() + timeout
        while time.monotonic() < end and not cond():
            time.sleep(0.2)
        return cond()

    def test_pause_stops_workers_and_resume_restarts_them(self):
        sched = Scheduler([Game(41, "a"), Game(42, "b")], Settings(max_parallel=2), set(),
                          log=lambda m: None, on_change=lambda *a: None,
                          dll=str(self.dll), seconds=120, remember=False)
        sched.start()
        try:
            self.assertTrue(self._wait_for(lambda: len(sched.snapshot().running) == 2))
            self.assertEqual(sched.pause(), 2)
            self.assertTrue(sched.is_paused)
            self.assertTrue(self._wait_for(lambda: not sched.snapshot().running))
            snap = sched.snapshot()
            self.assertEqual(sorted(g.appid for g in snap.pending), [41, 42])
            self.assertEqual(snap.finished, 0)
            time.sleep(1.0)
            self.assertEqual(sched.snapshot().running, [])  # nothing starts while paused
            self.assertTrue(sched.is_alive())
            sched.resume()
            self.assertTrue(self._wait_for(lambda: len(sched.snapshot().running) == 2))
            time.sleep(4.0)     # they must stay: a left-over stop file once ended them again at once
            self.assertEqual(sorted(j.game.appid for j in sched.jobs if j.running()), [41, 42])
            self.assertEqual(sched.snapshot().history, [])
        finally:
            sched.stop(wait=10)


if __name__ == "__main__":
    unittest.main()
