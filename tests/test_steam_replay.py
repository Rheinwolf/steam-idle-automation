"""Steam Replay: who asks, what is read from the answer, and what is said when there is none. No network."""
import base64
import calendar
import io
import json
import time
import unittest
import urllib.error
import urllib.parse
from types import SimpleNamespace

from steam_idle import idle_review as ir, steam_replay as sr

ME = "76561198000000001"


def month(m, seconds):
    return {"rtime_month": calendar.timegm((2026, m, 1, 0, 0, 0)), "stats": {"total_playtime_seconds": seconds}}


def answer(year=2026):
    """The shape of a real answer of 25 December 2026, with invented numbers."""
    return {"response": {"stats": {
        "account_id": 1, "year": year, "privacy_state": 1,
        "playtime_stats": {
            "total_stats": {"total_playtime_seconds": 720000, "total_sessions": 321},
            "games": [{"appid": 20, "stats": {"total_playtime_seconds": 180000}},
                      {"appid": 10, "stats": {"total_playtime_seconds": 360000}},
                      {"appid": 0, "stats": {"total_playtime_seconds": 5}}, "odd"],
            "playtime_streak": {"longest_consecutive_days": 61},
            "months": [month(1, 100), month(12, 900)],
            "game_summary": [{"appid": 10, "new_this_year": True}, {"appid": 20, "new_this_year": False}, {"appid": 30}],
            "summary_stats": {"total_achievements": 588}}}}}


def login(owner=ME, ends=None):
    said = base64.urlsafe_b64encode(json.dumps({"exp": ends or time.time() + 9999}).encode()).decode().rstrip("=")
    return f"{owner}%7C%7Ca.{said}.c"


class Steam:
    """Answers one after the other and remembers what was asked."""
    def __init__(self, *answers):
        self.answers, self.asked = list(answers), []

    def __call__(self, req, timeout=None):
        self.asked.append(dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(req.full_url).query)))
        now = self.answers.pop(0)
        if isinstance(now, Exception):
            raise now
        result, body = now
        reply = io.BytesIO(body if isinstance(body, bytes) else json.dumps(body).encode())
        reply.headers = {"x-eresult": str(result)}
        return reply


REFUSED = (15, {"response": {}})


class ParseTest(unittest.TestCase):
    def test_numbers(self):
        r = sr.parse(answer(), 2026)
        self.assertEqual((r.state, r.seconds, r.sessions, r.games, r.new_games, r.achievements, r.streak),
                         (sr.READY, 720000, 321, 3, 1, 588, 61))
        self.assertEqual((r.months[0], r.months[1], r.months[11]), (100, 0, 900))
        self.assertEqual(r.top, [(10, 360000), (20, 180000)])

    def test_missing_achievements_are_not_a_zero(self):
        data = answer()
        del data["response"]["stats"]["playtime_stats"]["summary_stats"]
        self.assertIsNone(sr.parse(data, 2026).achievements)

    def test_nothing_useful(self):
        for data in ({}, [], None, {"response": {}}, {"response": {"stats": []}}, answer(2025)):
            self.assertEqual(sr.parse(data, 2026).state, sr.NONE)

    def test_address(self):
        self.assertEqual(sr.page_address(2026), "https://store.steampowered.com/replay/2026")
        self.assertEqual(sr.page_address(2026, "steam"), "steam://openurl/https://store.steampowered.com/replay/2026")


class FetchTest(unittest.TestCase):
    def test_own_login_first(self):
        steam = Steam((1, answer()))
        self.assertEqual(sr.fetch(ME, 2026, login(), "K" * 32, steam).state, sr.READY)
        self.assertEqual(set(steam.asked[0]), {"steamid", "year", "access_token"})

    def test_login_of_another_account_is_never_sent(self):
        steam = Steam(REFUSED, REFUSED)
        got = sr.fetch(ME, 2026, login("76561198000000002"), "K" * 32, steam)
        self.assertEqual(got.state, sr.SIGNIN)
        self.assertEqual([set(q) - {"steamid", "year"} for q in steam.asked], [{"key"}, set()])

    def test_run_out_login_is_not_sent(self):
        steam = Steam(REFUSED)
        self.assertEqual(sr.fetch(ME, 2026, login(ends=5), "", steam).state, sr.SIGNIN)
        self.assertNotIn("access_token", steam.asked[0])

    def test_key_helps_when_the_login_does_not(self):
        steam = Steam(urllib.error.HTTPError("u", 401, "no", {}, io.BytesIO()), (1, answer()))
        self.assertEqual(sr.fetch(ME, 2026, login(), "K" * 32, steam).state, sr.READY)

    def test_public_without_any_login(self):
        self.assertEqual(sr.fetch(ME, 2026, opener=Steam((1, answer()))).state, sr.READY)

    def test_signed_in_and_still_none(self):
        self.assertEqual(sr.fetch(ME, 2026, login(), "", Steam((8, {"response": {}}), REFUSED)).state, sr.NONE)

    def test_trouble(self):
        for bad, state in ((OSError("off"), sr.NETWORK), ((84, {}), sr.NETWORK), ((1, b"<html>"), sr.CHANGED),
                           (urllib.error.HTTPError("u", 503, "x", {}, io.BytesIO()), sr.NETWORK)):
            self.assertEqual(sr.fetch(ME, 2026, opener=Steam(bad)).state, state)

    def test_no_question_where_no_replay_can_be(self):
        steam = Steam()
        self.assertEqual(sr.fetch(ME, 2021, login(), "", steam).state, sr.NONE)
        self.assertEqual(sr.fetch("", 2026, login(), "", steam).state, sr.NONE)
        self.assertEqual(steam.asked, [])


class OptionTest(unittest.TestCase):
    def test_odd_values(self):
        got = ir.options_from(SimpleNamespace(review_steam_top=99, review_steam_open="ftp", review_steam=0))
        self.assertEqual((got["review_steam_top"], got["review_steam_open"], got["review_steam"]), (10, "browser", False))
        self.assertEqual(ir.options_from(SimpleNamespace(review_steam_top=None))["review_steam_top"], 5)


if __name__ == "__main__":
    unittest.main()
