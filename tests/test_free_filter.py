"""v3.9.4: fine filter for Free Packages, playtests as a kind of their own, pause while you play."""

import io
import json
import os
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace

from steam_idle import catalog, config as cfg
from steam_idle import free_filter as ff
from steam_idle import freepackages as fp
from steam_idle.catalog import CatalogApp, SteamCatalog


class Resp(io.BytesIO):
    def __init__(self, body, url: str = "") -> None:
        super().__init__(body if isinstance(body, bytes) else str(body).encode("utf-8"))
        self._url = url

    def geturl(self) -> str:
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return None


def _facts(**kw) -> ff.Facts:
    base = {"rating": 95, "reviews": 500, "tags": frozenset({19, 1667}), "languages": frozenset({0, 1}),
            "audio": frozenset({0})}
    return ff.Facts(**{**base, **kw})


def _code(facts, base=None, **opts):
    got = ff.refine_reason(facts, ff.RefineOptions(**opts), base)
    return got and got[0]


class OptionsTest(unittest.TestCase):
    def test_defaults_do_nothing(self) -> None:
        opts = ff.RefineOptions.from_settings(cfg.Settings())
        self.assertFalse(opts.active)
        self.assertIsNone(ff.refine_reason(_facts(rating=-1, tags=frozenset()), opts))
        self.assertTrue(cfg.Settings().free_pause_when_playing)
        self.assertFalse(cfg.Settings().free_include_playtests)

    def test_wrong_values_are_repaired(self) -> None:
        o = ff.options_from(SimpleNamespace(
            free_min_rating="150", free_min_reviews="abc", free_tags_include=["19", 19, "x", -4],
            free_tags_mode="ALL", free_languages=[1, 999, "0"], free_languages_mode=None,
            free_pause_resume_minutes=-3))
        self.assertEqual((o["free_min_rating"], o["free_min_reviews"], o["free_pause_resume_minutes"]), (100, 0, 0))
        self.assertEqual((o["free_tags_include"], o["free_tags_mode"]), ([19], "all"))
        self.assertEqual((o["free_languages"], o["free_languages_mode"]), ([0, 1], "any"))

    def test_settings_survive_save_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            cfg.save_settings(cfg.Settings(free_min_rating=80, free_tags_exclude=[21], free_languages=[1],
                                           free_include_playtests=True, free_pause_when_playing=False), path)
            s = cfg.load_settings(path)
        self.assertEqual((s.free_min_rating, s.free_tags_exclude, s.free_languages), (80, [21], [1]))
        self.assertTrue(s.free_include_playtests)
        self.assertFalse(s.free_pause_when_playing)


class ReasonTest(unittest.TestCase):
    def test_rating_and_reviews(self) -> None:
        self.assertIsNone(_code(_facts(), min_rating=95))
        self.assertEqual(_code(_facts(), min_rating=96), ff.REASON_RATING)
        self.assertEqual(_code(_facts(), min_reviews=501), ff.REASON_REVIEWS)

    def test_unrated_and_base_game(self) -> None:
        unrated = _facts(rating=-1, reviews=0)
        self.assertEqual(_code(unrated, min_rating=50), ff.REASON_UNRATED)
        self.assertIsNone(_code(unrated, min_rating=50, keep_unrated=True))
        self.assertIsNone(_code(unrated, _facts(rating=90), min_rating=80))
        self.assertEqual(_code(unrated, _facts(rating=70), min_rating=80, keep_unrated=True), ff.REASON_RATING)
        self.assertEqual(_code(unrated, _facts(rating=90), min_rating=80, rating_from_base=False),
                         ff.REASON_UNRATED)

    def test_tags(self) -> None:
        self.assertIsNone(_code(_facts(), tags_include=(19, 21)))
        self.assertEqual(_code(_facts(), tags_include=(19, 21), tags_all=True), ff.REASON_TAGS)
        self.assertEqual(_code(_facts(), tags_include=(21,)), ff.REASON_TAGS)
        self.assertEqual(_code(_facts(), tags_include=(19,), tags_exclude=(1667,)), ff.REASON_TAG_EXCLUDED)

    def test_languages(self) -> None:
        self.assertIsNone(_code(_facts(), languages=(1, 2)))
        self.assertEqual(_code(_facts(), languages=(1, 2), languages_all=True), ff.REASON_LANGUAGE)
        self.assertEqual(_code(_facts(), languages=(1,), language_audio=True), ff.REASON_LANGUAGE)

    def test_no_store_page(self) -> None:
        self.assertIsNone(_code(ff.Facts(found=False), min_rating=50))
        self.assertEqual(_code(ff.Facts(found=False), min_rating=50, keep_unknown=False), ff.REASON_UNKNOWN)


def _entry(**kw) -> CatalogApp:
    return CatalogApp(**{"name": "x", "kind": 0, "details_at": time.time(), "dv": catalog.DETAILS_VERSION, **kw})


class RefineFilterTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cat = SteamCatalog(None)
        self.asked: list[list[int]] = []
        self.answers: dict[int, dict] = {}

    def _opener(self, req, timeout=0):
        import urllib.parse

        url = req if isinstance(req, str) else req.full_url
        data = json.loads(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["input_json"][0])
        self.assertTrue(data["data_request"]["include_supported_languages"])
        ids = [row["appid"] for row in data["ids"]]
        self.asked.append(ids)
        return Resp(json.dumps({"response": {"store_items": [
            {"id": a, "appid": a, **self.answers.get(a, {"success": 15})} for a in ids]}}))

    def _filter(self, **opts) -> ff.RefineFilter:
        flt = ff.RefineFilter(lambda: self.cat, self._opener)
        flt.set_options(ff.RefineOptions(**opts))
        return flt

    def test_catalog_answers_without_asking_steam(self) -> None:
        self.cat.apps = {1: _entry(rv_pct=95, rv_count=9), 2: _entry(rv_pct=40, rv_count=9)}
        flt = self._filter(min_rating=80)
        self.assertEqual(flt.missing([1, 2]), [])
        self.assertIsNone(flt.reason(1))
        self.assertEqual(flt.reason(2)[0], ff.REASON_RATING)
        self.assertIsNone(flt.reason(None))              # a pasted SubID is never filtered
        self.assertEqual(self.asked, [])

    def test_older_catalog_entries_know_no_languages(self) -> None:
        self.cat.apps = {1: _entry(dv=2, rv_pct=95, rv_count=9)}
        self.assertEqual(self._filter(min_rating=80).missing([1]), [])
        self.assertEqual(self._filter(languages=(1,)).missing([1]), [1])

    def test_load_asks_steam_and_then_the_base_game(self) -> None:
        self.answers = {
            5: {"success": 1, "type": 4, "name": "DLC", "related_items": {"parent_appid": 6}},
            6: {"success": 1, "type": 0, "name": "Game",
                "reviews": {"summary_filtered": {"review_count": 50, "percent_positive": 60}}},
        }
        flt = self._filter(min_rating=80)
        self.assertFalse(flt.known(5))
        self.assertIsNone(flt.reason(5))                 # not known yet: stays in the list
        self.assertTrue(flt.load([5, 7], delay=0))
        self.assertEqual(self.asked, [[5, 7], [6]])
        self.assertEqual(flt.reason(5)[0], ff.REASON_RATING)
        self.assertIn("base game", flt.reason(5)[1])
        self.assertIsNone(flt.reason(7))                 # no store page: "keep unknown" is on

    def test_batches_of_200_and_offline(self) -> None:
        flt = self._filter(min_rating=80)
        self.assertTrue(flt.load(range(1, 451), delay=0))
        self.assertEqual([len(a) for a in self.asked], [200, 200, 50])

        def offline(*_a, **_k):
            raise urllib.error.URLError("offline")
        flt = ff.RefineFilter(lambda: None, offline)
        flt.set_options(ff.RefineOptions(min_rating=80))
        self.assertFalse(flt.load([1], delay=0))
        self.assertIsNone(flt.reason(1))

    def test_new_options_forget_old_verdicts(self) -> None:
        self.cat.apps = {1: _entry(rv_pct=70, rv_count=9)}
        flt = self._filter(min_rating=80)
        self.assertIsNotNone(flt.reason(1))
        self.assertTrue(flt.set_options(ff.RefineOptions(min_rating=60)))
        self.assertIsNone(flt.reason(1))
        self.assertFalse(flt.set_options(ff.RefineOptions(min_rating=60)))


class CatalogLanguagesTest(unittest.TestCase):
    def test_languages_parsed_and_saved(self) -> None:
        cat = SteamCatalog(None)
        cat.set_details(1, {"success": 1, "type": 0, "name": "x", "supported_languages": [
            {"elanguage": 0, "supported": True, "full_audio": True}, {"elanguage": 1, "subtitles": True},
            {"elanguage": 2}]}, 1000.0)
        self.assertEqual((cat.apps[1].langs, cat.apps[1].audio), ((0, 1), (0,)))
        self.assertEqual(catalog._app_from_json(catalog._app_to_json(cat.apps[1])), cat.apps[1])


OPEN_PAGE = '<div id="account_pulldown"></div><a onclick="ConfirmRequestPlaytestAccess( true );">Mitmachen</a>'
REQUEST_PAGE = '<div id="account_pulldown"></div><a onclick="ConfirmRequestPlaytestAccess( false );">Anfragen</a>'
DONE_PAGE = '<div id="account_pulldown"></div><script>$J.post("https://x/ajaxrequestplaytestaccess/5")</script>'


class PlaytestTest(unittest.TestCase):
    session = fp.SteamWebSession("s", "l")

    def _join(self, page: str, answer="", **kw):
        self.posts: list = []

        def opener(req, timeout=0):
            if req.get_method() == "POST":
                self.posts.append((req.full_url, req.data))
                if isinstance(answer, Exception):
                    raise answer
                return Resp(answer)
            return Resp(page)
        return fp.join_playtest(5, self.session, opener=opener, **kw)

    def test_open_playtest_is_joined(self) -> None:
        got = self._join(OPEN_PAGE, '{"success": 1, "granted": true}')
        self.assertEqual((got[0], got[2]), (fp.CLAIM_OK, fp.PLAYTEST_GRANTED))
        self.assertTrue(self.posts[0][0].endswith("/ajaxrequestplaytestaccess/5"))
        self.assertIn(b"sessionid=", self.posts[0][1])

    def test_closed_playtest_only_when_requests_are_allowed(self) -> None:
        got = self._join(REQUEST_PAGE)
        self.assertEqual(got[:2], (fp.CLAIM_SKIPPED, fp.PLAYTEST_REQUEST_ONLY_TEXT))
        self.assertEqual(self.posts, [])
        got = self._join(REQUEST_PAGE, '{"success": 1, "granted": null}', request_access=True)
        self.assertEqual((got[0], got[2]), (fp.CLAIM_OK, fp.PLAYTEST_REQUESTED))

    def test_other_pages_and_errors(self) -> None:
        self.assertEqual(self._join(DONE_PAGE)[0], fp.CLAIM_OWNED)
        self.assertEqual(self._join('<div id="account_pulldown"></div>')[0], fp.CLAIM_SKIPPED)
        self.assertEqual(self._join('<a class="login_btn_signin">')[0], fp.CLAIM_AUTH_ERROR)
        self.assertEqual(self._join(OPEN_PAGE, "<html>")[0], fp.CLAIM_ERROR)
        busy = urllib.error.HTTPError("https://x", 429, "busy", None, io.BytesIO(b""))
        self.assertEqual(self._join(OPEN_PAGE, busy)[0], fp.CLAIM_RATE_LIMITED)
        self.assertEqual(self._join(OPEN_PAGE, urllib.error.URLError("off"))[0], fp.CLAIM_OFFLINE)
        self.assertEqual(fp.join_playtest(5, fp.SteamWebSession("", ""))[0], fp.CLAIM_AUTH_ERROR)

    def test_search_is_a_kind_of_its_own(self) -> None:
        only = fp.FreeSearchFilter(include_games=False, include_demos=False, include_dlc=False,
                                   include_software=False, include_playtests=True, only_achievements=False)
        params = only.query_params() if hasattr(only, "query_params") else only.to_query_params()
        self.assertEqual(params["category1"], "989")
        self.assertNotIn("maxprice", params)             # most base games of playtests cost money
        everything = fp.preset_filter("all")
        self.assertNotIn("include_playtests", fp.selected_kind_flags(everything))
        rows = fp.as_playtests([fp.FreeItem(appid=5, name="Game"), fp.FreeItem(appid=6, name="Foo Playtest")])
        self.assertEqual([(r.key, r.name, r.filter_appid) for r in rows],
                         [("pt:5", "Game Playtest", 5), ("pt:6", "Foo Playtest", 6)])

    def test_batch_joins_without_touching_the_activation_limit(self) -> None:
        history = fp.ClaimedHistory()
        queue = [fp.FreeItem(playtest_of=n, name=f"P{n}") for n in (1, 2, 3, 4)]
        answers = {1: (fp.CLAIM_OK, "joined", fp.PLAYTEST_GRANTED), 2: (fp.CLAIM_SKIPPED, "closed", ""),
                   3: (fp.CLAIM_ERROR, "HTTP 500", ""), 4: (fp.CLAIM_OK, "asked", fp.PLAYTEST_REQUESTED)}
        gate: list[int] = []

        def run():
            return fp.claim_free_batch(
                fp.FreeSearchFilter(include_playtests=True), self.session, set(), set(), history,
                preloaded_items=list(queue), use_store_search=False, request_delay=0.0,
                claim_fn=lambda *_: self.fail("a playtest is no licence"),
                playtest_fn=lambda appid, _s: answers[appid], pause_gate=lambda: gate.append(1))
        stats = run()
        self.assertEqual((stats.claimed, stats.skipped, stats.errors), (2, 1, 1))
        self.assertFalse(stats.rate_limited)
        self.assertEqual(history.activations, [])
        self.assertEqual({k: v[0] for k, v in history.playtests.items()}, {1: "granted", 4: "requested"})
        self.assertEqual(len(gate), 4)
        again = run()
        self.assertEqual((again.claimed, again.already_owned), (0, 2))

    def test_history_and_cache_roundtrip(self) -> None:
        history = fp.ClaimedHistory()
        item = fp.FreeItem(playtest_of=7, name="P")
        history.record_playtest(item, fp.PLAYTEST_REQUESTED, now=12.0)
        cache = fp.FreePackageCache()
        cache.searches["k"] = fp.CachedSearch(total=2, items=[item, fp.FreeItem(appid=1, subid=2, name="G")])
        with tempfile.TemporaryDirectory() as tmp:
            fp.save_claimed(history, Path(tmp) / "c.json")
            self.assertEqual(fp.load_claimed(Path(tmp) / "c.json").playtests, {7: ("requested", 12.0)})
            fp.save_free_cache(cache, Path(tmp) / "f.json")
            items = fp.load_free_cache(Path(tmp) / "f.json").searches["k"].items
        self.assertEqual([i.key for i in items], ["pt:7", "app:1"])

    def test_closed_playtests_come_back(self) -> None:
        h = fp.ClaimedHistory()
        e = h.record_skipped(fp.FreeItem(playtest_of=7, name="P"), fp.PLAYTEST_CLOSED_TEXT,
                             category=fp.SKIP_CAT_NO_FREE_SUB)
        h.record_skipped(fp.FreeItem(playtest_of=8, name="Q"), fp.PLAYTEST_REQUEST_ONLY_TEXT,
                         category=fp.SKIP_CAT_NO_FREE_SUB)
        self.assertEqual(h.revive_skips(set(), now=e.timestamp + 60), [])
        self.assertEqual(h.revive_skips(set(), now=e.timestamp + 60, request_access=True), ["pt:8"])
        self.assertEqual(h.revive_skips(set(), now=e.timestamp + fp.PAID_SKIP_RECHECK_SECONDS + 1), ["pt:7"])


class PlayGateTest(unittest.TestCase):
    def test_pause_and_buffer(self) -> None:
        now = [0.0]
        gate = ff.PlayGate(lambda: now[0])
        self.assertFalse(gate.blocked)
        self.assertTrue(gate.playing([10]))
        self.assertFalse(gate.playing([10]))
        self.assertTrue(gate.blocked)
        gate.quiet(2)
        self.assertEqual(gate.seconds_left, 120)
        now[0] = 119
        self.assertTrue(gate.blocked)
        gate.playing([11])                               # a new game during the buffer
        now[0] = 500
        self.assertTrue(gate.blocked)
        gate.quiet(0)
        self.assertFalse(gate.blocked)

    def test_wait_reports_and_stop_ends_it(self) -> None:
        gate, stop, seen = ff.PlayGate(), threading.Event(), []
        self.assertFalse(gate.wait(stop))
        gate.playing([10])

        def tick(games, _left) -> None:
            seen.append(set(games))
            if len(seen) == 2:
                gate.open()
        self.assertTrue(gate.wait(stop, tick, step=0.001))
        self.assertEqual(seen, [{10}, {10}])
        gate.playing([10])
        stop.set()
        self.assertFalse(gate.wait(stop, step=0.001))


class FineFilterWindowTest(unittest.TestCase):
    """Smoke test: the box in the Free Packages view filters the list and saves everything."""

    def test_box_filters_the_list(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from unittest import mock

        from steam_idle import app as app_mod
        from steam_idle import store_search as ss
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                cfg.save_settings(cfg.Settings(debug_log_level="off", steam_path="__nonexistent__",
                                               free_only_achievements=False), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                app_mod.apply_theme(root)
                with mock.patch.object(ss.TagNames, "refresh", lambda *a, **k: None), \
                        mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                    app = app_mod.App(root)
                    try:
                        app._ss_tags = ss.TagNames(None)
                        app._ss_tags.tags = {19: "Action", 1667: "Horror"}
                        app._catalog = SteamCatalog(None)
                        app._catalog.apps = {
                            1: _entry(rv_pct=95, rv_count=100, tags=(19,), langs=(0, 1)),
                            2: _entry(rv_pct=50, rv_count=100, tags=(19,), langs=(0, 1)),
                            3: _entry(rv_pct=95, rv_count=100, tags=(1667,), langs=(0,)),
                        }
                        app._free_catalog_items = [fp.FreeItem(appid=n, name=f"G{n}") for n in (1, 2, 3)]

                        app._ff_toggle()
                        self.assertTrue(app.settings.free_refine_open)
                        self.assertTrue(app._ff_box.grid_info())
                        app._ff_vars["free_min_rating"].set("90")
                        app._ff_changed()
                        self.assertEqual([app._ff.reason(n) is None for n in (1, 2, 3)], [True, False, True])
                        app._ff_vars["free_tags_exclude"].set("horror, nonsense")
                        app._ff_lang_vars[1].set(True)
                        app._ff_changed()
                        self.assertEqual([app._ff.reason(n) is None for n in (1, 2, 3)], [True, False, False])
                        self.assertEqual(app.settings.free_tags_exclude, [1667])
                        self.assertEqual(app._ff_vars["free_tags_exclude"].get(), "Horror")
                        saved = cfg.load_settings(cfg.CONFIG_FILE)
                        self.assertEqual((saved.free_min_rating, saved.free_languages), (90, [1]))

                        app._ff_reset()
                        self.assertFalse(app._ff.options.active)
                        self.assertEqual(app.settings.free_tags_exclude, [])
                        self.assertTrue(app.settings.free_pause_when_playing)
                    finally:
                        app._dlog.remove_listener(app._on_dlog_entry)
                        root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(level=orig_level, path=orig_path)


if __name__ == "__main__":
    unittest.main()
