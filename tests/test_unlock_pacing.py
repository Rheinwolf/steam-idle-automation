"""v3.9.7: unlock pace from worldwide rates or a public profile (logic, worker, settings)."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import unlock_pacing as up, worker  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.eta import estimate_achievement_game_seconds  # noqa: E402
from steam_idle.i18n import TEXTS  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import worker_command  # noqa: E402
from tests import test_steamworks  # noqa: E402

SHARED = json.loads((Path(__file__).parent / "fixtures" / "shared" / "unlock_pacing.json").read_text("utf-8"))
FRIEND_ID = "76561197960287930"


class SharedCases(unittest.TestCase):
    """The same file is checked by flutter_preview/test/unlock_pacing_test.dart."""

    def test_plans(self) -> None:
        for case in SHARED["plans"]:
            numbers = iter(case["random"] * 20)
            plan = up.build_plan(case["locked"], case["names"], case["rates"], up.normalize_options(case["options"]),
                                 case["friend_times"], lambda: next(numbers))
            self.assertEqual([n for n, _ in plan], [n for n, _ in case["plan"]], case["name"])
            for (_, got), (_, want) in zip(plan, case["plan"]):
                self.assertAlmostEqual(got, want, places=4, msg=case["name"])

    def test_options_and_friend_names(self) -> None:
        for text, want in SHARED["friends"]:
            got = up.parse_friend(text)
            self.assertEqual(list(got) if got else None, want, text)
        for options, want in SHARED["encoded"]:
            self.assertEqual(up.encode_options(options), want)
            again = up.decode_options(want)
            self.assertEqual(up.encode_options(again), want)
        for raw, want in SHARED["normalized"]:
            self.assertEqual(up.normalize_options(raw), want)

    def test_estimates(self) -> None:
        for case in SHARED["estimates"]:
            got = up.estimate_seconds(case["open"], case["total"], up.normalize_options(case["options"]),
                                      case["max_count"])
            self.assertAlmostEqual(got, case["seconds"], places=4)


class PlanRules(unittest.TestCase):
    OPTS = up.normalize_options({"ach_pace_mode": "global", "ach_pace_jitter": 0, "ach_pace_max_gap_minutes": 0,
                                 "ach_pace_min_gap_seconds": 1})

    def test_all_pauses_together_take_the_wanted_time(self) -> None:
        names = [f"N{i}" for i in range(30)]
        rates = {n: 95.0 / (i + 1) for i, n in enumerate(names)}
        self.assertAlmostEqual(sum(g for _, g in up.global_gaps(names, rates, self.OPTS)), 10 * 3600.0, places=3)

    def test_first_wait_is_the_first_delay(self) -> None:
        opts = dict(self.OPTS, ach_pace_first_delay_minutes=0.0)
        self.assertEqual(up.build_plan(["A"], ["A"], {"A": 50.0}, opts)[0], ("A", 0.0))

    def test_random_part_stays_in_its_range(self) -> None:
        opts = dict(self.OPTS, ach_pace_jitter=30)
        names = ["A", "B", "C"]
        for _ in range(50):
            for _, wait in up.build_plan(names, names, {}, opts)[1:]:
                self.assertTrue(12000 * 0.7 - 1 <= wait <= 12000 * 1.3 + 1, wait)


class FriendData(unittest.TestCase):
    def _get(self, answers: dict):
        self.calls = []

        def get(path, params, _timeout):
            self.calls.append((path, params))
            answer = next(v for k, v in answers.items() if k in path)
            if isinstance(answer, Exception):
                raise answer
            return answer
        return get

    def test_times_of_a_custom_name(self) -> None:
        get = self._get({"ResolveVanityURL": {"response": {"steamid": FRIEND_ID, "success": 1}},
                         "GetPlayerAchievements": {"playerstats": {"achievements": [
                             {"apiname": "A", "achieved": 1, "unlocktime": 5}, {"apiname": "B", "achieved": 0},
                             {"apiname": "C", "achieved": 1, "unlocktime": 3}, {"achieved": 1}, None]}}})
        self.assertEqual(up.fetch_friend_times("k", "someone", 480, get=get), {"A": 5, "C": 3})
        self.assertEqual(self.calls[1][1]["steamid"], FRIEND_ID)

    def test_errors(self) -> None:
        for key, text, answers, code in (
                ("", FRIEND_ID, {}, "no_key"), ("k", "a b", {}, "invalid"),
                ("k", "nobody", {"Resolve": {"response": {"success": 42}}}, "not_found"),
                ("k", FRIEND_ID, {"GetPlayerAchievements": up.FriendError("private")}, "private"),
                ("k", FRIEND_ID, {"GetPlayerAchievements": {"playerstats": {"success": True}}}, "no_data")):
            with self.assertRaises(up.FriendError) as ctx:
                up.fetch_friend_times(key, text, 480, get=self._get(answers))
            self.assertEqual(ctx.exception.code, code)

    def test_check_button(self) -> None:
        good = {"GetPlayerSummaries": {"response": {"players": [{"personaname": "Pal"}]}},
                "GetOwnedGames": {"response": {"game_count": 12}}}
        self.assertEqual(up.check_friend("k", FRIEND_ID, get=self._get(good)), (FRIEND_ID, "Pal", 12))
        with self.assertRaises(up.FriendError) as ctx:
            up.check_friend("k", FRIEND_ID, get=self._get({**good, "GetOwnedGames": {"response": {}}}))
        self.assertEqual(ctx.exception.code, "private")

    def test_error_never_shows_the_key(self) -> None:
        with mock.patch("urllib.request.urlopen", side_effect=OSError("https://x/?key=SECRET")):
            with self.assertRaises(up.FriendError) as ctx:
                up._get("X/", {"key": "SECRET"}, 1)
        self.assertNotIn("SECRET", str(ctx.exception))
        self.assertIsNone(ctx.exception.__cause__)


class WorkerSide(unittest.TestCase):
    def _args(self, *extra: str):
        return worker.parse_args(["--appid", "480", "--achievements-only", *extra])

    def test_planner_order_waits_and_limit(self) -> None:
        sw, stores = test_steamworks.PacingLogicTests._make_fake_steamworks(self)
        seen, waits, asked = [], [], []

        def planner(locked, names):
            asked.append((locked, names))
            return [("A4", 0.0), ("A2", 9.0), ("A1", 0.05), ("A3", 60.0)]  # A2 is already unlocked

        got = sw.unlock_achievements(max_count=2, planner=planner, skip=set(),
                                     on_unlock=lambda n, p, name: seen.append((n, p, name)),
                                     on_wait=lambda n, p, sec: waits.append((n, p, sec)))
        self.assertEqual(asked, [(["A1", "A3", "A4"], ["A1", "A2", "A3", "A4"])])
        self.assertEqual(seen, [(1, 2, "A4"), (2, 2, "A1")])
        self.assertEqual(waits, [(2, 2, 0.05)])
        self.assertEqual((got, len(stores)), ((2, 4, 1), 2))

    def test_stop_during_a_long_wait(self) -> None:
        sw, stores = test_steamworks.PacingLogicTests._make_fake_steamworks(self)
        start = time.monotonic()
        got = sw.unlock_achievements(planner=lambda locked, _n: [(n, 3600.0) for n in locked],
                                     should_stop=lambda: time.monotonic() - start > 0.2)
        self.assertEqual((got, stores), ((0, 4, 3), []))
        self.assertLess(time.monotonic() - start, 3)

    def test_worker_planner(self) -> None:
        self.assertIsNone(worker._pacing_planner(self._args()))
        self.assertIsNone(worker._pacing_planner(self._args("--achievements-pacing", "mode=manual")))
        with mock.patch.object(worker, "_global_rates", return_value={"A": 5.0, "B": 90.0}):
            plan = worker._pacing_planner(self._args("--achievements-pacing", "mode=global"))(["A", "B"], ["A", "B"])
        self.assertEqual([n for n, _ in plan], ["B", "A"])

    def test_worker_friend_key_comes_from_the_environment(self) -> None:
        text = up.encode_options({"ach_pace_mode": "friend", "ach_pace_friend": FRIEND_ID})
        with mock.patch.object(worker, "_global_rates", return_value={}), \
                mock.patch.dict(os.environ, {up.KEY_ENV: "abc"}), \
                mock.patch.object(up, "fetch_friend_times", return_value={"B": 10, "A": 20}) as fetch:
            plan = worker._pacing_planner(self._args("--achievements-pacing", text))(["A", "B"], ["A", "B"])
        self.assertEqual(fetch.call_args[0], ("abc", FRIEND_ID, 480))
        self.assertEqual([n for n, _ in plan], ["B", "A"])

    def test_command_line_never_holds_the_key(self) -> None:
        cmd = worker_command(480, 10, False, None, None, True, achievements_pacing="mode=global;hours=10")
        self.assertEqual(cmd[cmd.index("--achievements-pacing") + 1], "mode=global;hours=10")
        self.assertNotIn("--achievements-pacing", worker_command(480, 10, False, None, None, True))


class SettingsSide(unittest.TestCase):
    def test_defaults_keep_the_old_behaviour(self) -> None:
        self.assertFalse(up.is_active(up.options_from(Settings())))
        self.assertEqual(up.options_from(Settings()), up.normalize_options({}))

    def test_saved_and_loaded(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(ach_pace_mode="friend", ach_pace_friend="pal", ach_pace_jitter=10), path)
            loaded = load_settings(path)
        self.assertEqual((loaded.ach_pace_mode, loaded.ach_pace_friend, loaded.ach_pace_jitter), ("friend", "pal", 10))

    def test_estimate_uses_the_pace(self) -> None:
        game = Game(1, "G", 0, achievements_total=40, achievements_unlocked=0)
        slow = estimate_achievement_game_seconds(game, Settings(ach_pace_mode="global"), 0, 10, 1.0)
        self.assertAlmostEqual(slow, 35400.0, delta=1)

    def test_every_text_in_every_language(self) -> None:
        for lang, texts in TEXTS.items():
            for code in ("no_key", "invalid", "not_found", "private", "network"):
                self.assertTrue(texts.get("pace_err_" + code), (lang, code))

    def test_settings_group(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from tkinter import ttk
        from steam_idle.unlock_pacing_ui import UnlockPacingMixin

        root = tk.Tk()
        try:
            ui = UnlockPacingMixin()
            ui.settings, ui.vars, ui._settings_groups = Settings(), {}, {}
            ui.t = lambda key, **kw: TEXTS["en"][key].format(**kw) if kw else TEXTS["en"][key]
            ui._build_pace_group(ttk.Frame(root))
            self.assertEqual(ui._pace_summary(), "")
            ui.vars["ach_pace_mode"].set(TEXTS["en"]["pace_mode_global"])
            ui.vars["ach_pace_hours"].set("2,5")
            ui.vars["ach_pace_jitter"].set("oops")
            ui._pace_apply()
            self.assertEqual((ui.settings.ach_pace_mode, ui.settings.ach_pace_hours, ui.settings.ach_pace_jitter),
                             ("global", 2.5, 30))
            self.assertIn(TEXTS["en"]["pace_mode_global"], ui._pace_summary())
            ui.vars["ach_pace_mode"].set(TEXTS["en"]["pace_mode_friend"])
            self.assertEqual(ui.vars["pace_preview"].get(), TEXTS["en"]["pace_err_invalid"])
            ui.vars["ach_pace_friend"].set("pal")
            self.assertEqual(ui.vars["pace_preview"].get(), TEXTS["en"]["pace_preview_friend"])
        finally:
            root.destroy()


if __name__ == "__main__":
    unittest.main()
