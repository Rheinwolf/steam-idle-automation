"""v4.0.9: Playtime fills every place and lends some to Achievements (slot_share.py + scheduler)."""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import scheduler as sch, slot_share as ss  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import MODE_ACHIEVEMENTS, MODE_IDLE, Scheduler, SteamSlotPool  # noqa: E402

SHARED = json.loads((Path(__file__).parent / "fixtures" / "shared" / "slot_share.json").read_text("utf-8"))


class SharedCases(unittest.TestCase):
    """The same file is checked by flutter_preview/test/slot_share_test.dart."""

    def test_options(self) -> None:
        self.assertEqual(ss.DEFAULTS, SHARED["defaults"])
        for raw, want in SHARED["normalized"]:
            self.assertEqual(ss.normalize_options(raw), want)

    def test_playtime_limit(self) -> None:
        for total, others, borrowed, want in SHARED["limits"]:
            self.assertEqual(ss.playtime_limit(total, others, borrowed), want)

    def test_picks(self) -> None:
        for case in SHARED["picks"]:
            got = ss.pick_to_pause([ss.Running(*g) for g in case["games"]], case["count"],
                                   ss.normalize_options(case["options"]), case["wanted"])
            self.assertEqual(got, case["pick"], case)

    def test_swaps(self) -> None:
        for case in SHARED["swaps"]:
            got = ss.pick_swap([ss.Running(*g) for g in case["games"]], case["waiting"],
                               ss.normalize_options(case["options"]))
            self.assertEqual(got, tuple(case["swap"]) if case["swap"] else None, case["name"])

    def test_loans(self) -> None:
        for case in SHARED["loans"]:
            loan, opts = ss.Loan(), ss.normalize_options(case["options"])
            for now, running, waiting, want in case["steps"]:
                self.assertEqual(loan.update(now, running, waiting, case["limit"], opts), want, (case["name"], now))


class SettingsTests(unittest.TestCase):
    def test_off_by_default_and_kept_in_the_file(self) -> None:
        self.assertEqual(ss.options_from(Settings()), ss.DEFAULTS)
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "config.json"
            save_settings(Settings(slot_share=True, slot_share_pick="newest", slot_share_total=500), file)
            again = load_settings(file)
            self.assertTrue(again.slot_share)
            self.assertEqual((again.slot_share_pick, again.slot_share_total), ("newest", 32))


class FakeJob:
    """A worker that runs until it is stopped, or until ``ends`` contains its AppID."""
    ends: set = set()

    def __init__(self, game, seconds, *_args, achievements_only=False, **_kw) -> None:
        self.game, self.seconds, self.ach = game, seconds, achievements_only
        self.started, self.state = time.monotonic(), "running"
        self.stopped = False
        self.unlocked_now, self.achievements_total = 0, game.achievements_total
        self.achievements = self.achievements_remaining = None
        self.process = mock.Mock(returncode=0)

    @property
    def final_status(self):
        return "stopped" if self.stopped else "finished"

    def running(self) -> bool:
        return not self.stopped and (self.ach, self.game.appid) not in self.ends

    def elapsed(self) -> float:
        return time.monotonic() - self.started

    def remaining(self) -> float:
        return max(0.0, self.seconds - self.elapsed())

    def request_stop(self) -> None:
        self.stopped = True

    def finish(self) -> None:
        pass

    def kill(self) -> None:
        self.stopped = True


def idle_game(appid: int, played_hours: float) -> Game:
    return Game(appid, f"idle{appid}", playtime_minutes=int(played_hours * 60))


def ach_game(appid: int, open_count: int = 5) -> Game:
    return Game(appid, f"ach{appid}", achievements_unlocked=0, achievements_total=open_count, has_stats=True)


class PlacesCase(unittest.TestCase):
    """Both runners on one pool, stepped by hand (no threads, no Steam)."""

    def setUp(self) -> None:
        FakeJob.ends = set()
        patcher = mock.patch.object(sch, "Job", FakeJob)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.pool = SteamSlotPool()
        self.lines: list[str] = []
        self.s = Settings(slot_share=True, slot_share_total=4, slot_share_return_seconds=0, max_parallel=2,
                          achievements_max_parallel=2, skip_above_hours=100, hours_per_game=0, language="en")

    def runner(self, mode, games) -> Scheduler:
        return Scheduler(games, self.s, set(), log=self.lines.append, on_change=lambda *_a: None, remember=False,
                         mode=mode, slot_pool=self.pool, watch_mode=True)

    def step(self, *runners, times=3) -> None:
        for _ in range(times):
            for r in runners:
                r._reap()
                r._share_ask()
                r._share_give()
                r._fill()
                self.assertLessEqual(self.pool.counts()[0], self.s.slot_share_total)

    @staticmethod
    def ids(runner) -> set:
        return {j.game.appid for j in runner.jobs}


class TogetherTests(PlacesCase):
    def test_borrow_and_give_back(self) -> None:
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 7)])   # 6 has the most time left
        ach = self.runner(MODE_ACHIEVEMENTS, [])
        self.step(pt, ach)
        self.assertEqual(self.ids(pt), {1, 2, 3, 4})        # all places, not only max_parallel
        ach.enqueue_games([ach_game(101), ach_game(102), ach_game(103)])
        self.step(ach, pt)
        self.assertEqual(self.ids(ach), {101, 102})
        self.assertEqual(self.ids(pt), {1, 2})              # 3 and 4 were the furthest from the target
        self.assertEqual({g.appid for g in pt.pending[:2]}, {3, 4})
        self.assertEqual(sum("make room" in line for line in self.lines), 2)
        FakeJob.ends = {(True, 101), (True, 102)}
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), ({103}, {1, 2} | (self.ids(pt) & {3, 4})))
        self.assertEqual(len(pt.jobs), 3)                   # one place is back already
        FakeJob.ends.add((True, 103))
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), (set(), {1, 2, 3, 4}))
        self.assertEqual(pt.finished, 0)

    def test_off_keeps_the_old_limits(self) -> None:
        self.s.slot_share = False
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 7)])
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(101)])
        self.step(pt, ach)
        self.assertEqual((len(pt.jobs), self.ids(ach)), (2, {101}))
        self.assertEqual(pt.parallel_limit, 2)

    def test_game_that_idles_itself_uses_its_own_place(self) -> None:
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 6)])
        ach = self.runner(MODE_ACHIEVEMENTS, [])
        self.step(pt, ach)
        ach.enqueue_games([ach_game(1)])                    # closest to its target, but it is the one that is needed
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), ({1}, {2, 3, 4}))
        FakeJob.ends = {(True, 1)}
        self.step(ach, pt)
        self.assertEqual(self.ids(pt), {1, 2, 3, 4})

    def test_games_of_playtime_are_left_alone_when_told_so(self) -> None:
        self.s.slot_share_same_game = False
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 6)])
        ach = self.runner(MODE_ACHIEVEMENTS, [])
        self.step(pt, ach)
        ach.enqueue_games([ach_game(1)])
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), (set(), {1, 2, 3, 4}))

    def test_own_place_with_every_achievement_place_busy(self) -> None:
        """A waiting game that idles is only stopped when it really is its turn."""
        self.s.achievements_max_parallel = 1
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 6)])
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(101), ach_game(1)])
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), ({101}, {1, 2, 3}))
        FakeJob.ends = {(True, 101)}
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), self.ids(pt)), ({1}, {2, 3, 4}))

    def test_slow_unlocks_have_their_own_limit(self) -> None:
        self.s.slot_share_slow_max, self.s.ach_pace_mode = 1, "global"
        self.s.ach_pace_basis, self.s.ach_pace_minutes = "achievement", 10.0
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(101, 50), ach_game(102, 50), ach_game(103, 1)])
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 7)])
        self.step(ach, pt)
        self.assertEqual((self.ids(ach), len(pt.jobs)), ({101, 103}, 2))
        FakeJob.ends = {(True, 103)}
        self.step(ach, pt)                                  # 102 waits for the slow place, Playtime gets the other one
        self.assertEqual((self.ids(ach), len(pt.jobs)), ({101}, 3))

    def test_batch_waits_without_disturbing_playtime(self) -> None:
        self.s.slot_share_batch = 3
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 7)])
        ach = self.runner(MODE_ACHIEVEMENTS, [])
        self.step(pt, ach)
        ach.enqueue_games([ach_game(101), ach_game(102)])
        self.step(ach, pt)
        self.assertEqual((len(ach.jobs), len(pt.jobs)), (0, 4))
        ach.enqueue_games([ach_game(103)])
        self.step(ach, pt)
        self.assertEqual((len(ach.jobs), len(pt.jobs)), (2, 2))

    def test_paused_or_ended_achievements_free_their_places(self) -> None:
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(101), ach_game(102)])
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 7)])
        self.step(ach, pt)
        self.assertEqual(len(pt.jobs), 2)
        ach.pause()
        self.step(ach, pt)
        self.assertEqual((len(ach.jobs), len(pt.jobs)), (0, 4))
        ach.resume()
        self.step(ach, pt)
        self.assertEqual((len(ach.jobs), len(pt.jobs)), (2, 2))
        ach._stop.set()
        ach._share_end()
        FakeJob.ends = {(True, 101), (True, 102)}
        ach._reap()
        self.step(pt)
        self.assertEqual(len(pt.jobs), 4)

    def test_other_places_count(self) -> None:
        self.assertTrue(self.pool.try_acquire(9001, "cards"))
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 7)])
        self.step(pt)
        self.assertEqual((len(pt.jobs), pt.parallel_limit), (3, 3))

    def test_cards_get_a_place_while_playtime_fills_all_of_them(self) -> None:
        """v4.1.3: with 32 of 32 places in use trading cards never got a turn."""
        self.pool, self.s.slot_share_total = SteamSlotPool(4), 4
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 9)])
        self.assertTrue(pt.settings.slot_share)
        self.step(pt)
        self.assertFalse(self.pool.wait_acquire(9001, "cards", 0))              # not shared: a plain no
        self.assertFalse(self.pool.wait_acquire(1, "cards", 5))                 # runs as playtime already
        self.assertFalse(self.pool.wait_acquire(9001, "cards", 5, lambda: True))
        got: list = []
        asker = threading.Thread(target=lambda: got.append(self.pool.wait_acquire(9001, "cards", 10)))
        asker.start()
        end = time.monotonic() + 8
        while asker.is_alive() and time.monotonic() < end:
            self.step(pt, times=1)
            time.sleep(0.02)
        asker.join(1)
        self.step(pt)
        self.assertEqual((got, self.pool.asked, len(pt.jobs)), ([True], 0, 3))
        self.pool.release(9001)
        self.step(pt)
        self.assertEqual(len(pt.jobs), 4)

    def test_switching_it_off_stops_the_surplus(self) -> None:
        """v4.1.3: otherwise Achievements waited until the extra playtime games were done."""
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 7)])
        self.step(pt)
        self.assertEqual(len(pt.jobs), 4)
        self.s.slot_share = False
        self.step(pt)
        self.assertEqual((len(pt.jobs), len(pt.pending), pt.finished), (2, 4, 0))
        self.s.max_parallel = 1                             # a lower number alone still lets running games finish
        self.step(pt)
        self.assertEqual(len(pt.jobs), 2)

    def test_resume_in_the_normal_order(self) -> None:
        self.s.slot_share_resume, self.s.achievements_max_parallel = "queue", 1
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 7)])
        ach = self.runner(MODE_ACHIEVEMENTS, [])
        self.step(pt, ach)
        pt.enqueue_games([idle_game(50, 95)])
        ach.enqueue_games([ach_game(101)])
        self.step(ach, pt)
        self.assertEqual([g.appid for g in pt.pending], [50, 4, 5, 6])

    def full_house(self):
        """After a restart: four games run with one place lent, the nearly finished one (9) waits."""
        self.s.achievements_max_parallel, self.s.playtime_order = 1, "least_left"
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 6)])
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(101)])
        self.step(ach, pt)
        self.assertEqual(self.ids(pt), {1, 2, 3})
        return pt, ach

    def test_nearly_done_game_takes_the_place_of_the_furthest(self) -> None:
        """v4.6.9: Alien: Isolation waited 6 minutes before its target while a game with 12 hours left ran."""
        for resume in ("first", "queue"):
            with self.subTest(resume=resume):
                self.setUp()
                self.s.slot_share_resume = resume
                pt, ach = self.full_house()
                pt.enqueue_games([idle_game(9, 99.9)])
                self.step(ach, pt)
                self.assertEqual((self.ids(ach), self.ids(pt)), ({101}, {1, 2, 9}))
                self.assertEqual(pt.pending[0].appid, 3)    # it goes on first
                before = len(self.lines)
                self.step(ach, pt, times=6)                 # and nothing moves any more
                self.assertEqual((self.ids(pt), len(self.lines)), ({1, 2, 9}, before))
                FakeJob.ends = {(True, 101)}
                self.step(ach, pt)
                self.assertEqual(self.ids(pt), {1, 2, 3, 9})

    def test_no_swap_when_nothing_is_lent_or_the_order_is_another(self) -> None:
        pt = self.runner(MODE_IDLE, [idle_game(i, 90 - i) for i in range(1, 6)])
        self.step(pt)
        pt.enqueue_games([idle_game(9, 99.9)])
        self.step(pt)
        self.assertEqual(self.ids(pt), {1, 2, 3, 4})        # every place is Playtime's own: 9 is simply next
        for key, value in (("playtime_order", "name_asc"), ("slot_share_pick", "newest")):
            with self.subTest(key=key):
                self.setUp()
                pt, ach = self.full_house()
                setattr(self.s, key, value)
                running = self.ids(pt)
                pt.enqueue_games([idle_game(9, 99.9)])
                self.step(ach, pt)
                self.assertEqual(self.ids(pt), running)

    def test_game_started_by_hand_keeps_its_place(self) -> None:
        pt, ach = self.full_house()
        pt._by_hand.add(3)
        pt.enqueue_games([idle_game(9, 99.9)])
        self.step(ach, pt)
        self.assertEqual(self.ids(pt), {1, 3, 9})

    def test_real_threads(self) -> None:
        self.s.slot_share_total = 6
        pt = self.runner(MODE_IDLE, [idle_game(i, 10) for i in range(1, 9)])
        ach = self.runner(MODE_ACHIEVEMENTS, [ach_game(100 + i) for i in range(3)])

        def until(check) -> None:
            end = time.monotonic() + 15
            while time.monotonic() < end and not check():
                time.sleep(0.05)
            self.assertTrue(check())

        pt.start()
        ach.start()
        try:
            until(lambda: len(ach.jobs) == 2 and len(pt.jobs) == 4)
            FakeJob.ends = {(True, 100 + i) for i in range(3)}
            until(lambda: not ach.jobs and len(pt.jobs) == 6)
        finally:
            ach.stop(wait=5)
            pt.stop(wait=5)
        self.assertEqual(self.pool.counts()[0], 0)


class WindowTests(unittest.TestCase):
    def test_other_limits_follow_the_option(self) -> None:
        s = Settings(max_parallel=20, slot_share_total=31)
        self.assertEqual((ss.slots_key(s), ss.playtime_slots(s), ss.pool_size(s)), ("max_parallel", 20, 32))
        s.slot_share = True
        self.assertEqual((ss.slots_key(s), ss.playtime_slots(s), ss.pool_size(s)), ("slot_share_total", 31, 31))

    def test_note(self) -> None:
        t = Translator("en")
        self.assertEqual(ss.note(t, Settings()), ("", False))
        text, warn = ss.note(t, Settings(slot_share=True, achievements_max_parallel=2, ach_pace_mode="global",
                                         pause_when_playing=False))
        self.assertTrue(warn)                               # all 32 places and no pause while you play
        self.assertEqual(len(text.splitlines()), 3)
        self.assertNotIn("{", text)
        self.assertFalse(ss.note(t, Settings(slot_share=True, slot_share_total=31, pause_when_playing=False))[1])

    def test_fields_of_the_new_window(self) -> None:
        from steam_idle.qt_ui import settings_fields as sf
        fields = {f.key: f for page in sf.GROUPS for sec in page.sections for f in sec.items if isinstance(f, sf.Field)}
        self.assertLessEqual(set(ss.DEFAULTS), set(fields))
        self.assertTrue(fields["max_parallel"].when(Settings()))
        self.assertFalse(fields["max_parallel"].when(Settings(slot_share=True)))

    def test_group_of_the_classic_window(self) -> None:
        try:
            import tkinter as tk
            root = tk.Tk()
        except Exception:
            self.skipTest("no display")
        from tkinter import ttk
        from steam_idle.slot_share_ui import SlotShareMixin
        try:
            ui = type("Ui", (SlotShareMixin,), {})()
            ui.t, ui.settings, ui.vars, ui._settings_groups = Translator("en"), Settings(), {}, {}
            ui._build_share_group(ttk.Frame(root))
            self.assertEqual(ui.vars["share_note"].get(), "")
            ui.vars["slot_share"].set(True)
            ui.vars["slot_share_total"].set("31")
            ui.vars["slot_share_pick"].set(ui.t("share_pick_newest"))
            ui.vars["slot_share_keep_minutes"].set("2,5")
            ui.vars["slot_share_batch"].set("oops")
            self.assertIn("31", ui.vars["share_note"].get())
            ui._share_apply()
            s = ui.settings
            self.assertEqual((s.slot_share, s.slot_share_total, s.slot_share_pick, s.slot_share_keep_minutes,
                              s.slot_share_batch), (True, 31, "newest", 2.5, 1))
            ui.settings = Settings()
            ui._share_reload()
            self.assertFalse(ui.vars["slot_share"].get())
        finally:
            root.destroy()


if __name__ == "__main__":
    unittest.main()
