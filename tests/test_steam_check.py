"""Does Steam still answer as expected (v3.3.7): every probe with a good and a rebuilt answer, the file, the desk and what a phone gets."""
import base64
import dataclasses
import io
import json
import re
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from types import SimpleNamespace

from steam_idle import config as cfg, remote_steam_check, steam_check as sc, steam_check_desk as sd
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS as ALL, Translator
from steam_idle.i18n import area

from test_card_farming import PAGE1 as BADGES_PAGE
from test_license_cleanup import PAGE as LICENCES
from test_paid_prices import page as history_page

TEXTS = area("steam_check").TEXTS

ME = "76561198000000001"
KEY = "0123456789ABCDEF0123456789ABCDEF"
NOW = 1_800_000_000.0
DAY = 86400.0


def token(exp=4_000_000_000):
    body = base64.urlsafe_b64encode(json.dumps({"exp": exp}).encode()).decode().rstrip("=")
    return f"{ME}||a.{body}.c"


SHOP_PAGE = '<html><body><div>category_block</div><div class="game_area_details_specs">Single-player</div><script>var x = 620;</script></body></html>'
WALLET = '<html>var g_rgWalletInfo = {"wallet_currency":3,"wallet_fee_percent":"0.05","wallet_publisher_fee_percent_default":"0.10"};</html>'
SEARCH = ('<a href="https://store.steampowered.com/app/10/A/" data-ds-appid="10" class="search_result_row"><span class="title">A</span></a>')
ITEM = {"success": 1, "visible": True, "best_purchase_option": {"final_price_in_cents": "193", "original_price_in_cents": "969", "discount_pct": 80}}
# part of the address: what a healthy Steam answers
GOOD = {
    "IStoreBrowseService/GetItems": {"response": {"store_items": [{**ITEM, "id": 620, "appid": 620, "name": "Portal 2"}, {**ITEM, "id": 400, "appid": 400, "name": "Portal"}]}},
    "api/appdetails": {"620": {"success": True, "data": {"type": "game", "name": "Portal 2", "steam_appid": 620, "is_free": False}}},
    "store.steampowered.com/app/": SHOP_PAGE,
    "search/results": {"success": 1, "results_html": SEARCH, "total_count": 1234},
    "GetTagList": {"response": {"tags": [{"tagid": 9, "name": "Strategy"}, {"tagid": 19, "name": "Action"}]}},
    "GetGlobalAchievementPercentagesForApp": {"achievementpercentages": {"achievements": [{"name": "A", "percent": "73.9"}]}},
    "GetGameAchievements": {"response": {"achievements": [{"internal_name": "A", "groupid": 1}, {"internal_name": "B"}]}},
    "GetNumberOfCurrentPlayers": {"response": {"player_count": 2199, "result": 1}},
    "GetPublishedFileDetails": {"response": {"result": 1, "publishedfiledetails": [{"publishedfileid": "160250458", "result": 1, "title": "Wire", "time_updated": 1_799_000_000, "subscriptions": 9}, {"publishedfileid": "104691717", "result": 9}]}},
    "GetNewsForApp": {"appnews": {"appid": 440, "newsitems": [{"gid": "1", "title": "Update", "url": "https://x", "contents": "text", "date": 1_799_000_000, "feedname": "steam_community_announcements", "feed_type": 1}]}},
    "GetDLCForAppsSolr": {"response": {"dlc_lists": [{"parent_appid": 8930, "dlc_appids": [99610, 99611]}]}},
    "GetCMListForConnect": {"response": {"serverlist": [{"endpoint": "cmp1-fra1.steamserver.net:443", "type": "websockets", "wtd_load": 1}]}},
    "priceoverview": {"success": True, "lowest_price": "0,59€", "volume": "2,922", "median_price": "0,59€"},
    "GetOwnedGames": {"response": {"game_count": 2, "games": [{"appid": 10, "name": "A", "playtime_forever": 60, "has_community_visible_stats": True}, {"appid": 20, "name": "B", "playtime_forever": 5}]}},
    "GetTopAchievementsForGames": {"response": {"games": [{"appid": 10, "total_achievements": 5, "achievements": [{"statid": 1, "bit": n, "name": f"A{n}", "player_percent_unlocked": "7.5"} for n in (0, 1)]}]}},
    "GetBadges": {"response": {"player_xp": 550, "player_level": 5, "badges": [{"badgeid": 1, "level": 5, "xp": 250, "scarcity": 9}]}},
    "GetPlayerSummaries": {"response": {"players": [{"steamid": ME, "personaname": "Me", "communityvisibilitystate": 3}]}},
    "GetWishlist": {"response": {"items": [{"appid": 30, "priority": 1, "date_added": 1_700_000_000}]}},
    "GetFriendList": {"friendslist": {"friends": [{"steamid": "76561198000000002", "relationship": "friend"}]}},
    "dynamicstore/userdata": {"rgOwnedApps": [10, 20], "rgOwnedPackages": [1], "rgWishlist": [], "rgIgnoredApps": {}, "rgIgnoredPackages": {}},
    "account/licenses": LICENCES,
    "account/remotestorage": '<div id="main_content"><table><tr><td>Portal</td><td>2</td><td>1.50 KB</td><td><a href="https://store.steampowered.com/account/remotestorageapp/?appid=400">x</a></td></tr></table></div>',
    "account/history": history_page(),
    "/badges": BADGES_PAGE,
    f"/inventory/{ME}/753": {"success": 1, "total_inventory_count": 1, "assets": [{"classid": "1", "instanceid": "0", "assetid": "5", "amount": "1"}],
                             "descriptions": [{"classid": "1", "instanceid": "0", "name": "Card", "market_hash_name": "10-Card", "type": "A Trading Card", "marketable": 1, "tradable": 1}]},
    f"/profiles/{ME}/inventory/": WALLET,
    "/market/actions": {"data": {"eResult": 1, "cTotal": 1, "rgItems": [{"listing": {"listingid": "7", "price": 10, "steam_fee": 1, "publisher_fee": 1}, "description": {"name": "Card", "appid": 753}}]}},
    "boostercreator": '<script>CBoosterCreatorPage.Init( [{"appid":10,"name":"A","series":1,"price":"600"}], parseFloat("100"), parseFloat("50"), parseFloat("50") );</script>',
    "GetFamilyGroupForUser": {"response": {"family_groupid": "9", "family_group": {"name": "Us", "members": [{"steamid": ME, "role": 1}]}}},
    "GetSharedLibraryApps": {"response": {"apps": [{"appid": 10, "name": "A", "owner_steamids": [ME]}]}},
    "GetAllClientLogonInfo": {"response": {"sessions": [{"client_instanceid": "1", "machine_name": "pc", "os_name": "Windows"}]}},
    "GetClientInfo": {"response": {"client_info": {"running_games": []}}},
}
# … and the same questions in an account with nothing in it
BARE = {
    "GetOwnedGames": {"response": {"game_count": 0, "games": []}},
    "GetWishlist": {"response": {}},
    "GetFriendList": {"friendslist": {"friends": []}},
    "account/history": '<table class="wallet_history_table"><tbody></tbody></table>',
    "account/remotestorage": '<div id="main_content">No files</div>',
    "/badges": '<html><div class="badges_sheet"></div></html>',
    f"/inventory/{ME}/753": {"success": 1, "total_inventory_count": 0},
    f"/profiles/{ME}/inventory/": "<html>var g_rgWalletInfo = false;</html>",
    "/market/": "<html>var g_rgWalletInfo = false;</html>",
    "/market/actions": {"data": {"eResult": 1, "cTotal": 0, "rgItems": []}},
    "boostercreator": "<script>CBoosterCreatorPage.Init( [], parseFloat(\"0\"), parseFloat(\"0\"), parseFloat(\"0\") );</script>",
    "GetFamilyGroupForUser": {"response": {"is_not_member_of_any_group": True}},
    "GetAllClientLogonInfo": {"response": {}},
}


class Answer(io.BytesIO):
    def __init__(self, body, url, status=200):
        super().__init__(body)
        self.url, self.status, self.headers = url, status, {}

    def geturl(self):
        return self.url


class Steam:
    """Answers by address. ``every``: one thing for all questions (a number = that HTTP error, an exception = no connection)."""

    def __init__(self, answers=GOOD, every=None):
        self.answers, self.every, self.asked = dict(answers), every, []

    def open(self, request, *_args, **_kw):
        url = request if isinstance(request, str) else request.full_url
        data = None if isinstance(request, str) else request.data
        self.asked.append((url, data))
        said = self.every
        if said is None:
            part = max((p for p in self.answers if p in url), key=len, default=None)
            said = 404 if part is None else self.answers[part]
        if isinstance(said, Exception):
            raise said
        if isinstance(said, int):
            raise urllib.error.HTTPError(url, said, "x", {}, io.BytesIO(b""))
        final = url
        if isinstance(said, tuple):
            said, final = said
        return Answer((said if isinstance(said, str) else json.dumps(said)).encode(), final)

    current_sessionid = staticmethod(lambda: "sid")

    def access(self, **kw):
        return sc.Access(**{"key": KEY, "steam_id": ME, "sessionid": "sid", "login": token(), "steam_path": "/nowhere", "opener": self.open, "store": self, "community": self, **kw})


def states(steam, wanted=sc.IDS, **kw):
    found = sc.look(steam.access(**kw), wanted, pause=lambda _s: None)
    return {i: f.state for i, f in found.items()}


class ProbeTest(unittest.TestCase):
    def test_a_healthy_steam(self):
        steam = Steam()
        self.assertEqual(states(steam), dict.fromkeys(sc.IDS, sc.OK))
        # Only reading: nothing is posted but the numbers of the mods, whose question Steam takes in no other way, and nothing that could change something is asked for
        self.assertEqual([u.split("/")[-3] for u, data in steam.asked if data], ["GetPublishedFileDetails"])
        self.assertFalse([u for u, _d in steam.asked if re.search(r"sell|buy|create|cancel|remove|add|vote|redeem|claim", u.split("?")[0].replace("boostercreator", ""), re.I)])

    def test_an_account_with_nothing_in_it(self):
        got = states(Steam({**GOOD, **BARE}))
        self.assertEqual({i for i, s in got.items() if s == sc.EMPTY},
                         {"library", "counts", "trophies", "wishes", "friends", "history", "badges", "inventory", "wallet", "listings", "boosters", "family", "devices", "cloud"})
        self.assertTrue(all(s in sc.GOOD for s in got.values()), got)

    def test_a_rebuilt_answer_is_seen_by_every_probe(self):
        for new in ({"result": {"rows": [1, 2]}}, "<html><body><div id=\"root\"></div></body></html>"):
            got = states(Steam(every=new))
            # A page without a login in it may also be the page for strangers
            other = {i: s for i, s in got.items() if s != sc.CHANGED}
            self.assertLessEqual(set(other), {"licences", "history", "badges"}, (new, other))
            self.assertLessEqual(set(other.values()), {sc.LOGIN}, other)

    def test_a_rebuilt_page_behind_a_working_login(self):
        bad = Steam({**GOOD, "account/licenses": '<script>g_sessionID = "abcdef0123456789abcdef01";</script><div id="new"></div>', "account/history": "<div>new</div>", "/badges": "<div>new</div>"})
        got = states(bad)
        self.assertEqual([got[i] for i in ("licences", "history", "badges")], [sc.CHANGED] * 3)

    def test_what_is_no_change(self):
        for every, want in ((429, sc.BUSY), (503, sc.DOWN), (urllib.error.URLError("x"), sc.NET), (TimeoutError(), sc.NET)):
            got = states(Steam(every=every))
            self.assertEqual(set(got.values()), {want}, (every, got))
        got = states(Steam(every=403))
        self.assertEqual({p.id: got[p.id] for p in sc.PROBES}, {p.id: {"public": sc.BUSY, "key": sc.KEY, "login": sc.LOGIN}[p.group] for p in sc.PROBES})

    def test_a_login_that_ran_out(self):
        got = states(Steam(every=("<html>Sign In</html>", "https://store.steampowered.com/login/?redir=")), [p.id for p in sc.PROBES if p.group == sc.WITH_LOGIN])
        self.assertEqual(set(got.values()), {sc.LOGIN})

    def test_steams_own_error_page(self):
        got = states(Steam({**GOOD, "boostercreator": '<html><div class="error_ctn">Sorry</div></html>'}), ["boosters"])
        self.assertEqual(got, {"boosters": sc.REFUSED})

    def test_a_private_profile(self):
        got = states(Steam({**GOOD, "GetOwnedGames": {"response": {}}, "GetBadges": {"response": {}}, "GetFriendList": 401}), ["library", "counts", "level", "profile", "friends"])
        self.assertEqual(got, {"library": sc.PRIVATE, "counts": sc.PRIVATE, "level": sc.PRIVATE, "profile": sc.OK, "friends": sc.PRIVATE})

    def test_nothing_to_ask_with(self):
        steam = Steam()
        got = states(steam, key="", login="")
        self.assertEqual({p.group: {got[q.id] for q in sc.PROBES if q.group == p.group} for p in sc.PROBES}, {"public": {sc.OK}, "key": {sc.NO_KEY}, "login": {sc.NO_LOGIN}})
        self.assertEqual(len(steam.asked), 13)

    def test_one_game_taken_off_sale_is_no_alarm(self):
        gone = {"620": {"success": False}, "400": {"success": True, "data": {"type": "game", "name": "Portal", "steam_appid": 400, "is_free": False}}}
        self.assertEqual(states(Steam({**GOOD, "api/appdetails": gone}), ["details"]), {"details": sc.OK})

    def test_a_house_that_has_enough_is_left_alone(self):
        steam = Steam({**GOOD, "api/appdetails": 429})
        got = states(steam, ["price", "details", "page", "search", "tags"])
        self.assertEqual(got, {"price": sc.OK, "details": sc.BUSY, "page": sc.BUSY, "search": sc.BUSY, "tags": sc.OK})
        self.assertEqual(sum(urllib.parse.urlsplit(u).hostname == "store.steampowered.com" for u, _d in steam.asked), 1)

    def test_an_empty_answer_of_the_shop_is_enough_as_well(self):
        """v3.3.9: with "too many questions" the shop often says nothing at all instead of 429."""
        for nothing in ("null", "", 403):
            steam = Steam({**GOOD, "api/appdetails": nothing})
            got = states(steam, ["details", "page", "search", "tags", "owned"])
            self.assertEqual((got["details"], got["page"], got["search"], got["tags"]), (sc.BUSY, sc.BUSY, sc.BUSY, sc.OK), nothing)
            # a plain "no" to strangers says nothing about a request with a login
            self.assertEqual(got["owned"], sc.OK if nothing == 403 else sc.BUSY)
            self.assertEqual(sum(urllib.parse.urlsplit(u).hostname == "store.steampowered.com" for u, _d in steam.asked), 2 if nothing == 403 else 1)

    def test_a_house_that_had_enough_a_moment_ago_is_not_asked(self):
        steam = Steam()
        access = steam.access(full={sc.SHOP})
        found = sc.look(access, ["price", "details", "search"], pause=lambda _s: None)
        self.assertEqual({i: (f.state, f.code) for i, f in found.items()}, {"price": (sc.OK, 200), "details": (sc.BUSY, 0), "search": (sc.BUSY, 0)})
        self.assertEqual(len(steam.asked), 1)

    def test_a_pause_lies_between_any_two_requests(self):
        """v3.3.9: also where one question takes several of them."""
        gone = {"620": {"success": False}, "400": {"success": True, "data": {"type": "game", "name": "Portal", "steam_appid": 400, "is_free": False}}}
        steam, events = Steam({**GOOD, "api/appdetails": gone}), []
        inner = steam.open

        def ask(*a, **kw):
            events.append("ask")
            return inner(*a, **kw)
        steam.open = ask
        got = sc.look(steam.access(), sc.IDS, pause=lambda _s: events.append("rest"))
        self.assertEqual({f.state for f in got.values()}, {sc.OK})
        self.assertGreater(events.count("ask"), len(sc.IDS))
        self.assertNotIn(("ask", "ask"), set(zip(events, events[1:])))

    def test_too_many_questions_end_a_question_of_several_requests(self):
        steam = Steam({**GOOD, "GetFamilyGroupForUser": 429, "GetSharedLibraryApps": 429, "GetAllClientLogonInfo": 429})
        self.assertEqual(states(steam, ["family", "devices"]), {"family": sc.BUSY, "devices": sc.BUSY})
        self.assertEqual(len(steam.asked), 1)

    def test_a_question_stopped_halfway_says_nothing(self):
        gone = {"620": {"success": False}}
        steam, rests = Steam({**GOOD, "api/appdetails": gone}), []
        self.assertEqual(sc.look(steam.access(), ["details", "page"], pause=rests.append, stopped=lambda: bool(rests)), {})
        self.assertEqual(len(steam.asked), 1)

    def test_a_pause_does_not_make_an_answer_slow(self):
        gone = {"620": {"success": False}, "400": {"success": True, "data": {"type": "game", "name": "Portal", "steam_appid": 400, "is_free": False}}}
        found = sc.look(Steam({**GOOD, "api/appdetails": gone}).access(), ["details"], pause=lambda _s: time.sleep(0.3))
        self.assertLess(found["details"].ms, 250)

    def test_without_a_connection_it_gives_up(self):
        steam = Steam(every=urllib.error.URLError("x"))
        self.assertEqual(set(states(steam).values()), {sc.NET})
        self.assertLessEqual(len(steam.asked), 3 * 2)

    def test_stopping(self):
        seen = []
        got = sc.look(Steam().access(), sc.IDS, pause=lambda _s: None, stopped=lambda: len(seen) >= 2, step=lambda i, _n, _of: seen.append(i))
        self.assertEqual(list(got), ["price", "details"])

    def test_nothing_private_in_the_report(self):
        rows = {i: sc.Row(f) for i, f in sc.look(Steam().access(), sc.IDS, pause=lambda _s: None).items()}
        text = sc.report(Translator("en"), rows, "3.3.7", NOW)
        for secret in (KEY, ME, "sid", token(), "a.", "Portal", "http"):
            self.assertNotIn(secret, text.replace("HTTP", ""))
        self.assertEqual(text.count("✓"), 31)


class BookTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = sc.options_from({"sc_on": 1, "sc_hours": 9999, "sc_sure": 0, "sc_slow": "x", "sc_pause": 0.01, "sc_tell": [], "sc_probes": ["market", "rubbish", "price"]})
        self.assertEqual((o["sc_on"], o["sc_hours"], o["sc_sure"], o["sc_slow"], o["sc_pause"], o["sc_tell"], o["sc_probes"]), (False, 336, 1, 10, 0.5, "changed", ["price", "market"]))
        self.assertEqual(sc.options_from(cfg.Settings()), sc.options_from({}))
        self.assertEqual(cfg.Settings().sc_probes, list(sc.IDS))
        self.assertFalse(cfg.Settings().sc_on)

    def test_trouble_is_said_once_and_only_when_it_stays(self):
        book, bad, ok = sc.Book(), {"price": sc.Found(sc.CHANGED, code=200)}, {"price": sc.Found(sc.OK, 2, 200)}
        said = []
        for hour, found in enumerate((ok, bad, ok, bad, {"price": sc.Found(sc.BUSY, code=429)}, bad, bad, ok, ok)):
            book.learn(found, NOW + hour * 3600)
            said.append(book.news(found, sc.T_CHANGED, 2, True))
        self.assertEqual(said, [([], [])] * 5 + [(["price"], []), ([], []), ([], ["price"]), ([], [])])
        self.assertEqual(book.row("price").good, NOW + 8 * 3600)

    def test_two_looks_in_a_row_count_as_one(self):
        book, bad = sc.Book(), {"price": sc.Found(sc.CHANGED, code=200)}
        for second in (0, 5, 10):
            book.learn(bad, NOW + second)
        self.assertEqual((book.row("price").streak, book.unsure(2)), (1, ["price"]))

    def test_what_is_worth_a_message(self):
        for tell, want in ((sc.T_CHANGED, []), (sc.T_ALL, ["library"]), (sc.T_NONE, [])):
            book, found = sc.Book(), {"library": sc.Found(sc.KEY, code=403)}
            book.learn(found, NOW)
            self.assertEqual(book.news(found, tell, 1, True)[0], want)

    def test_only_what_was_just_asked_is_said(self):
        book = sc.Book()
        book.learn({"price": sc.Found(sc.CHANGED, code=200)}, NOW)
        self.assertEqual(book.news(["market"], sc.T_CHANGED, 1, True), ([], []))

    def test_file_and_two_folders(self):
        book = sc.Book(ME)
        book.learn({"price": sc.Found(sc.OK, 2, 200, "json", 900, 30), "level": sc.Found(sc.KEY, code=403)}, NOW)
        with tempfile.TemporaryDirectory() as tmp:
            sc.save(Path(tmp) / sc.FILE, book)
            self.assertEqual(sc.load(Path(tmp) / sc.FILE), book)
        raw = sc.book_to(book)
        later = {**raw, "at": raw["at"] + 5, "account": "2"}
        self.assertEqual(sc.merge(raw, later, True)["account"], "2")
        self.assertEqual(sc.merge(later, raw, False)["account"], "2")
        for rubbish in (None, [], {"rows": [1]}, {"at": "x", "rows": {"price": {"state": "?"}, "zzz": {"state": "ok"}, "tags": 3}}):
            self.assertEqual(sc.book_from(rubbish).rows, {})

    def test_all_languages_have_all_texts(self):
        en = TEXTS["en"]
        for lang in LANGUAGE_NAMES:
            self.assertEqual(set(TEXTS[lang]), set(en), lang)
            for k, v in en.items():
                self.assertEqual(sorted(re.findall(r"{(\w+)}", TEXTS[lang][k])), sorted(re.findall(r"{(\w+)}", v)), (lang, k))
        for p in sc.PROBES:
            self.assertTrue({"sc_p_" + p.id, *p.uses} <= set(ALL["en"]), p.id)
        for s in sc.STATES:
            self.assertTrue("sc_s_" + s in en and (s in sc.GOOD or "sc_w_" + s in en), s)


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, api_key=KEY, sc_probes=["price", "market", "library"])
        self.now, self.jobs, self.said, self.logged, self.shown, self.asked, self.busy = NOW, [], [], [], 0, [], False
        self.found = {"price": sc.Found(sc.OK, 2, 200), "market": sc.Found(sc.OK, 1, 200), "library": sc.Found(sc.OK, 5, 200)}
        self.full, self.left_alone = set(), set()
        self.gate = threading.Event()
        self.gate.set()

        def look(access, wanted, *, pause, seconds, stopped, step):
            self.asked.append(list(wanted))
            self.left_alone = set(access.full)
            access.full |= self.full
            step(wanted[0], 1, len(wanted))
            self.gate.wait(5)
            if isinstance(self.found, Exception):
                raise self.found
            return {} if stopped() else {i: f for i, f in self.found.items() if i in wanted}

        self.desk = sd.CheckDesk(lambda: self.s, lambda: Translator("en"), log=self.logged.append, post=self.jobs.append, changed=lambda: setattr(self, "shown", self.shown + 1),
                                 desktop=lambda _t, x: self.said.append(("pc", x)), phone=lambda _t, x, _p: self.said.append(("phone", x)), out=lambda _t, x, _p: self.said.append(("out", x)),
                                 blocked=lambda: self.busy, owner=lambda s: s.steam_id, look=look, clock=lambda: self.now)

    def drain(self):
        while self.jobs:
            self.jobs.pop(0)()

    def work(self):
        while self.desk._thread is not None:
            self.desk._thread.join(5)
            self.drain()

    def by_itself(self, hours):
        """The clock moves on, and the desk does what is due."""
        self.now += hours * 3600
        self.desk._next = 0.0
        before = len(self.asked)
        self.desk.tick(1.0)
        self.work()
        return len(self.asked) - before

    def test_off_by_default(self):
        for second in range(0, 1000, 10):
            self.desk.tick(second)
        self.assertEqual(self.asked, [])

    def test_a_change_is_reported_when_it_stays(self):
        self.s = dataclasses.replace(self.s, sc_on=True)
        self.assertEqual([self.by_itself(h) for h in (0, 1, 24)], [1, 0, 1])
        self.found["market"] = sc.Found(sc.CHANGED, code=200, kind="page")
        self.assertEqual(self.by_itself(25), 1)
        self.assertEqual(self.said, [])
        self.assertEqual(self.by_itself(1.1), 1)        # asked again after an hour, not after a day
        self.assertEqual([w for w, _x in self.said], ["pc", "phone", "out"])
        self.assertIn("Prices on the market", self.said[0][1])
        self.assertEqual(self.by_itself(1.1), 0)
        self.by_itself(24)
        self.assertEqual(len(self.said), 3)
        self.found["market"] = sc.Found(sc.OK, 1, 200)
        self.by_itself(24)
        self.assertEqual(self.said[-1][1], "Works again: Prices on the market.")

    def test_only_what_is_in_doubt_is_asked_again(self):
        """v3.3.9: all questions were asked every hour instead of every day, as long as one was in doubt."""
        self.s = dataclasses.replace(self.s, sc_on=True, sc_sure=3)
        self.found["market"] = sc.Found(sc.CHANGED, code=200)
        self.by_itself(0)
        self.assertEqual([self.by_itself(h) for h in (0.5, 0.6, 0.5, 0.6, 1.1, 5)], [0, 1, 0, 1, 0, 0])
        self.assertEqual(self.asked, [["price", "market", "library"], ["market"], ["market"]])
        self.assertEqual(len(self.said), 3)
        self.assertEqual((self.by_itself(16), len(self.asked[-1])), (1, 3))      # and the regular look comes when it always came

    def test_a_question_nobody_asks_any_more_is_not_in_doubt(self):
        self.s = dataclasses.replace(self.s, sc_on=True, sc_sure=3)
        self.found["market"] = sc.Found(sc.CHANGED, code=200)
        self.by_itself(0)
        self.s = dataclasses.replace(self.s, sc_probes=["price"])
        self.assertEqual([self.by_itself(2) for _ in range(5)], [0] * 5)
        self.found["price"] = sc.Found(sc.DOWN, code=503)
        self.by_itself(20)
        self.assertEqual([self.by_itself(2) for _ in range(5)], [0] * 5)          # a fault is not worth a message with these settings

    def test_too_many_questions_count_for_a_look_by_hand_too(self):
        self.full = {sc.SHOP}
        self.assertTrue(self.desk.start())
        self.work()
        for minutes, want in ((1, {sc.SHOP}), (10, {sc.SHOP}), (5, set())):
            self.full = set()
            self.now += minutes * 60
            self.desk.start()
            self.work()
            self.assertEqual(self.left_alone, want, minutes)
        self.full = {sc.API}
        self.desk.start()
        self.work()
        self.desk.other_account()           # it is about the connection, not about the account
        self.desk.start()
        self.work()
        self.assertEqual(self.left_alone, {sc.API})

    def test_a_changed_setting_does_not_undo_a_stop_or_the_wait_after_the_start(self):
        self.s = dataclasses.replace(self.s, sc_on=True)
        self.desk.options_changed()
        self.desk.tick(1000.0)
        self.assertEqual(self.asked, [])
        self.gate.clear()
        self.desk._next = 0.0
        self.desk.tick(1.0)
        self.desk.stop()
        self.gate.set()
        self.work()
        self.s = dataclasses.replace(self.s, sc_slow=20)
        self.desk.options_changed()
        self.assertEqual(self.by_itself(0.1), 0)
        for on in (False, True):            # switched off and on: that is a wish
            self.s = dataclasses.replace(self.s, sc_on=on)
            self.desk.options_changed()
        self.assertEqual(self.by_itself(0.1), 1)

    def test_a_look_by_hand_says_nothing_on_the_phone(self):
        self.s = dataclasses.replace(self.s, sc_sure=1)
        self.found["price"] = sc.Found(sc.CHANGED, code=200)
        self.assertTrue(self.desk.start())
        self.assertFalse(self.desk.start())
        self.work()
        self.assertEqual(self.said, [])
        self.assertIn("2 of 3 answers are as expected · different: 1", self.logged[0])

    def test_one_question_does_not_put_off_the_regular_look(self):
        self.s = dataclasses.replace(self.s, sc_on=True)
        self.by_itself(0)
        self.now += 23 * 3600
        self.assertTrue(self.desk.start(["market"]))
        self.work()
        self.assertEqual(self.asked[-1], ["market"])
        self.assertEqual(self.by_itself(1.1), 1)

    def test_a_question_left_out_never_disturbs_a_later_message(self):
        self.s = dataclasses.replace(self.s, sc_on=True, sc_sure=1)
        self.found["market"] = sc.Found(sc.CHANGED, code=200)
        self.desk.start()
        self.work()
        self.s = dataclasses.replace(self.s, sc_probes=["price"])
        self.by_itself(25)
        self.assertEqual(self.said, [])
        self.assertEqual(self.desk.view.rows["market"].found.state, sc.OFF)

    def test_a_stopped_look_does_not_come_back_at_once(self):
        self.s = dataclasses.replace(self.s, sc_on=True)
        self.gate.clear()
        self.desk._next = 0.0
        self.desk.tick(1.0)
        self.assertTrue(self.desk.running)
        self.desk.stop()
        self.gate.set()
        self.work()
        self.assertEqual([self.by_itself(h) for h in (0.1, 0.5, 0.5)], [0, 0, 1])

    def test_a_late_answer_of_the_old_account_is_thrown_away(self):
        self.gate.clear()
        self.desk.start()
        thread = self.desk._thread
        self.desk.other_account()
        self.gate.set()
        thread.join(5)
        self.drain()
        self.assertEqual(self.desk._read().rows, {})
        self.assertFalse(self.desk.view.running)

    def test_another_account_keeps_only_the_public_answers(self):
        self.desk.start()
        self.work()
        self.desk.other_account()
        self.assertEqual(set(self.desk._read().rows), {"price", "market"})

    def test_an_error_never_carries_an_address(self):
        self.found = ValueError("https://x/?key=" + KEY)
        self.desk.start()
        self.work()
        self.assertNotIn(KEY, "".join(self.logged))
        self.assertFalse(self.desk.running)

    def test_blocked_and_nothing_chosen(self):
        self.busy = True
        self.assertFalse(self.desk.start())
        self.assertFalse(self.desk.action("check_look", {})["ok"])
        self.busy, self.s = False, dataclasses.replace(self.s, sc_probes=[])
        self.assertEqual(self.desk.action("check_look", {}), {"ok": False, "error": "No question is selected in the settings."})

    def test_the_phone(self):
        ask = lambda lang="de": json.loads(json.dumps(remote_steam_check.answer(self.desk, {"lang": lang}, "en")))
        self.assertEqual((ask()["at"], ask()["running"]), (0, False))
        self.drain()
        self.gate.clear()
        self.assertTrue(self.desk.action("check_look", {})["ok"])
        while not self.jobs:
            pass
        self.jobs.pop(0)()
        got = ask()
        self.assertEqual((got["running"], got["n"], got["of"], got["asking"]), (True, 1, 3, Translator("de")("sc_p_price")))
        self.found["library"] = sc.Found(sc.KEY, code=403)
        self.gate.set()
        self.work()
        got = ask()
        self.assertEqual((got["good"], got["trouble"], got["skipped"], got["running"], got["asking"]), (2, 1, 28, False, ""))
        self.assertEqual({i["id"] for i in got["items"]}, set(sc.IDS))
        self.assertEqual([i["id"] for i in got["items"] if i["group"] == "public"], [p.id for p in sc.PROBES if p.group == "public"])
        self.assertEqual(next(i["id"] for i in got["items"] if i["group"] == "key"), "library", "what needs a look comes first")
        row = next(i for i in got["items"] if i["id"] == "library")
        self.assertEqual((row["state"], row["group"], row["why"]), ("key", "key", Translator("de")("sc_w_key")))
        self.assertNotIn(KEY, json.dumps(got))
        self.assertNotIn(ME, json.dumps(got))
        self.assertEqual(ask("xx")["groups"]["public"], "Open to everybody")

    def test_orders_of_the_phone(self):
        for one in ("rubbish", 5, ["price"], {"a": 1}):
            self.assertFalse(self.desk.action("check_look", {"probe": one})["ok"])
        self.assertTrue(self.desk.action("check_look", {"probe": "market"})["ok"])
        self.work()
        self.assertEqual(self.asked, [["market"]])
        self.assertTrue(self.desk.action("check_stop", {})["ok"])
        self.assertFalse(self.desk.action("check_x", {})["ok"])


class AccessTest(unittest.TestCase):
    def test_what_is_asked_with(self):
        s = SimpleNamespace(free_sessionid="a", free_steam_login_secure=token(), api_key=KEY, steam_path="")
        got = sc.access_from(s, ME)
        self.assertEqual((got.steam_id, got.me, got.can(sc.WITH_LOGIN), got.can(sc.WITH_KEY)), (ME, int(ME), "", ""))
        self.assertNotIn(token(), repr(got))


if __name__ == "__main__":
    unittest.main()
