"""The Playtime plan (v3.1.7): blocks that build on each other."""
from __future__ import annotations

import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, plans, playlists, playtime_dice, price_target, scheduler as sch
from steam_idle.config import Settings
from steam_idle.eta import estimate_playtime_eta, playtime_load
from steam_idle.library import Game
from steam_idle.progress import ROW_DONE, ROW_FILTERED, build_view


def game(appid: int, hours: float = 0.0, kind: str = "game", name: str = "") -> Game:
    return Game(appid, name or f"Game {appid}", round(hours * 60), kind=kind)


def plan(*blocks: dict, **more) -> dict:
    return plans.clean_plan({"name": "p", "blocks": list(blocks), **more}, "p1")


def settings(*blocks: dict, **more) -> Settings:
    base = {k: more.pop(k) for k in ("unknown", "family") if k in more}
    s = Settings(**{"skip_above_hours": 0.0, "hours_per_game": 0.0, "max_parallel": 4, "slot_share": False, **more})
    s.plans, s.plan_active = [plan(*blocks, **base)], "p1"
    return s


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.folder = Path(tempfile.mkdtemp())
        for what in (mock.patch.object(cfg, "DATA_DIR", self.folder),):
            what.start()
            self.addCleanup(what.stop)
        for clean in (plans.forget, lambda: playlists.set_groups(None)):
            clean()
            self.addCleanup(clean)

    def sides(self, **groups: str) -> None:
        playlists.set_groups({int(k[1:]): v for k, v in groups.items()})
        plans._grouped = ("paid", "free")


class CleaningTest(Base):
    def test_nonsense_becomes_a_plan_that_works(self) -> None:
        out = plans.normalize_plans([{"blocks": [{"goal": "x", "hours": "abc", "minutes": 10 ** 400, "games": 5, "low": 9, "high": 2, "share": 900}, 3]}, "no"])
        self.assertEqual(len(out), 1)
        block = out[0]["blocks"][0]
        self.assertEqual((block["goal"], block["hours"], block["games"], block["low"], block["high"], block["share"]),
                         ("hours", 100.0, "all", 9.0, 2.0, 100))       # sorted where they are used

    def test_ids_stay_apart(self) -> None:
        out = plans.normalize_plans([{"id": "a", "blocks": [{"id": "b1"}, {"id": "b1"}]}, {"id": "a"}])
        self.assertEqual([p["id"] for p in out], ["a", "plan1"])
        self.assertEqual([b["id"] for b in out[0]["blocks"]], ["b1", "b2"])

    def test_no_price_goal_for_free_games(self) -> None:
        self.assertEqual(plans.clean_block({"games": "free", "goal": "price"})["goal"], "hours")

    def test_the_order_of_the_list_needs_a_list(self) -> None:
        self.assertEqual(plans.clean_block({"order": "list", "goal": "list"})["order"], "least_left")
        self.assertEqual(plans.clean_block({"games": "list:pl1", "order": "list"})["order"], "list")

    def test_changing_plans(self) -> None:
        p = plans.add_block(plan({"hours": 5}), {"hours": 7})
        self.assertEqual([b["hours"] for b in p["blocks"]], [5, 7])
        self.assertEqual([b["hours"] for b in plans.move_block(p, "b2", -1)["blocks"]], [7, 5])
        self.assertEqual([b["id"] for b in plans.drop_block(p, "b1")["blocks"]], ["b2"])
        self.assertEqual(plans.changed(p, "b2", "goal", "endless")["blocks"][1]["goal"], "endless")
        self.assertEqual(plans.changed(p, "", "unknown", "free")["unknown"], "free")
        self.assertEqual(len(plans.drop_block(plan({}), "b1")["blocks"]), 1)

    def test_templates_are_clean(self) -> None:
        for word in plans.TEMPLATES:
            made = plans.template(word, [], "x")
            self.assertEqual(plans.clean_plan(made, made["id"]), made)


class StageTest(Base):
    def test_blocks_build_on_each_other(self) -> None:
        s = playlists.view(settings({"goal": "touch", "minutes": 5}, {"goal": "hours", "hours": 40}))
        c = playlists.plan(s)
        self.assertEqual([c.stage(1, h) for h in (0, 5 / 60, 39, 40)], [0, 1, 1, plans.DONE])
        self.assertAlmostEqual(sch.run_seconds(game(1), s), 6 * 60)
        self.assertAlmostEqual(sch.run_seconds(game(1, 39), s), 1.1 * 3600)

    def test_what_is_passed_stays_passed_until_steam_disagrees(self) -> None:
        s = playlists.view(settings({"hours": 10}, {"hours": 20}))
        plans.passed("b1", 1)
        self.assertEqual(playlists.plan(s).stage(1, 9.0), 1)
        plans.recall([1])
        self.assertEqual(playlists.plan(s).stage(1, 9.0), 0)

    def test_paid_and_free(self) -> None:
        self.sides(a1="paid", a2="free")
        s = playlists.view(settings({"games": "paid", "hours": 40}, {"games": "free", "hours": 5}))
        c = playlists.plan(s)
        self.assertEqual((c.stage(1, 6), c.stage(2, 1), c.stage(2, 5)), (0, 1, plans.DONE))
        self.assertEqual(c.stage(3, 1), 0)      # came after the last look at the prices: counts as "unknown"

    def test_filters_count_inside_a_block_but_not_in_a_list(self) -> None:
        s = settings({"hours": 5}, {"games": "list:pl1", "hours": 9}, include_free=False)
        s.playlists = playlists.normalize_playlists([{"id": "pl1", "name": "L", "games": [2]}])
        chosen = sch.select_games([game(1), game(2, kind="free"), game(3, kind="free")], set(), playlists.view(s))
        self.assertEqual([g.appid for g in chosen.todo], [1, 2])
        self.assertEqual([g.appid for g in chosen.skipped[sch.SKIP_FILTERED]], [3])

    def test_excluded_games(self) -> None:
        s = settings({"hours": 5}, excluded=[1])
        chosen = sch.select_games([game(1), game(2)], set(), playlists.view(s))
        self.assertEqual([g.appid for g in chosen.skipped[sch.SKIP_EXCLUDED]], [1])

    def test_missing_prices_are_no_target(self) -> None:
        s = settings({"goal": "price", "price_goal": 0.5})
        view = playlists.view(s)
        self.assertTrue(plans.waits(s))
        self.assertEqual(playlists.plan(view).stage(1, 0), plans.WAIT)
        store = {1: mock.Mock(regular=2000, final=1000, lowest=None, free=False), 2: mock.Mock(regular=None, final=None, lowest=None, free=True)}
        plans.compute(s, [game(1), game(2)], lambda _source: store, dict, lambda: ({}, {}))()
        self.assertFalse(plans.waits(s))
        self.assertAlmostEqual(sch.game_target(1, view, 0), price_target.target_hours(20.0, 0.5))
        self.assertEqual(playlists.plan(view).stage(2, 0), plans.NO_TARGET)

    def test_each_remembers_over_the_next_start(self) -> None:
        s, done = settings({"goal": "each", "hours": 2}), {1}
        plans.use_done(done)
        chosen = sch.select_games([game(1), game(2, 500)], done, playlists.view(s))
        self.assertEqual([g.appid for g in chosen.todo], [2])

    def test_random_hours_stay_and_lie_between(self) -> None:
        s = playlists.view(settings({"goal": "random", "low": 36, "high": 384}))
        first = [sch.game_target(a, s, 0) for a in range(1, 300)]
        self.assertTrue(all(36 <= h <= 384 for h in first))
        self.assertGreater(len(set(first)), 200)
        self.assertEqual(first, [sch.game_target(a, s, 0) for a in range(1, 300)])
        plans.roll_again()
        self.assertNotEqual(first, [sch.game_target(a, s, 0) for a in range(1, 300)])

    def test_only_a_part_of_the_games(self) -> None:
        s = playlists.view(settings({"hours": 5, "share": 30}))
        count = len(sch.select_games([game(a) for a in range(1, 1001)], set(), s).todo)
        self.assertTrue(220 < count < 380, count)

    def test_most_progress_first(self) -> None:
        s = playlists.view(settings({"goal": "hours", "hours": 100, "order": "most_done"}))
        self.assertEqual([g.appid for g in sch.select_games([game(1, 5), game(2, 80), game(3, 40)], set(), s).todo], [2, 3, 1])
        old = Settings(skip_above_hours=100, playtime_order="most_done")
        self.assertEqual([g.appid for g in sch.select_games([game(1, 5), game(2, 80), game(3, 40)], set(), old).todo], [2, 3, 1])

    def test_blocks_with_different_orders_can_be_sorted_together(self) -> None:
        s = settings({"goal": "touch", "order": "random"}, {"hours": 50, "order": "name_desc"}, {"games": "list:pl1", "order": "list", "hours": 90})
        s.playlists = playlists.normalize_playlists([{"id": "pl1", "name": "L", "games": [9, 8]}])
        games = [game(1), game(2, 1), game(3, 1), game(8, 60), game(9, 60)]
        self.assertEqual([g.appid for g in sch.select_games(games, set(), playlists.view(s), random_seed=1).todo], [1, 3, 2, 9, 8])


class OutlookTest(Base):
    def test_every_block_counts_for_the_time_left(self) -> None:
        s = playlists.view(settings({"goal": "touch", "minutes": 54, "extra_minutes": 6}, {"hours": 9.9}, max_parallel=2))
        games = [game(1), game(2)]
        # one hour each, then to 10 h: 1 + 9 hours, side by side
        self.assertAlmostEqual(sch.select_games(games, set(), s).estimated_hours(s), 10.0, places=3)
        self.assertAlmostEqual(estimate_playtime_eta(games, set(), s, now_ts=0).remaining_seconds, 36000, places=1)
        load = playtime_load(games, set(), s)
        self.assertEqual((len(load.pending), len(load.later)), (2, 2))

    def test_a_block_with_few_places_takes_longer(self) -> None:
        s = playlists.view(settings({"goal": "each", "hours": 1, "parallel": 1}, max_parallel=4))
        self.assertAlmostEqual(sch.select_games([game(1), game(2)], set(), s).estimated_hours(s), 2.0)

    def test_the_overview(self) -> None:
        self.sides(a1="paid", a2="free", a3="free")
        s = settings({"games": "paid", "hours": 40}, {"games": "free", "hours": 5})
        rows = {r.appid: r for r in build_view([game(1, 10), game(2, 5), game(3)], s, set(), None).rows}
        self.assertEqual([rows[a].group for a in (1, 2, 3)], ["b1", "b2", "b2"])
        self.assertEqual((rows[1].target, rows[2].state, rows[3].target), (40, ROW_DONE, 5))
        s = settings({"games": "free", "hours": 5})
        rows = {r.appid: r for r in build_view([game(1, 10), game(2)], s, set(), None).rows}
        self.assertEqual(rows[1].state, ROW_FILTERED)


class TakeOverTest(Base):
    """Settings of before become a plan that does the same."""
    def same(self, s: Settings, games: list[Game], done: set[int] = frozenset()) -> dict:
        view = playlists.view(s)
        before = [(g.appid, round(sch.run_seconds(g, view))) for g in sch.select_games(games, set(done), view).todo]
        endless = sch.is_endless_mode(view)
        plans.use_done(set(done))
        self.assertTrue(plans.adopt(s))
        if plans._needs(plans.active(s)["blocks"])[0]:
            plans._grouped = (plans.active(s)["unknown"], plans.active(s)["family"])
        after = [(g.appid, round(sch.run_seconds(g, view))) for g in sch.select_games(games, set(done), view).todo]
        self.assertEqual(after, before)
        self.assertEqual(sch.is_endless_mode(view), endless)
        self.assertFalse(plans.adopt(s))
        return plans.active(s)

    GAMES = [game(1, 5), game(2, 30), game(3), game(4, 200), game(5, 0.02)]

    def test_plain_settings(self) -> None:
        for more in ({"skip_above_hours": 100}, {"skip_above_hours": 100, "hours_per_game": 3}, {"hours_per_game": 2},
                     {"skip_above_hours": 50, "playtime_order": "most_left"}, {"skip_above_hours": 50, "excluded": [2]}):
            with self.subTest(more):
                self.same(Settings(**{"skip_above_hours": 0.0, "hours_per_game": 0.0, **more}), self.GAMES, {3})
        # "until I stop" no longer leaves out what an earlier goal had finished
        self.same(Settings(skip_above_hours=0.0, hours_per_game=0.0), self.GAMES)

    def test_free_and_paid(self) -> None:
        self.sides(a1="paid", a2="free", a3="free", a4="paid", a5="skip")
        for ident, count in (("@free_first", 2), ("@paid_first", 2), ("@free", 1)):
            for goal in ("app", "total", "each", "endless"):
                with self.subTest(ident=ident, goal=goal):
                    p = self.same(Settings(skip_above_hours=100, playlist_active=ident, playlist_split={"goal": goal, "hours": 20}), self.GAMES)
                    self.assertEqual(len(p["blocks"]), count)

    def test_touch(self) -> None:
        for which in ("all", "free_first", "paid", "free"):
            with self.subTest(which):
                self.sides(a1="paid", a2="free", a3="free", a4="paid", a5="paid")
                playlists.set_paid([1, 4, 5])
                self.addCleanup(playlists.set_paid, None)
                self.same(Settings(playlist_active="@touch", touch_games=which, touch_minutes=7), self.GAMES)

    def test_a_playlist(self) -> None:
        for more in ({"goal": "app"}, {"goal": "total", "hours": 50}, {"goal": "each", "hours": 2}, {"goal": "endless"}, {"order": "app"}):
            s = Settings(skip_above_hours=100, playlist_active="pl1", max_parallel=3)
            s.playlists = playlists.normalize_playlists([{"id": "pl1", "name": "L", "games": [3, 1, 2], **more}])
            with self.subTest(more):
                view = playlists.view(s)
                places = view.max_parallel
                self.same(s, self.GAMES)
                self.assertEqual(view.max_parallel, places)

    def test_old_keys_still_steer(self) -> None:
        s = Settings(skip_above_hours=100, hours_per_game=0)
        plans.adopt(s)
        s.skip_above_hours = 30.0
        self.assertTrue(plans.follow(s, ["skip_above_hours"]))
        self.assertEqual(plans.active(s)["blocks"][0]["hours"], 30)
        s.playlist_active = "@touch"
        self.assertTrue(plans.follow(s, ["playlist_active"]))
        self.assertEqual(plans.active(s)["blocks"][0]["goal"], "touch")
        self.assertFalse(plans.follow(s, ["qt_design"]))

    def test_one_old_hour_key_leaves_the_rest_alone(self) -> None:
        """v3.1.9: the keys beside it are left over from before the plan and must not come back."""
        s = Settings(skip_above_hours=100, hours_per_game=0, target_mode="price", price_goal=0.5)
        s.plans, s.plan_active = [plan({"hours": 40, "cap": 2}, {"goal": "each", "hours": 3}, {"goal": "endless"})], "p1"
        s.hours_per_game = 5.0
        self.assertTrue(plans.follow(s, ["hours_per_game"]))
        self.assertEqual([(b["goal"], b["hours"], b["cap"]) for b in plans.active(s)["blocks"]],
                         [("hours", 40, 5), ("each", 5, 0), ("each", 5, 0)])
        s.skip_above_hours = 60.0
        plans.follow(s, ["skip_above_hours"])
        self.assertEqual([(b["goal"], b["hours"], b["cap"]) for b in plans.active(s)["blocks"]],
                         [("hours", 60, 5), ("hours", 60, 5), ("hours", 60, 5)])
        s.skip_above_hours = 0.0
        plans.follow(s, ["skip_above_hours"])
        self.assertEqual({(b["goal"], b["hours"]) for b in plans.active(s)["blocks"]}, {("each", 5)})
        s.plans = [plan({"goal": "combo", "hours": 70, "cap": 1})]
        plans.follow(s, ["hours_per_game"])
        self.assertEqual([(b["goal"], b["hours"], b["cap"]) for b in plans.active(s)["blocks"]], [("combo", 70, 5)])

    def test_a_playlist_with_the_target_of_the_settings(self) -> None:
        """v3.1.9: that target may be a price per hour. Nobody asked for the prices, so the run waited for ever."""
        store = {1: mock.Mock(regular=2000, final=1000, lowest=None, free=False)}
        times = {1: mock.Mock(main=30.0, extra=None, complete=None, reports=50)}
        for mode in ("price", "combo", "beat"):
            with self.subTest(mode):
                plans.forget()
                s = Settings(target_mode=mode, skip_above_hours=50, price_goal=0.5, playlist_active="pl1")
                s.playlists = playlists.normalize_playlists([{"id": "pl1", "name": "L", "games": [1], "goal": "app"}])
                plans.adopt(s)
                self.assertTrue(plans.waits(s))
                self.assertEqual((plans.needs_prices(s), plans.uses_beat(s)), (True, mode == "beat"))
                with mock.patch.object(plans.beat_times, "compute_targets", return_value={1: 30.0}):
                    plans.compute(s, [game(1)], lambda _source: store, dict, lambda: (times, {}))()
                self.assertFalse(plans.waits(s))
                view = playlists.view(s)
                self.assertEqual(playlists.plan(view).stage(1, 0), 0)
                self.assertAlmostEqual(sch.game_target(1, view, 0), 30.0 if mode == "beat" else price_target.target_hours(20.0, 0.5))
                if mode == "price":     # another price goal in the settings counts at once
                    s.price_goal = 0.25
                    self.assertTrue(plans.waits(s))
                    self.assertEqual(playlists.plan(view).stage(1, 0), plans.WAIT)

    def test_the_file_of_before_is_kept(self) -> None:
        file = self.folder / "config.json"
        with mock.patch.object(cfg, "CONFIG_FILE", file):
            cfg.save_settings(Settings(skip_above_hours=77))
            s = cfg.load_settings()
            self.assertEqual(s.plan_active, "")
            self.assertTrue(plans.take_over(s))
            self.assertTrue((self.folder / plans.BACKUP).exists())
            again = cfg.load_settings()
            self.assertEqual((plans.active(again)["blocks"][0]["hours"], again.skip_above_hours), (77, 77))
            self.assertFalse(plans.take_over(again))


class FakeJob:
    """A worker without a process: runs until the test says it is over."""
    turned_away = False

    def __init__(self, game: Game, seconds: float, *_a, **_k) -> None:
        self.game, self.seconds, self.state, self.final_status, self.asked = game, seconds, "running", None, False
        self.ran, self.unlocked_now, self.achievements, self.achievements_total = 0.0, 0, None, None
        self.achievements_remaining, self.start_unlocked, self.started, self.on = None, 0, time.monotonic(), True
        self.process = mock.Mock(returncode=0)

    def running(self) -> bool:
        return self.on

    def elapsed(self) -> float:
        return self.ran

    def remaining(self) -> float:
        return max(0.0, self.seconds - self.ran)

    def finish(self) -> None:
        pass

    def request_stop(self) -> None:
        self.asked, self.on, self.final_status = True, False, "stopped"

    def through(self) -> None:
        self.ran, self.on, self.final_status = self.seconds, False, "finished"


class RunTest(Base):
    def run_of(self, games: list[Game], *blocks: dict, **more) -> sch.Scheduler:
        s = settings(*blocks, **more)
        view, self.done = playlists.view(s), set()
        plans.use_done(self.done)
        for what in (mock.patch.object(sch, "Job", FakeJob), mock.patch.object(sch, "save_done")):
            what.start()
            self.addCleanup(what.stop)
        run = sch.Scheduler(sch.select_games(games, self.done, view).todo, view, self.done, log=lambda _l: None, on_change=lambda *_a: None)
        run._fill()
        return run

    @staticmethod
    def ids(run: sch.Scheduler) -> list[int]:
        return sorted(j.game.appid for j in run.jobs)

    def step(self, run: sch.Scheduler, *appids: int) -> None:
        for job in run.jobs:
            if job.game.appid in appids:
                job.through()
        run._reap()
        run._fill()

    def test_the_price_pages_follow_the_plan(self):
        s = cfg.Settings(price_source="lowest", price_goal=0.5, price_max_hours=80)
        self.assertEqual(plans.price_options(s), ("lowest", 0.5, 80))
        plans.adopt(s)
        plans.put(s, plans.clean_plan({"name": "x", "blocks": [{"goal": "hours"}, {"goal": "price", "price_source": "current", "price_goal": 0.02,
                                                                                  "price_max_hours": 300}]}, s.plan_active))
        self.assertEqual(plans.price_options(s), ("current", 0.02, 300))

    def test_a_new_block_stays_what_it_is(self) -> None:
        """Its id says what it starts with, so moving or removing the blocks around it changes nothing in it."""
        s = settings({"games": "paid"}, {"games": "free"})
        self.assertEqual(plans.new_id(s.plans[0]), "b3")
        for order in ("b1,b2,b3", "b3,b1", "b3"):
            block = plans.drafted(s, {"plan.p1.blocks": order})["plans"][0]["blocks"]
            self.assertEqual([b["games"] for b in block if b["id"] == "b3"], ["all"], order)
        self.assertEqual(plans.new_id(settings({"games": "paid"}).plans[0]), "f1")
        self.assertEqual(plans.new_id(settings({"games": "free"}).plans[0]), "p1")
        made = plans.drafted(s, {"plan.p1.blocks": "b1,p1,f1"})["plans"][0]["blocks"]
        self.assertEqual([(b["games"], b["goal"]) for b in made], [("paid", "hours"), ("paid", "random"), ("free", "hours")])

    def test_a_game_goes_on_to_its_next_block(self) -> None:
        run = self.run_of([game(1), game(2)], {"goal": "touch", "minutes": 5}, {"hours": 10}, max_parallel=1)
        self.assertEqual(self.ids(run), [1])
        self.step(run, 1)
        self.assertEqual((self.ids(run), run.finished), ([2], 0))        # first everybody five minutes
        self.step(run, 2)
        self.assertEqual(len(run.jobs), 1)
        self.assertGreater(run.jobs[0].seconds, 9 * 3600)
        self.step(run, 1, 2)
        self.step(run, 1, 2)
        self.assertEqual((run.jobs, run.pending, run.finished, self.done), ([], [], 2, {1, 2}))

    def test_strict_blocks_wait_and_others_use_free_places(self) -> None:
        for wait, expected in ((True, [1]), (False, [1, 2, 3])):
            with self.subTest(wait):
                plans.begin()
                self.sides(a1="paid", a2="free", a3="free")
                run = self.run_of([game(1), game(2), game(3)], {"games": "paid", "hours": 40}, {"games": "free", "hours": 5, "wait": wait})
                self.assertEqual(self.ids(run), expected)
                self.assertEqual(run.snapshot().later, frozenset() if not wait else frozenset({2, 3}))

    def test_places_of_a_block(self) -> None:
        self.sides(a1="paid", a2="paid", a3="free", a4="free")
        run = self.run_of([game(a) for a in (1, 2, 3, 4)], {"games": "paid", "hours": 40, "parallel": 1},
                          {"games": "free", "hours": 5, "wait": False, "parallel": 2})
        self.assertEqual(self.ids(run), [1, 3, 4])

    def test_ran_once_is_written_down_at_once(self) -> None:
        run = self.run_of([game(1, 50)], {"goal": "each", "hours": 2}, {"hours": 100})
        self.step(run, 1)
        self.assertEqual((self.done, self.ids(run)), ({1}, [1]))
        self.assertGreater(run.jobs[0].seconds, 47 * 3600)

    def test_changing_the_plan_while_it_runs(self) -> None:
        self.sides(a1="paid", a2="free")
        run = self.run_of([game(1), game(2)], {"games": "paid", "hours": 40}, {"games": "free", "hours": 5, "wait": False})
        self.assertEqual(self.ids(run), [1, 2])
        base = run.settings._base
        base.plans = [plan({"games": "free", "hours": 5}, {"games": "paid", "hours": 60})]
        run.retarget([game(1), game(2)])
        run._reap()
        run._fill()
        self.assertEqual(self.ids(run), [2])
        self.assertEqual([g.appid for g in run.pending], [1])

    def test_a_higher_target_counts_for_games_that_were_through(self) -> None:
        """v3.1.9: 10 hours became 20 while the run was on; whoever had its 10 hours stayed "done"."""
        run = self.run_of([game(1)], {"hours": 10})
        self.step(run, 1)
        self.assertEqual((run.jobs, run.finished), ([], 1))
        base, library = run.settings._base, [game(1, 9.99)]         # Steam is a little behind
        base.plans = [plan({"hours": 10, "order": "name_asc"})]
        run.retarget(library)
        self.assertEqual(run.pending, [])       # the same target: still through
        base.plans = [plan({"hours": 20})]
        run.retarget(library)
        run._fill()
        self.assertEqual(self.ids(run), [1])

    def test_another_plan_begins_with_nothing_behind_it(self) -> None:
        run = self.run_of([game(1)], {"hours": 10}, {"games": "list:gone"})
        self.step(run, 1)
        base = run.settings._base
        base.plans = [*base.plans, plans.clean_plan({"name": "q", "blocks": [{"goal": "each", "hours": 3, "remember": False}]}, "p2")]
        base.plan_active = "p2"             # its first block is called "b1" as well
        run.retarget([game(1, 10)])
        run._fill()
        self.assertEqual(self.ids(run), [1])

    def test_new_dice_count_for_games_that_were_through(self) -> None:
        run = self.run_of([game(1)], {"goal": "random", "low": 1, "high": 100})
        self.step(run, 1)
        self.assertEqual(run.finished, 1)
        with mock.patch.object(playtime_dice, "hours", return_value=5000.0):
            plans.roll_again()
            run.retarget([game(1, 1)])
            run._fill()
            self.assertEqual(self.ids(run), [1])

    def test_a_block_without_end_is_the_last_thing(self) -> None:
        run = self.run_of([game(1)], {"hours": 5}, {"goal": "endless"})
        self.assertFalse(run.snapshot().endless)
        self.step(run, 1)
        self.assertEqual(run.jobs[0].seconds, 0)

    def test_started_by_hand_outside_the_plan(self) -> None:
        self.sides(a1="paid", a2="free")
        run = self.run_of([game(1), game(2)], {"games": "paid", "hours": 40})
        run.enqueue_games([game(2)], force_requeue=True, front=True)
        run._fill()
        self.assertEqual(self.ids(run), [1, 2])
        self.step(run, 2)
        self.assertEqual((self.ids(run), run.finished), ([1], 1))


class DiceTest(Base):
    def test_places_survive_the_next_start(self) -> None:
        d = playtime_dice.Dice(self.folder / "d.json")
        kept = [d.of(a) for a in range(5)]
        d.save()
        again = playtime_dice.Dice(self.folder / "d.json")
        for a, (place, pick) in enumerate(kept):
            self.assertAlmostEqual(again.of(a)[0], place, places=8)
            self.assertAlmostEqual(again.of(a)[1], pick, places=8)

    def test_a_damaged_file_is_no_problem(self) -> None:
        (self.folder / "d.json").write_text('{"games": {"1": ["x"], "2": [0.5, 0.25], "3": 7}}', encoding="utf-8")
        d = playtime_dice.Dice(self.folder / "d.json")
        self.assertEqual(d.of(2), (0.5, 0.25))
        self.assertTrue(0 <= d.of(1)[0] < 1)

    def test_more_luck_is_more_hours(self) -> None:
        net = playtime_dice.net()
        for low, high in ((36, 384), (1 / 60, 1_000_000), (5 / 60, 50_000), (1, 20)):
            hours = [net.draw(i / 50, low, high, 12.0) for i in range(51)]
            self.assertEqual(hours, sorted(hours))
            self.assertTrue(low <= hours[0] and hours[-1] <= high)

    def test_it_looks_real(self) -> None:
        """Most games stay near the lower end, few get far. An even spread would put half of them above 210 hours."""
        hours = sorted(playtime_dice.hours(a, 36, 384) for a in range(10, 20_010, 10))
        self.assertLess(hours[len(hours) // 2], 100)
        self.assertGreater(hours[-5], 250)

    def test_translating_playthrough_times(self) -> None:
        self.addCleanup(playtime_dice.learn_beat, {})
        known = dict(list(playtime_dice.net().typical.items())[:20])
        playtime_dice.learn_beat({**{a: h * 2 for a, h in known.items()}, 999_999_999: 30.0})
        self.assertAlmostEqual(playtime_dice.usual_hours(999_999_999), 15.0, places=6)


if __name__ == "__main__":
    unittest.main()
