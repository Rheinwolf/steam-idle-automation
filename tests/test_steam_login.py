"""Unit tests for the built-in Steam Mini-Browser login & CDP WebSocket client."""

from __future__ import annotations

import socket
import struct
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import steam_login  # noqa: E402
from steam_idle.steam_login import (  # noqa: E402
    LoginCaptureResult,
    capture_steam_login,
    clear_login_profile,
    encode_ws_frame,
    extract_steam_store_cookies,
    find_chromium_browser,
    recv_ws_message,
    refresh_steam_cookies_headless,
)


def _server_ws_frame(payload: bytes, opcode: int = 0x1, fin: bool = True) -> bytes:
    """Build an unmasked server->client WebSocket frame for testing."""
    b1 = (0x80 if fin else 0x00) | (opcode & 0x0F)
    n = len(payload)
    if n < 126:
        return bytes([b1, n]) + payload
    if n < 65536:
        return bytes([b1, 126]) + struct.pack("!H", n) + payload
    return bytes([b1, 127]) + struct.pack("!Q", n) + payload


class SteamLoginTests(unittest.TestCase):
    def setUp(self) -> None:
        # The stand-ins never end by themselves; the real wait is tested in test_login_pause.py.
        patch = mock.patch.object(steam_login, "CLOSE_SECONDS", 0.2)
        patch.start()
        self.addCleanup(patch.stop)

    def test_extract_steam_store_cookies_prefers_store_domain(self) -> None:
        cookies = [
            {"domain": "steamcommunity.com", "name": "sessionid", "value": "comm_sid"},
            {"domain": "steamcommunity.com", "name": "steamLoginSecure", "value": "76561198000000000%7C%7Ccomm_jwt"},
            {"domain": ".steampowered.com", "name": "sessionid", "value": "root_sid"},
            {"domain": "store.steampowered.com", "name": "sessionid", "value": "store_sid"},
            {"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": "76561198000000000%7C%7Cstore_jwt"},
            {"domain": "help.steampowered.com", "name": "sessionid", "value": "help_sid"},
        ]
        sid, login = extract_steam_store_cookies(cookies)
        self.assertEqual(sid, "store_sid")
        self.assertEqual(login, "76561198000000000%7C%7Cstore_jwt")

        # Ignores invalid steamLoginSecure without SteamID||JWT separator
        sid2, login2 = extract_steam_store_cookies([
            {"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": "deleted"},
        ])
        self.assertEqual((sid2, login2), ("", ""))

    def test_ws_frame_encode_and_fragmented_ping_decode(self) -> None:
        frame = encode_ws_frame(b"hello", mask_key=b"\x01\x02\x03\x04")
        self.assertEqual(frame[0], 0x81)
        self.assertEqual(frame[1], 0x80 | 5)
        self.assertEqual(frame[2:6], b"\x01\x02\x03\x04")
        unmasked = bytes(b ^ frame[2 + (i % 4)] for i, b in enumerate(frame[6:]))
        self.assertEqual(unmasked, b"hello")

        # Test receiving: Ping (must auto-reply Pong) + 2 fragmented extended frames!
        s_client, s_server = socket.socketpair()
        try:
            part1 = b'{"id":1,"result":{"cookies":[' + b"x" * 200
            part2 = b"]}}"
            s_server.sendall(
                _server_ws_frame(b"ping", opcode=0x9, fin=True)
                + _server_ws_frame(part1, opcode=0x1, fin=False)
                + _server_ws_frame(part2, opcode=0x0, fin=True)
            )
            msg = recv_ws_message(s_client)
            self.assertEqual(msg, (part1 + part2).decode("utf-8"))
            # Verify Pong frame was written back to server
            pong_hdr = s_server.recv(10)
            self.assertEqual(pong_hdr[0], 0x8A)
        finally:
            s_client.close()
            s_server.close()

    def test_find_browser_and_clear_profile(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_exe = Path(tmp) / "msedge.exe"
            fake_exe.write_bytes(b"")
            self.assertEqual(find_chromium_browser(extra_paths=[fake_exe]), fake_exe)

            prof = Path(tmp) / "steam_login_profile"
            prof.mkdir()
            (prof / "Cookies").write_text("x", encoding="utf-8")
            self.assertTrue(clear_login_profile(prof))
            self.assertFalse(prof.exists())
            self.assertFalse(clear_login_profile(prof))

    def test_refresh_headless_returns_no_profile_if_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            res = refresh_steam_cookies_headless(Path(tmp) / "nonexistent")
            self.assertFalse(res.ok)
            self.assertEqual(res.reason, "no_profile")

    def test_two_refreshes_do_not_end_each_other(self) -> None:
        """v1.8.1: after an update Free Packages and the window asked at once, and both ended without a login."""
        running, most, lock = 0, 0, threading.Lock()

        def capture(_profile, **_kw):
            nonlocal running, most
            with lock:
                running += 1
                most = max(most, running)
            time.sleep(0.3)
            with lock:
                running -= 1
            return LoginCaptureResult(ok=True, sessionid="s", steam_login_secure="t")

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(steam_login, "capture_steam_login", capture):
            got: list[LoginCaptureResult] = []
            threads = [threading.Thread(target=lambda: got.append(refresh_steam_cookies_headless(Path(tmp))))
                       for _ in range(2)]
            for th in threads:
                th.start()
            stopped = threading.Event()
            stopped.set()
            self.assertTrue(refresh_steam_cookies_headless(Path(tmp), stop_event=stopped).cancelled)
            for th in threads:
                th.join(10)
        self.assertEqual(([r.ok for r in got], most), ([True, True], 1))

    def test_capture_steam_login_ignores_old_expired_token_then_captures_fresh(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_exe = Path(tmp) / "msedge.exe"
            fake_exe.write_bytes(b"")
            prof = Path(tmp) / "profile"

            class FakeProc:
                def __init__(self):
                    self.terminated = False

                def poll(self):
                    return None

                def terminate(self):
                    self.terminated = True

                def wait(self, timeout=None):
                    return 0

                def kill(self):
                    self.terminated = True

            fake_proc = FakeProc()
            poll_count = [0]

            def fake_cdp_cookies(_ws, timeout=3.0):
                poll_count[0] += 1
                if poll_count[0] == 1:
                    # First poll still sees yesterday's expired cookie
                    return [
                        {"domain": "store.steampowered.com", "name": "sessionid", "value": "old_sid"},
                        {"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": "7656%7C%7COLD"},
                    ]
                # Second poll sees brand-new login cookie (even without sessionid yet!)
                return [
                    {"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": "7656%7C%7CFRESH"},
                ]

            def fake_verify(sess):
                if sess.steam_login_secure == "7656%7C%7CFRESH":
                    sess.sessionid = "fresh_sid_from_html"
                    return True, "Rheinwolf"
                return False, "expired"

            with mock.patch("steam_idle.steam_login.subprocess.Popen", return_value=fake_proc), \
                 mock.patch("steam_idle.steam_login._cdp_websocket_url", return_value="ws://127.0.0.1:9999/devtools/browser/x"), \
                 mock.patch("steam_idle.steam_login._cdp_has_open_pages", return_value=True), \
                 mock.patch("steam_idle.steam_login._cdp_browser_close") as mock_close, \
                 mock.patch("steam_idle.steam_login._cdp_fetch_cookies", side_effect=fake_cdp_cookies):
                res = capture_steam_login(
                    prof,
                    headless=False,
                    timeout_seconds=10.0,
                    ignore_expired_token="7656%7C%7COLD",
                    browser_path=fake_exe,
                    verify_fn=fake_verify,
                )
            self.assertEqual(
                res,
                LoginCaptureResult(
                    ok=True,
                    sessionid="fresh_sid_from_html",
                    steam_login_secure="7656%7C%7CFRESH",
                    account_name="Rheinwolf",
                    remembered=False,
                ),
            )
            mock_close.assert_called_once()
            self.assertTrue(fake_proc.terminated)

    def test_capture_survives_edge_launcher_reparent_exit_and_detects_cdp_close(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_exe = Path(tmp) / "msedge.exe"
            fake_exe.write_bytes(b"")
            prof = Path(tmp) / "profile"

            class ImmediateExitLauncher:
                """Simulates Edge's Windows 11 compat-layer launcher exiting immediately with code 0."""

                def poll(self):
                    return 0

                def terminate(self):
                    pass

                def wait(self, timeout=None):
                    return 0

                def kill(self):
                    pass

            # 1. Even though launcher exited immediately (poll() == 0), CDP is alive -> succeeds!
            ws_calls = [0]

            def ws_ready_second_try(_port, timeout=0):
                ws_calls[0] += 1
                return "ws://127.0.0.1:9999/devtools/browser/child" if ws_calls[0] >= 2 else None

            with mock.patch("steam_idle.steam_login.subprocess.Popen", return_value=ImmediateExitLauncher()) as popen_mock, \
                 mock.patch("steam_idle.steam_login._cdp_websocket_url", side_effect=ws_ready_second_try), \
                 mock.patch("steam_idle.steam_login._cdp_has_open_pages", return_value=True), \
                 mock.patch("steam_idle.steam_login._cdp_browser_close") as mock_close, \
                 mock.patch(
                     "steam_idle.steam_login._cdp_fetch_cookies",
                     return_value=[
                         {"domain": "store.steampowered.com", "name": "sessionid", "value": "sid123"},
                         {"domain": "store.steampowered.com", "name": "steamLoginSecure", "value": "7656%7C%7CTOK"},
                     ],
                 ):
                res = capture_steam_login(
                    prof,
                    headless=False,
                    timeout_seconds=10.0,
                    browser_path=fake_exe,
                    verify_fn=lambda _s: (True, "Rheinwolf"),
                )
            self.assertTrue(res.ok)
            self.assertEqual(res.account_name, "Rheinwolf")
            self.assertIn("--edge-skip-compat-layer-relaunch", popen_mock.call_args[0][0])
            mock_close.assert_called_once()

            # 2. When the user closes the Mini-Browser window, CDP becomes unreachable -> clean cancel
            with mock.patch("steam_idle.steam_login.subprocess.Popen", return_value=ImmediateExitLauncher()), \
                 mock.patch("steam_idle.steam_login._cdp_websocket_url", return_value="ws://127.0.0.1:9999/devtools/browser/x"), \
                 mock.patch("steam_idle.steam_login._cdp_browser_close"), \
                 mock.patch("steam_idle.steam_login._cdp_fetch_cookies", return_value=None):
                res_closed = capture_steam_login(
                    prof,
                    headless=False,
                    timeout_seconds=10.0,
                    browser_path=fake_exe,
                )
            self.assertFalse(res_closed.ok)
            self.assertTrue(res_closed.cancelled)
            self.assertEqual(res_closed.reason, "window_closed")


    def test_cdp_command_returns_none_when_browser_is_gone(self) -> None:
        """v1.2.7: a closed Mini-Browser (connection refused / timeout) must not raise."""
        from steam_idle import steam_login
        # A port nobody listens on -> connection refused.
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        url = f"ws://127.0.0.1:{port}/devtools/browser/x"
        self.assertIsNone(steam_login._cdp_fetch_cookies(url, timeout=0.5))
        steam_login._cdp_browser_close(url)  # must not raise either
        with mock.patch("steam_idle.steam_login.socket.create_connection", side_effect=TimeoutError("timed out")):
            self.assertIsNone(steam_login._cdp_command(url, "Browser.close", timeout=0.2))

    def test_capture_closed_window_mid_login_is_a_clean_cancel(self) -> None:
        """The real crash of 21.12.: window closed while the app polled cookies."""
        with tempfile.TemporaryDirectory() as tmp:
            prof = Path(tmp) / "steam_login_profile"
            fake_exe = Path(tmp) / "msedge.exe"
            fake_exe.write_text("x")

            class Proc:
                pid = 1
                returncode = None

                def poll(self):
                    return None

                def terminate(self):
                    pass

                def wait(self, timeout=None):
                    return 0

                def kill(self):
                    pass

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(("127.0.0.1", 0))
                port = s.getsockname()[1]
            with mock.patch("steam_idle.steam_login.subprocess.Popen", return_value=Proc()), \
                 mock.patch("steam_idle.steam_login._cdp_websocket_url",
                            return_value=f"ws://127.0.0.1:{port}/devtools/browser/x"):
                res = capture_steam_login(prof, headless=False, timeout_seconds=10.0, browser_path=fake_exe)
            self.assertFalse(res.ok)
            self.assertTrue(res.cancelled)

    def test_saved_sign_in_that_is_gone_says_so_soon(self) -> None:
        """v3.7.3: after a new Windows the profile is empty; 41 tries waited in vain and nobody was told."""
        self.addCleanup(steam_login.set_renewable, None)

        class Proc:
            pid, returncode = 1, None

            def poll(self):
                return None

            def terminate(self):
                pass

            kill = terminate

            def wait(self, timeout=None):
                return 0

        with tempfile.TemporaryDirectory() as tmp:
            prof, exe = Path(tmp) / "steam_login_profile", Path(tmp) / "msedge.exe"
            prof.mkdir()
            exe.write_text("x")
            with mock.patch.object(steam_login.subprocess, "Popen", return_value=Proc()), \
                 mock.patch.object(steam_login, "_cdp_websocket_url", return_value="ws://127.0.0.1:1/devtools/browser/x"), \
                 mock.patch.object(steam_login, "_cdp_fetch_cookies", return_value=[]), \
                 mock.patch.object(steam_login, "_close_browser", create=True), \
                 mock.patch.object(steam_login, "find_browser", return_value=exe, create=True), \
                 mock.patch.object(steam_login, "SIGNED_OUT_SECONDS", 0.3):
                begin = time.monotonic()
                res = refresh_steam_cookies_headless(prof)
        self.assertEqual((res.ok, res.reason, steam_login.renewable), (False, steam_login.SIGNED_OUT, False))
        self.assertLess(time.monotonic() - begin, 15)


if __name__ == "__main__":
    unittest.main()
