"""Cheap packs of the Steam store: reading, searching, walking through the numbers (no network)."""
import gzip
import io
import json
import tempfile
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from types import SimpleNamespace

from steam_idle import bundles as b, bundles_view as view, cache_store
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

FIX = json.loads((Path(__file__).parent / "fixtures" / "shared" / "bundles.json").read_text(encoding="utf-8"))


class Answer(io.BytesIO):
    headers: dict = {}


class FakeStore:
    """Answers like Steam: bundles by number, packages page by page."""

    def __init__(self, bundles=(), packages=()):
        self.items = {("bundleid", i): self.item(2, i) for i in bundles}
        self.packages = [self.item(1, i) for i in packages]
        self.asked, self.fail = [], []

    @staticmethod
    def item(kind, number, price=100, games=2):
        return {"item_type": kind, "id": number, "success": 1, "name": f"Pack {number}", "included_appids": [number, number + 1],
                "best_purchase_option": {"final_price_in_cents": str(price), "included_game_count": games}}

    def __call__(self, req, timeout=0):
        url = urllib.parse.urlsplit(req.full_url)
        q = json.loads(urllib.parse.parse_qs(url.query)["input_json"][0])
        if self.fail:
            raise self.fail.pop(0)
        if "IStoreQueryService" in url.path:
            start = q["query"]["start"]
            self.asked.append(("page", start))
            data = {"metadata": {"total_matching_records": len(self.packages)}, "store_items": self.packages[start:start + b.PAGE]}
        else:
            ids = [i["bundleid"] for i in q["ids"]]
            self.asked.append((ids[0], len(ids)))
            data = {"store_items": [self.items.get(("bundleid", i), {"item_type": 2, "id": i, "success": 15}) for i in ids]}
        return Answer(gzip.compress(json.dumps({"response": data}).encode()))


def refused(code):
    return urllib.error.HTTPError("https://api.example/?input_json=secret", code, "no", {}, None)


class Rules(unittest.TestCase):
    def setUp(self):
        self.packs = {p.key: p for p in map(b.parse_item, FIX["items"]) if p}

    def test_reads_steams_answers(self):
        self.assertEqual({k: b._to_row(p) for k, p in self.packs.items()}, FIX["packs"])
        for broken in (None, [], {}, {"success": 1}, {"success": 1, "item_type": 2, "best_purchase_option": []}):
            self.assertIsNone(b.parse_item(broken))

    def test_shared_searches(self):
        for case in FIX["searches"]:
            hits = b.search(self.packs, b.Query.from_dict(case["query"]), case["owned"], FIX["now"])
            self.assertEqual([h.pack.key for h in hits], case["keys"], case["query"])

    def test_price_of_a_new_game(self):
        def per_new(key, owned):
            return next(h for h in b.search(self.packs, b.Query(owned="any", min_games=None), owned, 0) if h.pack.key == key).per_new
        self.assertEqual(per_new("sub:66335", [10, 11]), 24.5)      # a package costs the same whatever one has
        self.assertEqual(per_new("bundle:232", [20]), 250)          # as does a bundle that is only sold whole
        self.assertEqual(per_new("bundle:300", [30, 31]), 100)      # other bundles get cheaper
        self.assertIsNone(per_new("bundle:300", [30, 31, 32, 33]))

    def test_presets_and_options(self):
        self.assertEqual({k: b.preset_query(k).to_dict() for k in b.PRESETS}, FIX["presets"])
        odd = SimpleNamespace(bundles_cache_hours="x", bundles_full_days=9999, bundles_pause_ms=1, bundles_limit=-4,
                              bundles_double="?", bundles_query=[1])
        self.assertEqual(b.options_from(odd), {
            "bundles_cache_hours": 24, "bundles_full_days": 365, "bundles_pause_ms": 250, "bundles_limit": 0,
            "bundles_auto": True, "bundles_double": "store", "bundles_query": b.Query().to_dict()})
        fresh, default = Settings(), b.options_from(SimpleNamespace())
        self.assertEqual({k: getattr(fresh, k) or v for k, v in default.items()}, default)

    def test_contents(self):
        def opener(_req, timeout=0):
            return Answer(json.dumps({"response": {"store_items": [
                {"appid": 11, "name": "extra", "type": 4}, {"appid": 12, "name": "Zoo", "type": 0},
                {"appid": 10, "name": "abc", "type": 0}]}}).encode())
        rows = b.contents(self.packs["sub:66335"], opener)
        self.assertEqual(rows, [(10, "abc", True), (12, "Zoo", True), (11, "extra", False)])
        self.assertTrue(view.content_text(Translator("en"), rows, [10]).startswith("✔  abc\n    Zoo"))

    def test_every_cell_has_a_text(self):
        for lang in TEXTS:
            for hit in b.search(self.packs, b.Query(adult=True, min_games=None), (), FIX["now"]):
                for c in b.COLUMNS:
                    self.assertIsInstance(view.cell(Translator(lang), hit, c, str), str)
        self.assertEqual(set(view.HEADS) & set(b.COLUMNS), set(b.COLUMNS))
        self.assertEqual(set(b.COLUMNS) - {"kind"}, set(b.SORTS))


class Walk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.path = Path(tmp.name) / b.CACHE_FILE
        self.waits = []

    def go(self, shelf, store, now=1000.0, **kw):
        return b.refresh(self.path, shelf, Settings(), opener=store, pause=self.waits.append, clock=lambda: now, **kw)

    def test_first_walk_finds_everything_and_stops_after_the_newest(self):
        store, shelf, steps = FakeStore([5, 232, 1900], [469, 470]), b.Shelf(), []
        self.assertEqual(self.go(shelf, store, on_progress=lambda *a: steps.append(a)), "")
        self.assertEqual(set(shelf.packs), {"bundle:5", "bundle:232", "bundle:1900", "sub:469", "sub:470"})
        self.assertEqual((shelf.walk, shelf.fetched, shelf.full), ("", 1000.0, 1000.0))
        numbers = [a for a in store.asked if a[0] != "page"]
        self.assertEqual(numbers, [(1 + 200 * i, 200) for i in range(10 + b.EMPTY_STOP)])
        self.assertTrue(all(done <= total for done, total, _n in steps))
        self.assertEqual(set(self.waits), {0.5})
        again = b.load(self.path)
        self.assertEqual((again.packs, again.fetched, again.full), (shelf.packs, 1000.0, 1000.0))

    def test_next_day_only_known_and_new_ones(self):
        store, shelf = FakeStore([5, 1900], [469]), b.Shelf()
        self.go(shelf, store)
        store.asked.clear()
        del store.items[("bundleid", 5)]
        store.items[("bundleid", 1950)] = store.item(2, 1950)
        store.packages = [store.item(1, 471)]
        self.go(shelf, store, now=1000.0 + 86400)
        self.assertEqual(set(shelf.packs), {"bundle:1900", "bundle:1950", "sub:471"})
        self.assertEqual(store.asked[1:3], [(5, 2), (1901, 200)])
        self.assertEqual((shelf.full, shelf.fetched), (1000.0, 1000.0 + 86400))
        store.asked.clear()
        self.go(shelf, store, now=1000.0 + 15 * 86400)      # after two weeks all numbers again
        self.assertIn((1, 200), store.asked)

    def test_goes_on_where_it_was_stopped(self):
        store, shelf = FakeStore([5, 900, 1900]), b.Shelf()
        self.go(shelf, store, should_stop=lambda: len(store.asked) >= 4)
        self.assertEqual((shelf.walk, shelf.fetched), ("full", 0.0))
        self.assertTrue(shelf.due(24, 0.0))
        shelf = b.load(self.path)
        self.go(shelf, store)
        self.assertEqual(set(shelf.packs), {"bundle:5", "bundle:900", "bundle:1900"})
        self.assertEqual((shelf.walk, shelf.due(24, 1000.0), shelf.due(24, 1000.0 + 25 * 3600)), ("", False, True))

    def test_waits_when_steam_says_slow_down_and_gives_up_without_losing_anything(self):
        store, shelf = FakeStore([5]), b.Shelf()
        store.fail = [refused(429), refused(502)]
        self.assertEqual(self.go(shelf, store), "")
        self.assertEqual(self.waits[:2], [60.0, 10.0])
        store.fail = [refused(429) for _ in range(b.MAX_FAILURES)]
        self.assertEqual(self.go(shelf, store, force=True), "HTTP 429")
        self.assertEqual((set(shelf.packs), shelf.walk), ({"bundle:5"}, "full"))

    def test_an_emptied_cache_is_not_written_back(self):
        store, shelf = FakeStore([5]), b.Shelf()
        self.go(shelf, store, should_stop=lambda: len(store.asked) == 2 and shelf.current and b.forget())
        self.assertEqual((shelf.current, len(store.asked)), (False, 2))
        self.assertEqual(b.load(self.path).packs, {})

    def test_broken_cache(self):
        cache_store.save(self.path, {"version": 1, "t": "x", "walk": "?", "packs": {"bundle:1": [1], "x": None, "app:1": [0] * 11}})
        shelf = b.load(self.path)
        self.assertEqual((shelf.packs, shelf.fetched, shelf.walk), ({}, 0.0, ""))


if __name__ == "__main__":
    unittest.main()
