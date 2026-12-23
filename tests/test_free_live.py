"""New free packages from Steam's list of changes (v4.2.7). The cases are shared with the Flutter app."""
from __future__ import annotations

import collections
import json
import re
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import test_000_key_isolation  # noqa: F401
from steam_idle import config as cfg, free_live as fl, i18n_free_live
from steam_idle.freepackages import CLAIM_ERROR, CLAIM_OK, FreeSearchFilter
from steam_idle.steam_stream import Changes, StreamError, read_package

CASES = json.loads((Path(__file__).parent / "fixtures" / "shared" / "free_live.json").read_text(encoding="utf-8"))
NOW = float(CASES["now"])


class PretendSteam:
    """Follows the numbers of a case; ``free``: hex records, ``paid``: ids that exist without details."""

    def __init__(self, steam: dict) -> None:
        self.steam, self.asked = steam, []
        self.free = {int(k): read_package(bytes.fromhex(v)) for k, v in steam["free"].items()}

    def __enter__(self):
        return self

    def __exit__(self, *_exc) -> None:
        pass

    def changes(self, since: int) -> Changes:
        self.asked.append(since)
        s = self.steam
        gone, apps_gone = since < s["packages_from"], since < s["apps_from"]
        return Changes(s["number"], [] if gone else s["packages"], [] if apps_gone else s["apps"], gone, apps_gone)

    def packages(self, ids, keep_on=lambda: True):
        ids = list(ids)
        for start in range(0, len(ids), 250):
            if not keep_on():
                return
            part = ids[start:start + 250]
            found = [self.free[i] for i in part if i in self.free]
            yield found, len(found) + sum(i in self.steam["paid"] for i in part)


class FinderCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "free_live.json"
        self.settings = cfg.Settings()
        self.now = NOW

    def finder(self, steam=None, store=None, **kw) -> fl.LiveFinder:
        store = {int(k): v for k, v in (store or {}).items()}
        return fl.LiveFinder(lambda: self.path, lambda: fl.LiveOptions.from_settings(self.settings),
                             fetch_items=lambda ids: {i: store[i] for i in ids if i in store},
                             open_stream=kw.pop("open_stream", lambda: steam), clock=lambda: self.now, **kw)

    def with_finds(self, *finds: fl.Find) -> fl.LiveFinder:
        self.path.write_text(json.dumps(fl.LiveState(finds={f.subid: f for f in finds}).to_json()), encoding="utf-8")
        return self.finder()


class SharedCasesTest(FinderCase):
    maxDiff = None

    def test_packages(self) -> None:
        for case in CASES["packages"]:
            with self.subTest(case["name"]):
                offer = fl.offer_from(read_package(bytes.fromhex(case["hex"])), NOW)
                self.assertEqual(offer and offer.to_json(), case["offer"])

    def test_what_the_store_says(self) -> None:
        for case in CASES["judge"]:
            with self.subTest(case["name"]):
                store = {int(k): v for k, v in case["store"].items()}
                verdict, find = fl.judge(fl.Offer.from_json(case["offer"]), store, NOW)
                self.assertEqual((verdict, find and find.to_json()), (case["verdict"], case["find"]))

    def test_options(self) -> None:
        for case in CASES["settings"]:
            settings = cfg.Settings(**case["in"])
            fl.normalize(settings)
            self.assertEqual({k: getattr(settings, k) for k in case["out"]}, case["out"])

    def test_looks(self) -> None:
        for case in CASES["looks"]:
            with self.subTest(case["name"]):
                self.path.write_text(json.dumps(case["state"]), encoding="utf-8")
                self.settings = cfg.Settings(**case["options"])
                steam = PretendSteam(case["steam"])
                look = self.finder(steam, case["store"]).look()
                want = case["expect"]
                self.assertEqual(steam.asked, case["asked_since"])
                self.assertEqual(([f.subid for f in look.fresh], look.changed, look.free),
                                 (want["fresh"], want["changed"], want["free"]))
                self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), want["state"])


class FinderTest(FinderCase):
    def test_order_and_choice_of_finds(self) -> None:
        live = self.with_finds(fl.Find(1, 11, "Old", found=NOW - 50, achievements=0), fl.Find(2, 12, "New", found=NOW - 5, achievements=9),
                               fl.Find(3, 13, "Ends", "demos", NOW + 60, NOW - 90, cards=True), fl.Find(4, 14, ends=1))
        self.assertEqual([f.subid for f in live.finds()], [3, 2, 1])            # what is over is gone
        self.assertEqual(list(live.front().values()), [0, 1, 2])
        self.settings.free_live_first = "timed"
        self.assertEqual(list(live.front()), [live.finds()[0].item().key])
        self.settings.free_live_first = "off"
        self.assertEqual(live.front(), {})

        def names(**kw) -> list[str]:
            return [i.name for i in live.items(FreeSearchFilter(**{"only_achievements": False, **kw}))]

        self.assertEqual(names(include_demos=False), ["New", "Old"])
        self.assertNotIn("Old", names(include_demos=True, only_achievements=True))
        self.assertEqual(names(include_demos=True, only_trading_cards=True), ["Ends"])
        self.assertEqual(names(include_demos=True, term="ne"), ["New"])

    def test_finds_first_keeps_the_rest_in_order(self) -> None:
        self.assertEqual(fl.finds_first(list("abcde"), {"d": 0, "b": 1, "x": 2}, str), list("dbace"))
        self.assertEqual(fl.finds_first([1, 2], {}, str), [1, 2])

    def test_clock_and_pause_after_errors(self) -> None:
        tries = []

        def broken():
            tries.append(self.now)
            raise StreamError("no answer")

        live = self.finder(open_stream=broken)

        def tick() -> None:
            live.tick()
            until = time.monotonic() + 5
            while live.busy and time.monotonic() < until:
                time.sleep(0.005)

        with mock.patch.object(fl, "env_disabled", lambda: False):
            tick()
            self.assertEqual(tries, [])                     # not in the first seconds
            self.now += fl.FIRST_DELAY
            tick()
            self.assertEqual((len(tries), live.error), (1, "no answer"))
            for _ in range(9):
                self.now = live.next_at
                tick()
            self.assertEqual(live.next_at - self.now, fl.RETRY_MAX)
            self.settings.free_live = False
            self.now = live.next_at
            tick()
            self.assertEqual(len(tries), 10)

    def test_env_switch(self) -> None:
        live = self.finder(open_stream=mock.Mock(side_effect=AssertionError))
        self.now += 999
        live.tick()
        self.assertFalse(live.busy)

    def test_closing_throws_a_half_look_away(self) -> None:
        case = CASES["looks"][0]
        live = self.finder(PretendSteam(case["steam"]), case["store"])
        live.close()
        self.assertEqual(live.look().fresh, [])
        self.assertFalse(self.path.exists())
        self.assertFalse(live.look_now())

    def test_new_data_folder_during_a_look(self) -> None:
        case, first = CASES["looks"][0], self.path
        live = self.finder(PretendSteam(case["steam"]), case["store"])
        self.path = first.with_name("other.json")
        live.look()
        self.assertFalse(first.exists() or self.path.exists())
        live.reread()
        live.look()
        self.assertTrue(self.path.exists())

    def test_one_look_at_a_time(self) -> None:
        gate = threading.Event()

        def slow():
            gate.wait(5)
            raise StreamError("x")

        live = self.finder(open_stream=slow)
        self.assertTrue(live.look_now())
        self.assertFalse(live.look_now())
        gate.set()

    def test_damaged_file(self) -> None:
        for text in ("", "[]", '{"number":"x","finds":[1,{"subid":3}],"waiting":[[1],null]}'):
            self.path.write_text(text, encoding="utf-8")
            self.assertEqual(fl.load_state(self.path), fl.LiveState())

    def test_achievements_are_counted(self) -> None:
        case = CASES["looks"][0]
        store = {"1010": {**case["store"]["1010"], "categories": {"feature_categoryids": [22]}}}
        look = self.finder(PretendSteam(case["steam"]), store, count=lambda ids: dict.fromkeys(ids, 24)).look()
        self.assertEqual([f.achievements for f in look.fresh], [24])


class CatalogTest(FinderCase):
    """Changed apps go into the Steam catalog, after the finds."""

    def setUp(self) -> None:
        super().setUp()
        self.taken: list[dict] = []
        self.asked: list[list[int]] = []
        self.on, self.fail = True, False
        patch = mock.patch.object(fl, "APPS_PAUSE", 0)
        patch.start()
        self.addCleanup(patch.stop)

    def live(self) -> fl.LiveFinder:
        def fetch(ids):
            self.asked.append(ids)
            if self.fail:
                raise RuntimeError("HTTP 429")
            return {i: {"success": 1, "name": f"App {i}"} for i in ids if i != 7}

        live = self.finder(catalog_on=lambda: self.on, take_apps=self.taken.append)
        live._fetch = fetch
        return live

    def test_in_portions_and_unknown_ones_too(self) -> None:
        live = self.live()
        live._apps_due = set(range(1, 451))
        live._apps_known = {5: {"success": 1, "name": "Known"}}
        live.keep_apps()
        self.assertEqual([len(ids) for ids in self.asked], [200, 200, 49])       # 5 is not asked twice
        self.assertEqual(self.taken[0], {5: {"success": 1, "name": "Known"}})
        self.assertEqual(self.taken[1][7], {"success": 0})
        self.assertEqual((live._apps_due, live.apps_kept), (set(), 450))

    def test_a_refusal_is_made_up_for_later(self) -> None:
        live, self.fail = self.live(), True
        live._apps_due = {1, 2}
        live.keep_apps()
        self.assertEqual((live._apps_due, self.taken, live.error), ({1, 2}, [], ""))
        self.fail = False
        live.keep_apps()
        self.assertEqual((live._apps_due, len(self.taken)), (set(), 1))

    def test_only_when_wanted(self) -> None:
        for option, catalog_on in ((False, True), (True, False)):
            self.settings.free_live_catalog, self.on = option, catalog_on
            live = self.live()
            live._apps_due = {1}
            live.keep_apps()
            self.assertEqual((self.asked, self.taken, live._apps_due), ([], [], set()))

    def test_a_look_names_the_apps(self) -> None:
        case = next(c for c in CASES["looks"] if c["state"].get("number") and c["steam"]["apps"]
                    and c["state"]["number"] >= c["steam"]["apps_from"])
        self.path.write_text(json.dumps(case["state"]), encoding="utf-8")
        live = self.finder(PretendSteam(case["steam"]), case["store"])
        live.look()
        self.assertEqual(live._apps_due, set(case["steam"]["apps"]))


class TextsTest(unittest.TestCase):
    def test_places_for_values_are_the_same_everywhere(self) -> None:
        for key in i18n_free_live.KEYS:
            wanted = set(re.findall(r"{\w+}", i18n_free_live.TEXTS["en"][key]))
            for lang, texts in i18n_free_live.TEXTS.items():
                self.assertEqual(set(re.findall(r"{\w+}", texts[key])), wanted, (lang, key))


class ClassicWindowTest(unittest.TestCase):
    """The part of the classic window that needs no window."""

    def app(self, items, **settings):
        from steam_idle.free_live_tab import FreeLiveMixin
        app = FreeLiveMixin()
        app.settings = cfg.Settings(free_sessionid="a", free_steam_login_secure="b", **settings)
        app.logged, app.claims = [], []
        app._fl = SimpleNamespace(items=lambda _flt: items)
        app._fl_tries = collections.Counter()
        app.t = lambda key, **kw: f"{key} {kw}"
        app._append, app._tray_icon = app.logged.append, mock.Mock()
        app._current_free_filter = lambda: None
        app._owned_sets_fast = lambda: (set(), {2}, None)
        app._free_list_filter = lambda _item: None
        app._ff_load_missing = lambda: None
        app._ff_playing_now = lambda: False
        app.pipeline_active = app._account_busy = False
        app._stop_holds = lambda _part: False
        app._run_free_watch = lambda found: app.claims.append([i.subid for i in found])
        return app

    def test_report_and_claim(self) -> None:
        finds = [fl.Find(1, 11, "One"), fl.Find(2, 12, "Owned"), fl.Find(3, 13, "Three")]
        items = [f.item() for f in finds]
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "CLAIMED_FREE_FILE", Path(tmp) / "c.json"):
            app = self.app(items)
            app._fl_look(fl.Look([finds[0], finds[1]]))
            self.assertIn("'n': 1, 'names': 'One'", app.logged[0])
            app._tray_icon.notify.assert_called_once()
            self.assertEqual(app.claims, [])                # only with "Start" unless wanted otherwise
            app = self.app(items, free_live_claim=True, free_live_tell="timed")
            app._fl_look(fl.Look([finds[0]]))
            app._tray_icon.notify.assert_not_called()
            self.assertEqual(app.claims, [[1, 3]])
            for _ in range(3):
                app._fl_claimed({items[0].key: CLAIM_ERROR, items[2].key: CLAIM_OK})
            app._fl_look(fl.Look())
            self.assertEqual(app.claims[-1], [3])
            app.pipeline_active = True
            app._fl_look(fl.Look())
            self.assertEqual(len(app.claims), 2)


if __name__ == "__main__":
    unittest.main()
