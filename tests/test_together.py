"""v4.1.3: functions that were built apart and met only in the finished program."""
from __future__ import annotations

import threading
import time
import unittest
from unittest import mock

from steam_idle import headless
from steam_idle.config import Settings
from steam_idle.library import Game


class Engine(headless.Engine):
    """Only what loading the library needs; the answers are handed over by hand."""

    def __init__(self) -> None:
        self.settings, self.loading, self.runners, self._want = Settings(), False, {}, []
        self._after_load, self.jobs, self.loaded = [], [], []
        self._family_reader, self._family_force = None, False
        self.t = lambda key, **_kw: key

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


if __name__ == "__main__":
    unittest.main()
