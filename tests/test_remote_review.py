"""v5.1.5: the year in review for the phone, ``GET /api/v1/review``."""
import datetime as dt
import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import (ach_extras, cache_store, config as cfg, idle_review as ir, play_history as ph,  # noqa: E402
                        remote_details as rd, remote_review as rr, remote_server as rs, steam_replay as sr)
from steam_idle.library import Game  # noqa: E402
from test_remote_server import call, free_port  # noqa: E402

ME = "76561197960265729"
GAMES = [Game(10, "Alpha", 600, kind="paid", achievements_unlocked=1, achievements_total=2),
         Game(20, "Beta", 0, kind="paid", achievements_unlocked=3, achievements_total=3)]


def at(*when) -> float:
    return dt.datetime(*when).timestamp()


NOW = at(2026, 12, 20, 12)


def ready(_sid, year, _login, _key):
    return sr.Replay(year, sr.READY, 720000, 40, 12, 3, 77, 9, [0] * 11 + [720000], [(10, 500000), (999, 1000)])


class ReviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = Path(tmp.name)
        for name in ("DATA_DIR", "CACHE_DIR"):
            patch = mock.patch.object(cfg, name, self.dir)
            patch.start()
            self.addCleanup(patch.stop)
        self.s = cfg.Settings(steam_path=str(self.dir), steam_id=ME)
        start = int(at(2026, 12, 14, 22))
        ph.save(self.dir, 2026, {"accounts": {ME: {
            "since": start, "free": {"5": start},
            "idle": {f"{start}-10": start + 4 * 3600, f"{start}-20": start + 3600}}}, "names": {"10": "Alpha", "20": "Beta"}})
        old = int(at(2025, 5, 1))
        ph.save(self.dir, 2025, {"accounts": {ME: {"since": old, "idle": {f"{old}-10": old + 7200}}}, "names": {}})
        self.runner = ach_extras.Runner(lambda: self.dir / ach_extras.CACHE_FILE)
        self.runner.cache().put_own(ME, 10, 1, {"WIN": start + 60}, time.time())
        self.replays = rr.Replays(ready)

    def ask(self, year=0, now=NOW, **settings):
        for key, value in settings.items():
            setattr(self.s, key, value)
        snap = rd.snapshot(self.s, "de", GAMES, set())
        snap.extras = self.runner
        return rr.answer(snap, year, now, self.replays)

    def test_the_numbers(self):
        d = self.ask()
        self.assertEqual((d["year"], d["years"]), (2026, [2026, 2025]))
        self.assertEqual((d["seconds"], d["clock"], d["factor"], d["most"], d["games"]), (5 * 3600, 4 * 3600, 1.25, 2, 2))
        self.assertEqual(d["days"], {"2026-12-14": 3 * 3600, "2026-12-15": 2 * 3600})
        self.assertEqual(d["best_day"], {"day": "2026-12-14", "seconds": 3 * 3600})
        self.assertEqual((d["hours"][22], d["hours"][1], sum(d["hours"])), (7200, 3600, 5 * 3600))
        self.assertEqual((d["since"], d["until"], d["longest"]), ("2026-01-01", "2026-12-20", 4 * 3600))
        self.assertEqual(d["top"][0], {"appid": 10, "name": "Alpha", "seconds": 4 * 3600})
        self.assertEqual((d["unlocked"], d["unlocked_games"], d["unlock_day"]), (1, 1, {"day": "2026-12-14", "count": 1}))
        self.assertEqual((d["unlock_read"], d["unlock_total"], d["free"]), (1, 2, 1))
        json.dumps(d)

    def test_another_year_and_one_nobody_knows(self):
        self.assertEqual((self.ask(2025)["year"], self.ask(2025)["seconds"]), (2025, 7200))
        self.assertEqual(self.ask(1999)["year"], 2026)
        self.assertEqual(self.ask(0, at(2027, 1, 5))["year"], 2026)        # early in January the old year counts
        self.assertEqual(self.ask(0, at(2027, 3, 5))["year"], 2027)

    def test_hidden_names_leave_the_pc_nowhere(self):
        self.ask()
        self.replays.wait()
        d = self.ask(review_names=False)
        self.assertEqual({(x["appid"], x["name"]) for x in d["top"] + d["replay"]["top"]}, {(0, "")})
        self.assertNotIn("Alpha", json.dumps(d))

    def test_steam_is_asked_beside_the_answer(self):
        self.assertEqual(self.ask()["replay"]["state"], sr.LOADING)
        self.replays.wait()
        r = self.ask()["replay"]
        self.assertEqual((r["state"], r["seconds"], r["achievements"], r["months"][11]), (sr.READY, 720000, 77, 720000))
        self.assertEqual([x["name"] for x in r["top"]], ["Alpha", "App 999"])
        self.assertEqual(r["page"], "https://store.steampowered.com/replay/2026")
        d = self.ask(review_steam_months=False, review_steam_top=1)["replay"]
        self.assertEqual((d["months"], len(d["top"])), ([], 1))
        self.assertIsNone(self.ask(review_steam=False)["replay"])

    def test_a_slow_steam_is_asked_once_and_a_failure_again_after_a_minute(self):
        go, asked, clock = threading.Event(), [], [0.0]

        def slow(sid, year, *_login):
            asked.append(year)
            go.wait(5)
            return sr.Replay(year, sr.NETWORK)

        box = rr.Replays(slow, lambda: clock[0])
        for _ in range(3):
            self.assertEqual(box.get(ME, 2026, "", "").state, sr.LOADING)
        go.set()
        box.wait()
        self.assertEqual((box.get(ME, 2026, "", "").state, asked), (sr.NETWORK, [2026]))
        clock[0] = rr.RETRY_SECONDS
        self.assertEqual(box.get(ME, 2026, "", "").state, sr.LOADING)
        box.wait()
        self.assertEqual(asked, [2026, 2026])

    def test_the_texts_of_the_phone_are_those_of_the_pc(self):
        sys.path.insert(0, str(ROOT / "packaging"))
        import review_l10n
        for lang in review_l10n.i18n_review.TEXTS:
            text = (review_l10n.PHONE / f"{lang}.tsv").read_text(encoding="utf-8")
            self.assertEqual([x for x in text.splitlines() if x.startswith("rv_")], review_l10n.lines(lang), lang)

    def test_an_empty_computer(self):
        d = rr.document(ir.build(ph.History(), {}, 2026, NOW, ir.DEFAULTS), [2026], ir.options_from(self.s))
        self.assertEqual((d["since"], d["best_day"], d["longest"], d["days"], d["replay"]), (None, None, None, {}, None))

    def test_over_the_wire(self):
        class Bridge:
            def remote_snapshot(inner, appid=0):
                snap = rd.snapshot(self.s, "de", GAMES, set())
                snap.extras = self.runner
                return snap
        port = free_port()
        self.s.review_steam = False
        server = rs.RemoteServer(rs.UiThreadBridge(Bridge(), lambda fn: fn()), version="3.0.0")
        server.start(port, "TESTTEST", host="127.0.0.1")
        self.addCleanup(server.stop)
        code, d = call(port, "GET", "/api/v1/review?year=2025", "TESTTEST")
        self.assertEqual((code, d["year"], d["seconds"]), (200, 2025, 7200))
        self.assertEqual(call(port, "GET", "/api/v1/review")[0], 401)
        self.assertIn("review", rs.CAPABILITIES)

    def test_the_card_on_the_first_page_only_around_new_year(self):
        for day, year in ((dt.date(2026, 12, 28), 2026), (dt.date(2026, 7, 1), None)):
            with mock.patch.object(ir, "season", lambda _t, d=day, real=ir.season: real(d)):
                self.assertEqual(rd.overview(rd.snapshot(self.s, "de", [], set()))["review"], year)


if __name__ == "__main__":
    unittest.main()
