"""v4.3.7: the tripwire notices missing or wrong playtime (tripwire.py, tripwire_desk.py) and hardly ever cries wolf."""
from __future__ import annotations

import importlib.util
import json
import os
import string
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]

from steam_idle import config as cfg, folder_move, i18n_tripwire, problems, scheduler as sch, tripwire as tw, tripwire_desk as td  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from steam_idle.library import Game, LibraryError  # noqa: E402
from tripwire_scenarios import play  # noqa: E402

SHARED = json.loads((ROOT / "tests" / "fixtures" / "shared" / "tripwire.json").read_text("utf-8"))
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


class SharedCases(unittest.TestCase):

    def test_cases(self) -> None:
        for case in SHARED["cases"]:
            with self.subTest(case["name"]):
                found, watch = play(case)
                self.assertEqual(found, case["expect"])
                self.assertEqual(watch.learned, case["learned"])

    def test_options(self) -> None:
        for case in SHARED["options"]:
            self.assertEqual(tw.options_from(case["in"]), case["out"])


class RuleTests(unittest.TestCase):
    def test_state_survives_and_rubbish_does_not(self) -> None:
        watch = tw.Watch(learned=90.0, told={"stall:10": 1000.0})
        again = tw.Watch()
        again.load(json.loads(json.dumps(watch.state())), 2000.0)
        self.assertEqual((again.learned, again.told), (90.0, {"stall:10": 1000.0}))
        for bad in (None, [], {"learned": "x", "told": 3}, {"learned": float("nan"), "told": {"all": "x", "diff:1": 9e12}}):
            fresh = tw.Watch()
            fresh.load(bad, 2000.0)
            self.assertEqual((fresh.learned, fresh.told), (0.0, {}))

    def test_learned_gap_makes_it_wait_longer(self) -> None:
        opts = tw.options_from({})
        self.assertEqual(tw.Watch(learned=200).limit(opts), 300)
        self.assertEqual(tw.Watch(learned=40).limit(opts), 120)
        self.assertEqual(tw.Watch(learned=200).limit({**opts, "tripwire_learn": False}), 120)


class TextTests(unittest.TestCase):
    def test_17_languages_with_the_same_placeholders(self) -> None:
        def names(text: str) -> list:
            return sorted(f for _a, f, _b, _c in string.Formatter().parse(text) if f)
        self.assertEqual(set(i18n_tripwire.TEXTS), set(TEXTS))
        for lang, texts in i18n_tripwire.TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(names(text), names(i18n_tripwire.TEXTS["en"][key]), (lang, key))


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.state_file = Path(tmp.name) / td.STATE_FILE


class DeskTests(Folder):
    def desk(self, **settings) -> td.TripwireDesk:
        self.jobs, self.lines, self.pc, self.phone, self.again = [], [], [], [], []
        self.running, self.steam, self.blocked, self.now, self.asked = [10, 20], {10: 600, 20: 600}, False, 0.0, 0
        self.wall = getattr(self, "wall", 1_800_000_000.0)
        self.s = cfg.Settings(tripwire_minutes=30, tripwire_confirm=2, **settings)

        def ask(_s):
            self.asked += 1
            if isinstance(self.steam, Exception):
                raise self.steam
            return "76561190000000001", dict(self.steam)

        self.back, self.saved, self.outages = [], {}, []
        self.hours = {10: ("Ten", 10.0), 20: ("Twenty", 10.0)}

        def restart(ids):
            self.again.append(ids)
            return len(ids)

        def catch_up(minutes):
            self.back.append(minutes)
            self.hours.update({a: (self.hours[a][0], m / 60) for a, m in minutes.items()})
            return set(minutes)

        def store(**values):
            self.saved.update(values)
            for key, value in values.items():
                setattr(self.s, key, value)
        return td.TripwireDesk(
            lambda: self.s, lambda: Translator("en"), log=self.lines.append, post=self.jobs.append,
            running=lambda: self.running, shown=lambda: self.hours, restart=restart,
            catch_up=catch_up, outages=lambda: self.outages, store=store,
            desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n),
            blocked=lambda: self.blocked, ask=ask, clock=lambda: self.wall)

    def minutes(self, desk, count: int, step: float = 60.0) -> None:
        for _ in range(count):
            self.now, self.wall = self.now + step, self.wall + step
            desk.tick(self.now)
            end = time.monotonic() + 5
            while desk.busy and time.monotonic() < end:
                while self.jobs:
                    self.jobs.pop(0)()
                time.sleep(0.001)
            self.assertFalse(desk.busy)

    def test_alarm_reaches_log_pc_and_phone_once(self) -> None:
        problems.take()
        desk = self.desk()
        self.minutes(desk, 90)
        self.assertEqual(problems.take(), [(problems.CHECK, "Ten"), (problems.CHECK, "Twenty")])     # good-morning report
        self.assertEqual(len(self.lines), 1)
        self.assertIn("2 games are running", self.lines[0])
        self.assertEqual((len(self.pc), len(self.phone)), (1, 1))
        self.assertEqual((desk.status()["state"], desk.status()["problems"]), ("bad", [10, 20]))
        self.assertIn("2 games", desk.lines()[0])
        # a new program (restart, update) does not tell it again
        old = json.loads(self.state_file.read_text("utf-8"))
        self.assertIn("all", old["told"])
        desk = self.desk()
        self.minutes(desk, 90)
        self.assertEqual(self.lines, [])

    def test_quiet_while_steam_counts(self) -> None:
        problems.take()
        desk = self.desk()
        for _ in range(6):
            self.minutes(desk, 20)
            self.steam = {k: v + 20 for k, v in self.steam.items()}
        self.assertEqual((self.lines, desk.state), ([], "ok"))
        self.assertEqual(problems.take(), [])
        self.assertIn("2 games", desk.lines()[0])

    def silent(self, desk, rounds: int) -> None:
        """Twenty runs, but Steam counts only Ten."""
        for _ in range(rounds):
            self.minutes(desk, 10)
            self.steam[10] += 10
            self.hours = {a: (n, h + 1 / 6) for a, (n, h) in self.hours.items()}

    def test_a_silent_game_is_restarted_and_makes_up_the_time(self) -> None:
        desk = self.desk()
        self.outages = [{"start": self.wall - 60, "end": self.wall + 90}]
        self.silent(desk, 4)
        self.assertEqual((self.again, self.back), ([], []))
        self.silent(desk, 1)
        self.assertEqual((self.again, self.back), ([[20]], [{20: 600}]))
        self.assertIn("Starting again: Twenty", self.lines[-1] + self.lines[-2])
        self.assertIn("Twenty (40 min)", self.lines[-1])
        self.assertEqual(self.pc[-1][1].count("\n"), 2)         # one note: what, restarted, made up
        case, = desk.status()["cases"]
        self.assertEqual((case["appid"], case["tries"], case["next"], case["why"]), (20, 1, "auto", "outage"))
        done, = desk.status()["fixed"]
        self.assertEqual((done["name"], done["minutes"], done["restart"], done["ok"]), ("Twenty", 40, True, False))
        self.steam[20] += 10                                    # it helped
        self.silent(desk, 1)
        self.assertEqual((desk.state, desk.status()["fixed"][0]["ok"], desk.watch.tries), ("ok", True, {}))
        self.assertIn("Twenty", self.lines[-1])

    def test_it_gives_up_after_the_tries(self) -> None:
        desk = self.desk(tripwire_tries=2)
        self.silent(desk, 5)
        for _ in range(4):
            self.running = [10]         # stopped and started: the wait begins again
            self.silent(desk, 1)
            self.running = [10, 20]
            self.silent(desk, 6)
        self.assertEqual(self.again, [[20], [20]])
        self.assertEqual(sum("2 attempts did not help" in line for line in self.lines), 1)
        self.assertEqual(desk.status()["cases"][0]["next"], "gave_up")
        self.assertTrue(desk.action("tripwire_fix", {"appid": 20})["ok"])       # a person may always try
        self.assertEqual(len(self.again), 3)

    def test_only_tells_when_repairs_are_off(self) -> None:
        desk = self.desk(tripwire_restart=False, tripwire_catch_up=False)
        self.silent(desk, 8)
        self.assertEqual((self.again, self.back), ([], []))
        case, = desk.status()["cases"]
        self.assertEqual((case["name"], case["steam"], case["next"], case["why"], case["running"]), ("Twenty", 600, "you", "one", True))
        self.assertEqual(case["missing"], 70)
        self.assertAlmostEqual(case["stopped"], self.wall - 80 * 60, delta=660)
        self.assertEqual(desk.status()["missing"], 70)

    def test_all_silent_is_not_repaired_by_itself(self) -> None:
        desk = self.desk()
        self.minutes(desk, 90)
        self.assertEqual((self.again, self.back), ([], []))
        self.assertEqual([c["why"] for c in desk.status()["cases"]], ["all", "all"])
        self.assertTrue(desk.action("tripwire_fix", {})["ok"])
        self.assertEqual(self.again, [[10], [20]])

    def test_a_finished_game_plays_the_rest_also_after_an_update(self) -> None:
        """26.12.: 211 minutes were missing and nobody said so for hours, because every update began anew."""
        desk = self.desk()
        self.hours = {10: ("Ten", 26.1), 20: ("Twenty", 10.0)}
        self.steam = {10: 1355, 20: 600}
        self.minutes(desk, 5)
        self.hours[10] = ("Ten", 22.6)                          # the new program knows only the library of Steam
        saved = self.hours, self.steam
        desk = self.desk()
        self.hours, self.steam = saved
        self.running = [20]
        for _ in range(6):
            self.minutes(desk, 10)
            self.steam[20] += 10
        self.assertEqual((self.again, self.back), ([], [{10: 1355}]))
        self.assertIn("Ten (3 h 31 min)", self.lines[-1])
        self.assertEqual(desk.state, "ok")

    def test_buttons(self) -> None:
        desk = self.desk(tripwire_restart=False, tripwire_catch_up=False)
        self.assertEqual(desk.action("tripwire_fix", {}), {"ok": False, "error": Translator("en")("tw_fix_none")})
        for action, body in (("tripwire_x", {}), ("tripwire_fix", {"appid": "20"}), ("tripwire_ignore", {}), ("tripwire_auto", {"value": 1})):
            self.assertFalse(desk.action(action, body)["ok"])
        self.silent(desk, 8)
        self.assertEqual(desk.state, "bad")
        self.assertTrue(desk.action("tripwire_auto", {"value": True})["ok"])
        self.assertEqual(self.saved, {"tripwire_restart": True, "tripwire_catch_up": True})
        self.assertTrue(desk.action("tripwire_ignore", {"appid": 20})["ok"])
        self.assertEqual((self.saved["tripwire_ignore"], desk.state, desk.status()["cases"]), ([20], "ok", []))

    def test_games_without_a_number_are_named(self) -> None:
        desk = self.desk()
        del self.steam[20]
        self.minutes(desk, 10)
        self.assertEqual((desk.status()["unknown"], desk.state), (["Twenty"], "ok"))

    def test_no_answer_and_no_key_are_no_alarm(self) -> None:
        for problem, state in ((LibraryError("down"), "error"), (td.NoKey(), "no_key"), (OSError("x"), "error")):
            desk = self.desk()
            self.steam = problem
            self.minutes(desk, 100)
            self.assertEqual((self.lines, desk.state), ([], state))

    def test_off_blocked_or_idle_never_asks(self) -> None:
        desk = self.desk(tripwire=False)
        self.minutes(desk, 60)
        self.assertEqual((self.asked, desk.status()["state"]), (0, "off"))
        desk = self.desk()
        self.blocked = True
        self.minutes(desk, 60)
        self.blocked, self.running = False, []
        self.minutes(desk, 60)
        self.assertEqual((self.asked, desk.state), (0, "idle"))

    def test_memory_moves_along_with_the_folder(self) -> None:
        self.assertTrue(folder_move._DATA_FILE.fullmatch(td.STATE_FILE))

    def test_a_sleeping_pc_is_no_alarm(self) -> None:
        desk = self.desk()
        self.minutes(desk, 25)
        self.wall += 8 * 3600       # the monotonic clock may stand still meanwhile
        self.minutes(desk, 25)
        self.assertEqual(self.lines, [])

    def test_ask_steam_takes_the_higher_number(self) -> None:
        s = cfg.Settings(api_key="k" * 32, steam_id="76561190000000001")
        games = [Game(10, "Ten", playtime_minutes=100), Game(20, "Twenty", playtime_minutes=50)]
        with mock.patch.object(td.library, "find_steam_folder", return_value=None), \
                mock.patch.object(td.library, "fetch_owned_games", return_value=games), \
                mock.patch.object(td.library, "read_local_playtimes", return_value={10: 130, 20: 7, 30: 1}):
            self.assertEqual(td.ask_steam(s), ("76561190000000001", {10: 130, 20: 50}))
            self.assertRaises(td.NoKey, td.ask_steam, cfg.Settings())


class SchedulerTests(unittest.TestCase):
    def test_restart_games(self) -> None:
        from test_slot_share import FakeJob, idle_game
        FakeJob.ends = set()
        with mock.patch.object(sch, "Job", FakeJob):
            s = cfg.Settings(max_parallel=3, skip_above_hours=100, hours_per_game=0, language="en")
            run = sch.Scheduler([idle_game(i, 5) for i in (1, 2, 3)], s, set(), log=lambda _l: None,
                                on_change=lambda *_a: None, remember=False, mode=sch.MODE_IDLE,
                                slot_pool=sch.SteamSlotPool(), watch_mode=True)
            run._fill()
            old = {j.game.appid: j for j in run.jobs}
            self.assertEqual(run.restart_games([2, 99]), 1)
            self.assertEqual(run.restart_games([2]), 0)     # on its way already
            for _ in range(3):
                run._reap()
                run._fill()
            new = {j.game.appid: j for j in run.jobs}
            self.assertEqual(set(new), {1, 2, 3})
            self.assertIsNot(new[2], old[2])
            self.assertIs(new[1], old[1])


    def test_correct(self) -> None:
        from test_slot_share import FakeJob, idle_game
        FakeJob.ends = set()
        with mock.patch.object(sch, "Job", FakeJob):
            s = cfg.Settings(max_parallel=2, skip_above_hours=26, hours_per_game=0, language="en")
            run = sch.Scheduler([idle_game(i, 5) for i in (1, 2, 3)], s, set(), log=lambda _l: None,
                                on_change=lambda *_a: None, remember=False, mode=sch.MODE_IDLE,
                                slot_pool=sch.SteamSlotPool(), watch_mode=True)
            run._fill()
            jobs = {j.game.appid: j for j in run.jobs}
            waiting, = run.pending
            a, b = jobs
            jobs[a].elapsed = lambda: 7200.0
            jobs[b].elapsed = lambda: 7200.0
            run.completed[99] = 30.0
            run.correct({a: 400, b: 30, waiting.appid: 60, 99: 1200})
            self.assertEqual(jobs[a].game.playtime_minutes, 280)        # 280 + 120 = what Steam says
            self.assertEqual((run.pending[0].playtime_minutes, run.completed[99]), (60, 20.0))
            self.assertEqual(run._requeue, {b})                         # less than this run: it begins a new one


class EngineTests(Folder):
    def test_catch_up(self) -> None:
        from steam_idle.headless import PLAYTIME, Engine
        engine = Engine(echo=lambda _l: None)
        engine.settings.skip_above_hours, engine.settings.hours_per_game = 26, 0
        engine.games = [Game(10, "Ten", playtime_minutes=1355), Game(20, "Twenty", playtime_minutes=700), Game(30, "Thirty", playtime_minutes=9)]
        engine._session_hours = {10: 26.1, 20: 15.0}
        engine.done = {10}
        runner = engine.runners[PLAYTIME] = mock.Mock(fixed_seconds=None, jobs=[], pending=[])
        with mock.patch.object(engine, "_views", return_value=(mock.Mock(rows=[mock.Mock(appid=10, played_hours=26.1), mock.Mock(appid=20, played_hours=15.0)]),)):
            self.assertEqual(engine._tripwire_catch_up({10: 1355, 20: 600}), {10})      # Twenty was stopped by hand
        runner.correct.assert_called_once_with({10: 1355, 20: 600})
        self.assertEqual([g.appid for g in runner.enqueue_games.call_args.args[0]], [10])
        self.assertEqual([g.playtime_minutes for g in engine.games], [1355, 600, 9])
        self.assertEqual((engine.done, engine._session_hours[20]), (set(), 10.0))

    def test_server_mode_watches_too(self) -> None:
        from steam_idle.headless import PLAYTIME, Engine
        engine = Engine(echo=lambda _l: None)
        notes = []
        engine.listeners.append(lambda kind, data: notes.append((kind, data)))
        engine.runners[PLAYTIME] = mock.Mock(fixed_seconds=None, **{
            "snapshot.return_value.running": [mock.Mock(appid=10, state="running"), mock.Mock(appid=20, state="starting")],
            "restart_games.return_value": 1})
        self.assertEqual(engine._tripwire_running(), [10])
        self.assertEqual(engine._tripwire_restart([10]), 1)
        engine.runners[PLAYTIME].fixed_seconds = 5
        self.assertEqual(engine._tripwire_running(), [])
        engine.tripwire._tell(["Ten"], engine.tripwire.options())
        self.assertEqual([k for k, _d in notes if k == "event_note"], ["event_note"])
        engine.runners.clear()
        self.assertEqual(engine.remote_status()["tripwire"]["state"], "idle")

    def test_the_phone_apps_have_the_same_words(self) -> None:
        import runpy
        make = runpy.run_path(str(ROOT / "packaging" / "tripwire_l10n.py"))
        for lang in i18n_tripwire.TEXTS:
            have = [x for x in (make["PHONE"] / f"{lang}.tsv").read_text(encoding="utf-8").splitlines() if x.startswith("tw_")]
            self.assertEqual(have, make["lines"](lang), "run packaging/tripwire_l10n.py")

    def test_the_phone_reaches_the_tripwire(self) -> None:
        from steam_idle.headless import Engine
        eng = mock.Mock()
        eng.stop_event.is_set.return_value = False
        eng.phone_push.action.return_value = eng.boom_action.return_value = None
        Engine.remote_action(eng, "tripwire_fix", {"appid": 10})
        eng.tripwire.action.assert_called_once_with("tripwire_fix", {"appid": 10})

    @unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
    def test_part_of_the_new_window(self) -> None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QLabel, QWidget
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_tripwire import Tripwire
        app = QApplication.instance() or QApplication([])

        class Live(QObject):
            tripwire = Signal(object)

        s, live, win = cfg.Settings(language="de"), Live(), QWidget()
        live.engine, live.post = QtEngine(s, lambda *_a: None), lambda fn: fn()
        win.settings, win.live, win.t = s, live, Translator("de")
        part = Tripwire(mock.Mock(win=win, t=win.t))
        part.sync()
        self.assertIn("Nichts zu überwachen", part.state.text())
        live.engine.tripwire.state, live.engine.tripwire.busy = "no_key", True
        live.tripwire.emit(None)
        self.assertIn("Web-API", part.state.text())
        self.assertFalse(part.check.isEnabled())
        case = {"appid": 10, "name": "<b>Ten</b>", "kind": "stall", "running": True, "app": 1566, "steam": 1355, "missing": 211, "stopped": 1798273965,
                "why": "outage", "outage": [1798273860, 1798274000], "tries": 0, "can_fix": True, "next": "auto"}
        desk = live.engine.tripwire
        desk.view = {**desk.view, "state": "bad", "missing": 211, "cases": [case], "unknown": ["Tool"],
                     "fixed": [{"appid": 1, "name": "One", "minutes": 40, "at": 1798273965, "restart": True, "ok": True}]}
        part.sync()
        self.assertEqual(part.head.text(), "Bei Steam fehlen 3 Std. 31 Min.")
        texts = [w.text() for w in part.place.findChildren(QLabel)]
        self.assertIn("<b>Ten</b>", texts)
        self.assertIn("−3 Std. 31 Min.", texts)
        self.assertTrue(any("Das Internet war von" in x for x in texts))
        self.assertIn("Steam zählt wieder", part.fixed.text())
        self.assertIn("Tool", part.unknown.text())
        app.processEvents()


if __name__ == "__main__":
    unittest.main()
