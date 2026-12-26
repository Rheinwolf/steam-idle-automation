"""The settings "Phone remote on the road" in both Python windows and on the command line, without the internet."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src")]

from steam_idle import config as cfg, relay_setup, remote_relay as rr, remote_server, remote_tls, safe_store  # noqa: E402
from fake_relay import FakeRelay  # noqa: E402
from test_remote_server import free_port  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))
TOKEN = "cfut_" + "a1B2" * 12


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.box = FakeRelay(rr.new_key())
        self.addCleanup(self.box.stop)
        self.got = {"remote_relay_url": self.box.url, "remote_relay_access": self.box.pc_key, "remote_relay_key": rr.new_key()}
        self.tokens: list[str] = []

    def set_up(self, token, old_url="", keep=("", ""), *, step=lambda _n: None):
        self.tokens.append(token)
        step(3)
        return dict(self.got)

    def server(self, bridge, phones=None) -> remote_server.RemoteServer:
        server = remote_server.RemoteServer(bridge, version="4.5.9", phones=phones)
        info = remote_tls.CertStore(cfg.DATA_DIR).ensure("never", 30, "days", starting=False)
        server.start(free_port(), "ABCD2345", host="127.0.0.1", tls=info, pair_secret="secret")
        self.addCleanup(server.stop)
        return server

    def until(self, done, seconds: float = 5) -> None:
        end = time.monotonic() + seconds
        while not done():
            self.assertLess(time.monotonic(), end, "took too long")
            time.sleep(0.01)

    def stored(self) -> str:
        return Path(safe_store.inside(cfg.DATA_DIR, "config.json")).read_text(encoding="utf-8")


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class QtTest(Base):
    def test_set_up_test_and_forget(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import part_pair, part_relay, window
        qapp = QApplication.instance() or QApplication([])
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(window, "save_settings", cfg.save_settings)):
            p.start()
            self.addCleanup(p.stop)
        s = cfg.Settings(language="en")
        win = window.MainWindow(s, Translator(s.language))

        def end_window() -> None:
            win._leaving = True     # no questions
            win.close()
            win.deleteLater()
            qapp.processEvents()
        self.addCleanup(end_window)
        win.show()
        win.switchTo(win.settings_page)
        qapp.processEvents()
        engine = win.live.engine
        win.settings_page.open("remote")
        page = win.settings_page.pages["remote"]
        part, tools, pair, code = (page.parts()[k] for k in ("relay", "relay_tools", "remote", "remote_code"))
        self.assertTrue(part.home.isChecked() and part.mailbox.isHidden() and pair.body.isHidden())
        self.assertEqual(pair.why.text(), win.t("rl_pair_first"))
        self.assertFalse(tools.test_button.isEnabled() or tools.forget_button.isEnabled())
        self.assertEqual(engine.phone_relay.way_line(), win.t("rl_now_never"))
        # only at home: the fixed address of this PC
        home = [("192.168.0.5", "home"), ("100.70.1.2", "tailscale")]
        with mock.patch.object(remote_server, "local_addresses", return_value=home):
            engine._remote = self.server(engine, engine.phones)
            s.remote_enabled = True
            pair._found(home)
            code.tick()
            self.assertFalse(pair.body.isHidden() or pair.qr.isHidden())
            self.assertTrue(pair.new_button.isHidden() and pair.why.isHidden())
            self.assertIn("192.168.0.5", pair.hand.text())
            self.assertEqual(pair._drawn, pair.link())
            # on the road as well: first the letter box
            part.road.click()
            self.assertTrue(s.remote_relay and not part.mailbox.isHidden() and pair.body.isHidden())
            self.assertEqual(pair.why.text(), win.t("rl_pair_setup"))
            engine.relay_setup._work = self.set_up
            engine.post = lambda fn: fn()       # the engine's thread is not running here
            part.token.setText(TOKEN)
            part.go.click()
            self.assertEqual(part.token.text(), "")
            self.until(lambda: not engine.relay_setup.running)
            part.tick()
            self.assertEqual(part.said.text(), win.t("rl_done"))
            self.assertTrue(all(w.isHidden() for w in part.steps))
            self.assertIsNone(engine.phones.invited())
            engine.phone_relay.tick()
            self.addCleanup(engine.phone_relay.close)
            self.until(lambda: not engine.phone_relay.can_invite())
            # the one QR code is now the invitation, and it came by itself
            self.until(lambda: qapp.processEvents() or pair.isVisible())    # nobody looks: no invitation
            pair.tick()
            link = engine.phone_relay.invite_link()
            self.assertTrue(link.startswith(self.box.url + "/#a=") and pair._drawn == link)
            self.assertIn("lets in: 1", pair.left.text())
            self.assertTrue(pair.hand.isHidden() and pair.new_button.isHidden() and not pair.qr.isHidden())
            pair.copy_button.click()
            self.assertEqual(qapp.clipboard().text(), link)
            engine.phones.redeem(engine.phones.invited().id, {"secret": rr.new_key(), "name": "Far away"})
            pair.tick()
            self.assertEqual((pair.left.text(), pair.qr.isHidden(), pair.new_button.isHidden()), (win.t("rl_pair_used"), True, False))
            pair.new_button.click()
            self.assertNotIn(engine.phone_relay.invite_link(), ("", link))
            self.assertFalse(pair.qr.isHidden())
            pair.end_button.click()
            pair.tick()                         # it does not come back by itself
            self.assertTrue(engine.phones.invited() is None and pair.qr.isHidden() and pair.why.isHidden())
            pair.new_button.click()
            engine.phones._clock = lambda: time.time() + 3600
            pair.tick()
            self.assertEqual((pair.qr.isHidden(), pair.why.text()), (True, win.t("ph_err_invite")))
            engine.phones._clock = time.time
            pair._end()
            # pairing through the box is not allowed: the QR code for home, with the reason
            s.remote_relay_pair = False
            pair.tick()
            self.assertEqual(pair.why.text(), win.t("rl_pair_off") + "\n" + win.t("rl_pair_only_home"))
            self.assertEqual(pair._drawn, pair.link())
            s.remote_relay_pair = True
            # test, and back to "only at home": asks first and keeps the box
            tools.tick()
            tools.test_button.click()
            self.until(lambda: engine.phone_relay.state()["tested"])
            tools.tick()
            self.assertIn("Works", tools.said.text())
            for yes in (False, True):
                with mock.patch.object(part_relay, "ask", return_value=yes) as asked:
                    part.home.click()
                asked.assert_called_once()
                self.assertEqual((s.remote_relay, part.road.isChecked()), (not yes, not yes))
            self.assertTrue(s.remote_relay_key and part.mailbox.isHidden())
            self.assertEqual(pair._drawn, pair.link())
            for yes, want in ((False, 0), (True, 1)):
                with mock.patch.object(part_pair, "ask", return_value=yes) as asked:
                    code.group.button(1).click()
                self.assertIn("100.70.1.2", asked.call_args[0][1])
                self.assertEqual(code.group.checkedId(), want)
                self.assertIn(pair.addresses[want][0], pair._drawn)
        self.assertEqual(s.remote_address, "100.70.1.2")
        engine._remote.note_phone("100.70.1.9")
        part.tick()
        self.assertEqual(part.way.text(), win.t("rl_now", ways="Tailscale"))
        engine.tailscale_check._run = lambda: None
        page.parts()["tailscale"].go.click()
        with mock.patch.object(part_relay, "ask", return_value=True):
            tools.forget_button.click()
        self.assertEqual((s.remote_relay, s.remote_relay_url, s.remote_relay_key), (False, "", ""))


class WayTest(unittest.TestCase):
    def test_which_way_is_in_use(self):
        from types import SimpleNamespace
        from steam_idle.i18n import Translator
        t, server = Translator("en"), SimpleNamespace(seen={}, running=False, encrypted=False)
        relay = rr.Relay(lambda: cfg.Settings(), lambda: t, lambda: server, lambda *_a, **_k: None)
        self.assertEqual(relay.way_line(), t("rl_now_never"))
        now = time.time()
        server.seen["home"] = now - 1
        relay.postman.last = now - 5
        self.assertEqual(relay.way_line(), t("rl_now", ways=t("rl_way_home") + " + Cloudflare"))
        server.seen["home"], relay.postman.last = now - 9000, now - 4000
        self.assertEqual(relay.way_line(), t("rl_now_last", way="Cloudflare", time=time.strftime("%H:%M", time.localtime(now - 4000))))

    def test_address_for_the_qr_code(self):
        found = [("192.168.0.5", "home"), ("10.0.0.3", "home"), ("100.70.1.2", "tailscale")]
        for wanted, index in (("", 0), ("10.0.0.3", 1), ("100.70.1.2", 2), ("100.99.9.9", 2), ("8.8.8.8", 0)):
            self.assertEqual(remote_server.used_address(found, wanted), index, wanted)
        self.assertEqual(remote_server.used_address([], "10.0.0.3"), -1)
        self.assertEqual([cfg._ip4(x) for x in (" 10.0.0.3 ", None, "1.2.3", "1.2.3.256", "01.2.3.4", 7)],
                         ["10.0.0.3", "", "", "", "", ""])


class CommandLineTest(Base):
    def run_cli(self, *args) -> tuple[int, str]:
        from steam_idle import cli
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            code = cli.main(["relay", *args])
        return code, said.getvalue()

    def test_every_step(self):
        self.assertIn("relay setup", self.run_cli()[1])
        with mock.patch.object(relay_setup, "set_up", self.set_up), mock.patch("sys.stdin", io.StringIO(TOKEN + "\n")):
            code, said = self.run_cli("setup")
        self.assertEqual(code, 0, said)
        self.assertNotIn(TOKEN, said + self.stored())
        s = cfg.load_settings()
        self.assertEqual((s.remote_relay, s.remote_relay_key), (True, self.got["remote_relay_key"]))
        s.remote_enabled, s.remote_pair_secret = True, "secret"
        cfg.save_settings(s)
        code, said = self.run_cli("test")
        self.assertEqual(code, 1)
        self.assertIn("not connected to it", said)
        self.assertIn("relay on", self.run_cli("off")[1])
        self.run_cli("remove")
        self.assertEqual(cfg.load_settings().remote_relay_key, "")


if __name__ == "__main__":
    unittest.main()
