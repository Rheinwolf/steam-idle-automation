"""The desk that keeps the news up to date (v3.2.4), with an invented Steam."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, game_news as gn
from steam_idle.game_news_desk import FIRST_SECONDS, NewsDesk, SETTLED
from steam_idle.i18n import Translator
from steam_idle.outlets import KINDS

from tests.test_game_news import DAY, NOW, answer, raw


class DeskTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.settings = cfg.Settings(language="en", gn_bundle=0)
        self.now, self.asked, self.told, self.lines = NOW, [], [], []
        self.steam: dict[int, list] = {1: [raw("1", "Hello", NOW - DAY)], 2: [raw("2", "Update 1", NOW - 2 * DAY)]}
        self.fail = ""
        self.games = [SimpleNamespace(appid=1, name="Alpha", playtime_minutes=100, recent_minutes=60),
                      SimpleNamespace(appid=2, name="Beta", playtime_minutes=0, recent_minutes=0)]
        self.desk = NewsDesk(lambda: self.settings, lambda: Translator("en"), games=lambda: self.games, log=self.lines.append,
                             post=lambda fn: fn(), changed=lambda: None, desktop=lambda t, x: self.told.append(("pc", x)),
                             phone=lambda t, x, p: self.told.append(("phone", x, p)), out=lambda t, x, p: self.told.append(("out", x, p)),
                             get=self.get, clock=lambda: self.now)
        self.desk._rules = lambda s: {**gn.options_from(s), "gn_pause": 0}
        self.addCleanup(self.desk.stop, 2)
        self.ticks = 0.0

    def get(self, url: str) -> bytes:
        appid = int(url.partition("appid=")[2].partition("&")[0])
        self.asked.append(appid)
        if self.fail:
            raise gn.SourceError(self.fail)
        return answer(*self.steam.get(appid, []))

    def round(self, hours: float = 0) -> None:
        self.now += hours * 3600
        self.ticks += FIRST_SECONDS + 100
        self.desk.tick(self.ticks)
        thread = self.desk._thread
        if thread is not None:
            thread.join(5)

    def test_waits_after_the_start_then_reads_and_tells_only_what_is_new(self):
        self.desk.tick(0.0)
        self.assertEqual(self.asked, [])
        self.round()
        self.assertEqual(self.asked, [1, 2], "what is played comes first")
        self.assertEqual((self.told, len(self.desk.rows())), ([], 2))
        self.round(1)
        self.assertEqual(len(self.asked), 2, "nothing is due yet")
        self.steam[1].insert(0, raw("3", "Update 2", self.now))
        self.settings.gn_notify = "recent"
        self.round(6)
        self.assertEqual(self.asked[2:], [1])
        self.assertIn(("pc", "Alpha: Update 2"), self.told)
        phone = next(x for x in self.told if x[0] == "phone")
        self.assertNotIn("Alpha", phone[2], "the short form carries no names")
        self.assertTrue(any("Alpha" in line for line in self.lines))

    def test_bundles_and_forgets_what_was_read_meanwhile(self):
        self.settings.gn_notify, self.settings.gn_bundle = "all", 60
        self.desk.tick(0.0)
        self.round()
        self.steam[1].insert(0, raw("3", "Update 2", self.now))
        self.round(7)
        self.assertEqual(sum(x[0] == "pc" for x in self.told), 1)
        self.steam[1].insert(0, raw("4", "Update 3", self.now + 100))
        self.steam[1].insert(0, raw("5", "Update 4", self.now + 101))
        self.settings.gn_hours_recent = 1
        # the message of the hour is out, the next ones wait
        self.desk._told_at = self.now + 3600 - 1
        self.round(1)
        self.assertEqual(sum(x[0] == "pc" for x in self.told), 1)
        self.desk.set_read([p for p in self.desk._waiting.values() if p.gid == "4"])
        self.round(1)
        self.assertEqual([x[1] for x in self.told if x[0] == "pc"][1:], ["Alpha: Update 4"])

    def test_gives_way_when_steam_refuses(self):
        self.fail = gn.BUSY
        self.desk.tick(0.0)
        self.round()
        self.assertEqual((len(self.asked), self.desk.error), (1, gn.BUSY))
        self.round(0.5)
        self.assertEqual(len(self.asked), 1)
        self.round(0.6)
        self.assertEqual(len(self.asked), 2)
        self.round(1.5)
        self.assertEqual(len(self.asked), 2, "twice as long after the second refusal")
        self.fail = ""
        self.round(1)
        self.assertEqual((len(self.asked), self.desk.error), (4, ""))

    def test_never_more_questions_an_hour_than_allowed(self):
        self.settings.gn_most_hour = 10
        self.games = [SimpleNamespace(appid=a, name=f"G{a}", playtime_minutes=0, recent_minutes=0) for a in range(1, 60)]
        self.desk.tick(0.0)
        for _ in range(4):
            self.round(0.1)
        self.assertEqual(len(self.asked), 10)
        self.round(1)
        self.assertEqual(len(self.asked), 20)

    def test_off_means_off_but_look_now_works(self):
        self.settings.gn_on = False
        self.desk.tick(0.0)
        self.round()
        self.assertEqual(self.asked, [])
        self.assertTrue(self.desk.start())
        self.desk._thread and self.desk._thread.join(5)
        self.assertEqual(self.asked, [1, 2])

    def test_read_marks(self):
        self.steam[1].append(raw("0", "Older", NOW - SETTLED - DAY))
        self.desk.tick(0.0)
        self.round()
        self.assertEqual(self.desk.unread(), 2, "what is older than two weeks counts as read at the first start")
        old = next(r.post for r in self.desk.rows() if r.post.gid == "0")
        self.desk.set_read([old], False)
        self.assertEqual(self.desk.unread(), 3)
        self.desk.read_all()
        self.assertEqual(self.desk.unread(), 0)

    def test_phone_list_article_and_commands(self):
        self.desk.tick(0.0)
        self.round()
        got = self.desk.answer(limit=1)
        self.assertEqual((got["total"], got["unread"], [i["id"] for i in got["items"]]), (2, 2, ["1"]))
        self.assertEqual(self.desk.answer(offset=1)["items"][0]["game"], "Beta")
        self.assertFalse(self.desk.answer(appid=99)["ok"], "only own games")
        self.assertEqual(self.desk.answer(appid=2)["total"], 1)
        status, text = self.desk.answer_article(1, "1")
        self.assertEqual((status, text["blocks"], text["title"]), (200, [["p", "Text"]], "Hello"))
        self.assertEqual(self.desk.answer_article(1, "77")[0], 404)
        self.assertTrue(self.desk.change({"do": "read", "appid": 1, "id": "1"})["ok"])
        self.assertEqual(self.desk.unread(), 1)
        self.assertTrue(self.desk.change({"do": "star", "appid": 2})["ok"])
        self.assertEqual([i["id"] for i in self.desk.answer(stars=True)["items"]], ["2"])
        self.assertTrue(self.desk.change({"do": "read", "all": True})["ok"])
        self.assertEqual(self.desk.unread(), 0)
        for bad in ({}, {"do": "delete"}, {"do": "star", "appid": 99}, {"do": "star", "appid": True}, {"do": "read", "appid": 1, "id": "9"}):
            self.assertFalse(self.desk.change(bad)["ok"], bad)

    def test_over_the_line(self):
        from steam_idle import phones as ph, remote_server as rs
        from tests.test_remote_server import call, free_port
        self.desk.tick(0.0)
        self.round()
        port = free_port()
        server = rs.RemoteServer(rs.UiThreadBridge(SimpleNamespace(remote_news=lambda: self.desk), lambda fn: fn()), version="3.2.4")
        server.start(port, "TESTTEST", host="127.0.0.1")
        self.addCleanup(server.stop)

        def ask(method: str, path: str, body=None):
            return call(port, method, "/api/v1/news" + path, "TESTTEST", body)
        code, d = ask("GET", "?view=patch&limit=5")
        self.assertEqual((code, [i["id"] for i in d["items"]]), (200, ["2"]))
        self.assertEqual(ask("GET", "?q=hell")[1]["total"], 1)
        self.assertEqual(ask("GET", "?appid=99")[0], 404)
        self.assertEqual(ask("GET", "?appid=1&id=1")[1]["blocks"], [["p", "Text"]])
        self.assertEqual(ask("GET", "?appid=1&id=77")[0], 404)
        self.desk._articles.clear()
        self.fail = gn.NET
        self.assertEqual(ask("GET", "?appid=1&id=1")[1]["code"], "net")
        self.assertEqual(ask("POST", "", {"do": "star", "appid": 1})[0], 200)
        self.assertEqual(ask("POST", "", {"do": "nonsense"})[0], 400)
        self.assertEqual(call(port, "GET", "/api/v1/news")[0], 401)
        self.assertIn("news", rs.CAPABILITIES)
        with mock.patch.object(rs.ph, "may", lambda _role, right: right != ph.CONTROL):        # a phone that may only look
            self.assertEqual(ask("POST", "", {"do": "read", "appid": 1, "id": "1"})[0], 200)
            for body in ({"do": "star", "appid": 2}, {"do": "look"}, {}):
                self.assertEqual(ask("POST", "", body)[0], 403, body)

    def test_hidden_games_are_not_asked(self):
        self.desk.set_hidden(1, True)
        self.desk.tick(0.0)
        self.round()
        self.assertEqual(self.asked, [2])
        self.desk.show_all()
        self.assertFalse(self.desk.is_hidden(1))

    def test_games_hidden_everywhere_stay_out_of_the_phone_list(self):
        self.desk.tick(0.0)
        self.round()
        self.settings.hidden_games = [1]
        got = self.desk.answer()
        self.assertEqual((got["total"], got["unread"], [i["id"] for i in got["items"]]), (1, 1, ["2"]))
        self.assertEqual(self.desk.answer(appid=1)["total"], 1, "its own page still has them")
        self.settings.hide_places = ["library"]
        self.assertEqual(self.desk.answer()["total"], 2)

    def test_is_a_kind_of_message_everywhere(self):
        self.assertEqual(KINDS["news"], "gn_title")
        for key in ("out_discord_tell", "out_telegram_tell", "out_home_tell", "out_web_tell"):
            self.assertIn("news", getattr(cfg.Settings(), key))


if __name__ == "__main__":
    unittest.main()
