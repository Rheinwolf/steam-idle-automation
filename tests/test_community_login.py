"""The community's own login cookie (v4.3.2). Every token here is made up."""
import base64
import http.cookiejar
import json
import tempfile
import threading
import time
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

from steam_idle import card_farming as cf, community_login as cl, steam_login

STEAMID = 76561197960265729


def cookie(audience, ends=3600.0, steamid=STEAMID) -> str:
    body = base64.urlsafe_b64encode(json.dumps({"aud": audience, "exp": time.time() + ends}).encode()).decode()
    return f"{steamid}%7C%7Cx.{body.rstrip('=')}.y"


STORE, COMMUNITY = cookie(["web:store"]), cookie(["web:community"])


class CommunityLoginTest(unittest.TestCase):
    def setUp(self):
        cl.forget()
        self.addCleanup(cl.forget)
        self.asked = 0

    def fetch(self, answer):
        def ask():
            self.asked += 1
            return answer
        return ask

    def test_what_a_cookie_opens(self):
        for value, opens in ((STORE, False), (COMMUNITY, True), (cookie("web:community"), True),
                             (cookie(["web:store", "mobile"]), True), (f"{STEAMID}||plain", True)):
            self.assertEqual(cl.opens_community(value), opens, value)
        self.assertTrue(cl.usable(COMMUNITY, STEAMID))
        self.assertFalse(cl.usable(COMMUNITY, STEAMID + 1))
        self.assertFalse(cl.usable(cookie(["web:community"], ends=30), STEAMID))
        for broken in ("", "x", "deleted", "1%7C%7Ca.b.c"):
            self.assertFalse(cl.usable(broken, STEAMID))

    def test_the_store_cookie_is_replaced_once(self):
        self.assertEqual(cl.secure_for(STORE, self.fetch(COMMUNITY)), COMMUNITY)
        self.assertEqual(cl.secure_for(STORE, self.fetch("")), COMMUNITY)      # held now
        self.assertEqual(self.asked, 1)
        cl.forget()
        self.assertEqual(cl.secure_for(cookie(["web:community", "web:store"]), self.fetch("")).split(".")[0],
                         f"{STEAMID}%7C%7Cx")
        self.assertEqual(self.asked, 1)                                         # good enough as it is

    def test_without_success_it_waits(self):
        other = cookie(["web:community"], steamid=STEAMID + 1)
        self.assertEqual(cl.secure_for(STORE, self.fetch(other)), STORE)       # somebody else's login
        self.assertEqual(cl.secure_for(STORE, self.fetch(COMMUNITY)), STORE)
        self.assertEqual(self.asked, 1)
        cl.forget()
        self.assertEqual(cl.secure_for(STORE, self.fetch(COMMUNITY)), COMMUNITY)

    def test_a_refused_cookie_does_not_open_the_browser_over_and_over(self):
        """v4.7.6: every refused page used to start 20 seconds of waiting for a profile that is signed out."""
        cl.secure_for(STORE, self.fetch(""))
        cl.drop()
        self.assertEqual(cl.secure_for(STORE, self.fetch(COMMUNITY)), STORE)
        self.assertEqual(self.asked, 1)
        cl.remember(COMMUNITY)                              # signed in again: counts at once
        self.assertEqual(cl.secure_for(STORE, self.fetch("")), COMMUNITY)
        cl.drop()
        self.assertEqual(cl.secure_for(STORE, self.fetch(COMMUNITY)), COMMUNITY)
        self.assertEqual(self.asked, 2)

    def test_no_second_browser_while_somebody_signs_in(self):
        steam_login.window_open.set()
        self.addCleanup(steam_login.window_open.clear)
        with mock.patch.object(steam_login, "refresh_steam_cookies_headless") as refresh:
            self.assertEqual(cl.secure_for(STORE), STORE)
        refresh.assert_not_called()

    def test_session_sends_the_community_cookie(self):
        cl.remember(COMMUNITY)
        session, seen = cf.CommunitySession("sid", STORE), []

        class Opener:
            def open(self, req, timeout=0):
                session._jar.add_cookie_header(req)
                seen.append(req.get_header("Cookie"))

        real = cf.SteamWebSession.build_opener

        def build(self):
            real(self)
            return Opener()

        with mock.patch.object(cf.SteamWebSession, "build_opener", build):
            for _ in range(2):
                session.open(urllib.request.Request("https://steamcommunity.com/my/badges"))
        for header in seen:
            self.assertIn(f"steamLoginSecure={COMMUNITY}", header)
            self.assertIn("sessionid=sid", header)
            self.assertNotIn(STORE, header)
        self.assertIsInstance(session._jar, http.cookiejar.CookieJar)


class CaptureTest(unittest.TestCase):
    """The Mini-Browser hands over both cookies; the values never reach the log."""

    def setUp(self):
        cl.forget()
        self.addCleanup(cl.forget)

    def jar(self, community=""):
        found = [{"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": STORE}]
        if community:
            found.append({"domain": "steamcommunity.com", "name": "steamLoginSecure", "value": community})
        return found

    def run_it(self, jars, stop=None, wait=2.2):
        pages, logged = [], []

        def command(_ws, method, params=None, timeout=0):
            pages.append((method, params["url"]))

        with mock.patch.object(steam_login, "_cdp_fetch_cookies", side_effect=lambda *_a, **_k: jars.pop(0) if
                               len(jars) > 1 else jars[0]), \
                mock.patch.object(steam_login, "_cdp_command", side_effect=command), \
                mock.patch.object(steam_login, "COMMUNITY_WAIT_SECONDS", wait), \
                mock.patch.object(steam_login, "dlog_info", side_effect=lambda *a: logged.append(a)):
            got = steam_login._community_cookie("ws://x", STORE, stop or threading.Event())
        self.assertNotIn(COMMUNITY, str(logged))
        return got, pages

    def test_already_there(self):
        self.assertEqual(self.run_it([self.jar(COMMUNITY)]), (COMMUNITY, []))
        self.assertEqual(cl.secure_for(STORE, lambda: self.fail("nothing to fetch")), COMMUNITY)

    def test_the_community_page_is_opened_for_it(self):
        # The eighth look comes after 2.1 s of pauses alone; slow Macs need longer. It ends as soon as the cookie is there.
        got, pages = self.run_it([self.jar()] * 7 + [self.jar(COMMUNITY)], wait=20)
        self.assertEqual(got, COMMUNITY)
        self.assertEqual(pages, [("Target.createTarget", steam_login.COMMUNITY_LOGIN_URL)])

    def test_none_or_an_old_one(self):
        old = cookie(["web:community"], ends=-5)
        self.assertEqual(self.run_it([self.jar(old)])[0], "")
        self.assertEqual(self.run_it([None])[0], "")

    def test_clearing_the_profile_forgets_it(self):
        cl.remember(COMMUNITY)
        with tempfile.TemporaryDirectory() as tmp:
            steam_login.clear_login_profile(Path(tmp) / "none")
        self.assertEqual(cl._held, {})


if __name__ == "__main__":
    unittest.main()
