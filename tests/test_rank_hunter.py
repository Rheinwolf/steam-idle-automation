"""Rank hunter (v1.9.5): shared rules, the file, Steam Ladder, and the engine. The Qt card: test_qt_rank.py."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import (cache_store, config as cfg, debug_log, price_target, profile_features as pf, rank_engine, rank_hunter as rh, rank_words,
                        secret_box)
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.library import KIND_APP, KIND_FAMILY, KIND_FREE, Game, parse_owned_games

SHARED = json.loads((Path(__file__).parent / "fixtures/shared/rank_hunter.json").read_text(encoding="utf-8"))
SID = SHARED["ladder"]["own_id"]
KEY = "0123456789abcdef"


def pairs(rows):
    return [tuple(r) for r in rows]


def shared_answers():
    c = SHARED["ladder"]
    rows = [{"pos": i, "steam_user": {"steam_id": sid, "steam_name": name},
             "steam_stats": {"games": {"total_playtime_min": hours * 60}}}
            for i, (sid, name, hours) in enumerate(c["rows"])]
    return c["profile"], {"ladder": rows}


def shared_ladder():
    c = SHARED["ladder"]
    last = rh.Ladder(at=c["last_at"], players=tuple(rh.Player(*p) for p in c["before"]))
    return rh.parse_ladder(*shared_answers(), "country", c["at"], last)


class SharedRulesTest(unittest.TestCase):
    def test_options(self):
        self.assertEqual(SHARED["defaults"], rh.DEFAULTS)
        self.assertEqual(rh.options_from(Settings()), rh.DEFAULTS)
        for case in SHARED["options"]:
            got = rh.normalize_options(case["in"])
            self.assertEqual({k: got[k] for k in case["out"]}, case["out"])

    def test_goals_titles_and_clock(self):
        for case in SHARED["goals"]:
            self.assertEqual([[g.name, g.hours] for g in rh.parse_goals(case["text"])], case["goals"])
            self.assertEqual(rh.goals_ok(case["text"]), case["ok"], case["text"])
        for case in SHARED["goals_for"]:
            got = rh.goals_for(case["total"], rh.normalize_options(case["options"]))
            self.assertEqual([g.hours for g in got], case["goals"])
        for hours, title in SHARED["titles"]:
            self.assertEqual(rh.title_of(hours), title, hours)
        for seconds, parts in SHARED["clock"]:
            self.assertEqual(list(rh.clock_parts(seconds)), parts)

    def test_pace(self):
        for case in SHARED["measure"]:
            gained, span = rh.measure(pairs(case["samples"]), case["now"], case["days"])
            self.assertAlmostEqual(gained, case["gained"])
            self.assertAlmostEqual(span, case["span"])
        for case in SHARED["pace"]:
            got = rh.pace(pairs(case["samples"]), case["recent"], case["slots"], rh.normalize_options(case["options"]),
                          case["now"])
            self.assertAlmostEqual(got.per_day, case["per_day"])
            self.assertEqual(got.source, case["source"])
        for case in SHARED["add_sample"]:
            got = rh.add_sample(pairs(case["samples"]), case["now"], case["total"], case["keep"])
            self.assertEqual(got, None if case["result"] is None else pairs(case["result"]))
        for case in SHARED["needed_target"]:
            self.assertAlmostEqual(rh.needed_target(case["hours"], case["missing"]), case["target"])

    def test_ladder_and_report(self):
        c, ladder = SHARED["ladder"], shared_ladder()
        for key in ("world", "region", "country", "code", "hours"):
            self.assertEqual(getattr(ladder, key), c[key])
        want = SHARED["report"]
        r = rh.report(want["total"], rh.Pace(want["per_day"], "measured", 24), rh.normalize_options(want["options"]),
                      want["limit"], want["open_hours"], ladder, SID)
        self.assertEqual(len(r.steps), len(want["steps"]))
        for step, w in zip(r.steps, want["steps"]):
            self.assertEqual((step.goal.hours, step.goal.name, step.goal.place, step.goal.speed, step.beyond),
                             (w["hours"], w["name"], w["place"], w["speed"], w["beyond"]))
            if w["days"] is None:
                self.assertIsNone(step.days)
            else:
                self.assertAlmostEqual(step.days, w["days"], 6)
        self.assertEqual((r.reached, r.next.goal.hours, r.rival.goal.name), (want["reached"], want["next"], "Near"))
        self.assertAlmostEqual(r.seconds_to(r.next.goal, r.total), want["seconds"], 3)
        self.assertAlmostEqual(r.target, want["target"])


class KeeperTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / rh.FILE
        self.keeper = rh.Keeper(lambda: self.path)

    def test_file_format_other_features_read(self):
        """The yearly review reads this file: the shape must stay."""
        self.assertTrue(self.keeper.note(SID, 100.0, 0, 1_000_000))
        self.assertFalse(self.keeper.note(SID, 101.0, 0, 1_000_100))
        self.assertTrue(self.keeper.note(SID, 130.0, 0, 1_003_600))
        self.assertTrue(self.keeper.note("1", 5.0, 0, 1_003_600))
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")),
                         {"1": {"samples": {"1003600": 5.0}}, SID: {"samples": {"1000000": 100.0, "1003600": 130.0}}})
        self.assertEqual(self.keeper.samples(SID), [(1_000_000.0, 100.0), (1_003_600.0, 130.0)])
        self.assertFalse(self.keeper.note("", 5.0, 0))
        self.assertFalse(self.keeper.note(SID, 0.0, 0))

    def test_broken_file(self):
        self.path.write_text(json.dumps({SID: {"samples": {"x": 1, "5": None}, "ladder": {"at": 1}}}), encoding="utf-8")
        self.assertEqual(self.keeper.samples(SID), [])
        self.assertIsNone(self.keeper.ladder(SID))

    def test_ladder_round_trip_keeps_the_samples(self):
        self.keeper.note(SID, 100.0, 0, 1_000_000)
        ladder = shared_ladder()
        self.keeper.save_ladder(SID, ladder)
        self.assertEqual(self.keeper.ladder(SID), ladder)
        self.assertEqual(len(self.keeper.samples(SID)), 1)

    def test_due(self):
        opts = rh.normalize_options({"rank_ladder": True})
        self.assertTrue(self.keeper.is_due(SID, opts, KEY, 5))
        self.assertFalse(self.keeper.is_due(SID, opts, "", 5))
        self.assertFalse(self.keeper.is_due(SID, rh.DEFAULTS, KEY, 5))
        calm = {**opts, "rank_ladder_refresh": False}
        self.keeper.save_ladder(SID, rh.Ladder(at=1000))
        self.assertFalse(self.keeper.is_due(SID, calm, KEY, 1000 + 599))
        self.assertTrue(self.keeper.is_due(SID, calm, KEY, 1000 + 600))
        self.assertFalse(self.keeper.is_due(SID, {**opts, "rank_ladder_minutes": 0}, KEY, 10 ** 9))

    @staticmethod
    def clock(hour, minute=0, second=0, day=5):
        return time.mktime((2026, 3, day, hour, minute, second, 0, 0, -1))

    def read_at(self, at):
        self.path.write_text(json.dumps({SID: {"ladder_read": at}}), encoding="utf-8")

    def test_the_profile_is_read_at_fixed_times(self):
        opts = rh.normalize_options({"rank_ladder": True})

        def following(now, **more):
            return self.keeper.next_reading(SID, {**opts, **more}, now)
        self.assertEqual(following(self.clock(5)), self.clock(8))                   # nothing known yet: the first time waits
        self.path.write_text(json.dumps({SID: {"ladder_from": self.clock(5)}}), encoding="utf-8")
        self.assertFalse(self.keeper.reads_again(SID, opts, self.clock(7, 59, 59)))
        self.assertTrue(self.keeper.reads_again(SID, opts, self.clock(8)))
        self.read_at(self.clock(8, 0, 1))
        self.assertEqual(following(self.clock(9)), self.clock(12))
        self.assertEqual(following(self.clock(9), rank_ladder_refresh_hours=24), self.clock(0, day=6))
        self.assertEqual(following(self.clock(9), rank_ladder_refresh=False), float("inf"))
        self.assertEqual(following(self.clock(9), rank_ladder_minutes=0), float("inf"))
        self.read_at(self.clock(5))                                                 # by hand at five: no time is left out
        self.assertEqual(following(self.clock(6)), self.clock(8))
        self.assertTrue(self.keeper.reads_again(SID, opts, self.clock(15, day=6)))  # the PC was off: at once

    def ask(self, now, refuse):
        """What the program does on its own at that moment. The requests it sent."""
        sent = []

        def refresh(_path, _key):
            sent.append("POST")
            if refuse:
                raise rh.LadderError(refuse)
        s = Settings(rank_ladder=True, ladder_key=KEY, steam_id=SID)
        with mock.patch.object(rh.time, "time", side_effect=lambda: now), mock.patch.object(rh, "refresh_profile", refresh), \
                mock.patch.object(rh, "_get", side_effect=lambda path, _key: sent.append(path) or shared_answers()[0]), \
                mock.patch.object(rh.Keeper.fetch, "__defaults__", (rh._get, None, True)):
            rank_engine.look_at_ladder(self.keeper, s)
            self.wait()
        return sent

    def test_a_refused_reading_is_tried_every_minute(self):
        self.keeper.save_ladder(SID, rh.Ladder(at=self.clock(7, 55)))
        self.path.write_text(json.dumps({SID: {**json.loads(self.path.read_text(encoding="utf-8"))[SID], "ladder_from": self.clock(5)}}), encoding="utf-8")
        self.assertEqual(self.ask(self.clock(7, 59), "network"), [])
        self.assertEqual(self.ask(self.clock(8), "network"), ["POST"])              # refused: no look on top of it
        self.assertEqual(self.ask(self.clock(8, 0, 59), "network"), [])
        self.assertEqual(self.ask(self.clock(8, 1), "network"), ["POST"])
        self.assertEqual(len(self.ask(self.clock(8, 2), "throttled")), 5)           # too early or too much? the look tells
        self.assertEqual(self.keeper.error, "")
        self.assertEqual(len(self.ask(self.clock(8, 3), "")), 5)                    # it worked: new hours for all three areas
        self.assertEqual(self.ask(self.clock(8, 4), ""), [])
        self.assertEqual(len(self.ask(self.clock(8, 13), "")), 4)                   # ten minutes later only the look

    def test_too_many_requests_is_a_long_pause(self):
        with mock.patch.object(rh.time, "time", return_value=self.clock(8)):
            self.keeper.fetch(SID, "world", KEY, mock.Mock(side_effect=rh.LadderError("throttled")), look=False)
            self.wait()
        self.assertEqual(self.ask(self.clock(8, 59), ""), [])
        self.assertGreater(len(self.ask(self.clock(9, 1), "")), 1)

    def test_the_button_reads_again_after_four_hours_only(self):
        s = Settings(rank_ladder=True, ladder_key=KEY, steam_id=SID)
        self.read_at(self.clock(9))
        for hour, minute, again in ((12, 59, False), (13, 0, True)):
            with mock.patch.object(rh.time, "time", return_value=self.clock(hour, minute)), mock.patch.object(self.keeper, "fetch") as fetch:
                rank_engine.ask_ladder(self.keeper, s)
                self.assertEqual(self.keeper.fresh_at(SID), self.clock(13))
            self.assertEqual((fetch.call_args[1]["refresh"] is not None, fetch.call_args[1]["look"]), (again, True))

    def test_requests_of_the_last_hour(self):
        now = [self.clock(9)]
        with mock.patch.object(rh.time, "time", side_effect=lambda: now[0]):
            self.keeper.fetch(SID, "world", KEY, lambda _p, _k: {}, lambda _p, _k: None)
            self.wait()
            self.assertEqual(self.keeper.requests(SID), 3)
            self.assertEqual(rh.Keeper(lambda: self.path).requests(SID), 3)         # a restart does not forget them
            now[0] += 1800
            self.keeper.fetch(SID, "world", KEY, lambda _p, _k: {})
            self.wait()
            self.assertEqual(self.keeper.requests(SID), 5)
            now[0] += 1801
            self.assertEqual(self.keeper.requests(SID), 2)
            self.keeper._asked = [now[0] - 1] * (rh.MOST_REQUESTS - rh.LAST_REQUESTS + 1)
            self.assertFalse(self.keeper.fetch(SID, "world", KEY, lambda _p, _k: {}))   # never up to their limit

    def test_all_areas_with_every_look(self):
        profile, _ladder = shared_answers()
        lists = {"/ladder/playtime/de/": 300, "/ladder/playtime/europe/": 400, "/ladder/playtime/": 500}

        def get(path, _key):
            if path.startswith("/profile"):
                return profile
            if lists[path] is None:
                raise rh.LadderError("unknown")
            return {"ladder": [{"steam_user": {"steam_id": "7", "steam_name": path}, "steam_stats": {"games": {"total_playtime_min": lists[path] * 6000}}}]}
        self.keeper.fetch(SID, "country", KEY, get)
        self.wait()
        found = self.keeper.ladder(SID)
        self.assertEqual([found.of(area).players[0].hours for area in rh.AREAS], [30000, 40000, 50000])
        opts = rh.normalize_options({"rank_ladder": True})
        pace = rh.Pace(700.0, "measured", 24)
        for area, best in zip(rh.AREAS, (30000, 40000, 50000)):                     # switched without a new question
            r = rh.report(15000, pace, {**opts, "rank_ladder_area": area}, ladder=found)
            self.assertEqual((r.places.area, r.places, [s.goal.hours for s in r.steps if s.goal.place]), (area, r.areas[area], [best]))
        lists["/ladder/playtime/europe/"] = None                                    # one list less does not cost the others
        again = rh.fetch_ladder(KEY, SID, "world", found, get, found.at + 600)
        self.assertEqual((again.area, again.of("region").players[0].hours, again.of("country").at), ("world", 40000, found.at + 600))

    def test_region_of_a_profile(self):
        self.assertEqual([rh.region_of({}, code) for code in ("de", "us", "br", "jp", "za", "au", "zz", "")],
                         ["europe", "north_america", "south_america", "asia", "africa", "oceania", "", ""])
        self.assertEqual(rh.region_of({"ladder_rank": {"region": {"region_playtime": 5, "region_name": "North America"}}}, "de"), "north_america")
        codes = " ".join(rh.REGIONS.values()).split()
        self.assertEqual(len(codes), len(set(codes)))

    def test_hours_of_an_older_version_become_minutes(self):
        from steam_idle.config import load_settings
        file = self.path.with_name("config.json")
        for old, new in (({}, 10), ({"rank_ladder_hours": 24}, 10), ({"rank_ladder_hours": 6}, 360), ({"rank_ladder_hours": 0}, 0),
                         ({"rank_ladder_hours": 6, "rank_ladder_minutes": 30}, 30)):
            file.write_text(json.dumps(old), encoding="utf-8")
            self.assertEqual(load_settings(file).rank_ladder_minutes, new, old)

    def test_speed_of_the_others_with_many_looks_a_day(self):
        last, hours = None, 100.0
        for n in range(6 * 24 * 3):
            games = {"steam_user": {"steam_id": "7", "steam_name": "x"}, "steam_stats": {"games": {"total_playtime_min": (hours + n) * 60}}}
            last = rh.parse_ladder({}, {"ladder": [games]}, "world", 1_000_000 + n * 600, last)
        self.assertGreaterEqual(last.at - last.before_at, rh.SPEED_DAYS * 86400)
        self.assertLess(last.at - last.before_at, 2 * rh.SPEED_DAYS * 86400 + 600)

    def wait(self):
        end = time.monotonic() + 5
        while self.keeper.busy and time.monotonic() < end:
            time.sleep(0.01)

    def test_fetch(self):
        asked, (profile, ladder) = [], shared_answers()

        def get(path, key):
            asked.append((path, key))
            return profile if path.startswith("/profile") else ladder
        self.assertTrue(self.keeper.fetch(SID, "country", KEY, get))
        self.wait()
        self.assertEqual(asked, [(f"/profile/{SID}/", KEY), *((f"/ladder/playtime/{x}", KEY) for x in ("de/", "europe/", ""))])
        self.assertEqual(self.keeper.error, "")
        self.assertEqual(self.keeper.ladder(SID).country, 8685)
        self.assertFalse(self.keeper.fetch(SID, "country", KEY, get))       # the button cannot hammer
        self.assertEqual(len(asked), 4)
        self.assertLessEqual(4 * 3600 / rh.PAUSE_SECONDS, 1000)             # their limit an hour
        with mock.patch.object(rh.time, "time", return_value=time.time() + rh.PAUSE_SECONDS + 1):
            self.assertTrue(self.keeper.can_ask())

    def test_failures_wait_before_asking_again(self):
        def get(_path, _key):
            raise rh.LadderError("throttled")
        self.keeper.fetch(SID, "world", KEY, get)
        self.wait()
        self.assertEqual(self.keeper.error, "throttled")
        with mock.patch.object(rh.time, "time", return_value=time.time() + rh.RETRY_SECONDS - 60):
            self.assertFalse(self.keeper.can_ask())
        self.assertFalse(self.keeper.is_due(SID, rh.normalize_options({"rank_ladder": True}), KEY))
        for key, sid, code in (("a\nb" * 9, SID, "key"), ("", SID, "key"), (KEY, "../x", "unknown")):
            with self.assertRaises(rh.LadderError) as e:
                rh.fetch_ladder(key, sid, "world", get=get)
            self.assertEqual(e.exception.code, code)

    def test_a_patron_never_has_the_profile_read(self):
        """v4.0.7: Steam Ladder does it by itself, so nothing here sets it off; neither the button nor the clock."""
        opts = rh.normalize_options({"rank_ladder": True, "rank_ladder_patron": True})
        self.assertFalse(rh.may_refresh(opts))
        self.path.write_text(json.dumps({SID: {"ladder_from": 1}}), encoding="utf-8")
        self.assertEqual(self.keeper.next_reading(SID, opts), float("inf"))
        self.assertTrue(self.keeper.look_due(SID, opts))                    # the numbers are still loaded
        for more, by_hand, only_load, sent in (({}, True, False, True), ({}, True, True, False), ({}, False, False, True),
                                               ({"rank_ladder_patron": True}, True, False, False), ({"rank_ladder_patron": True}, False, False, False)):
            s = Settings(steam_id=SID, rank_ladder=True, ladder_key=KEY, **more)
            with mock.patch.object(self.keeper, "fetch", return_value=True) as fetch:
                self.assertTrue(rank_engine.ask_ladder(self.keeper, s, by_hand, only_load))
            self.assertEqual(fetch.call_args.kwargs["refresh"] is not None, sent, (more, by_hand, only_load))
            self.assertTrue(fetch.call_args.kwargs["look"])

    def test_a_renewed_key_need_not_wait(self):
        """v4.0.7: after "401" the next look waits an hour, but not with another key."""
        opts = rh.normalize_options({"rank_ladder": True})

        def refused(_path: str, _key: str) -> None:
            raise rh.LadderError("key")
        self.assertTrue(self.keeper.fetch(SID, "world", KEY, get=refused))
        end = time.monotonic() + 5
        while self.keeper.busy and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(self.keeper.error, "key")
        self.assertFalse(self.keeper.is_due(SID, opts, KEY))
        self.assertTrue(self.keeper.is_due(SID, opts, KEY + "new"))

    def test_a_private_profile(self):
        """v4.0.7: Steam Ladder leaves the country and the region empty then and knows no playtime; the world is still there."""
        profile = {"steam_user": {"steam_country_code": None}, "steam_stats": {"games": {"total_playtime_min": 0}, "friends": None},
                   "ladder_rank": {"worldwide_playtime": None, "region": {}, "country": {}}}
        paths = []

        def get(path: str, _key: str) -> dict:
            paths.append(path)
            return {"ladder": []} if "ladder/" in path else profile
        ladder = rh.fetch_ladder(KEY, SID, "country", get=get, now=5.0)
        self.assertEqual(paths, [f"/profile/{SID}/", "/ladder/playtime/"])
        self.assertEqual((ladder.hours, ladder.world, ladder.region, ladder.country, ladder.code, ladder.area), (0.0, 0, 0, 0, "", "world"))

    def test_a_thousand_names(self):
        """v4.0.7: as many players as the answer names, and they are still there after a restart."""
        rows = [{"steam_user": {"steam_id": str(n), "steam_name": f"P{n}"}, "steam_stats": {"games": {"total_playtime_min": (5000 - n) * 60}}}
                for n in range(1000)]
        ladder = rh.fetch_ladder(KEY, SID, "world", get=lambda path, _k: {"ladder": rows} if "ladder/" in path else {}, now=1000.0)
        self.keeper.save_ladder(SID, ladder)
        self.assertEqual(len(self.keeper.ladder(SID).players), 1000)

    def test_odd_answers(self):
        for answer in (None, [], "x", {"ladder": [None, 5, {"steam_user": 7}]}):
            ladder = rh.fetch_ladder(KEY, SID, "country", get=lambda _p, _k, a=answer: a, now=5)
            self.assertEqual((ladder.world, ladder.players, ladder.area), (0, (), "world"))


class EngineTest(unittest.TestCase):
    def engine(self, games, snap=None, **settings):
        e = rank_engine.RankMixin()
        e.settings = Settings(steam_id=SID, **settings)
        e.games, e.done, e.loading, e._session_hours = games, set(), False, {}
        e.runners = {} if snap is None else {"playtime": SimpleNamespace(is_paused=False, snapshot=lambda: snap)}
        e._rank_init()
        return e

    def test_running_time_is_never_counted_on_top(self):
        job = SimpleNamespace(appid=1, start_hours=20.0, elapsed=2 * 3600)
        e = self.engine([Game(1, "A", playtime_minutes=21 * 60), Game(2, "B", playtime_minutes=600),
                         Game(3, "C", playtime_minutes=6000, kind=KIND_FAMILY)],
                        SimpleNamespace(completed={2: 12.0}, running=[job]))
        self.assertEqual({g.appid: g.playtime_hours for g in e.rank_games()}, {1: 22, 2: 12, 3: 100})
        self.assertEqual(e.rank_playing(), {1})
        self.assertEqual(rank_engine.total_hours(e.rank_games(), rh.DEFAULTS), 34)

    def test_kinds(self):
        games = [Game(i, "x", playtime_minutes=60 * 10 ** i, kind=k)
                 for i, k in enumerate(("game", KIND_FREE, KIND_APP, KIND_FAMILY))]
        for opts, want in (({}, 111), ({"rank_count_free": False}, 101), ({"rank_count_apps": False}, 11),
                           ({"rank_count_family": True}, 1111)):
            self.assertEqual(rank_engine.total_hours(games, rh.normalize_options(opts)), want)

    def test_report_and_limit(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)):
            games = [Game(1, "A", playtime_minutes=600, recent_minutes=14 * 60), Game(2, "B", playtime_minutes=3000)]
            e = self.engine(games, skip_above_hours=26.0, hours_per_game=0.0, rank_goals="50; 100")
            r = e.rank_views().all.report
            self.assertEqual((r.total, r.pace.source, r.pace.per_day), (60, "two_weeks", 1))
            self.assertGreater(r.limit, 75)
            self.assertLess(r.limit, 77)
            self.assertTrue(r.next.beyond)
            self.assertAlmostEqual(r.target, 50)
            self.assertIsNone(self.engine(games, skip_above_hours=0.0, hours_per_game=0.0).rank_views().all.report.limit)
            self.assertIsNone(self.engine([]).rank_views())

    def test_paid_games_only(self):
        """v2.4.9: a second total for the games that cost money, with its own pace, goals and limit."""
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)), \
                mock.patch.object(cfg, "CACHE_DIR", Path(tmp)):
            self.addCleanup(cache_store.close_all)
            games = [Game(1, "Paid", playtime_minutes=60 * 60, recent_minutes=14 * 60), Game(2, "Free", 600),
                     Game(3, "Gone", 1200), Game(4, "New", 1800), Game(5, "Gift", 60, kind=KIND_FREE),
                     Game(6, "Lent", 60, kind=KIND_FAMILY)]
            running = SimpleNamespace(completed={}, running=[SimpleNamespace(appid=i, start_hours=-1, elapsed=0)
                                                             for i in (1, 2)])
            e = self.engine(games, running, rank_goals="65; 1000", skip_above_hours=0.0, hours_per_game=2.0)
            self.assertIsNone(e.rank_views().paid)
            self.assertEqual(e.rank_views().pick("paid").report.total, 121)
            price_target.save_cache(Path(tmp) / price_target.CACHE_FILE_NAME, {
                1: price_target.StorePrice(final=0, regular=999), 2: price_target.StorePrice(free=True),
                3: price_target.StorePrice(), 5: price_target.StorePrice(final=500, regular=500)})
            v = e.rank_views()
            self.assertEqual((v.all.report.total, v.all.running, v.all.games), (121, 2, 5))
            self.assertEqual((v.paid.report.total, v.paid.running, v.paid.games), (60, 1, 1))
            self.assertEqual((v.paid.report.next.goal.hours, v.all.report.next.goal.hours), (65, 1000))
            self.assertEqual(v.paid.report.pace.per_day, 1)
            self.assertLess(v.paid.report.limit, v.all.report.limit)
            self.assertEqual((v.prices.unasked, v.prices.unsold, v.prices.unsold_hours), (1, 1, 20))
            self.assertIs(v.pick("paid"), v.paid)
            e.settings.rank_paid_unsold = True
            self.assertEqual((e.rank_views().paid.report.total, e.rank_views().prices.unsold), (80, 0))
            rank_engine.take_sample(e.rank, games, e.settings)
            self.assertEqual([[h for _t, h in e.rank.samples(SID, view)] for view in rh.VIEWS], [[121], [80], []])

    def test_without_the_games_steam_is_learning_about(self):
        """v2.7.3: a third total for the games that count for Steam; a game without an answer counts for now."""
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)), \
                mock.patch.object(cfg, "CACHE_DIR", Path(tmp)):
            self.addCleanup(cache_store.close_all)
            games = [Game(1, "Full", 600), Game(2, "New", 1200), Game(3, "Gone", 60), Game(4, "Open", 120),
                     Game(5, "Lent", 60, kind=KIND_FAMILY)]
            running = SimpleNamespace(completed={}, running=[SimpleNamespace(appid=i, start_hours=-1, elapsed=0)
                                                             for i in (1, 2)])
            e = self.engine(games, running)
            self.assertIsNone(e.rank_views().known)
            self.assertIs(e.rank_views().pick("known").games, 4)
            cache = pf.ProfileFeaturesCache(Path(tmp) / rank_engine.PROFILE_FILE)
            for appid, status in ((1, pf.FULL), (2, pf.LIMITED), (3, pf.UNKNOWN), (5, pf.LIMITED)):
                cache.put(appid, status)
            cache.save()
            v = e.rank_views()
            self.assertEqual((v.all.report.total, v.known.report.total, v.known.running, v.known.games), (33, 13, 1, 3))
            self.assertEqual((v.steam.unchecked, v.steam.learning, v.steam.learning_hours), (1, 1, 20))
            self.assertIs(v.pick("known"), v.known)
            words = rank_words.Words(Translator("de"))
            words.decimals = 5
            table = words.table(v, 0)
            self.assertEqual(table.rows[2][:3], ("Zählt für Steam", "13,000 h", "3"))
            self.assertTrue(any("20,0 h" in note for note in table.notes))
            rank_engine.take_sample(e.rank, games, e.settings)
            self.assertEqual([h for _t, h in e.rank.samples(SID, "known")], [13])

    def test_table_of_both_views(self):
        pace, opts = rh.Pace(24.0, "measured", 24), rh.normalize_options({"rank_goals": "2000", "rank_ladder": True})
        one = rank_engine.View(rh.report(1000.0, pace, opts, ladder=rh.Ladder(at=5.0, hours=700.0)), 32, 1200)
        two = rank_engine.View(rh.report(500.0, pace, opts), 0, 9)
        words = rank_words.Words(Translator("de"))
        table = words.table(rank_engine.Views(one, two, rank_engine.Paid(frozenset(), True, 3, 2, 50.0)), 60)
        self.assertEqual(table.rows[0][:6], ("Gesamt", "1.000,533 h", "1.200", "32", "24,0 h", "2.000 h"))
        self.assertEqual(table.rows[1][:4], ("Nur bezahlte Spiele", "500,000 h", "9", "0"))
        self.assertEqual(table.rows[2][:2], ("Zählt für Steam", "–"))
        self.assertIn(TEXTS["de"]["rk_not_checked"], table.notes)
        self.assertEqual(len(table.rows), 3)            # Steam Ladder keeps to its own small line
        words.decimals = 5
        self.assertEqual(words.table(rank_engine.Views(one, two), 60).rows[0][1], "1.000,533 h")   # the big number shows them
        self.assertEqual({len(r) for r in (table.head, *table.rows)}, {7})
        self.assertEqual(len(table.notes), 3)
        self.assertEqual(words.table(rank_engine.Views(two, None), 0).rows[1],
                         ("Nur bezahlte Spiele", TEXTS["de"]["rk_no_prices"], "", "", "", "", ""))

    def test_tick_writes_one_sample(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)):
            e = self.engine([Game(1, "A", playtime_minutes=600)])
            e._rank_tick(1000.0)
            end = time.monotonic() + 5
            while e._rank_writing and time.monotonic() < end:
                time.sleep(0.01)
            self.assertEqual([h for _t, h in e.rank.samples(SID)], [10.0])
            with mock.patch.object(e, "rank_games") as asked:
                e._rank_tick(1000.0 + rank_engine.LOOK_SECONDS - 1)
                asked.assert_not_called()

    def test_ladder_only_with_key_and_switch(self):
        for kw in ({}, {"rank_ladder": True}, {"ladder_key": KEY}):
            e = self.engine([], **kw)
            with mock.patch.object(e.rank, "fetch") as fetch:
                self.assertFalse(e.ask_ladder())
                fetch.assert_not_called()

    def test_key_is_a_secret(self):
        self.assertIn("ladder_key", secret_box.SECRET_KEYS)
        self.assertIn("ladder_key", debug_log._SENSITIVE_SETTINGS)
        self.assertIn(rh.FILE, cfg.DATA_FILES)

    def test_two_weeks_come_from_steam(self):
        answer = {"response": {"games": [{"appid": 1, "name": "A", "playtime_forever": 100, "playtime_2weeks": 40}]}}
        self.assertEqual(parse_owned_games(answer)[0].recent_minutes, 40)

    def test_texts(self):
        for lang, texts in TEXTS.items():
            for key in (*rh.DEFAULTS, *(f"rk_title_{i}" for i in range(len(rh.TITLES)))):
                self.assertTrue(texts.get(key), f"{lang} {key}")


if __name__ == "__main__":
    unittest.main()
