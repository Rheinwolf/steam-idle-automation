"""v3.2.2: games that somebody does not want to see. The lists lose them, the run and the sums only if asked to."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import account_switch, cache_store, config as cfg, hidden_games as hg, remote_server, stats_dashboard
from steam_idle.headless import Engine, Options
from steam_idle.library import Game
from steam_idle.scheduler import Scheduler, select_achievement_games, select_games

GAMES = [Game(10, "Alpha", 60, kind="paid", achievements_unlocked=1, achievements_total=4), Game(20, "Beta", 120, kind="paid"),
         Game(30, "Gamma", 0, kind="paid", achievements_unlocked=0, achievements_total=2)]


def snap(*running):
    return SimpleNamespace(running=[SimpleNamespace(appid=a) for a in running])


class RulesTest(unittest.TestCase):
    def test_broken_values_are_repaired(self):
        s = SimpleNamespace(hidden_games=[20, "10", True, -3, 0, None, "x", 20], hide_places=["files", "nonsense", "library"], hide_alone="yes", hide_sums=0)
        self.assertEqual(hg.options_from(s), {"hidden_games": [10, 20], "hide_places": ["library", "files"], "hide_running": False, "hide_alone": False,
                                              "hide_sums": True, "hide_note": True})
        self.assertEqual(hg.options_from(SimpleNamespace(hide_places="all"))["hide_places"], list(hg.PLACES))
        self.assertEqual(hg.options_from(SimpleNamespace(hide_places=[]))["hide_places"], [])   # hidden nowhere is a choice

    def test_every_place_for_itself(self):
        s = cfg.Settings(hidden_games=[10], hide_places=["tools"])
        self.assertEqual([g.appid for g in hg.shown(GAMES, s, hg.TOOLS)], [20, 30])
        for place in (hg.LIBRARY, hg.FILES, hg.PHONE):
            self.assertEqual(hg.shown(GAMES, s, place), GAMES)

    def test_shown_while_it_runs(self):
        s = cfg.Settings(hidden_games=[10, 20])
        run = hg.running(snap(10), None, snap(30))
        self.assertEqual(run, {10, 30})
        self.assertEqual(hg.gone(s, hg.LIBRARY, run), {10, 20})
        s.hide_running = True
        self.assertEqual(hg.gone(s, hg.LIBRARY, run), {20})
        self.assertEqual(hg.gone(s, hg.LIBRARY), {10, 20})

    def test_sums(self):
        s = cfg.Settings(hidden_games=[10])
        self.assertEqual(hg.counted(GAMES, s, hg.LIBRARY), GAMES)
        s.hide_sums = False
        self.assertEqual([g.appid for g in hg.counted(GAMES, s, hg.LIBRARY)], [20, 30])

    def test_hide_and_show(self):
        s = cfg.Settings(hidden_games=[10])
        self.assertEqual(hg.with_game(s, [30, 10]), [10, 30])
        self.assertEqual(hg.with_game(s, [10, 99], False), [])

    def test_saved_and_belongs_to_the_account(self):
        old = cfg.DATA_DIR
        with tempfile.TemporaryDirectory() as tmp:
            cfg.set_data_dir(Path(tmp))
            self.addCleanup(cfg.set_data_dir, old)
            cfg.save_settings(cfg.Settings(hidden_games=[20, 10], hide_places=["phone"], hide_alone=True, hide_sums=False))
            s = cfg.load_settings()
        self.assertEqual((s.hidden_games, s.hide_places, s.hide_alone, s.hide_sums, s.hide_note), ([10, 20], ["phone"], True, False, True))
        self.assertIn("hidden_games", account_switch.PART_KEYS[account_switch.PART_LIBRARY])


class RunTest(unittest.TestCase):
    """Hidden games idle on, unless they are to be left alone."""

    def picked(self, s):
        return ([g.appid for g in select_games(GAMES, set(), s).todo], [g.appid for g in select_achievement_games(GAMES, set(), s).todo])

    def test_only_left_alone_when_asked(self):
        s = cfg.Settings(hidden_games=[10], excluded=[20], skip_above_hours=26)
        playtime, achievements = self.picked(s)
        self.assertEqual((sorted(playtime), sorted(achievements)), ([10, 30], [10, 30]))
        s.hide_alone = True
        self.assertEqual(self.picked(s), ([30], [30]))
        self.assertEqual((s.excluded, hg.left_alone(s)), ([20], [20, 10]))      # the exclusion list itself stays as it is

    def test_a_running_game_leaves_unless_started_by_hand(self):
        sched = Scheduler.__new__(Scheduler)
        sched._by_hand, sched.fixed_seconds = {20}, None
        with mock.patch.object(sched, "_let_go") as gone:
            sched.drop([10, 20])
            gone.assert_called_once_with({10}, "Hidden games")
            sched.drop([20])
            sched.fixed_seconds = 60
            sched.drop([10])
            gone.assert_called_once()


class EngineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        self.addCleanup(cache_store.close_all)
        cfg.set_data_dir(Path(tmp.name))
        self.engine = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        self.engine.settings = cfg.Settings(language="en", skip_above_hours=26)
        self.engine.games = list(GAMES)

    def ids(self, name="playtime", flt="all", q=""):
        return sorted(r["appid"] for r in self.engine.remote_list(name, flt, q, 0, 50)["items"])

    def do(self, action, **body):
        return self.engine.remote_action(action, body)

    def test_a_phone_hides_and_shows(self):
        e = self.engine
        total = e.remote_status()["library"]["total"]
        self.assertEqual((e.remote_status()["hidden"], self.ids("hidden")), (0, []))
        said = self.do("game_hide", appid=10)
        self.assertEqual((said["ok"], said["message"]), (True, "Alpha is hidden."))
        self.assertEqual((self.ids(), self.ids("hidden")), ([20, 30], [10]))
        self.assertNotIn(10, self.ids("achievements"))
        self.assertEqual(self.ids(flt=hg.EVERY), [10, 20, 30])                  # what the browser extension asks
        st = e.remote_status()
        self.assertEqual((st["hidden"], st["library"]["total"]), (1, total))
        self.assertEqual(cfg.load_settings().hidden_games, [10])
        self.assertEqual(self.do("game_unhide", appid=10)["message"], "Alpha is shown again.")
        self.assertEqual(self.ids(), [10, 20, 30])

    def test_all_again_and_games_that_left_the_library(self):
        self.engine.settings.hidden_games = [10, 777]
        self.assertEqual([r["name"] for r in self.engine.remote_list("hidden", "all", "", 0, 50)["items"]], ["Alpha", "App 777"])
        self.assertEqual(self.ids("hidden", q="alp"), [10])
        self.assertTrue(self.do("game_unhide", appid=777)["ok"])
        self.do("game_hide", appid=20)
        self.assertTrue(self.do("game_unhide", all=True)["ok"])
        self.assertEqual(self.engine.settings.hidden_games, [])

    def test_nonsense_is_refused(self):
        for body in ({}, {"appid": "10"}, {"appid": True}, {"appid": -1}, {"appid": 4711}, {"all": True}):
            self.assertFalse(self.do("game_hide", **body)["ok"], body)
        for body in ({}, {"all": "yes"}, {"all": 1}, {"appid": 4711}):
            self.assertFalse(self.do("game_unhide", **body)["ok"], body)
        self.assertEqual(self.engine.settings.hidden_games, [])

    def test_left_alone_leaves_the_run_at_once(self):
        e = self.engine
        run = e.runners["playtime"] = mock.Mock()
        with mock.patch.object(e, "_feed") as feed, mock.patch.object(e, "_emit"):
            e.hide_games([10])
            self.assertFalse(run.drop.called or feed.called)                    # out of sight, nothing else
            e.settings.hide_alone = True
            e.hide_games([20])
            self.assertEqual(sorted(run.drop.call_args[0][0]), [10, 20])
            feed.assert_called_once_with(GAMES)

    def test_announced(self):
        for name in ("action:game_hide", "action:game_unhide"):
            self.assertIn(name, remote_server.CAPABILITIES)
        self.assertIn("hidden", remote_server.LISTS)


class PagesTest(unittest.TestCase):
    def test_statistics_count_but_do_not_name(self):
        every, less = stats_dashboard.compute(GAMES, {}, {}), stats_dashboard.compute(GAMES, {}, {}, skip={20})
        self.assertEqual((less.total, less.total_hours), (every.total, every.total_hours))
        self.assertEqual([a for a, *_ in every.top_played], [20, 10])
        self.assertEqual([a for a, *_ in less.top_played], [10])


if __name__ == "__main__":
    unittest.main()
