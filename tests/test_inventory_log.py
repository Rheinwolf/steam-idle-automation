"""The logbook of the inventory (v4.8.0): what was there when. Steam is never asked."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_manager as cm, cache_store, config as cfg, folder_merge, inventory as inv, \
    inventory_log as il, market as mk
from steam_idle.i18n import TEXTS

from tests.test_inventory import make_desk

NOW = 1_800_000_000
DAY = il.DAY
ALL = il.Rules(0)
P = il.Point


def thing(count=1, price=None):
    return il.Thing("Case", "CS2", 730, count, price)


class RulesTest(unittest.TestCase):
    def test_how_long(self):
        self.assertEqual([il.days_of(c, 5) for c in il.KEEPS], [None, 3, 7, 14, 30, 90, 180, 365, 0, 5])
        self.assertIsNone(il.days_of("nonsense"))
        off = il.rules_from(inv.options_from({}))
        self.assertFalse(off.on)                                # nothing is written until it is wanted
        one = il.rules_from(inv.options_from({"inventory_log_items": {"a": "30", "b": "off", "c": "x"}}))
        self.assertTrue(one.on)
        self.assertEqual([one.keep(k) for k in "abc"], [30, None, None])
        self.assertFalse(il.Rules(0, counts=False, prices=False).on)

    def test_options_are_cleaned(self):
        got = inv.options_from({"inventory_log_keep": 7, "inventory_log_step": "x", "inventory_log_items": [1],
                                "inventory_log_auto_hours": -4, "inventory_log_own_days": 0})
        self.assertEqual([got["inventory_log_" + k] for k in ("keep", "step", "items", "auto_hours", "own_days")],
                         ["7", "change", {}, 0, 1])
        self.assertEqual(inv.options_from({"inventory_log_keep": "10"})["inventory_log_keep"], "off")

    def test_only_changes_are_written(self):
        points = il.add((), P(1, 2, 50, 3), ALL)
        self.assertEqual(il.add(points, P(2, 2, 50, 3), ALL), points)
        self.assertEqual(il.add(points, P(2, 2), ALL), points)                          # price not asked for
        self.assertEqual(il.add(points, P(2, 5), ALL)[-1], P(2, 5, 50, 3))
        self.assertEqual(il.add(points, P(0, 9), ALL), points)                          # the clock went back
        self.assertEqual(il.add(points, P(2, 2, 60, 3), il.Rules(0, prices=False)), points)
        self.assertEqual(il.add(points, P(2, 3), il.Rules(0, counts=False)), points)
        self.assertEqual(il.add(points, P(2, 0), il.Rules(0, counts=False))[-1].count, 0)       # gone always counts

    def test_prices_once_a_day(self):
        rules, noon = il.Rules(0, step="day"), int(time.mktime((2026, 12, 24, 12, 0, 0, 0, 0, -1)))
        points = (P(noon - DAY, 1, 50, 3),)
        for minute, price in enumerate((60, 70, 80)):
            points = il.add(points, P(noon + minute * 60, 1, price, 3), rules)
        self.assertEqual(points, (P(noon - DAY, 1, 50, 3), P(noon, 1, 80, 3)))
        self.assertEqual(len(il.add(points, P(noon + 300, 2, 90, 3), rules)), 3)        # another number: a line
        self.assertEqual(len(il.add(points, P(noon + DAY, 1, 90, 3), rules)), 3)

    def test_old_lines_go_but_the_state_stays(self):
        points = (P(NOW - 50 * DAY, 1), P(NOW - 40 * DAY, 2), P(NOW - DAY, 3))
        self.assertEqual(il.cut(points, 0, NOW), points)
        self.assertEqual(il.cut(points, 30, NOW), points[1:])
        self.assertEqual(il.cut(points[:2], 7, NOW), points[1:2])
        self.assertEqual(il.cut((P(NOW - 40 * DAY, 0),), 7, NOW), ())                   # long gone
        entry = il.Entry("k", "Case", points=points[1:])
        self.assertEqual(il.lost([entry], 30, NOW), 0)              # only the state of then is older, and it stays
        self.assertEqual(il.lost([entry, il.Entry("l", "Card", points=points)], 30, NOW), points[0].time)

    def test_rows(self):
        entry = il.Entry("730:Case", "Case", "CS2", 730, (P(1, 2, 3, 3), P(4, 0)), False)
        self.assertEqual(il.from_row("730:Case", json.loads(json.dumps(il.to_row(entry)))), entry)
        for bad in (None, {}, {"log": []}, {"log": [1, 2, 3]}, {"log": [1, 2, 3, "x"]}, {"log": [True, 1, 1, 1]}):
            self.assertIsNone(il.from_row("x", bad))

    def test_what_happened(self):
        entry = il.Entry("k", "Case", points=(P(10, 1, 5, 3), P(20, 3, 5, 3), P(30, 2, 5, 3), P(40, 2, 9, 3), P(50, 0, 9, 3),
                                              P(60, 1, 9, 3)))
        self.assertEqual([e.what for e in il.events([entry])], ["new", "gone", "price", "less", "more", "start"])
        self.assertEqual([e.time for e in il.events([entry], 30, ("price", "less"))], [40, 30])
        self.assertEqual([il.state_at([entry], t) and il.state_at([entry], t)[0][1].count for t in (5, 10, 35, 55, 99)],
                         [[], 1, 2, [], 1])

    def test_days_of_the_chart(self):
        noon = int(time.mktime((2026, 12, 1, 12, 0, 0, 0, 0, -1)))
        day = il.local_day(noon)
        entry = il.Entry("k", "Case", points=(P(noon, 1, 5, 3), P(noon + 60, 2, 6, 3), P(noon + 3 * DAY, 2, 7, 1)))
        self.assertEqual(il.daily(entry, 0, day + 3, 3), [(day, 6, 2), (day + 1, 6, 2), (day + 2, 6, 2), (day + 3, 0, 2)])
        self.assertEqual(il.daily(entry, day + 2, day + 2, 3), [(day + 2, 6, 2)])
        self.assertEqual(il.local_day(il.evening(2026, 12, 1)), day)
        self.assertEqual(il.local_day(il.evening(2026, 12, 31) + 1), il.local_day(il.evening(2027, 1, 1)))

    def test_known_to_the_cache_list(self):
        self.assertIn(il.DOC, cm.CACHES)
        self.assertEqual(cm.ACTION[il.DOC], cm.ACTION_NONE)
        self.assertIn(il.CACHE_FILE, cfg.CACHE_FILES)
        for key in ("cache_name_", "cache_desc_"):
            self.assertIn(key + il.DOC, TEXTS["en"])


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = tmp.name


class LogTest(Folder):
    def setUp(self):
        super().setUp()
        self.log = il.Log(Path(self.dir))

    def counts(self, key="730:Case", me=1):
        entry = self.log.entry(me, key)
        return [p.count for p in entry.points] if entry else None

    def test_new_more_gone(self):
        self.assertEqual(self.log.entries(1), [])
        self.assertEqual(self.log.last_read(1), 0.0)
        self.log.note(1, {"730:Case": thing(2, 50)}, 3, ALL, NOW)
        self.assertEqual(self.log.note(1, {"730:Case": thing(2, 50)}, 3, ALL, NOW + 1), 0)
        self.log.note(1, {"730:Case": thing(5), "Card": thing()}, 3, ALL, NOW + 2)
        self.log.note(1, {"Card": thing()}, 3, ALL, NOW + 3)
        self.assertEqual(self.counts(), [2, 5, 0])
        self.assertEqual([(e.key, e.start) for e in self.log.entries(1)], [("730:Case", True), ("Card", False)])
        self.assertEqual(self.log.last_read(1), NOW + 3)
        self.assertEqual(self.log.entries(12), [])                  # "1|" is not the beginning of "12|"

    def test_a_closed_inventory_is_not_empty(self):
        self.log.note(1, {"730:Case": thing(2), "Card": thing()}, 3, ALL, NOW)
        self.log.note(1, {}, 3, ALL, NOW + 1, missing={730})
        self.assertEqual((self.counts(), self.counts("Card")), ([2], [1, 0]))
        self.log.note(1, {"730:Case": thing(2), "730:Other": thing()}, 3, ALL, NOW + 2)
        self.assertTrue(self.log.entry(1, "730:Other").start)       # nobody knows whether it is new

    def test_prices_alone_do_not_count(self):
        self.log.note(1, {"730:Case": thing(2, 50)}, 3, ALL, NOW)
        self.log.note(1, {"730:Case": thing(9, 60), "Card": thing()}, 3, ALL, NOW + 1, counted=False)
        self.assertEqual(self.log.entry(1, "730:Case").points[-1], P(NOW + 1, 2, 60, 3))
        self.assertIsNone(self.log.entry(1, "Card"))
        self.assertEqual(self.log.last_read(1), NOW)

    def test_single_things(self):
        only = il.Rules(None, {"Card": 0})
        self.log.note(1, {"730:Case": thing(), "Card": thing()}, 3, only, NOW)
        self.assertIsNone(self.counts())
        self.log.note(1, {"730:Case": thing(), "Card": thing()}, 3, ALL, NOW + 1)
        self.assertTrue(self.log.entry(1, "730:Case").start)        # it was not followed before
        rules = il.Rules(7, {"Card": None})
        self.log.note(1, {}, 3, rules, NOW + 40 * DAY)
        self.assertEqual((self.counts(), self.counts("Card")), ([1, 0], [1]))
        self.log.note(1, {}, 3, rules, NOW + 80 * DAY)
        self.assertEqual((self.counts(), self.counts("Card")), (None, [1]))     # off keeps what is there

    def test_many(self):
        self.log.note(1, {f"730:{n}": thing(n + 1) for n in range(500)}, 3, ALL, NOW)
        self.assertEqual(self.log.note(1, {f"730:{n}": thing(n + 1) for n in range(499)}, 3, ALL, NOW + 1), 1)
        self.assertEqual(len(self.log.entries(1)), 500)

    def test_two_folders_become_one(self):
        with tempfile.TemporaryDirectory() as other:
            old = il.Log(Path(other))
            old.note(1, {"730:Case": thing(1), "Old": thing()}, 3, ALL, NOW - 9)
            old.note(1, {"730:Case": thing(4), "Old": thing()}, 3, ALL, NOW - 5)
            self.log.note(1, {"730:Case": thing(4), "New": thing()}, 3, ALL, NOW)
            self.log.note(1, {"730:Case": thing(2), "New": thing()}, 3, ALL, NOW + 1)
            cache_store.close_all()
            folder_merge.merge_cache(Path(self.dir) / "steam_cache.db", Path(other) / "steam_cache.db", "1")
            self.assertEqual(self.counts(), [1, 4, 2])
            self.assertEqual({e.key for e in self.log.entries(1)}, {"730:Case", "Old", "New"})
            self.assertEqual(self.log.last_read(1), NOW + 1)
            cache_store.close_all()


class DeskTest(Folder):
    def loaded(self, **options):
        desk, client, s = make_desk(self.dir, **options)
        desk.load()
        desk.join()
        return desk, client, s

    def test_off_by_default(self):
        desk, _client, _s = self.loaded()
        self.assertEqual(desk.logbook.entries(desk.client.steamid), [])

    def test_every_reading_is_noted(self):
        desk, client, _s = self.loaded(inventory_log_keep="all")
        me = desk.client.steamid
        first = desk.logbook.entries(me)
        self.assertEqual({e.key for e in first}, {i.market_key for i in desk.items})
        self.assertEqual(sum(e.points[-1].count for e in first), sum(i.count for i in desk.items))
        self.assertEqual(desk.missing, {440})                       # Steam did not hand it out
        whole = client.inventory
        client.inventory = lambda app=753, *a, **kw: [] if app == 730 else whole(app, *a, **kw)
        desk.load()
        desk.join()
        gone = [e for e in desk.logbook.entries(me) if not e.points[-1].count]
        self.assertTrue(gone)
        self.assertTrue(all(e.key.startswith("730:") for e in gone))

    def test_prices_are_noted(self):
        desk, client, _s = self.loaded(inventory_log_keep="30")
        client.price = lambda *_a: mk.Price(70, 70, 1, time.time())
        desk.load_prices(desk.items)
        desk.join()
        item = next(i for i in desk.items if i.marketable)
        self.assertEqual(desk.logbook.entry(desk.client.steamid, item.market_key).points[-1].price, 70)

    def test_failing_prices_do_not_lose_the_count(self):
        desk, client, _s = make_desk(self.dir, inventory_log_keep="all")

        def price(*_a):
            raise mk.MarketError("offline")
        client.price = price
        desk.load(prices=True)
        desk.join()
        self.assertTrue(desk.problem)
        self.assertTrue(desk.logbook.entries(desk.client.steamid))

    def test_the_kept_list_is_no_reading(self):
        self.loaded()
        desk, _client, _s = make_desk(self.dir, inventory_log_keep="all")
        self.assertTrue(desk.items)
        self.assertEqual(desk.note_log(), 0)

    def test_a_full_disk_does_not_hide_the_inventory(self):
        with mock.patch.object(il.cache_store, "write_rows", side_effect=OSError("full")):
            desk, _client, _s = self.loaded(inventory_log_keep="all")
        self.assertTrue(desk.items)
        self.assertFalse(desk.problem)


if __name__ == "__main__":
    unittest.main()
