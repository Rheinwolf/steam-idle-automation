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

    def set_up(self, token, old_url="", *, step=lambda _n: None):
        self.tokens.append(token)
        step(3)
        return dict(self.got)

    def server(self, bridge) -> remote_server.RemoteServer:
        server = remote_server.RemoteServer(bridge, version="4.5.9")
        info = remote_tls.CertStore(cfg.DATA_DIR).ensure("never", 30, "days", starting=False)
        server.start(free_port(), "ABCD2345", host="127.0.0.1", tls=info, pair_secret="secret")
        self.addCleanup(server.stop)
        return server

    def stored(self) -> str:
        return Path(safe_store.inside(cfg.DATA_DIR, "config.json")).read_text(encoding="utf-8")


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicTest(Base):
    def test_set_up_test_and_forget(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here: the library cannot load
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._finish_destroy)

        def wait(check) -> None:
            end = time.monotonic() + 10
            while not check() and time.monotonic() < end:
                root.update()
                time.sleep(0.02)
            self.assertTrue(check(), (app._relay_state.get(), app._relay_said.get()))
        s = app.settings
        self.assertEqual(app._relay_state.get(), app.t("rl_state_setup"))
        self.assertTrue(app._relay_test.instate(["disabled"]))
        self.assertEqual(app._remote_now.get(), app.t("rl_now_never"))
        app._relay_setup._work = self.set_up
        app._relay_token.set(TOKEN)
        app._relay_set_up()
        self.assertEqual(app._relay_token.get(), "")
        wait(lambda: s.remote_relay and s.remote_relay_url == self.box.url)
        self.assertTrue(app.vars["remote_relay"].get())
        self.assertEqual(self.tokens, [TOKEN])
        app._relay_show()
        self.assertEqual(app._relay_steps.winfo_manager(), "")
        for secret in (TOKEN, self.got["remote_relay_access"], self.got["remote_relay_key"]):
            self.assertNotIn(secret, self.stored())
        app._relay_tick(0)
        self.assertEqual(app._relay_state.get(), app.t("rl_state_home"))
        app._remote_server = self.server(app)
        wait(lambda: app.phone_relay.state()["state"] == "on")
        app.vars["remote_relay_url"].set("no address")
        app._relay_check()
        wait(lambda: app.phone_relay.state()["tested"])
        app._relay_show()
        self.assertIn(app.t("rl_test_ok", ms=0).split(":")[0], app._relay_said.get())
        self.assertEqual(s.remote_relay_url, self.box.url)
        self.assertEqual(app.remote_relay(True)["url"], self.box.url)
        self.assertEqual(app._remote_now.get(), app.t("rl_now_never"))      # the test button is no phone
        app._remote_server.note_phone("127.0.0.1")
        app._remote_server.note_phone("192.168.0.7")
        app._relay_show()
        self.assertEqual(app._remote_now.get(), app.t("rl_now", ways=app.t("rl_way_home")))
        # one card: the address stays until another one is confirmed
        s.remote_enabled = True
        app._remote_addrs = [("192.168.0.5", "home"), ("100.70.1.2", "tailscale")]
        app._remote_refresh_ui()
        for yes, want in ((False, 0), (True, 1)):
            app._remote_pick.set(1)
            with mock.patch("steam_idle.app.messagebox.askyesno", return_value=yes) as asked:
                app._remote_choose()
            self.assertIn("100.70.1.2", asked.call_args[0][1])
            self.assertEqual(app._remote_pick.get(), want)
        self.assertEqual(cfg.load_settings().remote_address, "100.70.1.2")
        self.assertNotIn("relay_group", app._settings_groups)
        app._relay_ts._run = lambda: None
        app._relay_ts_check()
        with mock.patch("steam_idle.relay_ui.messagebox.askyesno", return_value=True):
            app._relay_remove()
        self.assertEqual((s.remote_relay, s.remote_relay_url, s.remote_relay_key), (False, "", ""))
        self.assertEqual(app._relay_state.get(), app.t("rl_state_setup"))
        self.assertEqual(app._relay_steps.winfo_manager(), "grid")


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class QtTest(Base):
    def test_set_up_test_and_forget(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import part_relay, window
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
        part = page.parts()["relay"]
        self.assertFalse(part.test_button.isEnabled())
        self.assertEqual(engine.phone_relay.way_line(), win.t("rl_now_never"))
        engine.relay_setup._work = self.set_up
        engine.post = lambda fn: fn()       # the engine's thread is not running here
        part.token.setText(TOKEN)
        part.go.click()
        self.assertEqual(part.token.text(), "")
        end = time.monotonic() + 5
        while engine.relay_setup.running and time.monotonic() < end:
            time.sleep(0.01)
        part.tick()
        self.assertTrue(page.rows()["remote_relay"].control.isChecked())
        self.assertEqual(part.said.text(), win.t("rl_done"))
        self.assertTrue(all(w.isHidden() for w in part.steps))
        self.assertEqual(part.state.text(), win.t("rl_state_home"))
        engine._remote = self.server(engine)
        engine.phone_relay.tick()
        self.addCleanup(engine.phone_relay.close)
        while engine.phone_relay.state()["state"] != "on" and time.monotonic() < end:
            time.sleep(0.01)
        part.test_button.click()
        while not engine.phone_relay.state()["tested"] and time.monotonic() < end:
            time.sleep(0.01)
        part.tick()
        self.assertIn("Works", part.said.text())
        s.remote_enabled = True
        phone = page.parts()["remote"]
        phone.tick()
        phone._found([("192.168.0.5", "home"), ("100.70.1.2", "tailscale")])
        for yes, want in ((False, 0), (True, 1)):
            with mock.patch("steam_idle.qt_ui.settings_parts.ask", return_value=yes) as asked:
                phone.group.button(1).click()
            self.assertIn("100.70.1.2", asked.call_args[0][1])
            self.assertEqual(phone.group.checkedId(), want)
            self.assertIn(phone.addresses[want][0], phone.link())
        self.assertEqual(s.remote_address, "100.70.1.2")
        engine._remote.note_phone("100.70.1.9")
        phone.tick()
        self.assertEqual(phone.way.text(), win.t("rl_now", ways="Tailscale"))
        engine.tailscale_check._run = lambda: None
        page.parts()["tailscale"].go.click()
        with mock.patch.object(part_relay, "ask", return_value=True):
            part.forget_button.click()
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
