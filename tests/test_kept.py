"""v4.5.7: library, wishlist, inventory and mod versions are kept in steam_cache.db for the next start."""
from __future__ import annotations

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import (ach_extras, cache_manager as cm, cache_store, config as cfg, game_mods,  # noqa: E402
                        inventory as inv, kept, market as mk, market_desk as md)
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.wishlist import WishItem  # noqa: E402

SHARED = Path(__file__).parent / "fixtures" / "shared" / "kept.json"
ME, OTHER = "76561198000000001", "76561198000000002"
KINDS = {"items": mk.Item, "badges": mk.Badge, "listings": mk.Listing, "boosters": mk.Booster}


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        patch = mock.patch.object(cfg, "CACHE_DIR", self.dir)
        patch.start()
        self.addCleanup(patch.stop)
        self.addCleanup(cache_store.close_all)
        self.s = SimpleNamespace(steam_id=ME, steam_path="", cache_refresh={})


class LibraryTest(Folder):
    GAMES = [Game(620, "Portal 2", 90, True, "game", 3, 51, 0, 5), Game(440, "Team Fortress 2", 0, True, "free")]

    def test_comes_back_after_a_restart(self):
        self.assertTrue(kept.save_library(self.s, self.GAMES, 100.0))
        found = kept.load_library(self.s)
        self.assertEqual((found.games, found.fetched), (self.GAMES, 100.0))

    def test_belongs_to_one_account(self):
        kept.save_library(self.s, self.GAMES)
        self.s.steam_id = OTHER
        self.assertEqual(kept.load_library(self.s).games, [])

    def test_last_count_stands_until_the_new_one_is_there(self):
        kept.save_library(self.s, self.GAMES)
        kept.save_library(self.s, [Game(620, "Portal 2", 120)])
        game = kept.load_library(self.s).games[0]
        self.assertEqual((game.playtime_minutes, game.achievements_unlocked, game.achievements_total), (120, 3, 51))

    def test_nothing_is_not_saved_over_something(self):
        kept.save_library(self.s, self.GAMES)
        self.assertFalse(kept.save_library(self.s, []))
        self.assertEqual(len(kept.load_library(self.s).games), 2)

    def test_broken_cache_is_an_empty_one(self):
        for bad in ([], {"version": 9}, {"version": 1, "steam_id": ME, "games": {"x": 1, "5": 3, "6": {"minutes": "a"}}}):
            with mock.patch.object(cache_store, "load", return_value=bad):
                self.assertLessEqual(len(kept.load_library(self.s).games), 1)


class WishlistTest(Folder):
    def test_round_trip_and_owner(self):
        items = [WishItem(10), WishItem(620, "Portal 2", 199, 999, 80, "1,99€", "9,99€", False, 5, 1, 7)]
        kept.save_wishlist(ME, items, 50.0)
        found = kept.load_wishlist(ME)
        self.assertEqual((found.items, found.fetched), (items, 50.0))
        self.assertEqual(kept.load_wishlist(OTHER).items, [])


class ModTest(Folder):
    RELEASE = game_mods.ModRelease("v1.2", "mod.zip", "https://github.com/x/mod.zip", "ab" * 32, "https://github.com/x")

    def test_github_is_asked_once(self):
        asked = []

        def fetch(mod):
            asked.append(mod["id"])
            return self.RELEASE
        for _ in range(3):
            self.assertEqual(game_mods.latest({"id": "m"}, self.s, fetch), self.RELEASE)
        self.assertEqual(asked, ["m"])
        cache_store.expire(cfg.CACHE_DIR / f"{kept.MODS}.json")        # "Refresh"
        game_mods.latest({"id": "m"}, self.s, fetch)
        self.assertEqual(asked, ["m", "m"])

    def test_rule_of_the_overview_counts(self):
        kept.save_mod("m", self.RELEASE, 1000.0)
        self.assertIsNone(kept.load_mod("m", game_mods.ModRelease, kept.MODS_HOURS))
        self.s.cache_refresh = {kept.MODS: {"unit": "never", "every": 1}}
        self.assertEqual(kept.load_mod("m", game_mods.ModRelease, kept.hours_for(self.s, kept.MODS, 1)), self.RELEASE)


class Client:
    def __init__(self, steamid=ME):
        self.steamid, self.calls = steamid, []
        self.items = [mk.Item("753-A", "A", "Game", 1, "card", True, True, ("1", "2"), 2)]

    def wallet(self):
        self.calls.append("wallet")
        return mk.Wallet(currency=3, known=True)

    def inventory(self, *_a, **_k):
        self.calls.append("inventory")
        return list(self.items)

    def badges(self, **_k):
        self.calls.append("badges")
        return [mk.Badge(5, "Game", have=2, total=5)]

    def sources(self):
        return [inv.STEAM]

    def price(self, _name, _currency):
        self.calls.append("price")
        return mk.Price(100, 100, 5, time.time())


class DeskTest(Folder):
    def desk(self, client, kind=md.MarketDesk):
        s = cfg.Settings()
        s.market_sell_enabled = True
        s.market_keep_copies = 0
        return kind(lambda: s, client, Translator("en"), prices=self.dir / mk.PRICES_FILE, log=self.dir / mk.LOG_FILE,
                    sleep=lambda _s: None)

    def loaded(self):
        desk = self.desk(Client())
        desk.load()
        desk.join()
        self.assertFalse(desk.problem, desk.status)
        return desk

    def test_shown_at_once_next_time(self):
        self.loaded()
        client = Client()
        desk = self.desk(client)
        self.assertEqual(desk.items, client.items)
        self.assertTrue(desk.young("items"))
        self.assertIn("from the cache", desk.status)
        self.assertEqual(client.calls, [])
        self.assertEqual(self.desk(Client(OTHER)).items, [])

    def test_sale_looks_at_the_inventory_of_now(self):
        self.loaded()
        client = Client()
        desk = self.desk(client)
        client.items = [mk.replace(client.items[0], assets=("2",), count=1)]      # one was sold elsewhere
        desk.prepare(desk.items)
        desk.join()
        self.assertFalse(desk.problem, desk.status)
        self.assertIn("inventory", client.calls)
        self.assertEqual([line.assets for line in desk.take_plan().lines], [("2",)])

    def test_old_list_is_shown_but_not_young(self):
        self.loaded()
        cache_store.expire(cfg.CACHE_DIR / f"{kept.INVENTORY}.json")
        desk = self.desk(Client())
        self.assertTrue(desk.items)
        self.assertFalse(desk.young("items"))

    def test_the_tab_keeps_its_own_bigger_list(self):
        self.loaded()
        self.assertFalse(self.desk(Client(), inv.InventoryDesk).loaded)

    def test_every_kind_round_trips(self):
        lists = {"items": Client().items, "badges": [mk.Badge(5, "G", True, 1, 2, 3, True, 4)],
                 "listings": [mk.Listing("9", "A", "G", 115, 100, 5.5, hash_name="753-A")],
                 "boosters": [mk.Booster(5, "G", 2, 750, False, "tomorrow")]}
        shelf = kept.Shelf(ME)
        shelf.put(now=7.0, **lists)
        self.assertEqual(shelf.lists(KINDS), {k: (v, 7.0) for k, v in lists.items()})


class RatesTest(Folder):
    def test_steam_is_asked_once_a_month(self):
        asked = []

        def fetch(appid):
            asked.append(appid)
            return {"A": 12.5}
        for _ in range(2):
            runner = ach_extras.Runner(lambda: cfg.CACHE_DIR / ach_extras.CACHE_FILE)
            self.assertEqual(runner.percentages(620, 30, fetch), {"A": 12.5})
        self.assertEqual(asked, [620])

    def test_no_network_shows_the_old_ones(self):
        runner = ach_extras.Runner(lambda: cfg.CACHE_DIR / ach_extras.CACHE_FILE)
        runner.percentages(620, 30, lambda _a: {"A": 1.0})
        self.assertEqual(runner.percentages(620, 0, lambda _a: {}), {"A": 1.0})


class OverviewTest(Folder):
    def test_every_row_has_a_name_an_order_and_words(self):
        for doc in cm.TABLE:
            self.assertIn(doc, cm.ACTION)
            for lang, texts in TEXTS.items():
                self.assertTrue(texts.get("cache_name_" + doc) and texts.get("cache_desc_" + doc), (lang, doc))

    def test_rows_are_counted(self):
        kept.save_library(self.s, LibraryTest.GAMES)
        self.assertEqual(cache_store.info(cfg.CACHE_DIR)["library_cache"]["rows"], 2)
        kept.Shelf(ME).put(badges=[mk.Badge(n, "G", True, 1, 2, 3, True, 4) for n in (5, 6)],
                           boosters=[mk.Booster(5, "G", 2, 750, False, "")])
        self.assertEqual(cache_store.info(cfg.CACHE_DIR)["inventory_cache"]["rows"], 3)


class SharedTest(Folder):
    """What the documents look like on disk; an installed Flutter program (until v4.7.0) reads them too."""

    def test_same_documents(self):
        want = json.loads(SHARED.read_text("utf-8"))
        kept.save_library(self.s, LibraryTest.GAMES, 100.0)
        kept.save_wishlist(ME, [WishItem(620, "Portal 2", 199, 999, 80, "1,99€", "9,99€", False, 5, 1, 7)], 50.0)
        kept.save_mod("m", ModTest.RELEASE, 60.0)
        kept.Shelf(ME).put(now=7.0, steam_items=Client().items, badges=[mk.Badge(5, "G", True, 1, 2, 3, True, 4)],
                           listings=[mk.Listing("9", "A", "G", 115, 100, 5.5, hash_name="753-A")],
                           boosters=[mk.Booster(5, "G", 2, 750, False, "tomorrow")])
        for doc in (kept.LIBRARY, kept.WISHLIST, kept.INVENTORY, kept.MODS):
            self.assertEqual(json.loads(json.dumps(cache_store.load(kept._path(doc), {}))), want[doc], doc)


if __name__ == "__main__":
    unittest.main()
