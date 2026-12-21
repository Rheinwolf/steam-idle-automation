"""v3.9.9: the 2026-07-28 MCP protocol, finer rights, the Claude plugin/extension and its assistant window."""

import gc
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "packaging"))

import gen_mcp_files  # noqa: E402
from steam_idle import ai_connect, ai_server, config as cfg, i18n, key_vault, mcp_core, mcp_setup  # noqa: E402

PLUGIN = ROOT / "integrations" / "claude-plugin"
MODERN = {mcp_core.META_VERSION: "2026-07-28", mcp_core.META_CLIENT: {"name": "Claude", "version": "2"}}


class FakeBridge:
    def remote_status(self):
        return {"playtime": {"running": True}}

    def remote_list(self, list_name, flt, query, offset, limit):
        rows = [{"appid": i, "name": f"Größe {i}", "state": "queued", "hours": 1, "progress": 0.1} for i in range(1, 500)]
        return {"items": rows, "total": len(rows)}

    def remote_log(self, n):
        return []

    def remote_action(self, action, body):
        return {"ok": True}


def core(**kw):
    return mcp_core.McpCore(FakeBridge(), version="9", **kw)


def msg(method, params=None, mid=1, meta=MODERN):
    return {"jsonrpc": "2.0", "id": mid, "method": method, "params": {**(params or {}), "_meta": meta}}


class ModernProtocolTest(unittest.TestCase):
    def test_discover_replaces_initialize(self):
        res = core().handle(msg("server/discover"))["result"]
        self.assertEqual(res["supportedVersions"], ["2026-07-28"])
        self.assertEqual(res["resultType"], "complete")
        self.assertEqual(res["_meta"][mcp_core.META_SERVER]["version"], "9")
        self.assertIn("ttlMs", res)
        self.assertEqual(core().handle(msg("initialize"))["error"]["code"], -32601)

    def test_unknown_version_names_the_supported_ones(self):
        err = core().handle(msg("tools/list", meta={mcp_core.META_VERSION: "2031-01-01"}))["error"]
        self.assertEqual(err["code"], mcp_core.UNSUPPORTED_VERSION)
        self.assertIn("2026-07-28", err["data"]["supported"])
        self.assertEqual(err["data"]["requested"], "2031-01-01")

    def test_old_clients_get_the_old_shape(self):
        res = core().handle({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})["result"]
        self.assertEqual(set(res), {"tools"})

    def test_headers_must_repeat_the_body(self):
        call = msg("tools/call", {"name": "get_status"})
        good = mcp_core.request_headers(call)
        self.assertEqual(good["Mcp-Name"], "get_status")
        self.assertIsNone(mcp_core.header_problem(call, good.get))
        bad = mcp_core.header_problem(call, {**good, "Mcp-Name": "stop_mode"}.get)
        self.assertEqual(bad["error"]["code"], mcp_core.HEADER_MISMATCH)
        res = msg("resources/read", {"uri": "sia://help/de/Größe"})
        self.assertTrue(mcp_core.request_headers(res)["Mcp-Name"].startswith("=?base64?"))
        self.assertIsNone(mcp_core.header_problem(res, mcp_core.request_headers(res).get))


class RightsTest(unittest.TestCase):
    def test_blocked_tool_is_invisible_and_refused(self):
        c = core(blocked=lambda: ["get_status", "get_help"])
        names = [t["name"] for t in c.handle(msg("tools/list"))["result"]["tools"]]
        self.assertNotIn("get_status", names)
        answer = c.handle(msg("tools/call", {"name": "get_status"}))["result"]
        self.assertTrue(answer["isError"])
        self.assertIn("turned off", answer["content"][0]["text"])
        status = c.handle(msg("resources/read", {"uri": "sia://status"}))["result"]["contents"][0]["text"]
        self.assertNotIn("playtime", status)
        self.assertEqual(c.handle(msg("resources/list"))["result"]["resources"], [])

    def test_page_size(self):
        c = core(max_page=lambda: 300)
        got = c.call_tool("search_games", {"list": "playtime", "limit": 999})
        self.assertEqual(got["count"], 300)
        tool = next(t for t in c._tools() if t["name"] == "search_games")
        self.assertEqual(tool["inputSchema"]["properties"]["limit"]["maximum"], 300)
        self.assertEqual(mcp_core.TOOLS[1]["inputSchema"]["properties"]["limit"]["maximum"], mcp_core.MAX_PAGE)

    def test_settings_are_clamped(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "config.json"
            f.write_text(json.dumps({"ai_max_page": 9, "ai_lock_tries": "x", "ai_lock_seconds": 99999,
                                     "ai_blocked_tools": ["get_log", "get_log"], "ai_plugin_link": 1}), encoding="utf-8")
            s = cfg.load_settings(f)
        self.assertEqual((s.ai_max_page, s.ai_lock_tries, s.ai_lock_seconds), (10, 10, 3600))
        self.assertEqual(s.ai_blocked_tools, ["get_log"])
        self.assertFalse(s.ai_plugin_link)


class PluginFilesTest(unittest.TestCase):
    def test_generated_files_are_current(self):
        self.assertEqual(gen_mcp_files.stale(), [], "run: python packaging/gen_mcp_files.py")

    def test_extension_carries_the_program_version(self):
        raw = gen_mcp_files.mcpb(gen_mcp_files.offline_json("4.5.6"), "4.5.6")
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            self.assertEqual(sorted(z.namelist()), sorted(gen_mcp_files.MCPB_FILES))
            self.assertEqual(json.loads(z.read("manifest.json"))["version"], "4.5.6")

    def test_status_line_speaks_every_language_and_uses_the_buttons_name(self):
        text = (PLUGIN / "hooks" / "texts.ts").read_text(encoding="utf-8")
        rows = dict(re.findall(r"^  '?([\w-]+)'?: row\(`(.*)`\),$", text, re.M))
        self.assertEqual(set(rows), set(i18n.TEXTS))
        for lang, row in rows.items():
            self.assertEqual(len(row.split("|")), 15, lang)
            self.assertEqual(row.count(i18n.TEXTS[lang]["ai_wiz_title"]), 2, lang)

    def test_the_short_name_is_explained(self):
        for text in (mcp_core.ABOUT, mcp_core.INSTRUCTIONS,
                     *(f.read_text(encoding="utf-8") for f in PLUGIN.glob("skills/*/SKILL.md"))):
            self.assertIn("Steam Idle Automation", text)
            self.assertIn("SIA", text)

    def test_marketplace_points_to_the_plugin(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        entry = market["plugins"][0]
        folder = ROOT / entry["source"]
        self.assertEqual(json.loads((folder / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["name"],
                         entry["name"])
        self.assertTrue((folder / "skills" / "steam-idle-automation" / "SKILL.md").is_file())
        self.assertIn("server/index.js", (folder / ".mcp.json").read_text(encoding="utf-8"))


class WithServer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = key_vault._dir_override
        key_vault.set_key_dir(Path(self.tmp.name))
        self.server = ai_server.AiServer(FakeBridge(), version="9", control_allowed=lambda: False)
        self.key = ai_server.generate_key()
        self.server.start(0, self.key)

    def tearDown(self):
        self.server.stop()
        key_vault.set_key_dir(self.old)
        self.tmp.cleanup()


class ServerTest(WithServer):
    def post(self, payload, headers):
        req = urllib.request.Request(ai_server.endpoint_url(self.server.port), json.dumps(payload).encode(), {
            "Content-Type": "application/json", "Authorization": f"Bearer {self.key}", **headers})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as err:
            return err.code, json.loads(err.read())

    def test_modern_status_codes(self):
        call = msg("tools/list")
        self.assertEqual(self.post(call, mcp_core.request_headers(call))[0], 200)
        self.assertEqual(self.post(call, {})[0], 400)
        nope = msg("no/such")
        self.assertEqual(self.post(nope, mcp_core.request_headers(nope))[0], 404)
        self.assertEqual(self.server.last_client, "Claude 2")

    def test_self_test_is_no_visitor(self):
        self.assertEqual(ai_server.self_test(self.server.port, self.key), (True, str(len(mcp_core.TOOLS))))
        self.assertEqual(ai_server.self_test(self.server.port, "wrong"), (False, "HTTP 401"))
        self.assertEqual(self.server.last_seen, 0)

    def test_assistant_lamps(self):
        t = lambda key, **kw: key + (str(kw) if kw else "")  # noqa: E731
        lamps = lambda test, opened: [x[0] for x in ai_connect.steps(t, test, self.server, opened, str)]  # noqa: E731
        self.assertEqual(lamps(None, False), [ai_connect.GREY] * 3)
        self.assertEqual(lamps((False, "x"), False)[0], ai_connect.RED)
        self.assertEqual(lamps((True, "12"), True), [ai_connect.GREEN, ai_connect.YELLOW, ai_connect.GREY])
        self.server.last_seen = time.time()
        self.assertEqual(lamps((True, "12"), False)[2], ai_connect.YELLOW)
        self.server.bridge_seen = time.time()
        self.assertEqual(lamps((True, "12"), False), [ai_connect.GREEN] * 3)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class NodeBridgeTest(WithServer):
    def talk(self, *messages):
        env = dict(os.environ, SIA_KEY_DIR=self.tmp.name)
        proc = subprocess.run(["node", str(PLUGIN / "server" / "index.js")], env=env, capture_output=True, timeout=60,
                              input="".join(json.dumps(m) + "\n" for m in messages).encode("utf-8"))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return {a["id"]: a for a in map(json.loads, proc.stdout.decode("utf-8").splitlines())}

    def test_passes_messages_on(self):
        mcp_setup.write_connection(self.server.port, self.key)
        got = self.talk({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
                            "protocolVersion": "2025-06-18", "clientInfo": {"name": "Claude Desktop", "version": "1"}}},
                        {"jsonrpc": "2.0", "method": "notifications/initialized"},
                        msg("tools/call", {"name": "find_game", "arguments": {"query": "Größe 7"}}, 2),
                        msg("resources/read", {"uri": "sia://help/de/Größe"}, 3))
        self.assertEqual(got[1]["result"]["serverInfo"]["version"], "9")
        self.assertIn("Größe 7", got[2]["result"]["content"][0]["text"])
        self.assertEqual(got[3]["error"]["code"], -32602)
        self.assertTrue(self.server.last_bridge.startswith("claude-plugin/"))
        self.assertGreater(self.server.bridge_seen, 0)

    def test_answers_while_the_program_is_closed_or_the_key_is_wrong(self):
        ask = [msg("tools/list", mid=1), {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                                          "params": {"name": "get_status"}},
               {"jsonrpc": "2.0", "id": 3, "method": "initialize", "params": {}}]
        got = self.talk(*ask)  # no connection file
        names = [t["name"] for t in got[1]["result"]["tools"]]
        self.assertEqual(names, [t["name"] for t in mcp_core.TOOLS] + ["about_program", "check_connection"])
        self.assertIn("Connect Claude", got[2]["result"]["content"][0]["text"])
        self.assertIn("protocolVersion", got[3]["result"])
        mcp_setup.write_connection(self.server.port, "sia_wrong_key")
        self.assertIn("refused the key", self.talk(ask[1])[2]["result"]["content"][0]["text"])
        port = self.server.port
        self.server.stop()
        mcp_setup.write_connection(port, self.key)
        self.assertIn("not reachable", self.talk(ask[1])[2]["result"]["content"][0]["text"])

    def check(self, **args):
        got = self.talk({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                         "params": {"name": "check_connection", "arguments": args}})
        return json.loads(got[1]["result"]["content"][0]["text"])

    def status_line(self, **env):
        proc = subprocess.run(["node", str(PLUGIN / "server" / "index.js"), "--status"], capture_output=True, timeout=60,
                              env={**{k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_REMOTE"},
                                   "SIA_KEY_DIR": self.tmp.name, **env})
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_says_what_works_and_what_does_not(self):
        self.assertEqual((self.check()["result"], self.status_line()["state"]), ("not_connected", "off"))
        mcp_setup.write_connection(self.server.port, "sia_wrong_key")
        self.assertEqual((self.check()["result"], self.status_line()["state"]), ("wrong_key", "key"))
        mcp_setup.write_connection(self.server.port, self.key)
        good = self.check()
        self.assertEqual(good["result"], "connected")
        self.assertTrue(all(s["ok"] for s in good["steps"]))
        self.assertEqual(good["overview"]["language"], "en")
        line = self.status_line()
        self.assertEqual((line["state"], line["language"], line["playtime"]), ("running", "en", {"running": True}))
        self.assertEqual(self.status_line(CLAUDE_CODE_REMOTE="true")["state"], "cloud")
        self.server.stop()
        self.assertEqual((self.check(wait_seconds=2)["tries"] > 1, self.status_line()["state"]), (True, "closed"))

    def test_a_stranger_learns_what_the_program_is_while_it_is_closed(self):
        got = self.talk({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "about_program"}},
                        msg("prompts/get", {"name": "sia-reload"}, 2), msg("prompts/list", mid=3))
        self.assertEqual(got[1]["result"]["content"][0]["text"], mcp_core.ABOUT)
        self.assertIn("check_connection", got[2]["result"]["messages"][0]["content"]["text"])
        self.assertEqual(got[2]["result"]["resultType"], "complete")
        self.assertIn("sia-reload", [p["name"] for p in got[3]["result"]["prompts"]])

    def test_one_bridge_survives_closing_updating_and_a_new_key(self):
        """The same process all the time, as Claude keeps it: the program goes, comes back on another port with another key."""
        proc = subprocess.Popen(["node", str(PLUGIN / "server" / "index.js")], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                env=dict(os.environ, SIA_KEY_DIR=self.tmp.name))

        def ask(name, mid, **args):
            proc.stdin.write((json.dumps({"jsonrpc": "2.0", "id": mid, "method": "tools/call",
                                          "params": {"name": name, "arguments": args}}) + "\n").encode())
            proc.stdin.flush()

        def answer(mid):
            got = json.loads(proc.stdout.readline())
            self.assertEqual(got["id"], mid)
            return got["result"]
        try:
            mcp_setup.write_connection(self.server.port, self.key)
            ask("get_status", 1)
            self.assertFalse(answer(1).get("isError"))
            self.server.stop()
            ask("get_status", 2)
            self.assertIn("not reachable", answer(2)["content"][0]["text"])
            ask("check_connection", 3, wait_seconds=30)
            time.sleep(1)
            self.server.start(0, ai_server.generate_key())
            mcp_setup.write_connection(self.server.port, self.server.key)
            self.assertEqual(json.loads(answer(3)["content"][0]["text"])["result"], "connected")
            ask("get_status", 4)
            self.assertFalse(answer(4).get("isError"))
            self.assertIsNone(proc.poll())
        finally:
            proc.stdin.close()
            self.assertEqual(proc.wait(10), 0)
            proc.stdout.close()


class SetupTest(WithServer):
    def test_connection_file_is_private_and_removable(self):
        f = mcp_setup.write_connection(8766, "sia_x")
        self.assertEqual(json.loads(f.read_text(encoding="utf-8"))["port"], 8766)
        if os.name == "posix":
            self.assertEqual(f.stat().st_mode & 0o777, 0o600)
        self.assertEqual([p.name for p in f.parent.iterdir()], [f.name])
        mcp_setup.remove_connection()
        self.assertFalse(f.exists())
        mcp_setup.remove_connection()

    def test_extension_is_copied_out(self):
        self.assertEqual(mcp_setup.export_extension().read_bytes(), mcp_setup.bundled_extension().read_bytes())

    def test_old_direct_entry_goes_everything_else_stays(self):
        f = Path(self.tmp.name) / "Claude" / mcp_setup.CONFIG_NAME
        f.parent.mkdir()
        f.write_text(json.dumps({"x": 1, "mcpServers": {"other": {}, mcp_setup.SERVER_KEY: {}}}), encoding="utf-8")
        other = Path(self.tmp.name) / "else.json"
        other.write_text(f.read_text(encoding="utf-8"), encoding="utf-8")
        self.assertEqual(len(mcp_setup.remove_direct_entry([f, other])), 1)
        self.assertEqual(json.loads(f.read_text(encoding="utf-8")), {"x": 1, "mcpServers": {"other": {}}})
        self.assertIn(mcp_setup.SERVER_KEY, other.read_text(encoding="utf-8"))
        self.assertTrue(f.with_name(f.name + ".bak").is_file())
        self.assertEqual(mcp_setup.remove_direct_entry([f]), [])


class WindowTest(WithServer):
    def test_assistant_shows_a_visible_answer(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from unittest import mock
        from steam_idle.app import PANEL, App, apply_theme
        from steam_idle.debug_log import get_logger
        orig = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        with tempfile.TemporaryDirectory() as tmp:
            cfg.set_data_dir(Path(tmp))
            cfg.save_settings(cfg.Settings(debug_log_level="off", steam_path="__nonexistent__", language="en",
                                           ai_enabled=False), cfg.CONFIG_FILE)
            root = tk.Tk()
            root.withdraw()
            apply_theme(root)
            app = App(root)
            try:
                app.settings.ai_enabled = True
                app.settings.ai_port = self.server.port
                app.settings.ai_key = self.key
                app._ai_server = self.server
                app._ai_adv_toggle()
                app._ai_tool_vars["get_log"].set(False)
                app.vars["ai_max_page"].set("5000")
                app._ai_apply_advanced()
                self.assertEqual(app.settings.ai_blocked_tools, ["get_log"])
                self.assertEqual(app.vars["ai_max_page"].get(), "1000")
                with mock.patch("tkinter.messagebox.showerror"), mock.patch.object(app, "_open_path") as opened, \
                        mock.patch.object(mcp_setup, "claude_desktop_config_files", return_value=[]):
                    win = ai_connect.open_window(app, PANEL)
                    buttons, texts, dots = [], [], []

                    def walk(w):
                        for c in w.winfo_children():
                            if c.winfo_class() == "TButton":
                                buttons.append(c)
                            elif c.winfo_class() == "TLabel":
                                texts.append(c)
                            elif c.winfo_class() == "Label":
                                dots.append(c)
                            walk(c)
                    walk(win)
                    next(b for b in buttons if app.t("ai_wiz_open") in b.cget("text")).invoke()
                    self.assertEqual(opened.call_args[0][0].name, mcp_setup.EXTENSION_NAME)
                    self.assertTrue(mcp_setup.connection_file().is_file())
                    self.server.bridge_seen, self.server.last_client = time.time(), "Claude 2"
                    end = time.time() + 15
                    while time.time() < end:
                        root.update()
                        shown = " ".join(str(root.getvar(str(x.cget("textvariable")))) for x in texts
                                         if str(x.cget("textvariable")))
                        if [d.cget("fg") for d in dots] == [ai_connect.GREEN] * 3:
                            break
                        time.sleep(0.05)
                    self.assertIn("Connected: Claude 2", shown)
                    self.assertEqual([d.cget("fg") for d in dots], [ai_connect.GREEN] * 3)
            finally:
                app._ai_server = None
                app._profile_scan_stop = True
                app._catalog_stop = True
                app._dlog.remove_listener(app._on_dlog_entry)
                root.destroy()
                del app  # free its Tk variables here, in the main thread
                gc.collect()
                cfg.set_data_dir(orig)
                dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
