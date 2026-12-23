"""An expired Steam sign-in only pauses Free Packages (v4.4.3), and the quiet renewal can work."""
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
from steam_idle import config as cfg, i18n_login_pause, login_pause, steam_login
from steam_idle.i18n import TEXTS

try:
    import tkinter as tk
    HAS_TK = True        # no window here: Tk 9.1 on the Mac crashes after one that was never shown
except Exception:  # noqa: BLE001 - no tkinter
    HAS_TK = False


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


class BrowserEndTests(unittest.TestCase):
    """Before v4.4.3 the Mini-Browser was ended before it had saved the sign-in."""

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


@unittest.skipUnless(HAS_TK, "needs tkinter")
class WindowTests(unittest.TestCase):
    def setUp(self) -> None:
        from steam_idle import app as app_mod
        from steam_idle.config import Settings, save_settings
        self.mod, self.real_restore = app_mod, app_mod.App._restore_login_from_profile
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        self.addCleanup(lambda: cfg.set_data_dir(old))
        cfg.set_data_dir(Path(tmp.name) / "data")
        save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", language="en"), cfg.CONFIG_FILE)
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("needs a display")
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        for target, name, value in (
                (app_mod.App, "_load_library", mock.Mock()), (app_mod.App, "_restore_login_from_profile", mock.Mock()),
                (login_pause, "LOOK_SECONDS", 0.05), (app_mod, "internet_available", lambda: True)):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        self.app = app = app_mod.App(self.root)
        app.vars["free_sessionid"].set("sid")
        app.vars["free_steam_login_secure"].set("dead")
        app.vars["free_use_store_search"].set(False)
        self.addCleanup(lambda: self.app.pipeline_stop.set())

    def pump(self, check, seconds: float = 12.0) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.root.update()
            if check():
                return True
            time.sleep(0.01)
        return False

    def test_a_dialog_does_not_hold_everything_up(self) -> None:
        """23.12.: the box was open for 50 minutes, and nothing else was dealt with meanwhile."""
        dealt, seen = [], []

        def dialog() -> None:       # like messagebox: comes back only after its own event loop
            seen.append(self.pump(lambda: dealt, 6))

        with mock.patch.object(self.mod, "POLL_SPARE_MS", 100):
            self.app.events.put(("call", dialog))
            self.root.after(300, lambda: self.app.events.put(("call", lambda: dealt.append(1))))
            self.assertTrue(self.pump(lambda: seen))
        self.assertEqual(seen, [True])
        self.pump(lambda: False, 0.8)
        polls = [i for i in self.root.tk.splitlist(self.root.tk.call("after", "info"))
                 if "_poll" in str(self.root.tk.call("after", "info", i))]
        self.assertEqual(len(polls), 1)     # and it does not run twice from then on

    def test_a_running_claimer_takes_the_early_renewal_over(self) -> None:
        app, mod = self.app, self.mod
        old = cookie(3600)
        app.settings.free_steam_login_secure = old
        app._free_run_session = mod.SteamWebSession("sid", old)
        app.pipeline_active = True
        res = steam_login.LoginCaptureResult(ok=True, sessionid="new", steam_login_secure="fresh", account_name="tobi")
        with mock.patch.object(mod.App, "_restore_login_from_profile", self.real_restore), \
                mock.patch.object(mod, "refresh_steam_cookies_headless", return_value=res) as ask:
            app._renew_login_early()
            self.assertTrue(self.pump(lambda: app.settings.free_steam_login_secure == "fresh"))
            app._renew_login_early()
        self.assertEqual(ask.call_count, 1)
        self.assertEqual((app._free_run_session.sessionid, app._free_run_session.steam_login_secure), ("new", "fresh"))
        self.assertTrue(app.pipeline_active)
        app.pipeline_active = False

    def test_only_free_packages_waits(self) -> None:
        app, mod = self.app, self.mod
        batches: list[str] = []

        def batch(_items, session, *_a, **_kw):
            batches.append(session.steam_login_secure)
            app.pipeline_stop.set()
            return mod.BatchClaimStats()

        def verify(session):
            return session.steam_login_secure == "fresh", "tobi"

        app._free_imported_subids = [1001]
        with mock.patch.object(mod, "verify_session", verify), mock.patch.object(mod, "claim_free_batch", batch), \
                mock.patch.object(mod.messagebox, "showwarning") as box:
            app.on_start_pipeline()
            self.assertTrue(self.pump(lambda: app._free_login_wait))
            self.assertTrue(app.pipeline_active)
            self.assertEqual(app.remote_status()["free"]["pause_reason"], app.t("free_login_paused"))
            self.assertTrue(self.pump(lambda: app.free_card_vars["free_card_phase"].get() == app.t("free_login_phase")))
            app.settings.free_sessionid, app.settings.free_steam_login_secure = "new", "fresh"
            self.assertTrue(self.pump(lambda: not app._free_login_wait))
            self.assertTrue(app._pipeline_thread.is_alive() or batches)
            app.pipeline_stop.set()
            self.assertTrue(self.pump(lambda: not app.pipeline_active))
            box.assert_not_called()
        self.assertEqual(app.remote_status()["free"]["pause_reason"], "")


if __name__ == "__main__":
    unittest.main()
