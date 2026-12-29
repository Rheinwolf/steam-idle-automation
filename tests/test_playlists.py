"""v2.0.8: playlists of up to 32 favourites and "paid games only"."""
from __future__ import annotations

import json
import re
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock


from steam_idle import account_switch, playlists as pl, rank_engine, rank_hunter, scheduler as sch, slot_share
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.i18n import area
from steam_idle.library import Game

LANGS, _ROWS = (area("playlists").LANGS, area("playlists").rows)

ROOT = Path(__file__).resolve().parent.parent
SHARED = json.loads((ROOT / "tests/fixtures/shared/playlists.json").read_text(encoding="utf-8"))


def _game(appid: int, hours: float = 0.0, kind: str = "game") -> Game:
    return Game(appid=appid, name=f"G{appid}", playtime_minutes=int(hours * 60), kind=kind)


def _settings(games=(), active="a", **options) -> Settings:
    s = Settings(excluded=[])
    s.playlists = [{"id": "a", "name": "A", "games": list(games), **pl.DEFAULTS, **options}]
    s.playlist_active = active
    return s


class _Job:
    """Stands in for a worker process: running until asked to stop."""

    def __init__(self, game: Game, seconds: float, ran: float = 600) -> None:
        self.game, self.seconds, self.started = game, seconds, time.monotonic() - ran
        self.state, self.final_status, self.stopped, self.unlocked_now = "running", None, False, 0
        self.achievements = self.achievements_total = self.achievements_remaining = None
        self.process = SimpleNamespace(returncode=0)

    def running(self) -> bool:
        return not self.stopped

    def elapsed(self) -> float:
        return time.monotonic() - self.started

    def request_stop(self) -> None:
        self.stopped, self.final_status = True, "stopped"

    def finish(self) -> None:
        pass


class SharedCases(unittest.TestCase):

    def tearDown(self) -> None:
        pl.set_paid(None)

    def test_defaults(self) -> None:
        self.assertEqual((pl.MAX_GAMES, pl.DEFAULTS, pl.PAID_DEFAULTS),
                         (SHARED["max_games"], SHARED["defaults"], SHARED["paid_defaults"]))

    def test_cleaning(self) -> None:
        for case in SHARED["normalize"]:
            self.assertEqual(pl.normalize_playlists(case["in"]), case["out"])
        for case in SHARED["normalize_paid"]:
            self.assertEqual(pl.normalize_paid(case["in"]), case["out"])
        for value, known, want in SHARED["active"]:
            self.assertEqual(pl.normalize_active(value, [{"id": i} for i in known]), want)

    def test_changing(self) -> None:
        for case in SHARED["add"]:
            self.assertEqual(pl.add_games({"games": case["games"]}, case["add"]), (case["out"], case["left"]))
        for case in SHARED["move"]:
            self.assertEqual(pl.move(case["games"], case["marked"], case["step"]), case["out"], case)

    def test_what_costs_money(self) -> None:
        for case in SHARED["paid"]:
            store = SimpleNamespace(**case["store"]) if case["store"] else None
            self.assertEqual(pl.is_paid(1, case["kind"], store, {1: case["own"]}, case["unsold"]), case["out"], case["name"])

    def test_how_a_run_sees_the_settings(self) -> None:
        pl.set_paid(SHARED["paid_known"])
        for case in SHARED["runs"]:
            s = Settings(**SHARED["base"], playlists=case["lists"], playlist_active=case["active"], playlist_paid=case["paid"])
            seen, pool = pl.view(s), pl.pool(pl.view(s))
            self.assertEqual({k: getattr(seen, k) for k in SHARED["base"]}, case["view"], case["name"])
            self.assertEqual(None if pool is None else sorted(pool), case["pool"], case["name"])


class SettingsTests(unittest.TestCase):
    def test_survives_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            self.assertEqual(pl.options_from(load_settings(path)),
                             {"playlists": [], "playlist_active": "", "playlist_paid": pl.PAID_DEFAULTS,
                              "playlist_split": pl.SPLIT_DEFAULTS, **pl.TOUCH_DEFAULTS})
            s = Settings()
            s.playlists = [pl.create([], "Favourites", range(1, 41))]
            s.playlist_active = "pl1"
            save_settings(s, path)
            got = load_settings(path)
            self.assertEqual((got.playlists, got.playlist_active), (s.playlists, "pl1"))
            self.assertEqual(len(got.playlists[0]["games"]), 32)
            raw = json.loads(path.read_text(encoding="utf-8"))
            raw["playlists"] = []
            path.write_text(json.dumps(raw), encoding="utf-8")
            self.assertEqual(load_settings(path).playlist_active, "")   # its list is gone: whole library

    def test_two_settings_do_not_share_their_values(self) -> None:
        Settings().playlist_paid["goal"] = "x"
        self.assertEqual(Settings().playlist_paid, pl.PAID_DEFAULTS)

    def test_every_account_keeps_its_own_lists(self) -> None:
        self.assertTrue(set(pl.KEYS) <= set(account_switch.PART_KEYS["targets"]))


class SelectionTests(unittest.TestCase):
    def tearDown(self) -> None:
        pl.set_paid(None)

    def _ids(self, games, s, done=()):
        return [g.appid for g in sch.select_games(games, set(done), s).todo]

    def test_the_list_decides_games_and_order(self) -> None:
        games = [_game(1, 500), _game(2), _game(3, kind="free"), _game(4), _game(5, kind="app")]
        s = _settings([5, 1, 3])
        s.include_apps = False
        self.assertEqual(self._ids(games, pl.view(s), done=[1, 3]), [5, 1, 3])   # finished games run as well
        self.assertNotIn(5, self._ids(games, s))                                  # plain settings: untouched

    def test_exclusion_list_counts_until_switched_off(self) -> None:
        s = _settings([730, 2])
        s.excluded = [730]
        self.assertEqual(self._ids([_game(730), _game(2)], pl.view(s)), [2])
        s.playlists[0]["excluded"] = True
        self.assertEqual(self._ids([_game(730), _game(2)], pl.view(s)), [730, 2])

    def test_endless_means_endless(self) -> None:
        s = _settings([1])
        s.skip_above_hours, s.hours_per_game, s.target_mode = 100, 5, "price"
        self.assertTrue(sch.is_endless_mode(pl.view(s)))
        self.assertEqual(slot_share.playtime_slots(pl.view(s)), 32)

    def test_paid_only(self) -> None:
        games = [_game(1), _game(2), _game(3, 60)]
        s = Settings(excluded=[], playlist_active=pl.PAID, skip_above_hours=50)
        self.assertTrue(pl.waits_for_prices(s))
        self.assertEqual(self._ids(games, pl.view(s)), [])       # unknown prices: better nothing than everything
        pl.set_paid([1, 3])
        self.assertEqual(self._ids(games, pl.view(s)), [1])      # 3 has its 50 hours already

    def test_why_a_game_stays_out(self) -> None:
        s = _settings([1, 2, 9], active="")
        s.excluded = [2]
        view = pl.view(pl.Preview(s, "a"))
        sel = sch.select_games([_game(1), _game(2)], set(), view)
        self.assertEqual(pl.game_states(s.playlists[0], sel, [1, 2]),
                         {1: pl.STATE_OK, 2: pl.STATE_EXCLUDED, 9: pl.STATE_MISSING})
        self.assertEqual(s.playlist_active, "")


class StillTests(unittest.TestCase):
    """v3.1.6: a list is built with settings that stand still, so that 5,000 games do not read them 60,000 times."""

    def test_the_same_list_as_before(self) -> None:
        library = [_game(i) for i in range(1, 40)]
        pl.set_paid(g.appid for g in library if g.appid % 3)
        self.addCleanup(pl.set_paid, None)
        for active in ("", "a", pl.TOUCH, pl.FREE, pl.PAID, pl.FREE_FIRST, pl.PAID_FIRST):
            s = _settings([2, 3, 30, 5], active=active)
            slow = pl.view(s)
            with mock.patch.object(pl, "still", side_effect=lambda x: x):
                old = sch.select_games(library, set(), slow)
                hours = old.estimated_hours(slow)
            new = sch.select_games(library, set(), pl.view(s))
            self.assertEqual([g.appid for g in new.todo], [g.appid for g in old.todo], active)
            self.assertEqual(new.estimated_hours(pl.view(s)), hours, active)

    def test_the_lists_are_read_once(self) -> None:
        s = Settings(excluded=[], playlist_active=pl.TOUCH)
        with mock.patch.object(pl, "active", wraps=pl.active) as asked:
            sch.select_games([_game(i) for i in range(1, 500)], set(), pl.view(s))
        self.assertLess(asked.call_count, 10)


class LiveTests(unittest.TestCase):
    def _sched(self, settings, pending):
        folder = Path(tempfile.mkdtemp())
        return sch.Scheduler(pending, pl.view(settings), set(), log=lambda m: None, on_change=lambda *a: None,
                             done_file=folder / "done.json", cleanup_delay=0)

    def tearDown(self) -> None:
        pl.set_paid(None)

    def test_choosing_a_list_while_running(self) -> None:
        library = [_game(1), _game(2), _game(3)]
        s = _settings([2, 3], active="")
        s.skip_above_hours = s.hours_per_game = 0
        sched = self._sched(s, library[2:])
        stays, leaves = _Job(library[1], sch.run_seconds(library[1], pl.view(s))), _Job(library[0], 0)
        sched.jobs, sched.pending = [leaves, stays], [library[2]]
        s.playlist_active = "a"
        sched.retarget(library)
        self.assertEqual((leaves.stopped, stays.stopped), (True, False))
        self.assertEqual([g.appid for g in sched.pending], [3])
        sched._reap()
        self.assertEqual([g.appid for g in sched.pending], [3])   # the one that left does not come back
        s.playlist_active = ""
        sched.retarget(library)
        self.assertEqual(sorted(g.appid for g in sched.pending), [1, 3])

    def test_a_game_started_by_hand_stays(self) -> None:
        library = [_game(1), _game(2)]
        s = _settings([2])
        sched = self._sched(s, [library[1]])
        job = _Job(library[0], sch.run_seconds(library[0], pl.view(s)))
        sched.jobs, sched._by_hand = [job], {1}
        sched.retarget(library)
        self.assertFalse(job.stopped)

    def test_unknown_prices_throw_nothing_out(self) -> None:
        library = [_game(1), _game(2)]
        s = Settings(excluded=[], playlist_active=pl.PAID)
        sched = self._sched(s, [library[1]])
        job = _Job(library[0], 0)
        sched.jobs, sched.pending = [job], [library[1]]
        sched.retarget(library)
        self.assertEqual((job.stopped, len(sched.pending)), (False, 1))


class RankTests(unittest.TestCase):
    def _limit(self, s: Settings):
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(rank_engine, "account_id", return_value="76561190000000000"):
            keeper = rank_hunter.Keeper(lambda: Path(folder) / "rank_hunter.json")
            return rank_engine.make_report([_game(1, 2), _game(2, 3), _game(3, 5)], set(), s, keeper).limit

    def test_the_outlook_follows_the_playlist(self) -> None:
        """The hours the queue still brings are those of the list, not of the whole library."""
        s = _settings([1], goal=pl.GOAL_TOTAL, hours=4)
        s.skip_above_hours = 100.0
        self.assertAlmostEqual(self._limit(s), 10 + 2 + sch.TARGET_BUFFER_HOURS)
        s.playlist_active = ""
        self.assertGreater(self._limit(s), 200)

    def test_a_list_without_an_end_has_no_limit(self) -> None:
        s = _settings([1])
        s.skip_above_hours = 100.0
        self.assertIsNone(self._limit(s))


class TextTests(unittest.TestCase):
    def test_every_language(self) -> None:
        for key, row in _ROWS.items():
            self.assertEqual(len(row), len(LANGS), key)
            for text in row:
                self.assertTrue(text.strip(), key)
                self.assertEqual(sorted(re.findall(r"{\w+}", text)), sorted(re.findall(r"{\w+}", row[0])), key)
        self.assertTrue(all(key in TEXTS[lang] for lang in LANGS for key in _ROWS))

    def test_choices_stay_apart(self) -> None:
        s = _settings([1])
        s.playlists.append({**s.playlists[0], "id": "b"})
        t = Translator("de")
        self.assertEqual(pl.choices(t, s), [
            ("", "Ganze Bibliothek"), (pl.FREE_FIRST, "Erst kostenlose, dann bezahlte Spiele"),
            (pl.PAID_FIRST, "Erst bezahlte, dann kostenlose Spiele"), (pl.FREE, "Nur kostenlose Spiele"),
            (pl.PAID, "Nur bezahlte Spiele"), (pl.TOUCH, "Jedes Spiel kurz anspielen"), ("a", "A (1)"), ("b", "A (1) #2")])
        self.assertEqual(pl.start_text(t, s, 1, 32), "▶ A: 1 Spiele, bis zu 1 gleichzeitig, bis du stoppst.")


if __name__ == "__main__":
    unittest.main()
