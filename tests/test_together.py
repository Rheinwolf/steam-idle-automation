"""v1.7.0: functions that were built apart and met only in the finished program."""
from __future__ import annotations

import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import headless, licence, steam_state
from steam_idle.config import Settings
from steam_idle.library import Game


class Engine(headless.Engine):
    """Only what loading the library needs; the answers are handed over by hand."""

    def __init__(self) -> None:
        self.settings, self.loading, self.runners, self._want = Settings(), False, {}, []
        self._after_load, self.jobs, self.loaded = [], [], []
        self._family_reader, self._family_force = None, False
        self.t = lambda key, **_kw: key
        self.paid = mock.Mock()
        self.wishes = mock.Mock()
        self.save_guard = mock.Mock()
        self.level = mock.Mock()
        self.steam_check = mock.Mock()
        self.shot_guard = mock.Mock()
        self.room = mock.Mock()
        self.diary = mock.Mock()
        self.trophies = mock.Mock()
        self.pile = mock.Mock()
        self.downloads = mock.Mock(way=mock.Mock(on=False), power=lambda: "")
        self.gone = mock.Mock()
        self.addons = mock.Mock()
        self.launch = mock.Mock()
        self.players = mock.Mock()
        self.cloud = mock.Mock()
        self.mods = mock.Mock()
        self.jotter = mock.Mock()
        self.shops = mock.Mock()
        self.companions = mock.Mock()

    log = _show = lambda self, *_a: None

    def post(self, fn) -> None:
        self.jobs.append(fn)

    def _prices(self, _games, s):
        return {1: 5.0} if s.target_mode == "beat" else None

    def _loaded(self, games, targets, silent) -> None:
        self.loading = False
        self.loaded.append((len(games), targets, silent))
        for fn in self._after_load:
            fn(games)

    def answer(self) -> None:
        end = time.monotonic() + 5
        while not self.jobs and time.monotonic() < end:
            time.sleep(0.01)
        self.jobs.pop(0)()


class LibraryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.go = threading.Event()
        self.asked = 0

        def fetch(*_a, **_kw):
            self.asked += 1
            self.go.wait(5)
            return [Game(1, "One")]

        patcher = mock.patch.object(headless, "fetch_library", fetch)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_target_changed_while_the_library_loads(self) -> None:
        """The answer belongs to the old settings: ask again instead of running without any target."""
        engine, then = Engine(), []
        engine._load_library(then.append)
        engine.settings.target_mode = "beat"
        self.go.set()
        engine.answer()
        self.assertEqual((engine.loaded, then, engine.loading), ([], [], True))
        engine.answer()
        self.assertEqual((engine.loaded, len(then), self.asked), ([(1, {1: 5.0}, True)], 1, 2))

    def test_other_settings_do_not_ask_twice(self) -> None:
        engine = Engine()
        engine._load_library(None)
        engine.settings.max_parallel += 1
        self.go.set()
        engine.answer()
        self.assertEqual((engine.loaded, self.asked), ([(1, None, False)], 1))


class FailedGamesTests(unittest.TestCase):
    """v1.7.2: asking Steam why games failed takes long, the window must not wait for it."""

    def setUp(self) -> None:
        self.engine, self.go, self.answer = Engine(), threading.Event(), steam_state.NOT_RUNNING
        run = mock.Mock()
        run.snapshot.return_value = SimpleNamespace(history=[("One", "error", ""), ("Two", "done", "")])
        self.run_ = self.engine.runners["playtime"] = run
        run.turned_away = {}
        self.engine._turned_away = set()
        self.engine.games = [Game(1, "One"), Game(2, "Two")]
        self.engine._seen_history, self.engine._failed_games, self.engine._error_probe = {}, {}, False
        self.engine._steam_down, self.engine._apply_pauses = False, lambda: None
        self.engine._net_failed = {}

        def probe(_path):
            self.go.wait(5)
            if isinstance(self.answer, Exception):
                raise self.answer
            return self.answer
        self.engine.probe = probe

    def ask(self) -> None:
        self.engine._check_errors(0.0)
        self.engine._check_errors(0.0)                    # still waiting: no second question
        self.assertEqual((self.engine.jobs, self.engine._error_probe), ([], True))
        self.go.set()
        self.engine.answer()
        self.assertEqual((self.engine.jobs, self.engine._error_probe), ([], False))

    def test_games_come_back_when_steam_is_gone(self) -> None:
        self.ask()
        games = self.run_.enqueue_games.call_args.args[0]
        self.assertEqual([g.name for g in games], ["One"])
        self.assertTrue(self.engine._steam_down)

    def test_a_real_error_stays_an_error(self) -> None:
        for self.answer in (steam_state.OK, RuntimeError("no answer")):
            self.engine._seen_history = {}
            self.go.clear()
            self.ask()
            self.run_.enqueue_games.assert_not_called()
            self.assertFalse(self.engine._steam_down)

    def refuse(self, answer=steam_state.OK) -> None:
        self.answer, self.engine._seen_history = answer, {}
        self.run_.turned_away = {1: self.engine.games[0]}
        self.run_.enqueue_games.reset_mock()
        self.go.clear()
        self.ask()

    def test_refused_twice_while_steam_is_online_is_left_out(self) -> None:
        """v2.3.6, seen on a real PC: such games stayed errors, the worker's own question did not notice it."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        licence.reset()
        self.addCleanup(licence.reset)
        licence.set_library(Path(tmp.name), "76561190000000001", [], {})
        self.refuse()
        self.assertEqual([g.appid for g in self.run_.enqueue_games.call_args.args[0]], [1])
        self.assertNotIn("front", self.run_.enqueue_games.call_args.kwargs)     # the others go first
        self.assertEqual(licence.held(1), "")
        self.refuse()
        self.run_.enqueue_games.assert_not_called()
        self.assertEqual(licence.held(1), licence.NO_LICENCE)

    def test_no_connection_or_no_answer_accuses_no_game(self) -> None:
        licence.reset()
        self.addCleanup(licence.reset)
        for answer in (steam_state.OFFLINE, RuntimeError("no answer"), steam_state.NOT_RUNNING):
            self.engine._steam_down = False
            self.refuse(answer)
            self.assertEqual((self.engine._turned_away, licence.held(1)), (set(), ""))


if __name__ == "__main__":
    unittest.main()
