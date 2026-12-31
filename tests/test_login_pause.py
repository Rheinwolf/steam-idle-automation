"""An expired Steam sign-in only pauses Free Packages (v2.0.0), and the quiet renewal can work."""
from __future__ import annotations

import base64
import json
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import test_000_key_isolation  # noqa: F401
from steam_idle import i18n, login_pause, steam_login
from steam_idle.i18n import TEXTS

i18n_login_pause = i18n.area("login_pause")


class WaitTests(unittest.TestCase):
    def setUp(self) -> None:
        for name, value in (("LOOK_SECONDS", 0.005), ("RENEW_SECONDS", 1000.0)):
            patch = mock.patch.object(login_pause, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        self.stop = threading.Event()
        self.login = ("sid", "dead")
        self.asked: list[str] = []
        self.shown = 0

    def wait(self, accept=lambda _secure: True, renew=lambda: False, online=lambda: True, on_show=None) -> bool:
        def ask(_sid: str, secure: str) -> bool:
            self.asked.append(secure)
            return accept(secure)

        def show() -> None:
            self.shown += 1
            if on_show:
                on_show(self.shown)
            if self.shown > 400:
                self.stop.set()

        return login_pause.wait_for_login(self.stop, "dead", current=lambda: self.login, accept=ask, renew=renew,
                                          online=online, show=show)

    def test_goes_on_with_the_new_login(self) -> None:
        def sign_in(n: int) -> None:
            if n == 3:
                self.login = ("sid", "fresh")

        self.assertTrue(self.wait(on_show=sign_in))
        self.assertEqual(self.asked, ["fresh"])     # the dead one is never asked again

    def test_a_refused_one_is_asked_once(self) -> None:
        self.login = ("sid", "wrong")
        self.assertFalse(self.wait(accept=lambda _s: False))
        self.assertEqual(self.asked, ["wrong"])

    def test_without_internet_it_is_asked_again(self) -> None:
        self.login = ("sid", "fresh")
        self.assertTrue(self.wait(accept=lambda _s: len(self.asked) >= 3, online=lambda: False))

    def test_quiet_renewal_is_tried_again_later(self) -> None:
        with mock.patch.object(login_pause, "RENEW_SECONDS", 0.02):
            self.assertTrue(self.wait(renew=lambda: True))
        self.assertEqual(self.asked, [])

    def test_stop(self) -> None:
        self.assertFalse(self.wait(on_show=lambda n: self.stop.set() if n == 2 else None))
        self.assertEqual(self.shown, 2)


def cookie(left: float, now: float | None = None) -> str:
    body = json.dumps({"exp": int((time.time() if now is None else now) + left)}).encode()
    return "76561197960265729%7C%7Cx." + base64.urlsafe_b64encode(body).decode().rstrip("=") + ".y"


class EarlyTests(unittest.TestCase):
    def test_some_hours_before_the_end_and_not_all_the_time(self) -> None:
        renewal, now = login_pause.EarlyRenewal(), 1_800_000_000.0
        self.assertFalse(renewal.due(cookie(36000, now), now))
        self.assertFalse(renewal.due("no token", now))
        soon = cookie(7200, now)
        self.assertEqual([renewal.due(soon, now + s) for s in (0, 600, 1860)], [True, False, True])
        over = cookie(-3600, now)
        self.assertEqual([renewal.due(over, now + s) for s in (0, 3600, 6 * 3600)], [True, False, True])


class EndWarningTests(unittest.TestCase):
    """v3.7.3: a login that cannot renew itself is told about while it still works."""

    def test_once_for_each_login(self) -> None:
        now, w = time.time(), login_pause.EndWarning()
        one, two = cookie(5 * 3600, now), cookie(9 * 3600, now)
        self.assertEqual([w.due(one, None, now), w.due(one, True, now), w.due("", False, now)], [0, 0, 0])
        self.assertEqual([w.due(one, False, now), w.due(one, False, now), w.due(two, False, now)], [5, 0, 9])
        self.assertEqual(login_pause.EndWarning().due(cookie(-5, now), False, now), 0, "it is over: the pause tells about that")
        self.assertEqual(login_pause.EndWarning().due(cookie(60, now), False, now), 1)

    def test_looks_once_after_the_start(self) -> None:
        clock = [0.0]
        w = login_pause.EndWarning(lambda: clock[0])
        self.assertFalse(w.look("x", None), "not right at the start")
        clock[0] = login_pause.LOOK_AFTER_SECONDS
        self.assertFalse(w.look("", None) or w.look("x", True) or w.look("x", False))
        self.assertEqual([w.look("x", None), w.look("x", None)], [True, False])


class BrowserEndTests(unittest.TestCase):
    """Before v2.0.0 the Mini-Browser was ended before it had saved the sign-in."""

    class Proc:
        def __init__(self, ends_after: float) -> None:
            self.ends, self.killed = time.monotonic() + ends_after, False

        def poll(self):
            return 0 if self.killed or time.monotonic() >= self.ends else None

        def terminate(self) -> None:
            self.killed = True

        kill = terminate

        def wait(self, timeout=None) -> int:
            return 0

    def close(self, proc, ws_url="ws://x") -> None:
        with mock.patch.object(steam_login, "_cdp_browser_close") as asked:
            steam_login._close_browser(proc, ws_url, 1)
        self.assertEqual(asked.called, bool(ws_url))

    def test_it_may_finish_saving(self) -> None:
        proc = self.Proc(0.5)
        self.close(proc)
        self.assertFalse(proc.killed)

    def test_one_that_hangs_is_ended(self) -> None:
        proc = self.Proc(99)
        with mock.patch.object(steam_login, "CLOSE_SECONDS", 0.3):
            self.close(proc)
        self.assertTrue(proc.killed)

    def test_edge_whose_launcher_is_gone(self) -> None:
        answers = ["ws://x", "ws://x", None]
        with mock.patch.object(steam_login, "_cdp_websocket_url", lambda *_a, **_kw: answers.pop(0)):
            self.close(self.Proc(-1))
        self.assertEqual(answers, [])

    def test_quiet_renewal_leaves_the_sign_in_window_alone(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(steam_login, "capture_steam_login") as capture:
            steam_login.window_open.set()
            try:
                res = steam_login.refresh_steam_cookies_headless(Path(tmp))
            finally:
                steam_login.window_open.clear()
        self.assertEqual((res.ok, res.reason, capture.called), (False, "window_open", False))

    def test_remember_me(self) -> None:
        cookie = {"name": "steamRefresh_steam", "domain": "login.steampowered.com", "session": False, "value": "x"}
        self.assertTrue(steam_login.login_is_remembered([cookie]))
        self.assertFalse(steam_login.login_is_remembered([{**cookie, "session": True}]))
        self.assertFalse(steam_login.login_is_remembered([{**cookie, "domain": "example.com"}]))
        self.assertFalse(steam_login.login_is_remembered([]))

    def test_a_real_browser_keeps_its_cookies(self) -> None:
        exe = next((p for p in map(Path, ("/opt/pw-browsers/chromium", "/usr/bin/google-chrome")) if p.is_file()), None)
        if exe is None:
            self.skipTest("no Chromium here")
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            def start():
                port = steam_login._pick_free_port()
                proc = subprocess.Popen([str(exe), "--headless=new", "--no-sandbox", "--disable-gpu", "--no-first-run",
                                         f"--user-data-dir={tmp}", f"--remote-debugging-port={port}", "about:blank"],
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                end = time.monotonic() + 20
                while time.monotonic() < end:
                    url = steam_login._cdp_websocket_url(port)
                    if url:
                        return proc, url, port
                    time.sleep(0.2)
                proc.kill()
                self.skipTest("Chromium does not start here")

            proc, url, port = start()
            steam_login._cdp_command(url, "Storage.setCookies", {"cookies": [
                {"name": "kept", "value": "1", "domain": "example.com", "path": "/", "expires": time.time() + 9999}]})
            steam_login._close_browser(proc, url, port)
            proc, url, port = start()
            names = [c["name"] for c in steam_login._cdp_fetch_cookies(url) or []]
            steam_login._close_browser(proc, url, port)
        self.assertIn("kept", names)


class TextTests(unittest.TestCase):
    def test_every_language_and_the_real_button(self) -> None:
        for lang, texts in i18n_login_pause.TEXTS.items():
            for key, text in texts.items():
                self.assertEqual(TEXTS[lang][key], text)
            for key in ("free_auth_failed", "free_login_paused"):
                with self.subTest(lang=lang, key=key):
                    self.assertIn(TEXTS[lang]["free_mini_login_btn"], TEXTS[lang][key])


if __name__ == "__main__":
    unittest.main()
