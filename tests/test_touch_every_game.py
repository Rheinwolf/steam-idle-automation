"""v3.0.3: every game for a few minutes, so that none stays "never played"."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import playlists as pl, scheduler as sch  # noqa: E402
from steam_idle.cli import _playlist_id  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import ROW_DONE, ROW_OPEN, build_view  # noqa: E402

GAMES = [Game(1, "Never"), Game(2, "Two minutes", 2), Game(3, "Five minutes", 5), Game(4, "Old love", 9000), Game(5, "Free", 0, kind="free")]


def settings(**kw) -> Settings:
    return Settings(**{"excluded": [], "skip_above_hours": 100, "hours_per_game": 2, "playlist_active": pl.TOUCH, **kw})


def todo(s: Settings, done=()) -> list[int]:
    return sorted(g.appid for g in sch.select_games(GAMES, set(done), pl.view(s)).todo)


class TouchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.addCleanup(pl.set_groups, None)
        self.addCleanup(pl.set_paid, None)

    def test_only_games_below_the_minutes_run(self) -> None:
        self.assertEqual(todo(settings()), [1, 2, 5])
        self.assertEqual(todo(settings(touch_minutes=10)), [1, 2, 3, 5])
        self.assertEqual(todo(settings(touch_minutes=1)), [1, 5])
        self.assertEqual(todo(settings(), done=[1, 2, 5]), [1, 2, 5])       # Steam's minutes decide, not the old list
        self.assertEqual(todo(settings(excluded=[1])), [2, 5])

    def test_a_game_runs_the_minutes_it_lacks_and_the_reserve(self) -> None:
        view = pl.view(settings())
        self.assertAlmostEqual(sch.run_seconds(GAMES[0], view), 6 * 60)
        self.assertAlmostEqual(sch.run_seconds(GAMES[1], view), 4 * 60)
        self.assertAlmostEqual(sch.run_seconds(GAMES[0], pl.view(settings(touch_extra_minutes=0))), 5 * 60)
        self.assertTrue(sch.reaches_target(GAMES[0], view))
        plain = settings(playlist_active="", hours_per_game=0, skip_above_hours=1)      # everything else keeps its reserve
        self.assertAlmostEqual(sch.run_seconds(GAMES[0], pl.view(plain)), (1 + sch.TARGET_BUFFER_HOURS) * 3600)

    def test_the_price_mode_does_not_get_in_the_way(self) -> None:
        self.assertEqual(todo(settings(target_mode="price")), [1, 2, 5])

    def test_places(self) -> None:
        self.assertEqual(pl.view(settings(max_parallel=7)).max_parallel, 7)
        self.assertEqual(pl.view(settings(max_parallel=7, touch_parallel=32)).max_parallel, 32)

    def test_together_with_free_and_paid(self) -> None:
        for word, wanted in (("free", [5]), ("paid", [1, 2]), ("free_first", [1, 2, 5])):
            s = settings(touch_games=word)
            pl.set_groups(None), pl.set_paid(None)
            self.assertTrue(pl.waits_for_prices(s))
            pl.set_groups({1: "paid", 2: "paid", 3: "paid", 4: "paid", 5: "free"})
            pl.set_paid([1, 2, 3, 4])
            self.assertFalse(pl.waits_for_prices(s))
            self.assertEqual(todo(s), wanted, word)
        self.assertEqual(sch.select_games(GAMES, set(), pl.view(s)).todo[0].appid, 5)
        self.assertEqual(pl.split(s), ("free", "paid"))
        self.assertFalse(pl.needs_prices(settings()))

    def test_the_table_shows_the_minutes(self) -> None:
        rows = {r.appid: r for r in build_view(GAMES, settings(), set(), None).rows}
        self.assertAlmostEqual(rows[1].target * 60, 5)
        self.assertEqual([rows[i].state for i in range(1, 6)], [ROW_OPEN, ROW_OPEN, ROW_DONE, ROW_DONE, ROW_OPEN])

    def test_values_are_cleaned(self) -> None:
        self.assertEqual(pl.touch_options({"touch_minutes": "7,4", "touch_games": ["x"], "touch_extra_minutes": -3, "touch_parallel": 99}),
                         {"touch_minutes": 7, "touch_games": "all", "touch_extra_minutes": 0, "touch_parallel": 32})
        self.assertEqual(pl.touch_options({"touch_minutes": 0})["touch_minutes"], 1)
        self.assertEqual({k: getattr(Settings(), k) for k in pl.TOUCH_DEFAULTS}, pl.TOUCH_DEFAULTS)

    def test_words(self) -> None:
        self.assertEqual(_playlist_id("touch"), pl.TOUCH)
        self.assertEqual(pl.start_text(Translator("de"), settings(), 3, 32),
                         "▶ Jedes Spiel kurz anspielen: 3 Spiele, bis zu 3 gleichzeitig, bis jedes Spiel 5 min hat.")


if __name__ == "__main__":
    unittest.main()
