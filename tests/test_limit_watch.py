"""v4.4.2: a game started by hand while Steam's 32 places are full (limit_watch.py)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import limit_watch as lw  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, Translator  # noqa: E402
from steam_idle.scheduler import MODE_IDLE, SteamSlotPool  # noqa: E402
import test_slot_share as shared_places  # noqa: E402

SHARED = json.loads((Path(__file__).parent / "fixtures" / "shared" / "limit_watch.json").read_text("utf-8"))


class SharedCases(unittest.TestCase):
    """The same file is checked by flutter_preview/test/limit_watch_test.dart."""

    def test_options(self) -> None:
        self.assertEqual(lw.DEFAULTS, SHARED["defaults"])
        for raw, want in SHARED["normalized"]:
            self.assertEqual(lw.normalize_options(raw), want)

    def test_looks(self) -> None:
        for case in SHARED["looks"]:
            watch, opts = lw.Watch(), lw.normalize_options(case["options"])
            for s in case["steps"]:
                seen = watch.look(s["now"], s["playing"], s["ours"], opts, pausing=s.get("pausing", False),
                                  at_once=s.get("at_once", False))
                self.assertEqual((list(seen.tell), seen.places), (s["tell"], s["places"]), (case["name"], s["now"]))


class SettingsTests(unittest.TestCase):
    def test_kept_in_the_file(self) -> None:
        self.assertEqual(lw.options_from(Settings()), lw.DEFAULTS)
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "config.json"
            save_settings(Settings(limit_watch_action="room", limit_watch_total=500, limit_watch_phone=False), file)
            again = load_settings(file)
            self.assertEqual((again.limit_watch_action, again.limit_watch_total, again.limit_watch_phone),
                             ("room", 32, False))


class DeskTests(unittest.TestCase):
    def setUp(self) -> None:
        self.s = Settings(pause_when_playing=False)
        self.pool = SteamSlotPool(32)
        self.runner = mock.Mock()
        self.playing: set[int] = set()
        self.log, self.desktop, self.phone = [], [], []
        env = mock.patch.object(lw.play_detect, "env_disabled", return_value=False)
        env.start()
        self.addCleanup(env.stop)
        self.desk = lw.Desk(settings=lambda: self.s, tr=lambda: Translator("de"), pool=self.pool,
                            runners=lambda: [self.runner], name=lambda a: f"Spiel {a}", log=self.log.append,
                            desktop=lambda *a: self.desktop.append(a), phone=lambda *a: self.phone.append(a))
        self.desk.detector = SimpleNamespace(ignored=set(), foreign=lambda own: self.playing - own)
        self.ours = set(range(1, 33))

    def test_tells_everywhere_once(self) -> None:
        self.desk.tick(0, self.ours, True)
        self.assertEqual(self.desktop, [])
        self.playing = {1, 570}                             # 1 is ours
        self.desk.tick(2, self.ours, True)                  # too early for the next look
        self.assertEqual(self.desktop, [])
        for now in (5, 10, 15):
            self.desk.tick(now, self.ours, True)
        self.assertEqual((len(self.desktop), len(self.phone), len(self.log)), (1, 1, 1))
        self.assertIn("Spiel 570", self.desktop[0][1])
        self.assertIn("32", self.desktop[0][1])
        self.assertEqual(self.pool.max_slots, 32)
        self.runner.make_room.assert_not_called()

    def test_quiet_channels(self) -> None:
        self.s.limit_watch_desktop = self.s.limit_watch_phone = False
        self.playing = {570}
        self.desk.tick(0, self.ours, True)
        self.assertEqual((self.desktop, self.phone, len(self.log)), ([], [], 1))

    def test_switched_off(self) -> None:
        self.s.limit_watch = False
        self.playing = {570}
        self.desk.tick(0, self.ours, True)
        self.desk.before_pause(1, {570}, 32)
        self.assertEqual(self.log, [])

    def test_room_is_given_back(self) -> None:
        self.s.limit_watch_action = "room"
        self.playing = {570}
        self.desk.tick(0, self.ours, True)
        self.assertEqual(self.pool.max_slots, 31)
        self.runner.make_room.assert_called_with("most_left")
        self.playing = set()
        self.desk.tick(5, self.ours, True)
        self.desk.tick(10, self.ours, True)
        self.assertEqual(self.pool.max_slots, 32)
        self.playing = {570}
        self.desk.tick(15, self.ours, True)
        self.desk.tick(16, set(), False)                    # everything stopped
        self.assertEqual(self.pool.max_slots, 32)

    def test_says_that_idling_pauses(self) -> None:
        self.s.pause_when_playing, self.s.limit_watch_after_seconds = True, 60
        self.desk.before_pause(0, {570}, 32)
        self.assertIn(Translator("de")("lw_then_pause"), self.desktop[0][1])
        self.desk.tick(100, set(), True)
        self.assertEqual(len(self.desktop), 1)

    def test_text_in_every_language(self) -> None:
        for code in LANGUAGE_NAMES:
            t = Translator(code)
            for pausing in (False, True):
                text = lw.message(t, "Half-Life", 32, lw.DEFAULTS, pausing)
                self.assertIn("Half-Life", text, code)
                self.assertNotIn("{", text, code)


class RoomTests(shared_places.PlacesCase):
    """The scheduler gives up places for the game of the person and takes them back."""

    def test_furthest_game_steps_aside(self) -> None:
        self.pool.max_slots = 4
        pt = self.runner(MODE_IDLE, [shared_places.idle_game(i, 90 - i) for i in range(1, 5)])
        self.step(pt)
        self.assertEqual(self.ids(pt), {1, 2, 3, 4})
        self.assertEqual(pt.make_room("most_left"), 0)
        self.pool.max_slots = 3
        self.assertEqual(pt.make_room("most_left"), 1)
        self.assertEqual(pt.make_room("most_left"), 0)      # asked once, not again while it is still closing
        self.step(pt)
        self.assertEqual((self.ids(pt), [g.appid for g in pt.pending], pt.finished), ({1, 2, 3}, [4], 0))
        self.assertTrue(any("idle4" in line for line in self.lines))
        self.pool.max_slots = 4
        self.step(pt)
        self.assertEqual(self.ids(pt), {1, 2, 3, 4})

    def test_works_without_shared_places(self) -> None:
        self.s.slot_share, self.s.max_parallel = False, 4
        pt = self.runner(MODE_IDLE, [shared_places.idle_game(i, 90 - i) for i in range(1, 7)])
        self.step(pt)
        self.pool.max_slots = 2
        self.assertEqual(pt.make_room("least_left"), 2)
        self.step(pt)
        self.assertEqual(self.ids(pt), {3, 4})


if __name__ == "__main__":
    unittest.main()
