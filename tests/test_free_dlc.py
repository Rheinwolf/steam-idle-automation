"""Free DLCs of the games in the account (v2.4.6)."""
from __future__ import annotations

import io
import json
import re
import tempfile
import threading
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

import test_000_key_isolation  # noqa: F401
from test_free_engine import FreeEngineCase, game, wait_for
from steam_idle import config as cfg, dlc_sets, folder_merge, folder_move, free_claimer as fc, free_dlc as fd, free_engine as fe, i18n
from steam_idle.freepackages import (CLAIM_OK, CLAIM_RATE_LIMITED, CLAIM_SKIPPED, SKIP_CAT_BASE_GAME,
                                     SKIP_CAT_NO_FREE_SUB, FreeItem, FreeSearchFilter)

i18n_free_dlc = i18n.area("free_dlc")

NOW = 1_800_000_000.0


def store(name: str = "DLC", *, free: bool = True, price: int = -1, package: int = 0, **more) -> dict:
    entry = {"success": 1, "name": name, "type": 4, "is_free": free, **more}
    if price >= 0:
        entry["best_purchase_option"] = {"packageid": package, "final_price_in_cents": str(price)}
    return entry


class JudgeTests(unittest.TestCase):
    def look(self, entry: dict):
        return fd.judge(11, 1, entry, NOW)

    def test_free_with_and_without_a_package(self) -> None:
        self.assertEqual(self.look(store()).subid, 0)
        self.assertEqual(self.look(store(free=False, price=0, package=77)).subid, 77)

    def test_everything_else_is_dropped(self) -> None:
        for entry in ({}, {"success": 0}, store(visible=False), store(free=False), store(free=False, price=499, package=7),
                      store(type=0), store(type="x"), store(release={"is_coming_soon": True}),
                      store(free=False, best_purchase_option={"final_price_in_cents": "?"})):
            self.assertIsNone(self.look(entry), entry)

    def test_achievements(self) -> None:
        self.assertEqual(self.look(store()).achievements, 0)
        self.assertIsNone(self.look(store(categories={"feature_categoryids": [22, 29]})).achievements)
        self.assertTrue(self.look(store(categories={"feature_categoryids": [22, 29]})).cards)


class QuestionTests(unittest.TestCase):
    def ask(self, payload):
        asked: list[str] = []

        def opener(request, timeout):
            asked.append(request.full_url)
            return io.BytesIO(json.dumps(payload).encode())

        return fd.fetch_lists([1, 2], "DE", opener=opener), asked

    def test_lists(self) -> None:
        rows = [{"parent_appid": 1, "dlc_appids": [11, 12]}, {"parent_appid": 2}, {"x": 1}, None]
        found, asked = self.ask({"response": {"dlc_lists": rows}})
        self.assertEqual(found, {1: [11, 12], 2: []})
        self.assertNotIn("key=", asked[0])
        sent = json.loads(urllib.parse.parse_qs(urllib.parse.urlsplit(asked[0]).query)["input_json"][0])
        self.assertEqual((sent["appids"], sent["count"]), ([1, 2], fd.DLC_PER_GAME))

    def test_a_strange_answer_is_an_error(self) -> None:
        for payload in ([], {}, {"response": []}):
            self.assertRaises(ValueError, self.ask, payload)

    def test_options(self) -> None:
        self.assertEqual(fd.options_from(cfg.Settings()), fd.DEFAULTS)
        bad = {"free_dlc": "yes", "free_dlc_first": "x", "free_dlc_days": float("nan"), "free_dlc_pause_ms": 1}
        self.assertEqual(fd.options_from(bad), {**fd.DEFAULTS, "free_dlc_pause_ms": 250})


class FinderTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / fd.FILE_NAME
        self.now, self.games = NOW, {1, 2, 3}
        self.options = {**fd.DEFAULTS, "free_dlc_pause_ms": 0}
        self.lists = {1: [11, 12], 2: [], 3: [31]}
        self.items = {11: store("Free one"), 12: store("Paid", free=False, price=499, package=5), 31: store("Three")}
        self.asked: list[list[int]] = []
        patcher = mock.patch.dict("os.environ", {"STEAM_IDLE_NO_STREAM": ""})
        patcher.start()
        self.addCleanup(patcher.stop)

    def finder(self, **kw) -> fd.DlcFinder:
        def lists(ids, _timeout):
            self.asked.append(list(ids))
            return {a: self.lists.get(a, []) for a in ids}

        return fd.DlcFinder(lambda: self.path, lambda: self.options, **{
            "games": lambda: self.games, "clock": lambda: self.now, "lists": lists,
            "items": lambda ids, _t: {a: self.items.get(a, {}) for a in ids}, "count": lambda _b, _t: {11: 757}, **kw})

    def test_round_and_memory(self) -> None:
        one = self.finder()
        self.assertEqual([d.appid for d in one.round()], [11, 31])
        self.assertEqual(one.found[11].achievements, 757)
        self.assertEqual(one.round(), [])
        self.assertEqual(self.asked, [[1, 2, 3]])
        two = self.finder()
        self.assertEqual((set(two.found), two.due()), ({11, 31}, []))
        self.now += 15 * 86400
        self.assertEqual(two.due(), [1, 2, 3])
        self.assertEqual(two.round(), [])               # nothing nobody knew before

    def test_no_longer_free(self) -> None:
        one = self.finder()
        one.round()
        self.items[11] = store(free=False, price=99, package=1)
        self.now += 15 * 86400
        one.round()
        self.assertEqual(set(one.found), {31})

    def test_a_new_game_is_asked_at_once_and_comes_first(self) -> None:
        one = self.finder()
        one.round()
        self.assertEqual([d.appid for d in one.added(3)], [31])
        self.assertEqual(one.front(), ["app:31"])
        self.options["free_dlc_first"] = fd.ALL
        self.assertEqual(one.front(), ["app:31", "app:11"])
        self.options["free_dlc_first"] = fd.OFF
        self.assertEqual(one.front(), [])
        self.options["free_dlc_own"] = False
        self.assertEqual([d.appid for d in one.rows(FreeSearchFilter())], [31])
        self.options["free_dlc"] = False
        self.assertEqual((one.all(), one.added(1)), ([], []))

    def test_no_answer_is_asked_again(self) -> None:
        def broken(_ids, _timeout):
            raise OSError("no net")

        one = self.finder(lists=broken)
        self.options["free_dlc_own"] = False
        self.assertEqual(one.added(1), [])
        self.assertEqual(one.due(), [1])
        self.assertLessEqual(one.next_at, self.now + fd.RETRY_SECONDS)
        good = self.finder()
        good._due = one._due
        self.assertTrue(good.round()[0].new)
        self.assertEqual(good.due(), [])

    def test_counts_are_not_needed(self) -> None:
        def broken(_base, _timeout):
            raise OSError

        self.assertEqual(len(self.finder(count=broken).round()), 2)

    def test_kinds_and_words(self) -> None:
        one = self.finder()
        one.round()
        flt = FreeSearchFilter(include_dlc=False)
        self.assertEqual(len(one.rows(flt)), 2)
        self.options["free_dlc_always"] = False
        self.assertEqual(one.rows(flt), [])
        self.assertEqual([d.appid for d in one.rows(FreeSearchFilter(include_dlc=True, only_achievements=True))], [11])
        self.assertEqual([d.appid for d in one.rows(FreeSearchFilter(include_dlc=True, only_achievements=False,
                                                                              term="three"))], [31])

    def test_clock(self) -> None:
        rounds: list = []
        one = self.finder(on_round=rounds.append)
        one.tick()
        self.assertFalse(one.busy)
        self.now += fd.FIRST_DELAY
        one.tick()
        self.assertTrue(wait_for(lambda: rounds and not one.busy))
        self.assertEqual(one.next_at, self.now + fd.PAUSE)
        for stop in ({"wanted": lambda: False}, {"rests": lambda: True}):
            idle = self.finder(**stop)
            idle.next_at = 0
            idle.tick()
            self.assertFalse(idle.busy)

    def test_a_big_library_goes_in_parts(self) -> None:
        self.games = set(range(1, fd.BATCH * fd.ROUND_MAX + 51))
        one = self.finder()
        one.round()
        self.assertEqual((len(self.asked), one.left), (fd.ROUND_MAX, 50))
        one.round()
        self.assertEqual(one.left, 0)

    def test_broken_file(self) -> None:
        for text in ("[", "[]", '{"asked": 3, "found": [1, {"appid": 5}]}', '{"asked": {"x": 1, "7": "y"}, "found": 4}'):
            self.path.write_text(text, encoding="utf-8")
            one = self.finder()
            self.assertEqual((one.asked, one.found), ({}, {}), text)


class EngineTests(FreeEngineCase):
    """Game 5 has two free DLCs: 51 with a package on the web, 52 only through Steam's own program."""

    def setUp(self) -> None:
        super().setUp()
        self.patch(fc.demo_check, "package_verdict", lambda *_a: fc.demo_check.NOT_DEMO)      # no test asks the real Steam
        patcher = mock.patch.dict("os.environ", {"STEAM_IDLE_NO_STREAM": ""})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.patch(self.engine, "_breathe", lambda: None)
        self.patch(self.engine.live, "tick", lambda: None)
        self.settings.free_window_limit = 0
        self.settings.free_sort_by = "name_asc"
        self.settings.free_include_dlc = False
        dlc = self.engine.dlc
        dlc._lists = lambda ids, _t: {a: {5: [51, 52]}.get(a, []) for a in ids}
        dlc._items = lambda ids, _t: {51: store("With package", price=0, package=1051), 52: store("Only Steam")}
        dlc._count = lambda _b, _t: {52: 757}
        self.claimed: list[int] = []

        def claim(subid, _session, *_a, **_kw):
            self.claimed.append(subid)
            return CLAIM_OK, "added"

        self.claim = claim
        self.patch(fe, "claim_free_license", claim)
        self.patch(fc, "claim_free_license", claim)
        self.patch(fe, "resolve_free_subid", lambda _a, _s: (None, CLAIM_SKIPPED))
        self.links: list[str] = []
        self.engine._open_link = self.links.append

    def test_the_claimer_takes_them_right_behind_their_game(self) -> None:
        self.patch(fc, "verify_session", lambda _session: (True, "tobi"))
        self.fill(game(1), game(5), game(6), game(7))
        real, asked = fc.claim_free_batch, []

        def batch(*args, **kw):
            return real(*args, **{**kw, "claim_fn": lambda subid, _s: asked.append(subid) or (CLAIM_OK, "added"),
                                  "resolve_fn": lambda _a, _s: (None, CLAIM_SKIPPED)})

        self.patch(fc, "claim_free_batch", batch)
        self.run_claimer()
        self.assertEqual(asked, [1001, 1005, 1051, 1006, 1007])
        self.assertEqual([d.appid for d in self.engine.client_only()], [52])
        self.assertTrue(any("With package" in line and "Game 5" in line for line in self.logged), self.logged)

    def test_one_game_by_hand(self) -> None:
        self.assertTrue(self.engine.claim_single(game(5)))
        self.assertTrue(wait_for(lambda: self.engine.client_only() and not self.engine.status.watching))
        self.assertEqual(self.claimed, [1005, 1051])
        self.assertEqual([i.dlc_of for i in self.handed], [None, 5])

    def test_only_in_the_list_when_not_wanted(self) -> None:
        self.settings.free_dlc_claim = fd.OFF
        self.engine._added(game(5))
        self.engine.follow_dlcs()
        self.assertEqual(self.claimed, [])
        self.fill(game(1))
        self.assertEqual([e[0].appid for e in self.engine._build_view().entries], [52, 51, 1])

    def test_games_from_before_wait_for_start(self) -> None:
        self.engine._games = lambda: [mock.Mock(appid=5)]
        fresh = self.engine.dlc.round()
        self.engine._dlc_round(fresh)
        self.assertEqual(self.claimed, [])
        self.assertTrue([d for k, d in self.events if k == "notice"])
        self.settings.free_dlc_claim = fd.ALL
        self.engine._dlc_round([])
        self.assertEqual(self.claimed, [1051])

    def test_a_dlc_that_waited_for_its_game_comes_back(self) -> None:
        self.engine.edit_history(lambda h: h.record_skipped(FreeItem(appid=51, name="x"), "needs the base game",
                                                            category=SKIP_CAT_BASE_GAME))
        self.settings.free_dlc_claim = fd.OFF
        self.engine._added(game(5))
        self.assertNotIn("app:51", self.engine.history().skipped)

    def test_limit_of_steam_keeps_them_open(self) -> None:
        self.patch(fe, "claim_free_license", lambda *_a: (CLAIM_RATE_LIMITED, "limit"))
        self.engine._added(FreeItem(appid=5, subid=1005, name="Game 5"))
        self.engine.dlc.found.pop(52)
        for _ in range(5):
            self.engine.follow_dlcs()
        self.assertEqual([i.appid for i in self.engine._open_dlcs()], [51])

    def test_open_in_steam_once_and_only_on_request(self) -> None:
        self.engine._added(game(5))
        self.engine._dlc_round([])
        self.assertEqual(self.links, [])
        self.settings.free_dlc_steam = True
        self.engine._dlc_round([])
        self.engine._dlc_round([])
        self.assertEqual(self.links, [dlc_sets.RUN_LINK.format(52)])
        self.engine._games = lambda: []
        self.patch(self.engine, "_read_owned", lambda: ({52}, set()))
        self.engine.forget_owned()
        self.engine._dlc_round([])                      # Steam has it: no longer "skipped"
        self.assertEqual(self.engine.history().skipped, {})

    def test_no_package_is_remembered(self) -> None:
        self.engine._added(game(5))
        self.engine.follow_dlcs()
        self.assertEqual(self.engine.history().skipped["app:52"].category, SKIP_CAT_NO_FREE_SUB)

    def test_the_page_never_reads_steams_files_itself(self) -> None:
        """v2.4.6 log: the window stood still for up to 14 s because its text read the package file."""
        self.engine._added(game(5))
        self.engine.follow_dlcs()               # 52 has no package on the web
        readers = []
        real = self.engine._read_owned
        self.patch(self.engine, "_read_owned", lambda: readers.append(threading.get_ident()) or real())
        self.engine.forget_owned()
        self.engine.dlc_text()
        self.assertEqual(readers, [])
        self.engine._count_client_only()        # what the list's thread does before every "status"
        self.assertEqual(self.engine._client_count, 1)
        self.assertIn(self.engine.t("fd_numbers", found="2", client="1", games=f"{len(self.engine.dlc.asked):,}"),
                      self.engine.dlc_text())

    def test_text_of_the_page(self) -> None:
        self.engine._added(game(5))
        self.assertIn("2 free DLCs", self.engine.dlc_text())
        self.settings.free_dlc = False
        self.engine.options_changed(["free_dlc"])
        self.assertNotIn("2 free DLCs", self.engine.dlc_text())


class FileAndTextTests(unittest.TestCase):
    def test_texts(self) -> None:
        for key in i18n_free_dlc.KEYS:
            wanted = set(re.findall(r"{\w+}", i18n_free_dlc.TEXTS["en"][key]))
            for lang, texts in i18n_free_dlc.TEXTS.items():
                self.assertTrue(texts[key].strip(), (lang, key))
                self.assertEqual(set(re.findall(r"{\w+}", texts[key])), wanted, (lang, key))

    def test_the_file_moves_and_merges(self) -> None:
        self.assertIn("free_dlc", folder_move._DATA_JSON)
        a = {"version": 1, "asked": {"1": 5, "2": 9}, "found": [{"appid": 11, "base": 1}]}
        b = {"version": 1, "asked": {"1": 7}, "found": [{"appid": 31, "base": 3}]}
        out = folder_merge.merge_json(fd.FILE_NAME, a, b, True)
        self.assertEqual(out["asked"], {"1": 7, "2": 9})
        self.assertEqual([r["appid"] for r in out["found"]], [11, 31])


if __name__ == "__main__":
    unittest.main()
