import io
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

from steam_idle import card_farming as cf, card_log, config as cfg

ROOT = Path(__file__).resolve().parent.parent

STEAMID = 76561198000000001
LOGIN = f"{STEAMID}%7C%7CeyJhbGciOi.fake.token"

PAGE1 = """
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/400/"></a>
  <div class="badge_title">Team &amp; Fortress&nbsp;<span class="badge_view_details">View details</span></div>
  <div class="badge_title_stats_playtime">&nbsp;12.5 hrs on record</div>
  <span class="progress_info_bold">3 card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/570/?border=1"></a>
  <div class="badge_title">Foil Row&nbsp;</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/730/"></a>
  <div class="badge_title">Done Game&nbsp;</div>
  <span class="progress_info_bold">No card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/badges/1/"></a>
  <div class="badge_title">Years of Service</div>
</div>
<div class="pageLinks"><a class="pagelink" href="?p=2">2</a></div>
"""

PAGE2 = """
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/10/"></a>
  <div class="badge_title">Counter&nbsp;</div>
  <div class="badge_title_stats_playtime">&nbsp;1,234.5 hrs on record</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
"""


def new_rows(page: str) -> str:
    """v3.7.5: the same page as Steam builds it since December 2026. Other attributes stand in front of the class."""
    return page.replace('<div class="badge_row is_link">', '<div id="badge_gamebadge_400_1_0" data-panel="{&quot;clickOnActivate&quot;:&quot;firstChild&quot;}" role="button" class="badge_row is_link">')


class _Resp(io.BytesIO):
    def __init__(self, body: str, url: str = "https://steamcommunity.com/x"):
        super().__init__(body.encode())
        self._url = url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class ParseTests(unittest.TestCase):
    def test_steamid_from_cookie(self):
        self.assertEqual(cf.steamid_from_login_secure(LOGIN), STEAMID)
        self.assertEqual(cf.steamid_from_login_secure(f"{STEAMID}||abc"), STEAMID)
        self.assertIsNone(cf.steamid_from_login_secure("garbage"))
        self.assertIsNone(cf.steamid_from_login_secure(""))

    def test_parse_badges_page(self):
        games = cf.parse_badges_page(PAGE1)
        self.assertEqual([(g.appid, g.name, g.drops, g.hours) for g in games],
                         [(400, "Team & Fortress", 3, 12.5), (730, "Done Game", 0, 0.0)])
        self.assertEqual(cf.page_count(PAGE1), 2)
        self.assertEqual(cf.parse_badges_page(PAGE2)[0].hours, 1234.5)

    def test_the_rows_are_found_whatever_stands_in_front_of_the_class(self):
        self.assertIn("data-panel", new_rows(PAGE1))
        self.assertEqual(cf.parse_badges_page(new_rows(PAGE1)), cf.parse_badges_page(PAGE1))
        for tag in ('<div class="is_link badge_row">', "<div\n class=\"badge_row\" id=\"x\">"):
            self.assertEqual(len(cf.parse_badges_page(PAGE1.replace('<div class="badge_row is_link">', tag))), 2, tag)
        inner = '<div class="badge_row_inner"><a href="/gamecards/400/"></a>3 card drops remaining</div>'
        self.assertEqual(cf.parse_badges_page(inner), [])
        self.assertEqual(cf.badge_names(new_rows(PAGE1)), {400: "Team & Fortress", 570: "Foil Row", 730: "Done Game"})
        self.assertLess(self._seconds("<div " * 60_000 + '<div class="' * 60_000 + "a class=" * 60_000), 5.0)

    @staticmethod
    def _seconds(page: str) -> float:
        began = time.perf_counter()
        cf.parse_badges_page(page)
        return time.perf_counter() - began

    def test_a_page_that_cannot_be_read_is_not_an_empty_one(self):
        odd = PAGE2.replace("badge_row is_link", "BadgeRow_x7")
        for page in (odd, PAGE1 + odd):         # the second one still has rows
            opener = lambda _req, timeout, page=page: _Resp(page)  # noqa: E731
            if page is odd:
                with self.assertRaises(cf.PageChanged):
                    cf.fetch_card_games(cf.CommunitySession("sid", LOGIN), STEAMID, opener=opener)
            else:
                self.assertTrue(cf.fetch_card_games(cf.CommunitySession("sid", LOGIN), STEAMID, opener=opener))
        nobody = '<script>g_steamID = "76561198000000001";</script><div class="badges_sheet"></div>'
        self.assertEqual(cf.fetch_card_games(cf.CommunitySession("sid", LOGIN), STEAMID, opener=lambda _req, timeout: _Resp(nobody)), [])

    def test_with_drops_sorts_and_excludes(self):
        games = cf.parse_badges_page(PAGE1) + cf.parse_badges_page(PAGE2)
        self.assertEqual([g.appid for g in cf.with_drops(games)], [10, 400])
        self.assertEqual([g.appid for g in cf.with_drops(games, excluded=[10])], [400])

    def test_normalize_check_minutes(self):
        self.assertEqual(cf.normalize_check_minutes("1"), cf.MIN_CHECK_MINUTES)
        self.assertEqual(cf.normalize_check_minutes(999), cf.MAX_CHECK_MINUTES)
        self.assertEqual(cf.normalize_check_minutes("x"), cf.DEFAULT_CHECK_MINUTES)

    def test_fetch_reads_all_pages_and_detects_logout(self):
        urls = []

        def opener(req, timeout=0):
            urls.append(req.full_url)
            return _Resp(PAGE2 if "p=2" in req.full_url else PAGE1)

        session = cf.CommunitySession("sid", LOGIN)
        games = cf.fetch_card_games(session, STEAMID, opener=opener)
        self.assertEqual(sorted(g.appid for g in games), [10, 400, 730])
        self.assertEqual(len(urls), 2)
        self.assertIn("/profiles/76561198000000001/badges/", urls[0])
        out = cf.fetch_card_games(session, STEAMID,
                                  opener=lambda req, timeout=0: _Resp("<html/>", "https://steamcommunity.com/login/home/"))
        self.assertIsNone(out)

    def test_community_session_cookie_domain(self):
        session = cf.CommunitySession("sid", LOGIN)
        session.build_opener()
        self.assertTrue(all(c.domain == "steamcommunity.com" for c in session._jar))


class _FakeJob:
    def __init__(self):
        self.stopped = False

    def running(self):
        return not self.stopped

    def request_stop(self):
        self.stopped = True


class FarmerTests(unittest.TestCase):
    def test_farms_until_all_drops_are_gone(self):
        rounds = [
            [cf.CardGame(1, "A", 1), cf.CardGame(2, "B", 2), cf.CardGame(3, "C", 5)],
            [cf.CardGame(1, "A", 0), cf.CardGame(2, "B", 1), cf.CardGame(3, "C", 5)],
            [cf.CardGame(1, "A", 0), cf.CardGame(2, "B", 0), cf.CardGame(3, "C", 0)],
        ]
        events, started, released, jobs = [], [], [], {}

        def start(g):
            started.append(g.appid)
            jobs[g.appid] = _FakeJob()
            return jobs[g.appid]

        clock = [0.0]
        farmer = cf.CardFarmer(lambda: rounds.pop(0), start, lambda g: released.append(g.appid),
                               lambda kind, *a: events.append(kind), max_parallel=2, check_minutes=5,
                               sleep=lambda s: clock.__setitem__(0, clock[0] + 60), clock=lambda: clock[0])
        farmer.run()
        self.assertEqual(started, [1, 2, 3])
        self.assertEqual(sorted(released), [1, 2, 3])
        self.assertTrue(all(j.stopped for j in jobs.values()))
        self.assertEqual(events.count(cf.EV_FINISHED), 3)
        self.assertEqual(events[-2:], [cf.EV_DONE, cf.EV_ENDED])

    def test_auth_failure_ends_without_done(self):
        events = []
        farmer = cf.CardFarmer(lambda: None, lambda g: None, lambda g: None,
                               lambda kind, *a: events.append(kind))
        farmer.run()
        self.assertEqual(events, [cf.EV_AUTH, cf.EV_ENDED])

    def test_stop_releases_running_games(self):
        released = []
        farmer = cf.CardFarmer(lambda: [cf.CardGame(1, "A", 3)], lambda g: _FakeJob(),
                               lambda g: released.append(g.appid), lambda kind, *a: None,
                               sleep=lambda s: farmer.stop())
        farmer.run()
        self.assertEqual(released, [1])
        self.assertEqual(farmer.jobs, {})


class SweepTests(unittest.TestCase):
    """v3.0.4: warm up together, then one game after the other until its last card."""

    def setUp(self):
        self.now, self.events, self.started, self.released, self.running = 0.0, [], [], [], {}
        self.games = {}

    def farmer(self, step=60.0, **kw):
        def start(g):
            self.started.append(g.appid)
            self.running[g.appid] = _FakeJob()
            return self.running[g.appid]

        def sleep(_s):
            self.now += step
            self.tick()
            if self.now > 90 * 3600:
                farmer.stop()

        kw = {"max_parallel": 1, "warmup_hours": 3.0, "warmup_parallel": 32, "quick_minutes": 5, **kw}
        farmer = cf.CardFarmer(lambda: list(self.games.values()), start, lambda g: self.released.append(g.appid),
                               lambda kind, *a: self.events.append((kind, *a)), sleep=sleep, clock=lambda: self.now,
                               look=self.look, **kw)
        self.f = farmer
        return farmer

    def look(self, game):
        now = self.games[game.appid]
        return cf.Look(now.drops, now.hours, tuple(cf.SetCard(n, self.owned.get(n, 0)) for n in ("Ace", "King", "Queen")))

    owned: dict = {}

    def tick(self):
        """Steam: a game that runs alone and long enough drops a card every 30 minutes."""
        alive = [a for a, j in self.running.items() if j.running()]
        if len(alive) == 1 and self.f._hours(self.games[alive[0]]) >= 3 and self.now % 1800 == 0 and self.games[alive[0]].drops:
            g = self.games[alive[0]]
            self.owned["Ace" if g.drops % 2 else "King"] = self.owned.get("Ace" if g.drops % 2 else "King", 0) + 1
            self.games[g.appid] = cf.replace(g, drops=g.drops - 1)

    def test_whole_sweep(self):
        self.owned = {}
        self.games = {1: cf.CardGame(1, "A", 2, 0.0), 2: cf.CardGame(2, "B", 1, 2.0), 3: cf.CardGame(3, "C", 1, 50.0)}
        farmer = self.farmer()
        farmer.run()
        self.assertEqual(self.started[:2], [2, 1], "the two cold ones warm up together, the warm one waits")
        self.assertEqual(self.started[2:], [2, 3], "1 simply stays on when it is warm, then the others follow one by one")
        cards = [e for e in self.events if e[0] == cf.EV_CARD]
        self.assertEqual(len(cards), 4)
        self.assertEqual(farmer.cards, 4)
        self.assertTrue(all(e[2] in (("Ace",), ("King",)) for e in cards), cards)
        self.assertTrue(all(25 <= e[4] <= 40 or e[4] == 0 for e in cards), cards)
        self.assertEqual([e[1].appid for e in self.events if e[0] == cf.EV_FINISHED].count(1), 1)
        self.assertEqual([e[0] for e in self.events][-2:], [cf.EV_DONE, cf.EV_ENDED])
        self.assertEqual(sorted(self.released), sorted(self.started))
        self.assertLess(self.now, 6 * 3600)

    def test_game_closes_with_its_last_card(self):
        self.owned, self.games = {}, {1: cf.CardGame(1, "A", 1, 9.0), 2: cf.CardGame(2, "B", 1, 9.0)}
        self.farmer(check_minutes=120).run()
        kinds = [(e[0], e[1].appid) for e in self.events if e[0] in (cf.EV_STARTED, cf.EV_CARD, cf.EV_FINISHED)]
        self.assertEqual(kinds, [(k, a) for a in (1, 2) for k in (cf.EV_STARTED, cf.EV_CARD, cf.EV_FINISHED)])
        self.assertLess(self.now, 90 * 60, "the look at the single game finds it, not the one every two hours")

    def test_a_dry_game_goes_to_the_end(self):
        self.owned, self.games = {}, {1: cf.CardGame(1, "A", 1, 9.0), 2: cf.CardGame(2, "B", 1, 9.0)}
        farmer = self.farmer(skip_hours=2)
        plain = self.tick

        def tick():
            if self.running.get(1) is None or not self.running[1].running() or self.started.count(1) > 1:
                plain()

        self.tick = tick
        farmer.run()
        self.assertEqual(self.started, [1, 2, 1])
        self.assertEqual([e[1].appid for e in self.events if e[0] == cf.EV_SKIPPED], [1])

    def test_progress_and_time_left(self):
        self.owned, self.games = {}, {1: cf.CardGame(1, "A", 2, 9.0), 2: cf.CardGame(2, "B", 1, 1.0)}
        farmer = self.farmer()
        farmer.run_round()
        self.assertEqual(self.started, [2])
        self.assertFalse(farmer.alone, "there is room for one game beside the others")
        self.now = 3600.0
        self.assertAlmostEqual(farmer.progress()[2].warm, 60)
        self.assertAlmostEqual(farmer.minutes_left(), 60 + 3 * 30 - 30, delta=31)
        self.now = 2 * 3600.0
        self.assertTrue(farmer._warmed_up())
        farmer.run_round()
        self.assertTrue(farmer.alone)
        self.assertEqual(farmer.running_appids(), {2})
        self.assertIsNotNone(farmer.progress()[2].next)
        farmer._stop_all()

    def test_warm_up_needs_the_places_of_others(self):
        self.games = {i: cf.CardGame(i, str(i), 1, 0.0) for i in range(1, 6)}
        told = []
        farmer = self.farmer(room=lambda: 3, on_alone=lambda: told.append(1))
        farmer.run_round()
        self.assertTrue(farmer.alone and told)

    def test_break_does_not_lose_the_time(self):
        self.games = {1: cf.CardGame(1, "A", 1, 9.0)}
        farmer = self.farmer()
        farmer.run_round()
        self.now = 600.0
        farmer._stop_all()
        self.now = 6000.0
        farmer.run_round()
        self.now = 6300.0
        self.assertAlmostEqual(farmer.progress()[1].since, 15)
        self.assertAlmostEqual(farmer.progress()[1].next, 15)

    def test_plan_and_minutes(self):
        self.assertEqual(cf.plan("sweep", 3.0, 4, 1.0, 20), (1, 3.0, 32))
        self.assertEqual(cf.plan("all", 3.0, 4, 1.0, 20), (32, 0.0, 1))
        self.assertEqual(cf.plan("own", 3.0, 4, 1.0, 20), (4, 1.0, 20))
        self.assertEqual(cf.normalize_mode("x"), cf.SWEEP)
        games = [cf.CardGame(1, "A", 2, 1.0), cf.CardGame(2, "B", 1, 2.0), cf.CardGame(3, "C", 1, 5.0)]
        self.assertEqual(cf.sweep_minutes(games, 3.0, 32, 30.0), 120 + 4 * 30)
        self.assertEqual(cf.sweep_minutes(games, 3.0, 1, 30.0), 180 + 4 * 30)
        self.assertEqual(cf.sweep_minutes([], 3.0, 1, 30.0), 0)

    def test_game_page(self):
        page = PAGE2 + """<div class="badge_card_set_card owned"><div class="badge_card_set_text ellipsis">
          <div class="badge_card_set_text_qty">(2)</div> The Ace </div></div>"""
        look = cf.parse_game_page(page)
        self.assertEqual((look.drops, look.hours, look.cards), (1, 1234.5, (cf.SetCard("The Ace", 2),)))
        self.assertIsNone(cf.parse_game_page("<html>busy</html>"))
        self.assertEqual(cf.new_cards((cf.SetCard("A", 0), cf.SetCard("B", 1)), (cf.SetCard("A", 1), cf.SetCard("B", 3))),
                         ("A", "B", "B"))
        session = cf.CommunitySession("sid", LOGIN)
        self.assertEqual(cf.fetch_game(session, STEAMID, 10, opener=lambda req, timeout=0: _Resp(page)).drops, 1)
        self.assertIsNone(cf.fetch_game(session, STEAMID, 10, opener=lambda req, timeout=0: _Resp("", "https://x/login/home")))


class LogTests(unittest.TestCase):
    def test_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / card_log.FILE_NAME
            self.assertEqual(card_log.load(path), [])
            rows = card_log.rows_for("7", 10, "Ten", ("Ace",), 2, 1, 20.0, 1000.0)
            self.assertEqual([(r["card"], r["left"]) for r in rows], [("Ace", 2), ("", 1)])
            card_log.save(path, rows)
            self.assertEqual(card_log.load(path), rows)
            path.write_text('{"cards": [5, {"at": 1}, {"at": 9, "appid": 3}]}', encoding="utf-8")
            self.assertEqual([r["appid"] for r in card_log.load(path)], [3])
        self.assertEqual(card_log.pace(rows, "7"), cf.PACE_MINUTES, "two are not enough to know")
        many = [{**rows[0], "minutes": m} for m in (10, 20, 40, 60, 300)]
        self.assertEqual(card_log.pace(many, "7"), 40)
        self.assertEqual(card_log.pace(many, "8"), cf.PACE_MINUTES)
        both = card_log.merge({"cards": rows}, {"cards": [rows[0], {**rows[1], "at": 5}]})
        self.assertEqual([r["at"] for r in both["cards"]], [5, 1000, 1000])


class TextAndSettingTests(unittest.TestCase):
    def test_own_numbers_from_before_stay(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            for data, mode in (({}, "sweep"), ({"cards_parallel": 8}, "own"), ({"cards_warmup_hours": 2.0}, "own"),
                               ({"cards_parallel": 8, "cards_mode": "sweep"}, "sweep"), ({"cards_mode": "nonsense"}, "sweep")):
                path.write_text(json.dumps(data), encoding="utf-8")
                self.assertEqual(cfg.load_settings(path).cards_mode, mode, data)


if __name__ == "__main__":
    unittest.main()
