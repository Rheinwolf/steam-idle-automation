"""The achievements of the friends for the phone (v3.2.6), ``GET /api/v1/friend_ach``. Never asks Steam."""
from __future__ import annotations

import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, friend_achievements as fa, friend_hours as fh, market as mk, phones as ph
from steam_idle import remote_friend_ach as rfa, remote_friends as rf, remote_server as rs
from steam_idle.i18n import Translator

from tests.test_friend_achievements import FakeStats
from tests.test_friend_hours import ANNA, BEN, CARL, ME, Fake, played


class AchTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        people, self.steam = Fake(), FakeStats()
        people.shelves = {ME: played(a10=10, a20=2, a30=5), ANNA: played(a10=20, a20=1, a40=3), BEN: None}
        self.steam.have = {ME: {10: 3, 20: 5, 30: 1}, ANNA: {10: 7, 20: 1}, BEN: {}, CARL: {}}
        self.s = cfg.Settings(steam_id=ME, api_key="key", fc_pause=0, fa_pause=0)
        hours = fh.Desk(Path(tmp.name) / fh.DOC_FILE, ME, lambda: self.s, client=people)
        self.desk = fa.Desk(Path(tmp.name) / fa.DOC_FILE, hours, lambda: self.s, client=self.steam)
        self.addCleanup(self.desk.stop)

    def read(self) -> None:
        self.desk.start()
        self.desk.join()

    def ask(self, gone=(), **q: str) -> dict:
        out = rfa.answer(self.desk, {k.rstrip("_"): v for k, v in q.items()}, gone=gone)
        self.assertEqual(json.loads(json.dumps(out)), out)
        return out

    def game(self, **q: str) -> dict:
        for _ in range(500):
            out = self.ask(view="game", **q)
            if not out["loading"]:
                return out
            q.pop("again", None)
            time.sleep(0.01)
        self.fail("still loading")


class AnswerTests(AchTest):
    def test_everybody(self):
        self.read()
        out = self.ask()
        self.assertEqual([(r["name"], r["me"], r["place"], r["unlocked"], r["state"]) for r in out["items"][:2]],
                         [("", True, 1, 9, "ok"), ("Anna", False, 2, 8, "ok")])
        self.assertEqual((out["view"], out["by"], out["counted"], out["above"], out["below"]["ahead"]), ("friends", "unlocked", 2, None, -1))
        self.assertEqual({k: out["reading"][k] for k in ("running", "error", "open", "closed")}, {"running": False, "error": "", "open": 1, "closed": 2})
        self.assertEqual(self.ask(by="average")["by"], "average")
        self.assertEqual((self.ask(by="money")["by"], self.s.fa_by), ("unlocked", "unlocked"))

    def test_private_friends_follow_the_option_of_the_pc(self):
        self.read()
        self.s.fc_private = False
        self.assertEqual(self.ask()["total"], 2)

    def test_one_friend(self):
        self.read()
        out = self.ask(view="together", with_=ANNA)
        self.assertEqual((out["friend"]["name"], out["common"], out["more"], out["less"]), ("Anna", 2, 1, 1))
        self.assertEqual([(g["appid"], g["total_ach"], g["mine"], g["theirs"]) for g in out["items"]], [(10, 10, 3, 7), (20, 40, 5, 1)])
        self.assertEqual([g["appid"] for g in self.ask(view="together", with_=ANNA, show="ahead")["items"]], [20])
        self.assertEqual([g["appid"] for g in self.ask(view="together", with_=ANNA, show="behind")["items"]], [10])
        self.assertEqual(self.ask(view="together", with_=BEN)["friend"]["state"], "private")
        self.assertIsNone(self.ask(view="together", with_="1")["friend"])

    def test_game_by_game_search_pages_and_hidden_games(self):
        self.read()
        out = self.ask(view="games")
        self.assertEqual([(g["appid"], g["place"], g["owners"], g["best"], g["best_count"], g["best_id"]) for g in out["items"]],
                         [(10, 2, 2, "Anna", 7, ANNA), (20, 1, 2, "Anna", 1, ANNA)])
        self.assertEqual([g["appid"] for g in self.ask(view="games", q=" TEN ")["items"]], [10])
        second = self.ask(view="games", offset="1", limit="1")
        self.assertEqual((second["total"], [g["appid"] for g in second["items"]]), (2, [20]))
        self.assertEqual([g["appid"] for g in self.ask(gone={10}, view="games")["items"]], [20])
        hidden = self.ask(gone={10}, view="together", with_=ANNA)
        self.assertEqual(([g["appid"] for g in hidden["items"]], hidden["common"]), ([20], 2))

    def test_opening_reads_only_what_is_too_old(self):
        self.ask()
        self.assertEqual(self.steam.asked, [])
        self.ask(open="1")
        self.desk.join()
        asked = len(self.steam.asked)
        self.assertGreater(asked, 0)
        self.ask(open="1")
        self.desk.join()
        self.assertEqual(len(self.steam.asked), asked)

    def test_without_an_account(self):
        for view in ("", "game"):
            out = rfa.answer(None, {"open": "1", "view": view}, False)
            self.assertEqual((out["reading"]["error"], out["items"], out["total"]), ("key", [], 0))

    def test_actions(self):
        t = Translator("en")

        def do(name, body=None, key=True):
            return rf.action(self.desk, name, body or {}, key, t, "friend_ach_")["ok"]
        self.assertFalse(do("friend_ach_load", key=False))
        self.assertTrue(do("friend_ach_load"))
        self.desk.join()
        self.steam.asked.clear()
        self.assertTrue(do("friend_ach_load", {"with": ANNA}))
        self.desk.join()
        self.assertEqual({who for who, _ in self.steam.asked}, {ANNA})
        self.assertFalse(do("friend_ach_load", {"with": "76561198999999999"}))
        self.assertTrue(do("friend_ach_stop"))
        self.assertFalse(do("friends_load"))


class GameTests(AchTest):
    def setUp(self) -> None:
        super().setUp()
        self.read()
        self.steam.asked.clear()
        self.steam.achievements = mock.Mock(return_value=[
            fa.Achievement("A", "First", "Do it", False, 50.0), fa.Achievement("B", "Second", "Psst", True, 5.0), fa.Achievement("C", "Third", "", False, 1.0)])
        self.steam.single = {(ME, 10): {"A": 5}, (ANNA, 10): {"A": 7, "B": 0}}

    def test_every_achievement_and_no_waiting(self):
        self.assertTrue(self.ask(view="game", appid="10")["loading"])
        out = self.game(appid="10")
        self.assertEqual((out["name"], out["friend"]["name"], out["all"], out["mine"], out["theirs"], out["both"], out["error"]),
                         ("Ten", "Anna", 3, 1, 2, 1, ""))
        self.assertEqual([(r["name"], r["mine"], r["theirs"]) for r in out["items"]], [("Second", -1, 0), ("Third", -1, -1), ("First", 5, 7)])
        self.assertEqual(out["friends"], [{"id": ANNA, "name": "Anna", "unlocked": 7}])
        self.assertEqual([r["name"] for r in self.game(appid="10", has="both")["items"]], ["First"])
        self.assertEqual(self.steam.achievements.call_count, 1)
        self.game(appid="10", again="1")
        self.assertEqual(self.steam.achievements.call_count, 2)

    def test_hidden_texts_stay_on_the_pc(self):
        self.assertNotIn("Psst", json.dumps(self.game(appid="10")))
        self.assertTrue(self.game(appid="10")["items"][0]["secret"])
        self.s.fa_secret = True
        self.assertIn("Psst", json.dumps(self.game(appid="10")))

    def test_the_language_of_the_phone(self):
        self.game(appid="10", lang="de")
        self.steam.achievements.assert_called_with(10, "german")
        self.game(appid="10", lang="xx")
        self.steam.achievements.assert_called_with(10, "english")

    def test_only_games_and_friends_that_are_known(self):
        for appid in ("", "-10", "x", "999", "9" * 40, "²"):
            out = self.game(appid=appid)
            self.assertEqual((out["friend"], out["all"], out["items"]), (None, 0, []), appid)
        self.assertEqual(self.game(appid="10", with_=BEN)["friend"]["id"], ANNA)      # shows nothing, so the first who does
        self.assertEqual({c.args[0] for c in self.steam.achievements.call_args_list}, {10})

    def test_an_error_stays_until_somebody_asks_again(self):
        self.steam.achievements.side_effect = mk.MarketError("limit")
        self.assertEqual(self.game(appid="10")["error"], "limit")
        self.assertEqual(self.game(appid="10")["error"], "limit")
        self.assertEqual(self.steam.achievements.call_count, 1)
        self.steam.achievements.side_effect = None
        self.assertEqual(self.game(appid="10", again="1")["error"], "")
        self.steam.achievements.side_effect = RuntimeError("odd")
        with mock.patch("threading.excepthook"):
            self.assertEqual(self.game(appid="10", again="1")["error"], "unknown")

    def test_steam_is_not_flooded(self):
        go = threading.Event()
        self.addCleanup(go.set)
        with mock.patch.object(self.desk, "look", side_effect=lambda appid, *_: go.wait(5) and fa.Game(appid)) as look:
            for appid in range(1, 20):
                self.assertIsNone(self.desk.peek(appid, ANNA, "english"))
            self.assertEqual(look.call_count, fa.LOOKING)
            go.set()
            for appid in range(1, 40):
                for _ in range(500):
                    if self.desk.peek(appid, ANNA, "english") is not None:
                        break
                    time.sleep(0.01)
            self.assertLessEqual(len(self.desk._looks), fa.LOOKS)

    def test_closed_profiles_are_named(self):
        self.steam.single = {}
        self.steam.unlocked = lambda who, appid: None
        out = self.game(appid="10")
        self.assertEqual((out["mine_closed"], out["theirs_closed"], out["mine"]), (True, True, 0))


class RightsTests(AchTest):
    def who(self, encrypted: bool = True, **settings):
        s = cfg.Settings(**settings)
        server = rs.RemoteServer(SimpleNamespace(remote_friends=dict, remote_friend_ach=dict), version="0", phones=SimpleNamespace(options=lambda: ph.rights_from(s)))
        with mock.patch.object(rs.RemoteServer, "encrypted", encrypted):
            return [server.may_friend_ach(ph.Who("x", role)) for role in ph.ROLES]

    def test_who_may_look(self):
        self.assertEqual(self.who(), [True, True, True])
        self.assertEqual(self.who(encrypted=False), [False, False, False])
        self.assertEqual(self.who(remote_friends="off"), [False, False, False])          # nobody gets names after an update who had said no
        self.assertEqual(self.who(remote_friends="admin"), [False, False, True])
        self.assertEqual(self.who(remote_friends="off", remote_friend_achievements="control"), [False, True, True])
        self.assertEqual(self.who(remote_friend_achievements="off"), [False, False, False])
        self.assertEqual(ph.rights_from({"remote_friend_achievements": ["off"]})["remote_friend_achievements"], "same")

    def test_through_the_server(self):
        from tests.test_remote_server import call, free_port
        self.read()
        bridge = SimpleNamespace(remote_status=lambda: {}, remote_friend_ach=lambda ask: rfa.answer(self.desk, ask),
                                 remote_action=lambda action, body: rf.action(self.desk, action, body, True, Translator("en"), "friend_ach_"))
        server, code = rs.RemoteServer(bridge, version="0"), "ABCD2345"
        server.start(free_port(), code, host="127.0.0.1")
        self.addCleanup(server.stop)
        status, body = call(server.port, "GET", "/api/v1/friend_ach", code)
        self.assertEqual(status, 403)
        self.assertNotIn("Anna", str(body))
        self.assertEqual(call(server.port, "POST", "/api/v1/action", code, {"action": "friend_ach_load"})[0], 403)
        self.assertIs(call(server.port, "GET", "/api/v1/status", code)[1]["me"]["friend_ach"], False)
        with mock.patch.object(type(server), "encrypted", True):
            status, body = call(server.port, "GET", f"/api/v1/friend_ach?view=together&with={ANNA}&q=ten", code)
            self.assertEqual((status, body["friend"]["name"], body["total"]), (200, "Anna", 1))
            self.assertEqual(call(server.port, "POST", "/api/v1/action", code, {"action": "friend_ach_stop"})[0], 200)


if __name__ == "__main__":
    unittest.main()
