"""v3.7.7: the Free Packages cache holds every kind; the filter only picks what is shown."""

import unittest

from steam_idle import freepackages as fp


def _item(appid: int, name: str) -> fp.FreeItem:
    return fp.FreeItem(appid=appid, subid=None, name=name, source="store")


class FreeAllKindsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.flt = fp.FreeSearchFilter(include_games=True, include_demos=False, include_dlc=True,
                                       include_software=False, include_soundtracks=False,
                                       include_mods=False, only_achievements=False, sort_by="")
        self.calls: list[str] = []

    def fake_stream(self, sub, cache, *, on_page=None, stop_event=None, **_kw):
        flag = next(name for name, _cat in fp.FREE_KIND_FLAGS if getattr(sub, name))
        self.calls.append(flag)
        base = {"include_games": 100, "include_dlc": 200, "include_demos": 300}.get(flag, 900)
        entry = fp.CachedSearch(total=2, complete=True, deterministic=True,
                                items=[_item(base + 1, f"{flag} a"), _item(base + 2, f"{flag} b")])
        cache.searches[fp.filter_cache_key(sub)] = entry
        if on_page:
            on_page(2, 2, list(entry.items), list(entry.items), True)
        return entry

    def test_every_kind_is_scanned_shown_kinds_first(self) -> None:
        cache = fp.FreePackageCache()
        cache.searches["c1=21,998|c2=|q=|s=Released_DESC"] = fp.CachedSearch(items=[_item(1, "old")])
        pages: list[list[int]] = []
        view = fp.stream_all_kinds(self.flt, cache, stream_fn=self.fake_stream,
                                   on_page=lambda _l, _t, _n, items, _c: pages.append([i.appid for i in items]))
        self.assertEqual(self.calls[:2], ["include_games", "include_dlc"])
        self.assertEqual(sorted(self.calls), sorted(n for n, _c in fp.FREE_KIND_FLAGS))
        self.assertEqual(sorted(i.appid for i in view.items), [101, 102, 201, 202])   # no demos shown
        self.assertTrue(view.complete)
        self.assertNotIn("c1=21,998|c2=|q=|s=Released_DESC", cache.searches)   # mixed kinds dropped
        self.assertTrue(all(301 not in p for p in pages))

    def test_waits_of_the_hidden_demo_scan_report_the_shown_list(self) -> None:
        """v3.8.8: "Rate limit at 35,425 / 35,425" with demos off – those were the demos."""
        waits: list[tuple[str, int, int]] = []

        def stream(sub, cache, *, on_page=None, stop_event=None, on_wait=None, **_kw):
            entry = self.fake_stream(sub, cache, on_page=on_page, stop_event=stop_event)
            if on_wait is not None:
                on_wait("rate_limit", 15.0, 1, 35425, 35425)
            return entry

        fp.stream_all_kinds(self.flt, fp.FreePackageCache(), stream_fn=stream,
                            on_wait=lambda kind, _r, _a, loaded, total: waits.append((kind, loaded, total)))
        self.assertEqual(waits[:2], [("rate_limit", 35425, 35425)] * 2)   # shown kinds: their own scan
        self.assertTrue(all(w == ("rate_limit", 4, 4) for w in waits[2:]))  # hidden: the shown list
        self.assertEqual(len(waits), len(fp.FREE_KIND_FLAGS))

    def test_switching_demos_on_shows_them_without_a_scan(self) -> None:
        cache = fp.FreePackageCache()
        fp.stream_all_kinds(self.flt, cache, stream_fn=self.fake_stream)
        with_demos = fp.FreeSearchFilter(**{**self.flt.__dict__, "include_demos": True})
        view = fp.cached_kinds_view(with_demos, cache)
        self.assertEqual(sorted(i.appid for i in view.items), [101, 102, 201, 202, 301, 302])
        self.assertEqual(view.total, 6)

    def test_nothing_cached_is_an_incomplete_empty_view(self) -> None:
        view = fp.cached_kinds_view(self.flt, fp.FreePackageCache())
        self.assertEqual(view.items, [])
        self.assertFalse(view.complete)

    def test_refresh_keeps_the_list_and_walks_the_store_again(self) -> None:
        cache = fp.FreePackageCache()
        fp.stream_all_kinds(self.flt, cache, stream_fn=self.fake_stream)
        before = {k: len(e.items) for k, e in cache.searches.items()}
        self.assertEqual(fp.rewalk_free_searches(cache), len(fp.FREE_KIND_FLAGS))
        self.assertEqual({k: len(e.items) for k, e in cache.searches.items()}, before)
        self.assertTrue(all(not e.complete and e.next_offset == 0 for e in cache.searches.values()))


if __name__ == "__main__":
    unittest.main()
