"""The comparison with friends for the phone (v3.2.1), ``GET /api/v1/friends``. Never asks Steam."""
from __future__ import annotations

import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "packaging")]

from steam_idle import cache_store, config as cfg, friend_hours as fh, phones as ph, remote_friends as rf, remote_server as rs  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

from tests.test_friend_hours import ANNA, BEN, CARL, ME, Fake, played  # noqa: E402


class FriendsTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.steam = Fake()
        self.steam.shelves = {ME: played(a10=10, a20=2, a30=5), ANNA: played(a10=20, a20=1, a40=3), BEN: None}
        self.s = cfg.Settings(steam_id=ME, api_key="key", fc_pause=0)
        self.desk = fh.Desk(Path(tmp.name) / fh.DOC_FILE, ME, lambda: self.s, client=self.steam)
        self.addCleanup(self.desk.stop)

    def read(self) -> None:
        self.desk.start()
        self.desk.join()

    def ask(self, **q: str) -> dict:
        out = rf.answer(self.desk, {k.rstrip("_"): v for k, v in q.items()})
        self.assertEqual(json.loads(json.dumps(out)), out)
        return out


class AnswerTests(FriendsTest):
    def test_everybody(self):
        self.read()
        out = self.ask()
        self.assertEqual([(r["name"], r["me"], r["place"], r["state"]) for r in out["items"]],
                         [("Anna", False, 1, "ok"), ("", True, 2, "ok"), ("Ben", False, 0, "private"), ("Carl", False, 0, "private")])
        self.assertEqual((out["view"], out["by"], out["counted"], out["total"]), ("friends", "total", 2, 4))
        self.assertEqual((out["above"]["id"], out["above"]["ahead"], out["me"]["place"], out["below"]), (ANNA, 7 * 60, 2, None))
        self.assertEqual({k: out["reading"][k] for k in ("running", "error", "open", "closed")},
                         {"running": False, "error": "", "open": 1, "closed": 2})

    def test_one_friend(self):
        self.read()
        out = self.ask(view="together", with_=ANNA)
        self.assertEqual((out["friend"]["name"], out["common"], out["more"], out["less"]), ("Anna", 2, 1, 1))
        self.assertEqual([(g["appid"], g["name"], g["mine"], g["theirs"]) for g in out["items"]], [(10, "Ten", 600, 1200), (20, "App 20", 120, 60)])
        self.assertEqual([g["appid"] for g in self.ask(view="together", with_=ANNA, show="ahead")["items"]], [20])
        self.assertEqual([g["appid"] for g in self.ask(view="together", with_=ANNA, show="behind")["items"]], [10])
        self.assertEqual(self.ask(view="together", with_=BEN)["friend"]["state"], "private")
        self.assertIsNone(self.ask(view="together", with_="1")["friend"])

    def test_game_by_game_search_and_pages(self):
        self.read()
        out = self.ask(view="games")
        self.assertEqual([(g["appid"], g["place"], g["owners"], g["best"], g["best_minutes"]) for g in out["items"]],
                         [(10, 2, 2, "Anna", 1200), (20, 1, 2, "Anna", 60)])
        self.assertEqual([g["appid"] for g in self.ask(view="games", q=" TEN ")["items"]], [10])
        second = self.ask(view="games", offset="1", limit="1")
        self.assertEqual((second["total"], second["offset"], [g["appid"] for g in second["items"]]), (2, 1, [20]))
        self.assertEqual(len(self.ask(view="games", offset="-4", limit="x")["items"]), 2)

    def test_hidden_games_have_no_line(self):
        self.read()
        self.assertEqual([g["appid"] for g in rf.answer(self.desk, {"view": "games"}, gone={10})["items"]], [20])
        out = rf.answer(self.desk, {"view": "together", "with": ANNA}, gone={10})
        self.assertEqual(([g["appid"] for g in out["items"]], out["common"]), ([20], 2))      # the sums still count them
        self.assertEqual(rf.answer(self.desk, {"view": "together", "with": ANNA, "show": "behind"}, gone={10})["items"], [])

    def test_the_question_does_not_change_the_options_of_the_pc(self):
        self.read()
        out = self.ask(by="recent", played="1")
        self.assertEqual((out["by"], out["played"]), ("recent", True))
        self.assertEqual((self.s.fc_by, self.s.fc_played), ("total", False))
        self.assertEqual((self.ask(by="money")["by"], self.ask(played="7")["played"]), ("total", False))
        self.s.fc_view = "games"
        self.assertEqual(self.ask()["view"], "games")
        self.s.fc_view = "together"
        self.assertEqual(self.ask()["view"], "friends")

    def test_opening_reads_only_what_is_too_old(self):
        self.ask()
        self.assertEqual(self.steam.asked, [])
        self.ask(open="1")
        self.desk.join()
        self.assertEqual(self.steam.asked, ["list", ME, ANNA, BEN])
        self.ask(open="1")
        self.desk.join()
        self.assertEqual(len(self.steam.asked), 4)
        self.s.fc_open, self.s.fc_hours = False, 1
        self.desk._clock = lambda: time.time() + 9999
        self.ask(open="1")
        self.assertEqual(len(self.steam.asked), 4)

    def test_hidden_people_stay_hidden(self):
        self.read()
        self.s.fc_hidden = [ANNA]
        self.assertNotIn("Anna", json.dumps([self.ask(view=v, with_=ANNA) for v in fh.VIEWS]))

    def test_without_an_account(self):
        out = rf.answer(None, {"open": "1"}, False)
        self.assertEqual((out["reading"]["error"], out["items"], out["total"]), ("key", [], 0))

    def test_actions(self):
        t = Translator("en")
        self.assertFalse(rf.action(None, "friends_load", {}, True, t)["ok"])
        self.assertFalse(rf.action(self.desk, "friends_load", {}, False, t)["ok"])
        self.assertTrue(rf.action(self.desk, "friends_load", {}, True, t)["ok"])
        self.desk.join()
        self.steam.asked.clear()
        self.assertTrue(rf.action(self.desk, "friends_load", {"with": ANNA}, True, t)["ok"])
        self.desk.join()
        self.assertEqual(self.steam.asked, [ANNA])
        self.assertFalse(rf.action(self.desk, "friends_load", {"with": "76561198999999999"}, True, t)["ok"])
        self.assertTrue(rf.action(self.desk, "friends_stop", {}, True, t)["ok"])
        self.assertFalse(rf.action(self.desk, "friends_eat", {}, True, t)["ok"])


class SeatTests(FriendsTest):
    def test_one_desk_for_everybody_and_a_new_one_for_another_account(self):
        seat = fh.Seat(lambda: self.s, tuple, lambda: self.desk.book.path)
        found: list = []
        threads = [threading.Thread(target=lambda: found.append(seat.get())) for _ in range(8)]
        for th in threads:
            th.start()
        for th in threads:
            th.join()
        self.assertEqual(len({id(d) for d in found}), 1)
        self.s.steam_id = f" {BEN} "
        self.assertEqual(seat.get().me, BEN)
        self.assertFalse(seat.running)
        self.s.steam_id = ""
        self.assertIsNone(seat.get())
        seat.stop()


class RightsTests(FriendsTest):
    def server(self, encrypted: bool = True, **settings):
        for key, value in settings.items():
            setattr(self.s, key, value)
        me = SimpleNamespace(encrypted=encrypted, bridge=SimpleNamespace(remote_friends=lambda ask: {}),
                             phones=SimpleNamespace(options=lambda: ph.rights_from(self.s)))
        return [rs.RemoteServer.may_friends(me, ph.Who("x", role)) for role in ph.ROLES]

    def test_who_may_look(self):
        self.assertEqual(self.server(), [True, True, True])
        self.assertEqual(self.server(remote_friends="control"), [False, True, True])
        self.assertEqual(self.server(remote_friends="admin"), [False, False, True])
        self.assertEqual(self.server(remote_friends="off"), [False, False, False])
        self.assertEqual(self.server(encrypted=False, remote_friends="all"), [False, False, False])

    def test_a_broken_setting_becomes_the_default(self):
        self.assertEqual(ph.rights_from({"remote_friends": ["off"]})["remote_friends"], "all")
        self.assertEqual(ph.rights_from({"remote_friends": "off"})["remote_friends"], "off")


class LineTests(FriendsTest):
    """Through the real server."""

    code = "ABCD2345"

    def call(self, server, path, body=None):
        from tests.test_remote_server import call
        return call(server.port, "GET" if body is None else "POST", path, self.code, body)

    def test_over_an_open_line_nothing_goes_out(self):
        from tests.test_remote_server import free_port
        self.read()
        bridge = SimpleNamespace(remote_status=lambda: {}, remote_friends=lambda ask: rf.answer(self.desk, ask),
                                 remote_action=lambda action, body: rf.action(self.desk, action, body, True, Translator("en")))
        server = rs.RemoteServer(bridge, version="0")
        server.start(free_port(), self.code, host="127.0.0.1")
        self.addCleanup(server.stop)
        status, body = self.call(server, "/api/v1/friends")
        self.assertEqual(status, 403)
        self.assertNotIn("Anna", str(body))
        self.assertEqual(self.call(server, "/api/v1/action", {"action": "friends_load"})[0], 403)
        self.assertEqual(self.call(server, "/api/v1/status")[1]["me"]["friends"], False)
        with mock.patch.object(type(server), "encrypted", True):
            status, body = self.call(server, f"/api/v1/friends?view=together&with={ANNA}&q=ten")
            self.assertEqual((status, body["friend"]["name"], body["total"]), (200, "Anna", 1))
            self.assertEqual(self.call(server, "/api/v1/action", {"action": "friends_stop"})[0], 200)


class TextTests(unittest.TestCase):
    def test_the_phone_apps_have_the_texts(self):
        import friends_l10n
        for path in friends_l10n.PHONE.glob("*.tsv"):
            have = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith(friends_l10n.OURS)]
            self.assertEqual(have, friends_l10n.rows(path.stem), f"{path.name}: run python packaging/friends_l10n.py")


if __name__ == "__main__":
    unittest.main()
