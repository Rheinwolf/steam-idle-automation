"""v2.0.5: what the phone shows when a card is tapped (statistics, one game, its achievements)."""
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

from steam_idle import cache_store, config as cfg, ladder_list, price_target, profile_features, rank_engine, rank_hunter, remote_details as rd, remote_server as rs  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from test_remote_server import call, free_port  # noqa: E402


def text(key, value):
    return b"\x01" + key.encode() + b"\0" + value.encode() + b"\0"


def block(key, *parts):
    return b"\x00" + key.encode() + b"\0" + b"".join(parts) + b"\x08"


SCHEMA = block("10", block("stats", block("1", block(
    "bits",
    block("0", text("name", "WIN"), block("display", block("name", text("english", "Win"), text("german", "Sieg")),
                                          block("desc", text("english", "Win once")), text("hidden", "0"),
                                          text("icon", "abc.jpg"), text("icon_gray", "../../evil/def.jpg"))),
    block("1", text("name", "LOSE"), block("display", block("name", text("english", "Lose")), text("hidden", "1"),
                                           text("icon", "https://example.org/x.png"))),
)))) + b"\x08"

GAMES = [Game(10, "Alpha", 600, kind="paid", achievements_unlocked=1, achievements_total=2, recent_minutes=90),
         Game(20, "Beta", 0, kind="paid"), Game(30, "Gamma", 60, kind="free")]


class DetailsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = Path(tmp.name)
        for name in ("DATA_DIR", "CACHE_DIR"):
            patch = mock.patch.object(cfg, name, self.dir)
            patch.start()
            self.addCleanup(patch.stop)
        self.settings = cfg.Settings(steam_path=str(self.dir), steam_id="76561197960265729", skip_above_hours=26)
        self.keeper = rank_hunter.Keeper(lambda: self.dir / rank_hunter.FILE)

    def snap(self, **blocks):
        return rd.snapshot(self.settings, "de", GAMES, set(), self.keeper, **blocks)

    def test_overview(self):
        price_target.save_own(self.dir / price_target.OWN_FILE_NAME, {10: 20.0, 20: 5.0})
        d = rd.overview(self.snap(tripwire={"state": "ok"}))
        self.assertEqual((d["stats"]["games"], d["stats"]["played"], d["stats"]["hours"]), (3, 2, 11.0))
        self.assertEqual(d["stats"]["recent_hours"], 1.5)
        self.assertEqual(sum(b["count"] for b in d["stats"]["buckets"]), 3)
        self.assertEqual([g["appid"] for g in d["stats"]["top"]], [10, 30])
        self.assertEqual(d["stats"]["value"]["chosen"], 25.0)
        self.assertEqual(d["stats"]["value"]["unplayed"], 5.0)
        self.assertEqual(d["stats"]["worst"][0]["per_hour"], 2.0)
        self.assertGreater(len(d["rank"]["steps"]), 0)
        self.assertEqual((d["rank"]["total_hours"], d["rank"]["running"], d["rank"]["games"]), (11.0, 0, 3))
        self.assertEqual((d["rank"]["paid"]["total_hours"], d["rank"]["paid"]["games"]), (10.0, 2))
        self.assertIsNone(d["rank"]["ladder"])
        self.assertEqual(d["tripwire"], {"state": "ok"})
        self.assertEqual(d["schedule"], {"enabled": False, "rules": 0, "modes": {}})

    def test_rank_counts_on_at_the_phone(self):
        """v2.4.9: the total and how many games add to each total right now."""
        self.keeper.save_ladder(self.settings.steam_id, rank_hunter.Ladder(at=7.0, hours=8.126))
        self.settings.rank_ladder = True
        games = [Game(10, "Alpha", 601), *GAMES[1:]]
        rank = rd.overview(rd.snapshot(self.settings, "de", games, set(), self.keeper, frozenset({10, 30})))["rank"]
        self.assertEqual((rank["total_hours"], rank["running"], rank["paid"]), (round(11 + 1 / 60, 12), 2, None))
        self.assertEqual((rank["decimals"], rank["split"], rank["rate"]), (3, True, 10))
        self.assertEqual(rank["ladder"], {"at": 7, "hours": 8.13})
        for at, place in ((7 * 86400, 8800), (8 * 86400, 8685)):
            self.keeper.save_ladder(self.settings.steam_id, rank_hunter.Ladder(at=at, hours=at / 3600, country=place, world=0))
        ladder = rd.overview(self.snap())["rank"]["ladder"]
        self.assertEqual((ladder["area"], ladder["measured"]), ("country", 7 * 86400))
        self.assertEqual(ladder["ranks"], [{"area": "country", "place": 8685, "gain": 115, "since": 7 * 86400}])
        self.assertEqual([(x["place"], x["ahead"]) for x in ladder["next"]], [(8650, 35), (8600, 85), (8550, 135), (8500, 185), (8450, 235)])
        self.assertGreater(ladder["next"][0]["days"], 0)
        self.assertEqual(ladder["areas"], {"country": {"measured": ladder["measured"], "next": ladder["next"]}})      # v3.0.0
        self.assertIsNone(rd.overview(self.snap())["rank"]["ladder_ask"])       # v3.0.0: no key, no button
        self.settings.ladder_key = "abcdefgh12345678"
        self.assertEqual(rd.overview(self.snap())["rank"]["ladder_ask"],
                         {"busy": False, "error": "", "wait": 0, "fresh_at": 0, "requests": 0, "most": 1000, "rereads": True})
        self.settings.rank_ladder_patron = True             # v4.0.7
        self.assertFalse(rd.overview(self.snap())["rank"]["ladder_ask"]["rereads"])
        self.assertIn("action:ladder_load", rs.CAPABILITIES)
        self.settings.ladder_key = ""
        # v4.0.7: the whole ranking for the phone
        own, now = self.settings.steam_id, 9e8
        world = tuple(rank_hunter.Player(str(n), f"Player {n}", 50000.0 - n) for n in range(1, 251))
        home = (rank_hunter.Player("a", "Anna", 900.0), rank_hunter.Player(own, "Me", 500.0))
        self.keeper.save_ladder(own, rank_hunter.Ladder(now, 500.0, 9000, 0, 2, "DE", "world", world, now - 86400, {"1": 49975.0},
                                                        others={"country": rank_hunter.Ladder(now, area="country", players=home)}))
        got = ladder_list.answer(self.snap(), {"area": "world", "offset": "200", "limit": "999"})
        self.assertEqual((got["at"], got["areas"], got["names"], got["total"], len(got["items"]), got["missing"]), (int(now), ["country", "world"], 250, 250, 50, 49250.0))
        self.assertEqual(ladder_list.answer(self.snap(), {"area": "world", "q": "player 1", "limit": "1"})["items"],
                         [{"place": 1, "id": "1", "name": "Player 1", "hours": 49999.0, "gap": 49499.0, "speed": 24.0, "me": False}])
        got = ladder_list.answer(self.snap(), {"area": "region"})       # nobody is named there
        self.assertEqual((got["area"], got["missing"], [(r["gap"], r["speed"], r["me"]) for r in got["items"]]), ("country", 0.0, [(400.0, None, False), (0.0, None, True)]))
        self.keeper.save_ladder(own, rank_hunter.Ladder(now, 0.0, area="world", players=world))     # a private profile: no own hours
        got = ladder_list.answer(self.snap(), {"limit": "1"})
        self.assertEqual((got["area"], got["missing"], got["items"][0]["gap"]), ("world", 0.0, None))
        self.settings.rank_ladder = False
        self.assertEqual(ladder_list.answer(self.snap(), {})["items"], [])
        self.assertIn("ladder", rs.CAPABILITIES)
        self.settings.rank_decimals = 5
        price_target.save_own(self.dir / price_target.OWN_FILE_NAME, {10: 20.0})
        rank = rd.overview(self.snap())["rank"]
        self.assertEqual((rank["decimals"], rank["paid"]["decimals"]), (5, 5))
        self.assertIsNone(rank["known"])
        cache = profile_features.ProfileFeaturesCache(self.dir / rank_engine.PROFILE_FILE)
        cache.put(30, profile_features.LIMITED)
        cache.save()
        rank = rd.overview(self.snap())["rank"]
        self.assertEqual((rank["known"]["total_hours"], rank["known"]["left_out"], rank["known"]["decimals"]), (10.0, 1, 5))
        self.settings.rank_decimals = 99       # config.json edited by hand
        self.assertEqual(rd.overview(self.snap())["rank"]["decimals"], 20)

    def test_empty_library(self):
        d = rd.overview(rd.snapshot(self.settings, "en", None, set(), self.keeper))
        self.assertIsNone(d["stats"])
        self.assertIsNone(d["rank"])

    def test_one_game(self):
        snap = self.snap()
        snap.rows["playtime"] = {"hours": 12.5, "state": "running"}
        price_target.save_own(self.dir / price_target.OWN_FILE_NAME, {10: 25.0})
        g = rd.game(snap, 10)
        self.assertEqual((g["name"], g["hours"], g["recent_hours"]), ("Alpha", 12.5, 1.5))
        self.assertEqual((g["price"]["own"], g["price"]["per_hour"]), (25.0, 2.0))
        self.assertEqual(g["playtime"]["run"], None)
        self.assertIsNone(g["achievements"])
        self.assertIsNone(rd.game(snap, 20)["price"])
        self.assertIsNone(rd.game(snap, 99))

    def test_players_to_catch_up_with(self):
        self.assertIsNone(rd.game(self.snap(), 10)["chase"])
        self.settings.chase_rivals = {"10": [{"name": "Place 1", "id": "", "day": 6.0, "weeks": None, "log": [[int(time.time()), 1000.0]]}]}
        self.settings.chase_nonstop, self.settings.chase_lead = False, 0
        snap = self.snap()
        snap.rows["playtime"] = {"hours": 100.0, "state": "running"}
        got = rd.game(snap, 10)["chase"]
        player, = got["players"]
        self.assertEqual((got["pace"], player["name"], player["hours"], player["gap"], player["pace"]), (24.0, "Place 1", 1000.0, 900.0, 6.0))
        self.assertEqual(player["cases"], [{"case": "still", "kind": "reached", "days": 37.5}, {"case": "same", "kind": "reached", "days": 50.0}])

    def test_schema(self):
        win, lose = rd.parse_schema(SCHEMA, 10, "german")
        self.assertEqual((win["display"], win["desc"], win["hidden"]), ("Sieg", "Win once", False))
        self.assertTrue(win["icon"].endswith("/apps/10/abc.jpg"))
        self.assertTrue(win["icon_locked"].endswith("/apps/10/def.jpg"))
        self.assertEqual((lose["display"], lose["hidden"], lose["icon"]), ("Lose", True, ""))

    def test_achievements_from_the_files_of_steam(self):
        stats = self.dir / "appcache" / "stats"
        stats.mkdir(parents=True)
        (stats / "UserGameStatsSchema_10.bin").write_bytes(SCHEMA)
        asked = []

        def steam(url):
            asked.append(url)
            return {"achievementpercentages": {"achievements": [{"name": "WIN", "percent": 50}, {"name": "LOSE", "percent": 3}]}}

        reader = rd.AchievementReader(steam)
        with mock.patch.object(rd, "find_steam_folder", return_value=self.dir), \
                mock.patch.object(rd.ach_extras, "read_local_times", return_value={"LOSE": 1700000000}):
            got = reader.read(self.settings, "de", 10)
            reader.read(self.settings, "de", 10)
        self.assertEqual([(a["name"], a["unlocked"], a["time"], a["percent"]) for a in got["items"]],
                         [("LOSE", True, 1700000000, 3.0), ("WIN", False, 0, 50.0)])
        self.assertEqual((got["error"], len(asked)), ("", 1))

    def test_achievements_from_the_web_and_without_anything(self):
        def steam(url):
            if "GetSchemaForGame" in url:
                return {"game": {"availableGameStats": {"achievements": [
                    {"name": "A", "displayName": "Eins", "hidden": 1, "icon": "https://x/y/1.jpg"}]}}}
            raise rd.ach_extras.SourceError("private")

        with mock.patch.object(rd, "find_steam_folder", return_value=None):
            self.assertEqual(rd.AchievementReader(steam).read(self.settings, "de", 10)["error"], "no_data")
            self.settings.api_key = "SECRET"
            got = rd.AchievementReader(steam).read(self.settings, "de", 10)
        self.assertEqual((got["error"], got["items"][0]["display"], got["items"][0]["unlocked"]), ("private", "Eins", None))
        self.assertNotIn("SECRET", str(got))

    def test_over_the_line_and_off_the_window_thread(self):
        test, seen = self, []

        class Window:
            def remote_status(self):
                return {}

            def remote_snapshot(self, appid=0):
                seen.append(threading.current_thread().name)
                return test.snap(tripwire={"state": "ok"})

        def on_window(job):
            threading.Thread(target=job, name="window").start()

        server = rs.RemoteServer(rs.UiThreadBridge(Window(), on_window), version="2.0.5")
        port = free_port()
        server.start(port, "ABCD2345", host="127.0.0.1")
        try:
            self.assertEqual(call(port, "GET", "/api/v1/details", "ABCD2345")[1]["stats"]["games"], 3)
            self.assertEqual(call(port, "GET", "/api/v1/game?appid=20", "ABCD2345")[1]["name"], "Beta")
            self.assertEqual(call(port, "GET", "/api/v1/game?appid=99", "ABCD2345")[0], 404)
            self.assertEqual(call(port, "GET", "/api/v1/achievements?appid=99", "ABCD2345")[0], 404)
            self.assertEqual(call(port, "GET", "/api/v1/details")[0], 401)
        finally:
            server.stop()
        self.assertEqual(set(seen), {"window"})
        self.assertLessEqual({"game", "achievements", "details"}, set(rs.CAPABILITIES))


if __name__ == "__main__":
    unittest.main()
