"""v3.9.2: Store search over the cached Steam catalog (engine, catalog fields, options)."""

from __future__ import annotations

import csv
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import catalog, protondb, store_search as ss  # noqa: E402
from steam_idle.catalog import CatalogApp, SteamCatalog  # noqa: E402

NOW = float(int(time.time()))   # the cache stores whole seconds
Y2019 = 1_560_000_000   # June 2019
Y2023 = 1_690_000_000   # July 2023


def _app(name: str, **kw) -> CatalogApp:
    base = dict(name=name, kind=0, details_at=NOW, dv=catalog.DETAILS_VERSION, coming_soon=False,
                platforms=catalog.PLATFORM_WINDOWS)
    base.update(kw)
    return CatalogApp(**base)


def _catalog() -> SteamCatalog:
    cat = SteamCatalog(None)
    cat.apps = {
        10: _app("Achievement Monster", achievements=5000, price=99, orig=499, discount=80, rv_pct=60,
                 rv_count=900, tags=(1, 2), released=Y2019, dev="Cheap Studio", pub="Cheap Pub"),
        20: _app("Portal 2", achievements=51, price=969, orig=969, rv_pct=98, rv_count=390000,
                 tags=(3, 4), cats=(9, 1), released=1_303_000_000, dev="Valve", pub="Valve",
                 platforms=catalog.PLATFORM_WINDOWS | catalog.PLATFORM_MAC | catalog.PLATFORM_LINUX, deck=3,
                 cards=True),
        30: _app("Tiny Puzzle", achievements=12, price=49, orig=49, rv_pct=85, rv_count=40, tags=(2,),
                 released=Y2023, cards=True),
        40: _app("Free Shooter", achievements=100, price=-1, free=True, rv_pct=70, rv_count=5000, tags=(4,),
                 deck=2),
        50: _app("Future Game", achievements=None, price=-1, coming_soon=True, tags=(1,)),
        60: _app("Giveaway Tale", achievements=20, price=0, orig=1999, discount=100, rv_pct=90, rv_count=300),
        70: _app("Old Entry", achievements=8, price=199, orig=199, dv=1, rv_pct=-1),
        80: _app("Some DLC", kind=4, achievements=3, price=149, orig=149, parent=20),
        90: CatalogApp(name="Delisted Thing", kind=catalog.KIND_NO_STORE, details_at=NOW,
                       dv=catalog.DETAILS_VERSION),
    }
    return cat


def _tags() -> ss.TagNames:
    t = ss.TagNames(None)
    t.tags = {1: "Indie", 2: "Puzzle", 3: "Co-op", 4: "Shooter", 5: "Open World"}
    return t


def _ids(cat: SteamCatalog, text: str = "", owned=None, **kw) -> list[int]:
    q = ss.Query(text=text, **kw)
    return [h.appid for h in ss.search(cat, q, owned=owned or set(), tags=_tags()).hits]


class SearchLineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cat = _catalog()

    def test_tobias_example_5000_trophies(self) -> None:
        for text in ("ach>=5000", "trophäen>=5000", "erfolge>=5.000", "achievements >= 5000"):
            self.assertEqual(_ids(self.cat, text), [10], text)

    def test_name_words_and_appid(self) -> None:
        self.assertEqual(_ids(self.cat, "portal"), [20])
        self.assertEqual(_ids(self.cat, "20"), [20])
        self.assertEqual(_ids(self.cat, '"tiny puzzle"'), [30])
        self.assertNotIn(20, _ids(self.cat, "-portal"))

    def test_price_words_in_german_and_english(self) -> None:
        self.assertEqual(sorted(_ids(self.cat, "preis<=1")), [10, 30, 60])
        self.assertEqual(sorted(_ids(self.cat, "price:0..1,50")), [10, 30, 60, 80])
        self.assertEqual(_ids(self.cat, "preis:gratis"), [60])
        self.assertEqual(_ids(self.cat, "rabatt>=100"), [60])

    def test_reviews_votes_year_date(self) -> None:
        self.assertEqual(_ids(self.cat, "bewertung>=95 stimmen>=100000"), [20])
        self.assertEqual(_ids(self.cat, "jahr:2023"), [30])
        self.assertEqual(_ids(self.cat, "released>=2019-01-01 released<2020"), [10])
        self.assertEqual(_ids(self.cat, "erschienen:2019"), [10])

    def test_type_tag_cat_dev_os_deck(self) -> None:
        self.assertEqual(_ids(self.cat, "typ:dlc"), [80])
        self.assertEqual(sorted(_ids(self.cat, "tag:puzzle")), [10, 30])
        self.assertEqual(sorted(_ids(self.cat, "tag:#4")), [20, 40])
        self.assertNotIn(40, _ids(self.cat, "-tag:Shooter"))
        self.assertEqual(_ids(self.cat, "cat:koop"), [20])
        self.assertEqual(_ids(self.cat, "entwickler:valve"), [20])
        self.assertEqual(_ids(self.cat, "os:linux"), [20])
        self.assertEqual(_ids(self.cat, "deck:verified"), [20])
        self.assertEqual(sorted(_ids(self.cat, "deck:playable")), [20, 40])

    def test_switches(self) -> None:
        self.assertEqual(_ids(self.cat, "f2p:ja"), [40])
        self.assertEqual(_ids(self.cat, "demnächst:ja"), [50])
        self.assertEqual(sorted(_ids(self.cat, "karten:ja")), [20, 30])
        self.assertEqual(_ids(self.cat, "besitz:ja", owned={30}), [30])
        self.assertNotIn(30, _ids(self.cat, "owned:no", owned={30}))

    def test_unknown_words_are_reported(self) -> None:
        res = ss.search(self.cat, ss.Query(text="foo:bar typ:raumschiff portal"), tags=_tags())
        self.assertEqual(res.warnings, ["foo:bar", "typ:raumschiff"])
        self.assertEqual([h.appid for h in res.hits], [20])

    def test_parse_text_returns_name_words(self) -> None:
        preds, words, bad = ss.parse_text('ach>=10 "open world" half', _tags())
        self.assertEqual(len(preds), 1)
        self.assertEqual(words, ["open world", "half"])
        self.assertEqual(bad, [])


class FormTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cat = _catalog()

    def test_numbers(self) -> None:
        self.assertEqual(_ids(self.cat, ach_min=1000), [10])
        self.assertEqual(sorted(_ids(self.cat, price_min=0.01, price_max=1.0)), [10, 30])
        self.assertEqual(_ids(self.cat, discount_min=90), [60])
        self.assertEqual(sorted(_ids(self.cat, ppa_max=0.05)), [10, 30, 60])
        self.assertEqual(sorted(_ids(self.cat, year_from=2019, year_to=2019)), [10])

    def test_kinds_platforms_tags(self) -> None:
        self.assertEqual(_ids(self.cat, kinds=["dlc"]), [80])
        self.assertEqual(_ids(self.cat, kinds=["no_store"]), [90])
        self.assertEqual(_ids(self.cat, platforms=["mac", "linux"]), [20])
        self.assertEqual(_ids(self.cat, tags_all=[1, 2]), [10])
        self.assertNotIn(10, _ids(self.cat, tags_none=[1]))
        self.assertEqual(_ids(self.cat, cats_all=[9]), [20])
        self.assertEqual(_ids(self.cat, dev="cheap"), [10])

    def test_three_way_switches(self) -> None:
        owned = {10, 20}
        q = ss.Query(owned="hide")
        ids = [h.appid for h in ss.search(self.cat, q, owned=owned).hits]
        self.assertFalse(set(ids) & owned)
        q = ss.Query(owned="only")
        self.assertEqual(sorted(h.appid for h in ss.search(self.cat, q, owned=owned).hits), [10, 20])
        self.assertEqual(_ids(self.cat, soon="only"), [50])
        self.assertNotIn(40, _ids(self.cat, f2p="hide"))

    def test_needs_details_hides_missing(self) -> None:
        self.cat.apps[99] = CatalogApp(name="Never asked")
        self.assertIn(99, _ids(self.cat))
        self.assertNotIn(99, _ids(self.cat, needs_details=True))
        self.assertNotIn(90, _ids(self.cat, needs_details=True))

    def test_missing_details_counter_and_limit(self) -> None:
        res = ss.search(self.cat, ss.Query(limit=2))
        self.assertEqual(len(res.hits), 2)
        self.assertEqual(res.total, len(self.cat.apps))
        self.assertEqual(res.searched, len(self.cat.apps))
        self.assertEqual(res.missing_details, 1)     # "Old Entry" (dv 1)

    def test_query_dict_roundtrip_and_cleaning(self) -> None:
        q = ss.Query(text="x", kinds=["game"], price_max=1.5, owned="hide", tags_all=[3], limit=7)
        self.assertEqual(ss.Query.from_dict(q.to_dict()), q)
        bad = ss.Query.from_dict({"kinds": ["game", "rocket"], "owned": "maybe", "sort": "nope",
                                  "price_max": "abc", "limit": -5, "tags_all": ["4", "x"], "deck": "sure"})
        self.assertEqual(bad.kinds, ["game"])
        self.assertEqual(bad.owned, "any")
        self.assertEqual(bad.sort, "relevance")
        self.assertIsNone(bad.price_max)
        self.assertEqual(bad.limit, 0)
        self.assertEqual(bad.tags_all, [4])
        self.assertEqual(bad.deck, "any")
        self.assertEqual(ss.Query.from_dict("junk"), ss.Query())


class PresetAndSortTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cat = _catalog()

    def _preset(self, key: str, owned=None, cheap_max=None) -> list[int]:
        q = ss.preset_query(key, cheap_max=cheap_max)
        return [h.appid for h in ss.search(self.cat, q, owned=owned or set(), tags=_tags()).hits]

    def test_every_preset_parses(self) -> None:
        for key in ss.PRESETS:
            res = ss.search(self.cat, ss.preset_query(key), tags=_tags())
            self.assertEqual(res.warnings, [], key)

    def test_cheap_games_raise_the_game_count(self) -> None:
        # games only, paid (> 0), not free to play, not coming soon, not owned, cheapest first
        self.assertEqual(self._preset("cheap_games"), [30, 10])
        self.assertEqual(self._preset("cheap_games", owned={30}), [10])
        self.assertEqual(self._preset("cheap_games", cheap_max=2.5), [30, 10, 70])
        self.assertEqual(self._preset("cheap_games", cheap_max=0.5), [30])

    def test_most_achievements_and_giveaways(self) -> None:
        self.assertEqual(self._preset("most_ach"), [10])
        self.assertEqual(self._preset("giveaways"), [60])
        self.assertEqual(self._preset("coming_soon"), [50])

    def test_preset_keeps_limit(self) -> None:
        q = ss.preset_query("most_ach", base=ss.Query(limit=33))
        self.assertEqual(q.limit, 33)

    def test_unknown_values_sort_last_both_ways(self) -> None:
        hits = ss.search(self.cat, ss.Query(kinds=["game"])).hits
        for desc in (False, True):
            order = [h.appid for h in ss.sort_hits(list(hits), "price", desc)]
            self.assertEqual(set(order[-2:]), {40, 50}, desc)   # no price shown
        asc = [h.appid for h in ss.sort_hits(list(hits), "price", False)]
        self.assertEqual(asc[:3], [60, 30, 10])
        reviews = [h.appid for h in ss.sort_hits(list(hits), "reviews", True)]
        self.assertEqual(reviews[0], 20)
        self.assertEqual(set(reviews[-2:]), {50, 70})     # no reviews yet

    def test_relevance_prefers_exact_name(self) -> None:
        self.cat.apps[21] = _app("Portal 2 Soundtrack", rv_count=10**7)
        self.assertEqual(_ids(self.cat, "portal 2")[0], 20)

    def test_ppa(self) -> None:
        hit = ss.Hit(10, self.cat.apps[10], False)
        self.assertAlmostEqual(hit.ppa, 99 / 5000)
        self.assertIsNone(ss.Hit(40, self.cat.apps[40], False).ppa)


class HelpersTest(unittest.TestCase):
    def test_formatting(self) -> None:
        self.assertEqual(ss.fmt_price(99), "0,99 €")
        self.assertEqual(ss.fmt_price(123456, comma=False), "1,234.56 €")
        self.assertEqual(ss.fmt_price(-1), "")
        self.assertEqual(ss.fmt_ppa(99 / 5000), "0,0002 €")
        self.assertEqual(ss.fmt_ppa(19, comma=False), "0.19 €")
        self.assertEqual(ss.fmt_ppa(0), "0,00 €")
        self.assertEqual(ss.fmt_date(0), "")
        self.assertEqual(ss.fmt_date(Y2023), "2023-07-22")
        self.assertEqual(ss.platforms_text(catalog.PLATFORM_WINDOWS | catalog.PLATFORM_VR), "Win VR")

    def test_export_csv(self) -> None:
        cat = _catalog()
        hits = ss.search(cat, ss.Query(text="ach>=5000")).hits
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "out.csv"
            self.assertEqual(ss.export_csv(path, hits, _tags(), tag_count=2), 1)
            raw = path.read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))
            rows = list(csv.reader(raw.decode("utf-8-sig").splitlines(), delimiter=";"))
        self.assertEqual(rows[0][:5], ["appid", "name", "type", "achievements", "price_eur"])
        row = dict(zip(rows[0], rows[1]))
        self.assertEqual(row["appid"], "10")
        self.assertEqual(row["price_eur"], "0.99")
        self.assertEqual(row["original_eur"], "4.99")
        self.assertEqual(row["tags"], "Indie, Puzzle")
        self.assertEqual(row["store_url"], "https://store.steampowered.com/app/10/")

    def test_options_from_cleans_values(self) -> None:
        raw = SimpleNamespace(store_search_query={"owned": "hide", "junk": 1},
                              store_search_presets=[{"name": " Mine ", "query": {"text": "ach>=1"}}, {"name": ""}, 5],
                              store_search_columns=["price", "bogus", "price"], store_search_limit=-3,
                              store_search_delay_ms=99999, store_search_tag_count="x", store_search_live=0,
                              store_search_mark_owned=1, store_search_double="explode",
                              store_search_cheap_max="0", store_search_tag_language="German!")
        out = ss.options_from(raw)
        self.assertEqual(out["store_search_query"]["owned"], "hide")
        self.assertNotIn("junk", out["store_search_query"])
        self.assertEqual([p["name"] for p in out["store_search_presets"]], ["Mine"])
        self.assertEqual(out["store_search_columns"], ["name", "price"])
        self.assertEqual(out["store_search_limit"], 0)
        self.assertEqual(out["store_search_delay_ms"], 5000)
        self.assertEqual(out["store_search_tag_count"], 3)
        self.assertFalse(out["store_search_live"])
        self.assertEqual(out["store_search_double"], "store")
        self.assertEqual(out["store_search_cheap_max"], 0.01)
        self.assertEqual(out["store_search_tag_language"], "")

    def test_settings_defaults_survive_load(self) -> None:
        from steam_idle import config as cfg
        s = cfg.Settings()
        out = ss.options_from(s)
        self.assertEqual(out["store_search_limit"], s.store_search_limit)
        self.assertEqual(out["store_search_cheap_max"], 1.0)
        self.assertIn("name", out["store_search_columns"])


class TagNamesTest(unittest.TestCase):
    def test_refresh_and_cache(self) -> None:
        import io
        import json

        class Resp(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def opener(req, timeout=0):
            if "GetTagList" in req.full_url:
                self.assertIn("language=german", req.full_url)
                return Resp(json.dumps({"response": {"tags": [{"tagid": 7, "name": "Rätsel"}]}}).encode())
            return Resp(json.dumps([{"categoryid": 9, "name": "Co-op"}]).encode())

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ss.TAGS_FILE
            t = ss.TagNames(path)
            self.assertTrue(t.is_due("german"))
            t.refresh("german", opener=opener, now=1000.0)
            again = ss.TagNames(path)
            self.assertEqual(again.tag_name(7), "Rätsel")
            self.assertEqual(again.tag_name(8), "#8")
            self.assertFalse(again.is_due("german", now=1000.0 + 3600))
            self.assertTrue(again.is_due("english", now=1000.0 + 3600))
            self.assertTrue(again.is_due("german", now=1000.0 + ss.TAGS_TTL_SECONDS + 1))
            self.assertEqual(again.find_tags("rät"), {7})
            self.assertEqual(again.find_cats("co-op"), {9})
            self.assertEqual(again.find_cats("Einzelspieler"), {2})

    def test_empty_tag_list_raises(self) -> None:
        import io

        class Resp(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        t = ss.TagNames(None)
        with self.assertRaises(ValueError):
            t.refresh("english", opener=lambda req, timeout=0: Resp(b'{"response": {}}'))


class CatalogFieldsTest(unittest.TestCase):
    ITEM = {
        "success": 1, "type": 0, "name": "Portal 2", "is_free": False,
        "release": {"steam_release_date": 1303171200, "is_coming_soon": False},
        "best_purchase_option": {"packageid": 7877, "final_price_in_cents": 193,
                                 "original_price_in_cents": 969, "discount_pct": 80},
        "reviews": {"summary_filtered": {"review_count": 394119, "percent_positive": 98}},
        "platforms": {"windows": True, "mac": True, "steamos_linux": True,
                      "steam_deck_compat_category": 3, "vr_support": {}},
        "tags": [{"tagid": 3859, "weight": 100}, {"tagid": 1664, "weight": 900}],
        "categories": {"supported_player_categoryids": [2, 9], "feature_categoryids": [22, 29],
                       "controller_categoryids": [28]},
        "basic_info": {"developers": [{"name": "Valve"}], "publishers": [{"name": "Valve"}, {"name": "Valve"}]},
    }

    def test_set_details_fills_search_fields(self) -> None:
        cat = SteamCatalog(None)
        cat.set_details(620, self.ITEM, NOW)
        e = cat.apps[620]
        self.assertEqual((e.price, e.orig, e.discount), (193, 969, 80))
        self.assertEqual((e.rv_pct, e.rv_count), (98, 394119))
        self.assertEqual(e.platforms, catalog.PLATFORM_WINDOWS | catalog.PLATFORM_MAC | catalog.PLATFORM_LINUX)
        self.assertEqual(e.deck, 3)
        self.assertEqual(e.tags, (1664, 3859))           # most votes first
        self.assertEqual(e.cats, (2, 9, 22, 28, 29))
        self.assertEqual((e.dev, e.pub), ("Valve", "Valve"))
        self.assertEqual(e.released, 1303171200)
        self.assertEqual(e.dv, catalog.DETAILS_VERSION)

    def test_no_reviews_and_vr(self) -> None:
        item = dict(self.ITEM, reviews={}, platforms={"windows": True, "vr_support": {"vrhmd": True}})
        cat = SteamCatalog(None)
        cat.set_details(1, item, NOW)
        self.assertEqual((cat.apps[1].rv_pct, cat.apps[1].rv_count), (-1, 0))
        self.assertTrue(cat.apps[1].platforms & catalog.PLATFORM_VR)

    def test_json_roundtrip(self) -> None:
        cat = SteamCatalog(None)
        cat.set_details(620, self.ITEM, NOW)
        cat.set_details(5, {"success": 15}, NOW)
        back = catalog._app_from_json(catalog._app_to_json(cat.apps[620]))
        self.assertEqual(back, cat.apps[620])
        # an app without a store page keeps no search fields and is never queued for the upgrade
        nostore = catalog._app_from_json(catalog._app_to_json(cat.apps[5]))
        self.assertEqual(nostore.kind, catalog.KIND_NO_STORE)
        cat.apps = {5: nostore}
        self.assertEqual(cat.needs_details(NOW), [])
        # old entries (before v3.9.2) read with the defaults
        old = catalog._app_from_json({"name": "x", "price": 100, "da": NOW, "kind": 0})
        self.assertEqual((old.dv, old.orig, old.rv_pct, old.tags), (0, -1, -1, ()))

    def test_orig_only_written_when_different(self) -> None:
        e = _app("x", price=500, orig=500)
        self.assertNotIn("orig", catalog._app_to_json(e))
        e.orig = 900
        self.assertEqual(catalog._app_to_json(e)["orig"], 900)

    def test_needs_details_upgrades_old_entries_after_new_ones(self) -> None:
        cat = SteamCatalog(None)
        cat.apps = {
            1: CatalogApp(name="never"),
            2: _app("old dv", dv=1),
            3: _app("fresh"),
            4: _app("stale", details_at=NOW - catalog.DETAILS_TTL_SECONDS - 10),
            5: CatalogApp(name="nostore", kind=catalog.KIND_NO_STORE, details_at=NOW, dv=0),
        }
        self.assertEqual(cat.needs_details(NOW), [1, 2, 4])


class StoreSearchTabTest(unittest.TestCase):
    """Smoke test: the main tab searches the catalog, applies presets and remembers the query."""

    def test_tab_searches_and_presets(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from unittest import mock

        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", catalog_cache=True,
                                       store_search_live=False), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                from steam_idle import app as app_mod
                with mock.patch.object(ss.TagNames, "refresh", lambda *a, **k: None), \
                        mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                    app = App(root)
                    try:
                        app._catalog = _catalog()
                        app._ss_tags = _tags()

                        def pump(cond) -> None:
                            end = time.monotonic() + 5
                            while time.monotonic() < end and not cond():
                                root.update()
                                time.sleep(0.02)

                        app.tabs.select(app.store_search_tab)
                        pump(lambda: bool(app._ss_all_hits))
                        self.assertEqual(len(app._ss_all_hits), len(app._catalog.apps))

                        app._ss_text.set("trophäen>=5000")
                        app._ss_run()
                        pump(lambda: [h.appid for h in app._ss_hits] == [10])
                        self.assertEqual([h.appid for h in app._ss_hits], [10])
                        self.assertEqual(len(app._ss_vtable._items), 1)
                        row = str(app._ss_format(0, app._ss_hits[0]))
                        self.assertIn("Achievement Monster", row)
                        self.assertIn(app.t("ss_row_kind_game"), row)
                        self.assertEqual(app.settings.store_search_query["text"], "trophäen>=5000")

                        # "cheap games for the game count", cheapest first
                        app._ss_preset_var.set(app.t("ss_preset_cheap_games"))
                        app._ss_apply_preset()
                        pump(lambda: [h.appid for h in app._ss_hits] == [30, 10])
                        self.assertEqual([h.appid for h in app._ss_hits], [30, 10])
                        self.assertIn("price<=1", app._ss_text.get())

                        # ProtonDB for the hits: the button loads, the search runs again with the ratings
                        app._ss_text.set("proton:gold trophäen>=5000")
                        app._ss_run()
                        pump(lambda: not app._ss_hits)
                        self.assertIn(app.t("ss_facts_open", n="1"), app._ss_status.get())
                        with mock.patch.object(protondb, "fetch",
                                               lambda *a, **k: protondb.Rating("platinum", 3, time.time())):
                            app._ss_load_facts()
                            pump(lambda: [h.appid for h in app._ss_hits] == [10])
                        self.assertEqual([h.appid for h in app._ss_hits], [10])
                        self.assertIn("Platinum", str(app._ss_format(0, app._ss_hits[0])))

                        app._ss_adv_open.set(True)
                        app._ss_toggle_advanced()
                        root.update()
                        self.assertTrue(app._ss_adv.winfo_ismapped() or app._ss_adv.grid_info())
                    finally:
                        app._dlog.remove_listener(app._on_dlog_entry)
                        root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
