"""The dice "What do I play today?": what may come up, how it is drawn, what is asked for."""
import collections
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, catalog as cat, collection_rules as cr, config as cfg, dice_desk, game_dice as gd
from steam_idle.collection_extras import Run
from steam_idle.i18n import Translator
from steam_idle.library import KIND_APP, KIND_DEMO, KIND_FAMILY, KIND_FREE, KIND_GAME, KIND_TOOL, Game
from steam_idle.play_history import History

NOW = 1_790_000_000.0
DAY = 86400


def app(**kw):
    return cat.CatalogApp(**{"kind": 0, "dv": cat.DETAILS_VERSION, "rv_pct": 80, **kw})


GAMES = [Game(1, "New", playtime_minutes=0), Game(2, "Begun", playtime_minutes=300, recent_minutes=200),
         Game(3, "Old love", playtime_minutes=3000), Game(4, "Gift", playtime_minutes=10, kind=KIND_FREE),
         Game(5, "Cousin", playtime_minutes=10, kind=KIND_FAMILY), Game(6, "Wallpaper", kind=KIND_APP),
         Game(7, "Mystery", playtime_minutes=10)]


def facts(**kw):
    store = {1: app(tags=(9,), cats=(2,)), 2: app(tags=(19,), cats=(1, 9), rv_pct=95), 3: app(tags=(9, 19), cats=(2, 24), rv_pct=40),
             4: app(rv_pct=70), 5: app(rv_pct=99), 6: app(kind=2)}
    return cr.Facts(**{"store": store, "installed": {2, 3}, "played": {2: int(NOW - DAY), 3: int(NOW - 400 * DAY)},
                       "beat": {1: 4.0, 2: 30.0, 3: 8.0}, "now": NOW, **kw})


def opts(**kw):
    return gd.options_from({f"dice_{k}": v for k, v in kw.items()})


def ids(games):
    return [g.appid for g in games]


class OptionsTest(unittest.TestCase):
    def test_defaults_are_those_of_the_settings(self):
        s, found = cfg.Settings(), gd.options_from({})
        self.assertEqual({k: getattr(s, k) for k in found}, found)
        self.assertEqual({k for k in vars(s) if k.startswith("dice_")}, set(found))

    def test_nonsense_is_repaired(self):
        found = opts(time=9999, count=0, repeat="x", state="?", weight=None, animate="no", genres=[9, 9, 987654, "a"], conds=[{"f": "?"}, 5],
                     never="12", last=[3, 3, -1, "4"])
        self.assertEqual((found["dice_time"], found["dice_count"], found["dice_repeat"]), (500, 1, 20))
        self.assertEqual((found["dice_state"], found["dice_weight"], found["dice_animate"]), ("any", "equal", True))
        self.assertEqual((found["dice_genres"], found["dice_conds"], found["dice_never"], found["dice_last"]), ([9], [], [], [3, 4]))

    def test_saved_and_read_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = cfg.DATA_DIR
            cfg.set_data_dir(Path(tmp))
            self.addCleanup(cfg.set_data_dir, old)
            cfg.save_settings(cfg.Settings(dice_state="new", dice_time=12, dice_never=[5], dice_conds=[{"f": "hours", "op": "<=", "v": 3}]))
            s = cfg.load_settings()
            self.assertEqual((s.dice_state, s.dice_time, s.dice_never), ("new", 12, [5]))
            self.assertEqual(s.dice_conds[0]["f"], "hours")
            cache_store.close_all()


class PoolTest(unittest.TestCase):
    def pool(self, f=None, **kw):
        return ids(gd.pool(GAMES, opts(**kw), f or facts()))

    def test_kinds(self):
        self.assertEqual(self.pool(), [1, 2, 3, 4, 5, 7])
        self.assertEqual(self.pool(free=False, family=False), [1, 2, 3, 7])
        self.assertEqual(self.pool(other=True), [1, 2, 3, 4, 5, 7])
        f = facts()
        for kind, store, switch in ((KIND_APP, 6, "apps"), (KIND_TOOL, 6, "tools"), (KIND_DEMO, 1, "demos"), (KIND_FREE, 1, "demos"), (KIND_GAME, 11, "other")):
            f.store[6] = app(kind=store)
            for name in ("apps", "tools", "demos", "other"):        # every kind listens to its own switch only
                self.assertEqual(ids(gd.pool([Game(6, "x", kind=kind)], opts(**{name: True}), f)), [6] if name == switch else [], (kind, name))
        self.assertEqual(self.pool(never=[1, 7]), [2, 3, 4, 5])

    def test_states(self):
        self.assertEqual(self.pool(state="new"), [1, 4, 5, 7])
        self.assertEqual(self.pool(state="started"), [2, 3])
        self.assertEqual(self.pool(state="forgotten"), [3])
        self.assertEqual(self.pool(state="forgotten", rest_days=500), [])
        self.assertEqual(self.pool(state="new", new_hours=0), [1])

    def test_choices(self):
        self.assertEqual(self.pool(time=8), [1, 3])
        self.assertEqual(self.pool(time=30, time_from=8), [2, 3])
        self.assertEqual(self.pool(genres=[19]), [2, 3])
        self.assertEqual(self.pool(players="solo"), [1, 3])
        self.assertEqual(self.pool(players="coop"), [2])
        self.assertEqual(self.pool(players="couch"), [3])
        self.assertEqual(self.pool(installed="yes"), [2, 3])
        self.assertEqual(self.pool(installed="no"), [1, 4, 5, 7])
        self.assertEqual(self.pool(reviews=90), [2, 5])

    def test_missing_facts_only_fit_on_request(self):
        self.assertEqual(self.pool(reviews=90, unknown=True), [2, 5, 7])
        self.assertEqual(self.pool(time=8, unknown=True), [1, 3, 4, 5, 7])

    def test_own_conditions(self):
        conds = [{"f": "hours", "op": ">=", "v": 10}, {"f": "installed", "op": "no", "v": None}]
        self.assertEqual(self.pool(conds=conds), [])
        self.assertEqual(self.pool(conds=conds, match="any"), [1, 3, 4, 5, 7])
        self.assertEqual(self.pool(conds=conds, match="any", reviews=90), [5])       # the page's choices still count


class OwnPlayTest(unittest.TestCase):
    def test_idle_time_is_taken_off(self):
        history = History()
        history.runs["idle"][3] = [(NOW - 100 * DAY, NOW - 100 * DAY + 40 * 3600)]
        history.runs["idle"][2] = [(NOW - DAY - 7200, NOW - DAY)]
        games, played = gd.own_play(GAMES, facts().played, history, NOW)
        by = {g.appid: g for g in games}
        self.assertEqual(by[3].playtime_minutes, 600)
        self.assertEqual((by[2].playtime_minutes, by[2].recent_minutes), (180, 80))
        self.assertEqual(played, {3: int(NOW - 400 * DAY)})                # game 2 was only seen by this program
        self.assertIs(by[1], GAMES[0])

    def test_never_below_zero(self):
        history = History()
        history.runs["ach"][1] = [(NOW - 3600, NOW)]
        self.assertEqual(gd.own_play(GAMES, {}, history, NOW)[0][0].playtime_minutes, 0)


class RollTest(unittest.TestCase):
    def roll(self, seed=1, **kw):
        return ids(gd.roll(GAMES, opts(**kw), facts(), random.Random(seed)))

    def test_count_and_no_doubles(self):
        self.assertEqual(len(set(self.roll(count=6))), 6)
        self.assertEqual(gd.roll([], opts(), facts()), [])

    def test_recent_ones_wait(self):
        for seed in range(30):
            self.assertIn(self.roll(seed, last=[1, 2, 3, 4, 5])[0], (6, 7))
        self.assertEqual(self.roll(last=[1, 2, 3, 4, 5, 6, 7]), [7])         # all were there: the oldest comes back
        self.assertEqual(self.roll(last=[7, 6, 5, 4, 3, 2, 1], count=2), [1, 2])
        self.assertIn(1, {self.roll(seed, last=[1], repeat=0)[0] for seed in range(60)})

    def test_weights(self):
        def often(kind):
            return collections.Counter(self.roll(seed, weight=kind)[0] for seed in range(600))
        self.assertGreater(often("new")[1], often("equal")[1])
        self.assertGreater(often("reviews")[2], 5 * often("reviews")[3])
        self.assertGreater(often("short")[1], 2 * often("short")[2])
        self.assertGreater(often("forgotten")[3], 5 * often("forgotten")[2])
        for kind in gd.WEIGHTS:
            self.assertTrue(all(gd.weight(kind, g, facts()) > 0 for g in GAMES))

    def test_remember(self):
        self.assertEqual(gd.remember([1, 2, 3], [GAMES[2], GAMES[6]]), [3, 7, 1, 2])
        self.assertEqual(len(gd.remember(range(1, 900), [])), gd.KEEP)

    def test_card(self):
        card = gd.card(GAMES[1], facts())
        self.assertEqual((card.hours, card.beat, card.reviews, card.installed), (5.0, 30.0, 95, True))
        blank = gd.card(GAMES[6], facts())
        self.assertEqual((blank.beat, blank.reviews, blank.genres, blank.installed, blank.played), (None, None, (), False, None))


class DeskTest(unittest.TestCase):
    """What is asked for. Nothing here reaches the internet."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.stored, self.asked, self.cache = [], [], {}

        def load_store(appids, known, **_k):
            self.stored.append([a for a in appids if a not in known])
            return {7: app(rv_pct=97)}

        def fetch(beat, proton, *_a, **_k):
            self.asked.append((list(beat), list(proton)))
            return None, {}
        tags = mock.Mock(**{"is_due.return_value": False})
        for target, name, new in ((dice_desk, "find_steam_folder", lambda _p: None), (dice_desk.cr, "load_store", load_store),
                                  (dice_desk, "find_folder", mock.Mock(side_effect=dice_desk.NoCollections("no"))),
                                  (dice_desk.beat_times, "has_key", lambda _s: self.key)):
            p = mock.patch.object(target, name, new)
            p.start()
            self.addCleanup(p.stop)
        p = mock.patch("steam_idle.collection_extras.game_facts.fetch", fetch)
        p.start()
        self.addCleanup(p.stop)
        self.key = True
        self.desk = dice_desk.Desk(cfg.Settings(), Translator("en"), GAMES, lambda: tags, facts().store, self.cache)
        self.desk.load()

    def fetch(self, o, run=None):
        self.desk.fetch(o, run or Run({}), "english", lambda _t: None)

    def test_works_without_steam(self):
        self.assertTrue(self.desk.ready and self.desk.store_missing)
        self.assertEqual(ids(self.desk.pool(opts())), [1, 2, 3, 4, 5, 7])

    def test_the_store_is_asked_once(self):
        self.fetch(opts())
        self.fetch(opts())
        self.assertEqual(self.stored, [[7]])
        self.assertEqual(list(self.cache), [7])
        self.assertEqual(self.asked, [])                                    # nobody wanted to know a playthrough time
        self.assertEqual(ids(self.desk.pool(opts(reviews=96))), [5, 7])

    def test_playthrough_times_only_for_games_that_fit_the_rest(self):
        o = opts(time=10, reviews=90)
        self.assertEqual(self.desk.todo(o), {"beat": [2, 5]})               # the store has not told about game 7 yet
        self.fetch(o)
        self.assertEqual([sorted(b) for b, _p in self.asked], [[2, 5, 7]])
        self.assertEqual(self.desk.todo(o), {})                             # no answer: not asked again

    def test_short_games_first_needs_the_times_too(self):
        self.fetch(opts(weight="short", state="started"))
        self.assertEqual([sorted(b) for b, _p in self.asked], [[2, 3]])

    def test_without_a_key(self):
        self.key = False
        o = opts(time=10)
        self.fetch(o)
        self.assertEqual(self.asked, [])
        self.assertTrue(self.desk.needs_key(o))
        self.assertFalse(self.desk.needs_key(opts()))

    def test_stopped(self):
        run = Run({})
        run.halt()
        self.fetch(opts(time=10), run)
        self.assertEqual(self.asked, [])
        self.assertTrue(self.desk.store_missing)


if __name__ == "__main__":
    unittest.main()
