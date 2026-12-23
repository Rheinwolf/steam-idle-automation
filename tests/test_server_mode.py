"""v3.9.8: command line, control line and the program without a window, end to end.

``steam-idle serve`` runs as a real process against a fake Steam folder whose library is
tests/fake_steam/fake_steamclient.c. The test logs that Steam out and closes it while games run."""

import contextlib
import io
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import cli, config as cfg, control, secret_box, steam_state  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


class FakeBridge:
    def __init__(self):
        self.actions = []

    def remote_status(self):
        return {"ok": 1}

    def remote_list(self, *args):
        return {"total": 0, "items": [], "args": list(args)}

    def remote_log(self, n):
        return ["b", "a"][:n]

    def remote_action(self, action, body):
        self.actions.append((action, body))
        return {"ok": True, "message": "done"}


class ControlLineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.file = self.tmp / "control.json"
        self.bridge = FakeBridge()
        self.server = control.ControlServer(self.bridge, kind=control.KIND_WINDOW, file=self.file,
                                            allow_achievements=lambda: False)
        self.server.start()
        self.addCleanup(self.server.stop)

    def _post(self, path="ping", token=None, host=None, data=b"{}", method="POST"):
        headers = {"Authorization": f"Bearer {self.server.token if token is None else token}"}
        if host:
            headers["Host"] = host
        req = urllib.request.Request(f"http://127.0.0.1:{self.server.port}/{path}", headers=headers, method=method,
                                     data=data if method == "POST" else None)
        try:
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=10) as res:
                return res.status, json.loads(res.read())
        except urllib.error.HTTPError as err:
            return err.code, json.loads(err.read())

    def test_only_with_the_key_and_only_as_localhost(self):
        self.assertEqual(self._post()[0], 200)
        self.assertEqual(self._post(token="")[0], 403)
        self.assertEqual(self._post(token="wrong")[0], 403)
        self.assertEqual(self._post(token="ä")[0], 403)
        self.assertEqual(self._post(host="evil.example")[0], 403)  # DNS rebinding
        self.assertEqual(self._post(method="GET")[0], 405)

    def test_bad_input_is_an_answer_not_a_crash(self):
        self.assertEqual(self._post("nonsense")[0], 400)
        self.assertEqual(self._post(data=b"[1]")[0], 400)
        self.assertEqual(self._post(data=b"{")[0], 400)
        self.assertEqual(self._post("list", data=b'{"limit": "x"}')[0], 400)

    def test_the_file_is_private_and_goes_away(self):
        if os.name == "posix":
            self.assertEqual(stat.S_IMODE(self.file.stat().st_mode), 0o600)
        self.server.stop()
        self.assertFalse(self.file.exists())
        self.assertIsNone(control.find_running(self.file))

    def test_a_newer_program_keeps_its_file(self):
        self.file.write_text(json.dumps({"port": 1, "token": "other"}), encoding="utf-8")
        self.server.stop()
        self.assertTrue(self.file.exists())

    def test_leftover_file_of_a_crash_counts_as_not_running(self):
        port = self.server.port
        self.server.stop()
        self.file.write_text(json.dumps({"port": port, "token": "x"}), encoding="utf-8")
        self.assertIsNone(control.find_running(self.file))

    def test_window_refuses_quit_and_switched_off_achievements(self):
        client = control.ControlClient(self.file)
        self.assertFalse(client.call("quit")["ok"])
        self.assertFalse(client.call("reload")["ok"])
        self.assertFalse(client.call("action", {"action": "achievements_start", "args": {"confirm": True}})["ok"])
        self.assertEqual(self.bridge.actions, [])
        self.assertTrue(client.call("action", {"action": "playtime_start"})["ok"])
        self.assertEqual(self.bridge.actions, [("playtime_start", {})])

    def test_two_data_folders_have_two_files(self):
        a, b = (control.control_file(self.tmp / x, self.tmp) for x in "ab")
        self.assertNotEqual(a, b)
        self.assertEqual(a.parent, Path(os.path.realpath(self.tmp)))


class CommandLineTests(unittest.TestCase):
    """What needs no running program. Settings live in a temp folder."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        for name, value in (("CONFIG_FILE", self.tmp / "config.json"), ("DATA_DIR", self.tmp)):
            patcher = mock.patch.object(cfg, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        real = cfg.load_settings, cfg.save_settings
        for name, fn in (("load_settings", lambda path=None: real[0](path or self.tmp / "config.json")),
                         ("save_settings", lambda s, path=None: real[1](s, path or self.tmp / "config.json"))):
            patcher = mock.patch.object(cfg, name, fn)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(control, "control_file", lambda *_a: self.tmp / "control.json")
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_cli(self, *argv, stdin=""):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), \
                mock.patch.object(sys, "stdin", io.StringIO(stdin)):
            code = cli.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_nothing_runs(self):
        for argv in (["status"], ["start"], ["stop"], ["list"], ["log"], ["quit"], ["slots", "4"], ["game", "440"]):
            code, _out, err = self.run_cli(*argv)
            self.assertEqual(code, cli.EXIT_NOT_RUNNING, argv)
            self.assertIn("not running", err)
        code, out, _err = self.run_cli("status", "--json")
        self.assertEqual((code, json.loads(out)["ok"]), (cli.EXIT_NOT_RUNNING, False))

    def test_achievements_need_a_yes(self):
        self.assertEqual(self.run_cli("start", "achievements")[0], cli.EXIT_USAGE)
        self.assertEqual(self.run_cli("serve", "achievements")[0], cli.EXIT_USAGE)
        self.assertEqual(self.run_cli("serve", "both", "--background")[0], cli.EXIT_USAGE)

    def test_config_round_trip_and_types(self):
        for key, given, want in (("max_parallel", "12", 12), ("hours_per_game", "2,5", 2.5),
                                 ("server_exit_when_done", "on", True), ("server_start", "resume", "resume"),
                                 ("excluded", "570 440", None)):
            code, _out, err = self.run_cli("config", "set", key, given)
            self.assertEqual(code, 0, err)
            if want is not None:
                self.assertEqual(getattr(cfg.load_settings(), key), want)
        self.assertEqual(sorted(cfg.load_settings().excluded), [440, 570])
        code, out, _err = self.run_cli("config", "list", "--changed", "--json")
        self.assertEqual((code, json.loads(out)["max_parallel"]), (0, 12))
        self.assertEqual(self.run_cli("config", "set", "max_parallel", "50")[0], cli.EXIT_USAGE)
        self.assertEqual(self.run_cli("config", "set", "max_parallel", "many")[0], cli.EXIT_USAGE)
        self.assertEqual(self.run_cli("config", "set", "no_such_key", "1")[0], cli.EXIT_USAGE)
        self.assertEqual(cfg.load_settings().max_parallel, 12)

    def test_secrets_are_neither_taken_from_the_command_line_nor_shown(self):
        key = "0123456789ABCDEF0123456789ABCDEF"
        self.assertEqual(self.run_cli("config", "set", "api_key", key)[0], cli.EXIT_USAGE)
        code, out, err = self.run_cli("config", "set", "api_key", "--stdin", stdin=key + "\n")
        self.assertEqual(code, 0, err)
        self.assertEqual(cfg.load_settings().api_key, key)
        for argv in (["config", "get", "api_key"], ["config", "list"], ["config", "list", "--json"]):
            out += self.run_cli(*argv)[1]
        self.assertNotIn(key, out)
        self.assertIn("(set)", out)

    def test_every_secret_of_the_config_is_known_here(self):
        self.assertEqual(sorted(cli.SECRET_KEYS), sorted(secret_box.SECRET_KEYS))

    def test_phone_remote_shows_a_code(self):
        code, out, _err = self.run_cli("remote")
        self.assertIn("off", out)
        self.assertEqual(self.run_cli("remote", "on")[0], 0)
        s = cfg.load_settings()
        s.remote_token, s.remote_tls = "ABCDEFGHJKLM", False
        cfg.save_settings(s)
        code, out, _err = self.run_cli("remote", "--address", "192.168.1.10")
        self.assertEqual(code, 0)
        self.assertIn("http://192.168.1.10:", out)
        self.assertIn("█", out)

    def test_bad_server_values_fall_back(self):
        (self.tmp / "config.json").write_text(json.dumps(
            {"server_start": "rockets", "server_wait_minutes": "x", "server_check_seconds": -5}), encoding="utf-8")
        s = cfg.load_settings()
        self.assertEqual((s.server_start, s.server_wait_minutes, s.server_check_seconds), ("playtime", 10.0, 0.0))


class SteamStateTests(unittest.TestCase):
    def test_steam_without_any_installed_game_is_found(self):
        from steam_idle.library import find_steam_folder
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / ".steam" / "steam"
            (steam / "linux64").mkdir(parents=True)
            (steam / "linux64" / "steamclient.so").write_bytes(b"")
            self.assertIsNone(find_steam_folder(platform="linux", home=Path(tmp)))
            (steam / "config").mkdir()
            self.assertEqual(find_steam_folder(platform="linux", home=Path(tmp)), steam)

    def test_answers(self):
        self.assertEqual(steam_state.classify(0, "STATUS probe ok"), steam_state.OK)
        self.assertEqual(steam_state.classify(3, "ConnectToGlobalUser failed"), steam_state.LOGGED_OUT)
        self.assertEqual(steam_state.classify(3, "CreateSteamPipe failed"), steam_state.NOT_RUNNING)
        self.assertEqual(steam_state.classify(2, ""), steam_state.NO_LIBRARY)
        self.assertEqual(steam_state.classify(9, "?"), steam_state.UNKNOWN)
        self.assertEqual(set(steam_state.TEXTS), {"ok", "no_library", "not_running", "logged_out", "offline",
                                                  "unknown"})

    def test_no_tkinter_without_a_window(self):
        code = "import sys; from steam_idle import cli, headless; sys.exit('tkinter' in sys.modules)"
        env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
        self.assertEqual(subprocess.run([sys.executable, "-c", code], env=env, timeout=60).returncode, 0)


@unittest.skipUnless(CC and sys.platform.startswith("linux"), "needs a C compiler on Linux")
class ServeTests(unittest.TestCase):
    """The whole way: command line -> server process -> scheduler -> worker -> (fake) Steam."""

    @classmethod
    def setUpClass(cls):
        cls.build = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.build, True)
        cls.state = cls.build / "state"  # what the fake Steam is doing, read at every call
        subprocess.run([CC, "-shared", "-fPIC", f'-DFAKE_STEAM_STATE="{cls.state}"',
                        "-o", str(cls.build / "steamclient.so"),
                        str(ROOT / "tests" / "fake_steam" / "fake_steamclient.c")], check=True)

    def setUp(self):
        self.home = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.home, True)
        self.steam = self.home / "Steam"
        (self.steam / "linux64").mkdir(parents=True)
        (self.steam / "steamapps").mkdir()
        shutil.copy(self.build / "steamclient.so", self.steam / "linux64")
        self.state.write_text("in")
        keep = {k: v for k, v in os.environ.items() if not k.startswith(("XDG_", "Steam", "SIA_"))}
        self.env = {**keep, "HOME": str(self.home), "XDG_CONFIG_HOME": str(self.home / ".config"),
                    "PYTHONPATH": str(ROOT / "src"), "LANG": "C.UTF-8",
                    "STEAM_IDLE_NO_PLAY_DETECT": "1", "STEAM_IDLE_NO_STREAM": "1"}
        self.proc = None
        self.addCleanup(self._kill)
        for key, value in (("steam_path", str(self.steam)), ("extra_appids", "220,400,620"), ("max_parallel", "2"),
                           ("language", "en"), ("cleanup_steam_leftovers", "off")):
            code, out = self.cli("config", "set", key, value)
            self.assertEqual(code, 0, out)

    def _kill(self):
        if self.proc is not None and self.proc.poll() is None:
            self.proc.kill()
        if self.proc is not None:
            self.proc.wait(10)
            self.proc.stdout.close()

    def cli(self, *argv):
        res = subprocess.run([sys.executable, "-m", "steam_idle.cli", *argv], env=self.env, timeout=90,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
        return res.returncode, res.stdout

    def serve(self, *argv):
        self.log = self.home / "out.txt"
        self.proc = subprocess.Popen([sys.executable, "-m", "steam_idle.cli", "serve", *argv], env=self.env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")

    def status(self):
        code, out = self.cli("status", "--json")
        return json.loads(out)["status"] if code == 0 else None

    def wait(self, test, text, seconds=60):
        end = time.monotonic() + seconds
        last = None
        while time.monotonic() < end:
            last = self.status()
            if last is not None and test(last):
                return last
            time.sleep(0.4)
        code, log = self.cli("log", "-n", "60")
        self.fail(f"{text}\nstatus: {last}\nlog: {log}")

    def test_run_watch_stop_quit(self):
        self.assertEqual(self.cli("check")[0], 0)
        self.serve("playtime", "--target", "50", "--check-steam", "5")
        st = self.wait(lambda s: s["playtime"]["active"] == 2, "two games run")
        self.assertEqual(st["server"]["steam"], "ok")
        code, out = self.cli("status")
        self.assertIn("server mode", out)
        self.assertIn("2 running of 2 slots", out)
        self.assertEqual(self.cli("serve")[0], cli.EXIT_BUSY)

        self.assertEqual(self.cli("slots", "3")[0], 0)
        self.wait(lambda s: s["playtime"]["active"] == 3, "three slots")
        code, out = self.cli("list", "--filter", "running")
        self.assertEqual(len(out.strip().splitlines()), 3, out)

        # one single game off, the run goes on
        self.assertEqual(self.cli("game", "400")[0], 0)
        self.wait(lambda s: 400 not in {g["appid"] for g in s["active"]}, "400 stopped")

        self.assertEqual(self.cli("stop")[0], 0)
        self.wait(lambda s: not s["playtime"]["running"], "stopped")
        self.assertEqual(self.cli("start", "playtime")[0], 0)
        self.wait(lambda s: s["playtime"]["active"] >= 2, "started again")

        code, out = self.cli("quit")
        self.assertEqual((code, out.strip()), (0, "stopped"))
        self.assertEqual(self.proc.wait(20), 0)
        self.assertEqual(self.cli("status")[0], cli.EXIT_NOT_RUNNING)

    def test_waits_while_steam_is_gone_and_carries_on(self):
        self.state.write_text("out")
        self.assertEqual(self.cli("check")[0], cli.EXIT_STEAM)
        self.serve("--target", "50", "--check-steam", "5")
        st = self.wait(lambda s: s["server"]["steam"] == "logged_out", "sees the logout")
        self.assertEqual(st["playtime"]["active"], 0)
        self.state.write_text("in")
        self.wait(lambda s: s["playtime"]["active"] == 2, "starts by itself after the login")
        self.state.write_text("gone")
        self.wait(lambda s: s["server"]["steam_down"], "notices that Steam is gone")
        self.state.write_text("in")
        self.wait(lambda s: not s["server"]["steam_down"] and s["playtime"]["active"] == 2, "carries on")
        self.proc.send_signal(signal.SIGTERM)  # what "docker stop" and systemd send
        self.assertEqual(self.proc.wait(30), 0)

    def test_gives_up_after_the_waiting_time(self):
        self.state.write_text("out")
        self.serve("--wait-steam", "0.02", "--no-remote")
        self.assertEqual(self.proc.wait(60), cli.EXIT_STEAM)

    def test_background_only_and_exit_when_done(self):
        # a game runs at least one minute, so this one looks at a library without open games
        self.assertEqual(self.cli("config", "set", "excluded", "220")[0], 0)
        code, out = self.cli("serve", "--only", "220", "--exit-when-done", "--background")
        self.assertEqual(code, 0, out)
        end = time.monotonic() + 60
        while self.cli("status")[0] == 0 and time.monotonic() < end:
            time.sleep(0.5)
        self.assertEqual(self.cli("status")[0], cli.EXIT_NOT_RUNNING)

    def test_one_run_options_stay_out_of_the_settings(self):
        self.serve("none", "--slots", "7", "--target", "9")
        self.wait(lambda s: s["server"]["steam"] == "ok", "runs")
        self.assertEqual(self.status()["playtime"]["slots"], 7)
        self.assertEqual(self.cli("config", "set", "log_keep_files", "4")[0], 0)  # makes the server read again
        self.assertEqual(self.status()["playtime"]["slots"], 7)
        self.assertEqual(self.cli("config", "get", "max_parallel")[1].strip(), "2")
        self.cli("quit")


@unittest.skipUnless(sys.platform == "win32" or os.environ.get("DISPLAY"), "needs a display")
class WindowTests(unittest.TestCase):
    """The window answers the command line, and does not fight with a running server mode."""

    def setUp(self):
        import tkinter as tk
        import tkinter.messagebox as mb
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(self.tmp)
        cfg.save_settings(cfg.Settings(debug_log_level="off", steam_path="__nonexistent__", check_updates=False))
        self.asked = []
        for name in ("showerror", "showwarning", "showinfo", "askokcancel"):
            patcher = mock.patch.object(mb, name, lambda *a, **k: None)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(mb, "askyesno", lambda *a, **k: self.asked.append(a[1]) or True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.root = tk.Tk()

    def open(self):
        from steam_idle.app import App, apply_theme
        apply_theme(self.root)
        app = App(self.root)
        self.addCleanup(lambda: app.on_close(defer_destroy_ms=0))
        return app

    def until(self, test, seconds=20):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.root.update()
            if test():
                return True
            time.sleep(0.02)
        return False

    def call(self, *argv):
        """The command line in another thread, while the window keeps running."""
        import threading
        res = {}

        def work():
            res["answer"] = control.ControlClient().call(*argv)
        threading.Thread(target=work, daemon=True).start()
        self.assertTrue(self.until(lambda: "answer" in res))
        return res["answer"]

    def test_window_answers_and_can_be_switched_off(self):
        app = self.open()
        self.assertTrue(self.until(lambda: getattr(app, "_control_server", None) is not None))
        st = self.call("status")
        self.assertEqual(st["app"]["kind"], "window")
        self.assertIn("Library", cli.format_status(st))
        self.assertFalse(self.call("quit")["ok"])
        app.vars["cli_enabled"].set(False)
        app.vars["server_wait_minutes"].set("oops")
        app._cli_apply()
        self.assertIsNone(app._control_server)
        self.assertEqual(app.settings.server_wait_minutes, 10.0)
        self.assertIsNone(control.find_running())

    def test_window_ends_a_running_server_mode_after_asking(self):
        ended = []
        server = control.ControlServer(FakeBridge(), kind=control.KIND_SERVER, on_quit=lambda: ended.append(1))
        server.start()
        self.addCleanup(server.stop)
        app = self.open()
        self.assertTrue(self.until(lambda: ended), "quit was sent")
        self.assertEqual(self.asked, [app.t("cli_server_ask")])
        server.stop()
        self.assertTrue(self.until(lambda: getattr(app, "_control_server", None) is not None), "the window takes over")


if __name__ == "__main__":
    unittest.main()
