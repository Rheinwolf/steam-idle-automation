"""Every package of Steam in the cache: walking through the numbers, the stream, the pack search (no network)."""
import gzip
import json
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import bundles as b, cache_manager as cm, cache_store, steam_packages as sp
from steam_idle.config import Settings
from steam_idle.steam_stream import Changes, StreamError
from tests.test_bundles import Answer, refused


class Steam:
    """The Store and the product database in one."""

    def __init__(self, bundles=(), subs=(), hidden=(), top=700):
        self.bundles = {i: self.item(2, i) for i in bundles}
        self.subs = {i: self.item(1, i) for i in subs}
        self.hidden = {i: {"packageid": i, "billingtype": 10, "licensetype": 1, "status": 2, "appids": {"0": i * 10}} for i in hidden}
        self.top, self.asked, self.fail, self.changed, self.lost = top, [], [], [], False
        self.number, self.opened, self.on_ask = 500, 0, lambda: None

    @staticmethod
    def item(kind, number, price=100, games=2, **more):
        return {"item_type": kind, "id": number, "success": 1, "name": f"Pack {number}", "included_appids": [number, number + 1],
                "best_purchase_option": {"final_price_in_cents": str(price), "included_game_count": games}, **more}

    def __call__(self, req, timeout=0):
        url = urllib.parse.urlsplit(req.full_url)
        q = json.loads(urllib.parse.parse_qs(url.query)["input_json"][0])
        self.on_ask()
        if self.fail:
            raise self.fail.pop(0)
        if "IStoreQueryService" in url.path:
            listed = list(self.subs.values())[:2]
            start = q["query"]["start"]
            self.asked.append(("listed", start, 0))
            data = {"metadata": {"total_matching_records": len(listed)}, "store_items": listed[start:start + b.PAGE]}
        else:
            name = next(iter(q["ids"][0]))
            ids, kind = [i[name] for i in q["ids"]], 2 if name == "bundleid" else 1
            have = self.bundles if kind == 2 else self.subs
            self.asked.append((name, ids[0], len(ids)))
            data = {"store_items": [have.get(i, {"item_type": kind, "id": i, "success": 15}) for i in ids]}
        return Answer(gzip.compress(json.dumps({"response": data}).encode()))

    # -- the stream
    def open(self):
        if self.opened < 0:
            raise StreamError("no server")
        self.opened += 1
        self.line = SimpleNamespace(close=lambda: None)
        return self

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        pass

    def changes(self, since):
        return Changes(self.number, [self.top] if since <= 1 or not self.changed else self.changed, [], self.lost and since > 1)

    def packages(self, ids, keep_on=lambda: True):
        ids = list(ids)
        for i in range(0, len(ids), 250):
            part = ids[i:i + 250]
            self.asked.append(("db", part[0], len(part)))
            yield [self.hidden[n] for n in part if n in self.hidden], len([n for n in part if n <= self.top])


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.folder = Path(tmp.name)
        self.path = self.folder / sp.CACHE_FILE
        self.now, self.saved = 10_000.0, []
        self.settings = Settings()
        self.settings.pkgs_on, self.settings.free_live = True, False

    def make(self, steam):
        self.steam = steam
        cat = sp.PackageCatalog(lambda: self.path, self.settings, opener=steam, open_stream=steam.open,
                                clock=lambda: self.now, pause=lambda _s: None, save=lambda: self.saved.append(1))
        self.addCleanup(cat.close)
        return cat

    def run_now(self, cat, walk=None):
        self.assertTrue(cat._begin(walk))
        cat._thread.join(120)       # a walk is about 50 synced writes: seconds here, over 20 s on a build machine with a slow disk
        self.assertFalse(cat.running)
        return cat.status

    def rows(self, part):
        return {k: json.loads(v) for k, v in cache_store.iter_map(self.path, part)}


class Walk(Base):
    def test_first_walk_writes_down_everything(self):
        cat = self.make(Steam([5, 232], [469, 470, 690], [3, 469, 600]))
        st = self.run_now(cat, sp.FULL)
        self.assertEqual((st.state, st.error, st.bundles, st.subs, st.hidden, st.exist), (sp.IDLE, "", 2, 3, 2, 700))
        self.assertEqual(set(self.rows(sp.SHOP)), {"bundle:5", "bundle:232", "sub:469", "sub:470", "sub:690"})
        self.assertEqual(self.rows(sp.HIDDEN), {"sub:3": ["", [30], 10, 1, 2], "sub:600": ["", [6000], 10, 1, 2]})
        head = cache_store.load_head(self.path)
        self.assertEqual((head["walk"], head["full"], head["t"], head["blocks"]), ("", 10_000.0, 10_000.0, [250, 250, 200]))

    def test_scopes(self):
        for scope, kinds in ((sp.STORE, {"listed", "bundleid"}), (sp.ALL, {"listed", "bundleid", "packageid"}),
                             (sp.HIDDEN, {"listed", "bundleid", "packageid", "db"})):
            cache_store.delete(self.path)
            self.settings.pkgs_scope = scope
            cat = self.make(Steam([5], [469], [3]))
            self.run_now(cat, sp.FULL)
            self.assertEqual({a[0] for a in self.steam.asked}, kinds, scope)

    def test_stops_and_goes_on_at_the_same_place(self):
        steam = Steam([5], [469, 690], [3])
        cat = self.make(steam)

        def halt():
            if steam.asked and steam.asked[-1][:2] == ("packageid", 1):
                cat.halt()
        steam.on_ask = halt
        self.run_now(cat, sp.FULL)
        head = cache_store.load_head(self.path)
        self.assertEqual((head["walk"], head["phase"], head["pos"]), (sp.FULL, "shop", 400))
        steam.on_ask, steam.asked = lambda: None, []
        again = self.make(steam)                    # the program was started anew
        self.now += 100
        st = self.run_now(again)
        self.assertEqual(steam.asked[0], ("packageid", 401, 200))
        self.assertEqual((st.subs, st.hidden, st.full), (2, 1, self.now))

    def test_short_walk_asks_for_the_known_ones_and_the_newest(self):
        steam = Steam([5, 232], [3, 469, 690])
        cat = self.make(steam)
        self.run_now(cat, sp.FULL)
        self.settings.pkgs_recent = 200
        steam.asked, steam.subs[3] = [], steam.item(1, 3, price=50)
        self.run_now(cat, "")
        self.assertEqual([a for a in steam.asked if a[0] == "packageid"][:2], [("packageid", 3, 1), ("packageid", 401, 200)])
        self.assertEqual(self.rows(sp.SHOP)["sub:3"][1], 50)
        self.assertEqual(cache_store.load_head(self.path)["full"], 10_000.0)

    def test_what_leaves_the_store_is_not_lost(self):
        steam = Steam([5], [469])
        cat = self.make(steam)
        self.run_now(cat, sp.FULL)
        del steam.subs[469], steam.bundles[5]
        st = self.run_now(cat, sp.FULL)
        self.assertEqual((st.bundles, st.subs, st.hidden), (0, 0, 2))
        self.assertEqual(self.rows(sp.HIDDEN)["sub:469"][:2], ["Pack 469", [469, 470]])
        steam.subs[469] = steam.item(1, 469)
        st = self.run_now(cat, sp.FULL)
        self.assertEqual((st.subs, st.hidden, "sub:469" in self.rows(sp.HIDDEN)), (1, 1, False))

    def test_trouble_is_waited_out(self):
        steam = Steam([5], [469])
        steam.fail = [refused(429), refused(500)]
        cat = self.make(steam)
        self.assertEqual(self.run_now(cat, sp.FULL).error, "")
        steam.fail = [refused(429)] * 20
        st = self.run_now(cat, sp.FULL)
        self.assertEqual((st.state, st.error), (sp.WAITING, "HTTP 429"))
        self.assertGreater(st.until, self.now)

    def test_without_the_stream_the_store_part_still_works(self):
        steam = Steam([5], [469])
        steam.opened = -1
        self.settings.pkgs_scope = sp.ALL
        self.assertEqual(self.run_now(self.make(steam), sp.FULL).subs, 1)

    def test_emptied_while_it_runs(self):
        steam = Steam([5], [469], [3])
        cat = self.make(steam)

        def wipe():
            if len(steam.asked) == 5:
                cat.forget()
                cache_store.delete(self.path)
        steam.on_ask = wipe
        self.run_now(cat, sp.FULL)
        self.assertFalse(cache_store.exists(self.path))


class Clock(Base):
    def test_what_is_due(self):
        cat, opts = self.make(Steam()), sp.options_from(self.settings)

        def due(head, **s):
            cat._head = head
            for k, v in s.items():
                setattr(self.settings, k, v)
            return cat._next_walk(sp.options_from(self.settings), 100 * 86400.0)
        fresh = {"full": 99 * 86400.0, "t": 99.9 * 86400, "scope": sp.HIDDEN}
        self.assertEqual(opts["pkgs_scope"], sp.HIDDEN)
        self.assertEqual(due({}), sp.FULL)
        self.assertEqual(due(fresh), "")
        self.assertEqual(due({**fresh, "gap": True}), sp.QUICK)
        self.assertEqual(due({**fresh, "t": 98 * 86400.0}), sp.QUICK)
        self.assertEqual(due({**fresh, "full": 60 * 86400.0}), sp.FULL)
        self.assertEqual(due({**fresh, "walk": sp.QUICK}), sp.QUICK)
        self.assertEqual(due({**fresh, "scope": sp.STORE}), sp.FULL)
        self.assertEqual(due({**fresh, "t": 98 * 86400.0}, cache_refresh={sp.DOC: {"unit": cm.UNIT_NEVER, "every": 1}}), "")
        self.assertEqual(due({**fresh, "t": 98 * 86400.0}, cache_refresh={sp.DOC: {"unit": "days", "every": 9}}), "")

    def test_tick_starts_by_itself_and_respects_the_switches(self):
        cat = self.make(Steam([5], [469]))
        cat.tick()
        self.assertFalse(cat.running)               # not right after the start of the program
        self.now += 100
        for key, value in (("pkgs_on", False), ("pkgs_paused", True)):
            setattr(self.settings, key, value)
            cat.tick()
            self.assertIsNone(cat._thread)
            setattr(self.settings, key, not value)
        cat.held = True
        cat.tick()
        self.assertIsNone(cat._thread)
        cat.held = False
        cat.tick()
        cat._thread.join(20)
        self.assertEqual(cat.status.full, self.now)

    def test_pause_and_start(self):
        cat = self.make(Steam([5], [469]))
        cat.pause()
        self.assertEqual((cat.status.state, self.settings.pkgs_paused, len(self.saved)), (sp.PAUSED, True, 1))
        self.settings.pkgs_on = False
        self.assertTrue(cat.start())
        cat._thread.join(20)
        self.assertEqual((self.settings.pkgs_on, self.settings.pkgs_paused), (True, False))

    def test_options(self):
        odd = SimpleNamespace(pkgs_scope="?", pkgs_full_days="x", pkgs_recent=-5, pkgs_pause_ms=1, pkgs_minutes=99999)
        self.assertEqual(sp.options_from(odd), {
            "pkgs_scope": sp.HIDDEN, "pkgs_full_days": 30, "pkgs_recent": 0, "pkgs_pause_ms": 250, "pkgs_minutes": 1440,
            "pkgs_on": False, "pkgs_paused": False, "pkgs_stream": True, "pkgs_single": False})
        fresh, default = Settings(), sp.options_from(SimpleNamespace())
        self.assertEqual({k: getattr(fresh, k) for k in default}, default)


class Stream(Base):
    def test_changed_packages_are_asked_for_at_once(self):
        steam = Steam([5], [469], [3])
        cat = self.make(steam)
        self.run_now(cat, sp.FULL)
        steam.subs[701], steam.asked = steam.item(1, 701), []
        steam.hidden[3]["appids"] = {"0": 77}
        cat.take({3, 701}, {3: steam.hidden[3]})
        self.assertEqual(cache_store.load_head(self.path)["due"], [3, 701])     # survives the end of the program
        self.now += 10
        cat.tick()
        cat._thread.join(20)
        self.assertEqual(steam.asked, [("packageid", 3, 2)])
        self.assertEqual((cat.status.live, cat.status.waiting, cat.status.subs), (2, 0, 2))
        self.assertEqual(self.rows(sp.HIDDEN)["sub:3"][1], [77])
        self.assertEqual(cache_store.load_head(self.path)["due"], [])

    def test_goes_first_while_a_walk_runs(self):
        steam = Steam([5], [469, 650])
        cat = self.make(steam)

        def name():
            if steam.asked and steam.asked[-1][0] == "bundleid" and not cat.status.live:
                cat._due[650] = None
        steam.on_ask = name
        self.run_now(cat, sp.FULL)
        subs = [a for a in steam.asked if a[0] == "packageid"]
        self.assertEqual(subs[0], ("packageid", 650, 1))

    def test_own_look_when_free_packages_does_not_listen(self):
        steam = Steam([5], [469])
        cat = self.make(steam)
        self.run_now(cat, sp.FULL)
        steam.changed, self.now = [469], self.now + 1000
        cat._own_look_due = lambda opts, now: now >= cat._look_at
        self.run_now(cat)
        self.assertEqual((cat.status.live, cache_store.load_head(self.path)["number"]), (1, 500))

    def test_a_long_break_asks_for_a_short_walk(self):
        cat = self.make(Steam([5], [469]))
        self.run_now(cat, sp.FULL)
        cat.take(set(), {}, lost=True)
        self.assertEqual(cat._next_walk(cat.options(), self.now), sp.QUICK)

    def test_switched_off_nothing_is_collected(self):
        cat = self.make(Steam())
        self.settings.pkgs_stream = False
        cat.take({1}, {})
        self.assertEqual(cat._due, {})


class PackSearch(Base):
    def test_uses_the_catalog(self):
        old = b.Shelf({"sub:9": b.Pack(b.SUB, 9, "Old", 5, 5, 0, 3)}, fetched=1.0)
        b.save(self.folder / b.CACHE_FILE, old)
        self.assertFalse(sp.shelf(self.folder, self.settings).kept)     # nothing there yet: the own list
        steam = Steam([5], [469, 470])
        steam.subs[470]["best_purchase_option"]["included_game_count"] = 1
        steam.subs[471] = steam.item(1, 471, price=0, is_free=True)
        steam.subs[472] = {"item_type": 1, "id": 472, "success": 1, "name": "No offer"}
        self.run_now(self.make(steam), sp.FULL)
        shelf = sp.shelf(self.folder, self.settings)
        self.assertEqual((set(shelf.packs), shelf.kept, shelf.due(1)), ({"bundle:5", "sub:469"}, True, False))
        self.settings.pkgs_single = True
        self.assertIn("sub:470", sp.shelf(self.folder, self.settings).packs)
        self.settings.pkgs_on = False
        self.assertEqual(set(sp.shelf(self.folder, self.settings).packs), {"sub:9"})
        self.assertEqual((self.rows(sp.SHOP)["sub:471"][1], self.rows(sp.SHOP)["sub:472"][1]), (0, -1))

    def test_a_new_state_is_noticed(self):
        steam = Steam([5], [469])
        cat = self.make(steam)
        self.run_now(cat, sp.FULL)
        shelf = sp.shelf(self.folder, self.settings)
        self.assertTrue(shelf.current)
        cat.take({469}, {})
        self.run_now(cat)
        self.assertFalse(shelf.current)

    def test_told_once_more_when_the_first_walk_is_complete(self):
        b.save(self.folder / b.CACHE_FILE, b.Shelf({"sub:9": b.Pack(b.SUB, 9, "Old", 5, 5, 0, 3)}, fetched=1.0))
        seen, forget = [], b.forget

        def look():                                 # the pack search reads as fast as it can
            forget()
            seen.append(set(sp.shelf(self.folder, self.settings).packs))
        with mock.patch.object(b, "forget", look):
            self.run_now(self.make(Steam([5], [469])), sp.FULL)
        self.assertIn("sub:9", seen[0])             # what the old list has stays until then
        self.assertEqual(seen[-1], {"bundle:5", "sub:469"})


class Rows(Base):
    def test_single_entries_without_reading_the_document(self):
        cache_store.save(self.path, {"a": {"1": 1}, "x": 1})
        cache_store.write_rows(self.path, {"a": {"2": 2}, "b": {"3": 3}}, {"a": ["9"]}, {"x": 2})
        self.assertEqual(cache_store.load(self.path), {"a": {"1": 1, "2": 2}, "b": {"3": 3}, "x": 2})
        cache_store.write_rows(self.path, {}, {"a": ["1"]})
        self.assertEqual((list(cache_store.iter_keys(self.path, "a")), cache_store.count_rows(self.path, "a"),
                          cache_store.load_head(self.path)), (["2"], 1, {"x": 2}))


if __name__ == "__main__":
    unittest.main()
