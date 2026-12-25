"""The good-morning report in the classic window and in the server mode (v4.3.9). The new window: test_qt_morning.py."""
from __future__ import annotations

import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, problems
from steam_idle.headless import Engine, Options
from steam_idle.i18n import Translator
from steam_idle.library import Game


class Base(unittest.TestCase):
    def setUp(self):
        problems.take()
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.box = Path(box.name)
        for key in ("DATA_DIR", "CONFIG_FILE", "DONE_FILE", "ACHIEVEMENTS_DONE_FILE", "CLAIMED_FREE_FILE", "CACHE_DIR",
                    "ETA_STATS_FILE", "LOG_FILE"):
            value = self.box if key == "DATA_DIR" else self.box / Path(getattr(cfg, key)).name
            p = mock.patch.object(cfg, key, value)
            p.start()
            self.addCleanup(p.stop)

    def a_night(self, desk, change) -> None:
        clock = [dt.datetime(2026, 12, 21, 22)]
        desk.diary.clock = lambda: clock[0]
        desk._next = desk._follow_at = 0.0
        desk.tick(1.0)
        change()
        clock[0] = dt.datetime(2026, 12, 22, 8, 1)
        desk.tick(40000.0)


class ServerTest(Base):
    def test_numbers_of_the_engine(self):
        engine = Engine(Options(modes=()), echo=lambda _line: None)
        engine.settings.language, engine.t = "en", Translator("en")
        engine.settings.net_watch = False                    # else the error waits until the line itself was looked at
        engine.games = [Game(1, "Portal", 600, achievements_unlocked=3, achievements_total=10), Game(2, "Doom", 60)]
        self.assertIsNone(engine._morning_now().games[2].unlocked)
        engine._remote = mock.Mock()
        engine.settings.push_enabled, engine.settings.push_tell = True, []      # the report has a switch of its own

        def night():
            engine.games = [Game(1, "Portal", 1080, achievements_unlocked=5, achievements_total=10), Game(2, "Doom", 60)]
            engine._load_failed("offline")
        with mock.patch.object(engine.phone_push, "_put") as put:
            self.a_night(engine.morning, night)
        message = put.call_args[0][0]                       # this one passes the ntfy server
        self.assertEqual(message.kind, "morning")
        self.assertIn("+8 h (games: 1)", message.text)
        self.assertNotIn("Portal", message.text)
        kind, note = engine._remote.feed.emit.call_args[0][0], engine._remote.feed.emit.call_args[1]
        self.assertEqual(kind, "notice")
        for part in ("+8 h (games: 1)", "Portal (+8 h)", "New achievements: 2", "could not be loaded: 1×", "Nothing is running"):
            self.assertIn(part, note["text"])


if __name__ == "__main__":
    unittest.main()
