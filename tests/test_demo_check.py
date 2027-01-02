"""v4.0.6: is it a demo? Steam's word decides, and while demos are off none gets playtime, whatever wants to start it."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import test_000_key_isolation  # noqa: F401
from steam_idle import catalog as cat, claim_reason, config as cfg, demo_check as dc, family, gone_games, self_destruct as sd
from steam_idle.free_claimer import ClaimMixin
from steam_idle.i18n import Translator
from steam_idle.library import KIND_APP, KIND_DEMO, KIND_FAMILY, KIND_FREE, KIND_GAME, KIND_TOOL, Game, wanted_kind
from steam_idle.scheduler import Job, Scheduler, passes_filter

GAMES = [Game(1, "Portal Demo"), Game(2, "Power of Ten - Demo"), Game(3, "Nobody knows", kind=KIND_FREE), Game(4, "Server"), Game(5, "Editor")]
TYPES = {1: "Demo", 2: "game", 4: "Tool", 5: "Application"}
T = Translator("en")


class Base(unittest.TestCase):
    def setUp(self) -> None:
        dc.reset()
        self.addCleanup(dc.reset)
        self.addCleanup(lambda: family.update_held([], cfg.Settings()))
        env = mock.patch.dict(os.environ, {"STEAM_IDLE_NO_STREAM": "0"})      # every question is answered by the fakes below
        env.start()
        self.addCleanup(env.stop)
        self.asked: list = []
        self.answers: dict = {}

        def ask(ids):
            self.asked.append(list(ids))
            return {a: self.answers[a] for a in ids if a in self.answers}
        for name, fake in (("_ask_database", ask), ("_ask_store", lambda ids: {})):
            p = mock.patch.object(dc, name, fake)
            p.start()
            self.addCleanup(p.stop)

    def load(self, **kw):
        s = cfg.Settings(**kw)
        games = dc.classify(GAMES, TYPES, None)
        family.update_held(games, s)
        return games, s


class VerdictTest(Base):
    def test_steam_decides_and_not_the_name(self):
        games, _ = self.load()
        self.assertEqual([dc.verdict(i) for i in (1, 2, 3, 4)], [dc.DEMO, dc.NOT_DEMO, dc.UNCLEAR, dc.NOT_DEMO])
        self.assertEqual([g.kind for g in games], [KIND_DEMO, KIND_GAME, KIND_FREE, KIND_TOOL, KIND_APP])
        self.assertEqual([dc.held(i) for i in (1, 2, 3, 4)], [dc.HOLD_DEMO, "", dc.HOLD_UNCLEAR, ""])

    def test_a_borrowed_demo_stays_borrowed_and_is_held(self):
        rows = dc.classify([Game(1, "x", kind=KIND_FAMILY)], TYPES, None)
        self.assertEqual((rows[0].kind, dc.held(1)), (KIND_FAMILY, dc.HOLD_DEMO))

    def test_playtests_and_prologues_are_no_demos(self):
        dc.learn({7: "Beta", 8: "Game"})
        self.assertEqual([dc.verdict(7), dc.verdict(8)], [dc.NOT_DEMO] * 2)

    def test_the_switches(self):
        self.load(include_demos=True)
        self.assertEqual([dc.held(1), dc.held(3)], ["", ""])
        self.load(include_unclear=True)
        self.assertEqual([dc.held(1), dc.held(3)], [dc.HOLD_DEMO, ""])

    def test_answers_are_kept_and_no_connection_is_asked_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            dc.use_folder(Path(tmp))
            dc.look([9])
            dc.look([9])
            self.assertEqual(self.asked, [[9], [9]])            # nobody answered at all: that was the connection
            self.answers = {9: "Demo"}
            dc.look([9, 10])
            dc.look([9, 10])
            self.assertEqual(self.asked[2:], [[9, 10]])
            dc.look([10], force=True)
            self.assertEqual(self.asked[3:], [[10]])
            self.assertEqual(json.loads((Path(tmp) / dc.FILE_NAME).read_text("utf-8"))["types"]["9"][0], "demo")
            dc.reset()
            dc.use_folder(Path(tmp))
            self.assertEqual(dc.verdict(9), dc.DEMO)

    def test_a_store_entry_without_a_type_is_no_game(self):
        self.assertNotEqual(cat.KIND_OTHER, 0)


class StartTest(Base):
    def test_no_job_for_a_demo(self):
        _, s = self.load()
        for appid in (1, 3):
            with self.assertRaises(dc.DemoHeld):
                Job(Game(appid, "x"), 60, False, "", "", lambda *_a: None)
        self.assertIsInstance(dc.DemoHeld(1, dc.HOLD_DEMO), OSError)

    def test_the_filter(self):
        games, s = self.load()
        self.assertEqual([passes_filter(g, s) for g in games], [False, True, True, True, True])
        s.include_tools = False
        self.assertEqual([passes_filter(g, s) for g in games], [False, True, True, False, True])

    def test_switching_off_ends_the_running_demo_but_lets_the_unclear_one_finish(self):
        self.load(include_demos=True)
        gone = []
        run = Scheduler.__new__(Scheduler)
        run.fixed_seconds, run.mode, run._by_hand = None, "playtime", {1}         # started by hand does not help
        run._lock = mock.MagicMock()
        run.pending, run.jobs = [GAMES[1]], [SimpleNamespace(game=GAMES[0]), SimpleNamespace(game=GAMES[2])]
        run._let_go = lambda out, why: gone.append(out)
        self.assertEqual((run.drop_held(), gone), (0, []))
        self.load()
        self.assertEqual((run.drop_held(), gone), (0, [{1}]))
        run.pending, run.jobs = [GAMES[2]], []
        run.drop_held()
        self.assertEqual(gone[1:], [{3}])

    def test_reasons_and_warnings(self):
        games, s = self.load()
        self.assertTrue(dc.refusal(T, 1, "Portal Demo").startswith("Portal Demo: "))
        self.assertEqual(dc.refusal(T, 2, "x"), "")
        self.assertIn("1", dc.warning(T, s))                    # one unclear title
        self.assertEqual(dc.warning(T, cfg.Settings(include_demos=True)), T("demo_warn_on"))
        self.assertEqual(dc.free_warning(T, s), "")
        self.assertEqual(dc.free_warning(T, cfg.Settings(free_include_demos=True)), T("demo_warn_free"))
        self.assertEqual(dc.boom_note(T, cfg.Settings(boom_kinds=["game", "demo"])), T("demo_warn_locked"))
        self.assertIn("Portal Demo", dc.status_line(T, games))


class SettingsTest(unittest.TestCase):
    def read(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return cfg.load_settings(path)

    def test_demos_are_off(self):
        for s in (cfg.Settings(), self.read({}), self.read({"include_apps": True, "dice_other": True, "gone_tools": True, "players_tools": True})):
            self.assertEqual((s.include_demos, s.include_unclear, s.dice_demos, s.gone_demos, s.players_demos), (False,) * 5)
            self.assertNotIn("demo", s.boom_kinds)
        self.assertNotIn("demo", sd.USUAL)

    def test_an_old_choice_counts_for_both(self):
        s = self.read({"include_apps": False, "rank_count_apps": False, "dice_other": True, "gone_tools": True, "players_tools": True, "boom_kinds": ["app"]})
        self.assertEqual((s.include_tools, s.rank_count_tools, s.dice_apps, s.dice_tools, s.gone_apps, s.players_apps), (False, False, True, True, True, True))
        self.assertEqual(s.boom_kinds, ["app", "tool"])
        self.assertTrue(self.read({"include_apps": False, "include_tools": True}).include_tools)       # only once

    def test_every_kind_has_its_own_switch(self):
        o = {"gone_apps": False, "gone_tools": True, "gone_demos": False}
        self.assertEqual([wanted_kind(k, o, "gone") for k in (KIND_GAME, KIND_APP, KIND_TOOL, KIND_DEMO)], [True, False, True, False])
        self.assertEqual(gone_games.trial(1, "x"), "demos")


class FreePackagesTest(Base):
    def reason(self, appid=None, subid=None, store="", **kw):
        me = SimpleNamespace(settings=cfg.Settings(**kw), _app_info=lambda _s, _a: SimpleNamespace(ok=bool(store), type=store))
        return ClaimMixin._demo_reason(me, None, SimpleNamespace(appid=appid, subid=subid, playtest_of=None))

    def test_one_app(self):
        self.answers = {1: "Demo", 2: "game"}
        self.assertEqual([self.reason(1), self.reason(2), self.reason(3)], [claim_reason.DEMO, "", claim_reason.DEMO_UNCLEAR])
        self.assertEqual([self.reason(3, store="demo"), self.reason(3, store="game")], [claim_reason.DEMO, ""])
        self.assertEqual(self.reason(1, free_include_demos=True), "")

    def test_a_package(self):
        self.answers = {1: "Demo", 2: "game"}
        inside = {50: (1,), 51: (1, 2), 52: ()}
        with mock.patch.object(dc, "apps_of", inside.__getitem__):
            self.assertEqual([self.reason(subid=s) for s in (50, 51, 52)], [claim_reason.DEMO, "", claim_reason.DEMO_UNCLEAR])


if __name__ == "__main__":
    unittest.main()
