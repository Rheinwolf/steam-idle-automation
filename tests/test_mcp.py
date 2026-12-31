"""AI assistants (MCP): protocol core, HTTP endpoint, stdio bridge and the connection helpers."""

import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import ai_server, mcp_core, mcp_setup, mcp_stdio, remote_server  # noqa: E402


class FakeBridge:
    def __init__(self):
        self.actions = []

    def remote_status(self):
        return {"playtime": {"running": True, "slots": 29}, "free": {"running": False}}

    def remote_list(self, list_name, flt, query, offset, limit):
        if list_name == "free":
            rows = [{"appid": 10 + i, "subid": 900 + i, "name": f"Free {i}", "state": "claimed" if i % 2 else "waiting",
                     "detail": "", "achievements": i} for i in range(6)]
        else:
            rows = [{"appid": i, "name": f"Game {i}", "state": "done" if i < 300 else "queued",
                     "hours": i / 10, "target_hours": 50.0, "progress": min(1.0, i / 1500),
                     "ach_unlocked": i % 7, "ach_total": 10 if i % 3 else -1,
                     "ach_tab": "open" if i % 2 else "done"} for i in range(1, 1501)]
        q = (query or "").lower()
        rows = [r for r in rows if not q or q in r["name"].lower() or q in str(r["appid"])]
        return remote_server.page(rows, offset, limit)

    def remote_log(self, n):
        lines = ["Started 3 games", "api key=ABCDEF0123456789ABCDEF0123456789 loaded",
                 "cookie steamLoginSecure=7656119%7C%7CeyJhbGciOiJFZERTQSJ9.payloadpart.signaturepart",
                 "Free key redeemed: Portal 2", "Authorization: Bearer sia_supersecretvalue123"]
        return lines[:n]

    def remote_action(self, action, body):
        self.actions.append((action, body))
        if action == "achievements_start" and body.get("confirm") is not True:
            return {"ok": False, "error": "confirm required"}
        return {"ok": True, "message": f"done {action}"}


def rpc(core, method, params=None, mid=1):
    msg = {"jsonrpc": "2.0", "id": mid, "method": method}
    if params is not None:
        msg["params"] = params
    return core.handle(msg)


def tool(core, name, **args):
    res = rpc(core, "tools/call", {"name": name, "arguments": args})["result"]
    text = res["content"][0]["text"]
    try:
        data = json.loads(text)
    except ValueError:
        data = text
    return res["isError"], data


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.bridge = FakeBridge()
        self.allowed = False
        self.core = mcp_core.McpCore(self.bridge, version="9.9.9", control_allowed=lambda: self.allowed,
                                     events=lambda since: {"seq": 3, "events": []})

    def test_initialize_echoes_known_version_and_says_what_it_offers(self):
        res = rpc(self.core, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                            "clientInfo": {"name": "t", "version": "1"}})["result"]
        self.assertEqual(res["protocolVersion"], "2025-06-18")
        self.assertIn("tools", res["capabilities"])
        self.assertIn("resources", res["capabilities"])
        self.assertEqual(res["serverInfo"]["version"], "9.9.9")
        self.assertIn("achievements", res["instructions"])
        unknown = rpc(self.core, "initialize", {"protocolVersion": "1999-01-01"})["result"]
        self.assertEqual(unknown["protocolVersion"], mcp_core.PROTOCOL_VERSIONS[0])

    def test_notifications_get_no_answer_and_unknown_methods_an_error(self):
        self.assertIsNone(self.core.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
        self.assertEqual(rpc(self.core, "nope")["error"]["code"], -32601)
        self.assertEqual(self.core.handle({"id": 1})["error"]["code"], -32600)
        self.assertEqual(rpc(self.core, "ping")["result"], {})

    def test_tools_list_has_read_and_control_tools_with_hints(self):
        tools = {t["name"]: t for t in rpc(self.core, "tools/list")["result"]["tools"]}
        self.assertTrue(tools["get_status"]["annotations"]["readOnlyHint"])
        self.assertFalse(tools["start_mode"]["annotations"]["readOnlyHint"])
        for t in tools.values():
            self.assertEqual(t["inputSchema"]["type"], "object")

    def test_status_reports_control_flag(self):
        err, data = tool(self.core, "get_status")
        self.assertFalse(err)
        self.assertFalse(data["ai_control_allowed"])
        self.assertEqual(data["language"], "en")
        self.assertEqual(data["playtime"]["slots"], 29)

    def test_search_filters_sorts_and_pages_the_whole_list(self):
        err, data = tool(self.core, "search_games", list="playtime", min_progress=0.9, sort_by="progress_desc",
                         limit=5)
        self.assertFalse(err)
        self.assertEqual(data["total"], 151)  # 1350..1500
        self.assertEqual(data["items"][0]["appid"], 1500)
        self.assertEqual(data["next_offset"], 5)
        _, done = tool(self.core, "search_games", list="playtime", state="done", limit=1)
        self.assertEqual(done["total"], 299)
        _, ach = tool(self.core, "search_games", list="achievements", state="open", min_open_achievements=9,
                      limit=200)
        self.assertTrue(all(r["ach_tab"] == "open" and r["ach_total"] - r["ach_unlocked"] >= 9 for r in ach["items"]))
        _, capped = tool(self.core, "search_games", list="playtime", limit=5000)
        self.assertEqual(capped["count"], mcp_core.MAX_PAGE)

    def test_find_game_searches_all_lists_and_puts_exact_hit_first(self):
        _, data = tool(self.core, "find_game", query="12")
        self.assertEqual(data["playtime"]["items"][0]["appid"], 12)
        self.assertEqual(data["free"]["items"][0]["appid"], 12)

    def test_library_stats(self):
        _, data = tool(self.core, "library_stats", list="playtime", top=3)
        self.assertEqual(data["total"], 1500)
        self.assertEqual(data["by_state"], {"done": 299, "queued": 1201})
        self.assertEqual(len(data["closest_to_done"]), 3)
        _, free = tool(self.core, "library_stats", list="free")
        self.assertEqual(free["by_state"], {"waiting": 3, "claimed": 3})

    def test_log_is_redacted(self):
        _, data = tool(self.core, "get_log", lines=10)
        text = "\n".join(data["lines"])
        self.assertNotIn("ABCDEF0123456789ABCDEF0123456789", text)
        self.assertNotIn("eyJhbGciOiJFZERTQSJ9", text)
        self.assertNotIn("supersecret", text)
        self.assertIn("Free key redeemed: Portal 2", text)  # ordinary words stay
        _, only = tool(self.core, "get_log", contains="portal")
        self.assertEqual(len(only["lines"]), 1)

    def test_control_is_refused_until_allowed(self):
        err, text = tool(self.core, "stop_mode", mode="playtime")
        self.assertTrue(err)
        self.assertIn("AI assistants", text)
        self.assertEqual(self.bridge.actions, [])
        self.allowed = True
        err, data = tool(self.core, "stop_mode", mode="playtime")
        self.assertFalse(err)
        self.assertEqual(self.bridge.actions[-1][0], "playtime_stop")

    def test_achievements_need_confirm(self):
        self.allowed = True
        err, text = tool(self.core, "start_mode", mode="achievements")
        self.assertTrue(err)
        self.assertIn("Ask the user", text)
        err, _ = tool(self.core, "start_mode", mode="achievements", confirm=True)
        self.assertFalse(err)
        self.assertEqual(self.bridge.actions[-1], ("achievements_start", {"action": "achievements_start",
                                                                           "confirm": True}))

    def test_slots_and_toggle_validate(self):
        self.allowed = True
        self.assertTrue(tool(self.core, "set_playtime_slots", value=99)[0])
        self.assertFalse(tool(self.core, "set_playtime_slots", value=12)[0])
        self.assertTrue(tool(self.core, "toggle_game", appid=0)[0])
        self.assertFalse(tool(self.core, "toggle_game", appid=440)[0])

    def test_help_and_resources_read_the_bundled_wiki(self):
        _, index = tool(self.core, "get_help")
        topics = [p["topic"] for p in index["pages"]]
        self.assertIn("AI-Assistants", topics)
        self.assertNotIn("de-Home", topics)
        _, page = tool(self.core, "get_help", topic="ai assistants", language="de")
        self.assertIn("MCP", page)
        res = rpc(self.core, "resources/list")["result"]["resources"]
        self.assertIn("sia://status", [r["uri"] for r in res])
        read = rpc(self.core, "resources/read", {"uri": "sia://help/fr/Playtime"})["result"]
        self.assertTrue(read["contents"][0]["text"].startswith("#"))
        self.assertEqual(rpc(self.core, "resources/read", {"uri": "sia://help/en/../../x"})["error"]["code"], -32002)

    def test_prompts(self):
        names = [p["name"] for p in rpc(self.core, "prompts/list")["result"]["prompts"]]
        self.assertIn("status_report", names)
        got = rpc(self.core, "prompts/get", {"name": "status_report"})["result"]
        self.assertEqual(got["messages"][0]["role"], "user")

    def test_offline_core_answers_with_a_clear_message(self):
        core = mcp_core.McpCore(None, version="1")
        err, text = tool(core, "get_status")
        self.assertTrue(err)
        self.assertIn("not reachable", text)

    def test_batch(self):
        out = self.core.handle_payload([{"jsonrpc": "2.0", "id": 1, "method": "ping"},
                                        {"jsonrpc": "2.0", "method": "notifications/initialized"}])
        self.assertEqual(len(out), 1)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def post(port, payload, key=None, headers=None, path="/mcp"):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=json.dumps(payload).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    if key is not None:
        req.add_header("Authorization", f"Bearer {key}")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=10) as res:
            raw = res.read()
            return res.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as err:
        raw = err.read()
        return err.code, (json.loads(raw) if raw else None)


class HttpTests(unittest.TestCase):
    def setUp(self):
        self.allowed = False
        self.server = ai_server.AiServer(FakeBridge(), version="9.9.9", control_allowed=lambda: self.allowed,
                                         max_failures=3, lockout_seconds=600)
        self.port = free_port()
        self.key = ai_server.generate_key()
        self.server.start(self.port, self.key)

    def tearDown(self):
        self.server.stop()

    def test_listens_on_loopback_only(self):
        self.assertEqual(self.server._httpd.server_address[0], "127.0.0.1")

    def test_initialize_and_tool_call_over_http(self):
        st, res = post(self.port, {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                                   "params": {"protocolVersion": "2025-03-26",
                                              "clientInfo": {"name": "claude-ai", "version": "0.1"}}}, self.key)
        self.assertEqual(st, 200)
        self.assertEqual(res["result"]["serverInfo"]["name"], "steam-idle-automation")
        self.assertEqual(self.server.last_client, "claude-ai 0.1")
        st, res = post(self.port, {"jsonrpc": "2.0", "method": "notifications/initialized"}, self.key)
        self.assertEqual((st, res), (202, None))
        st, res = post(self.port, {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                                   "params": {"name": "get_status", "arguments": {}}}, self.key)
        self.assertEqual(json.loads(res["result"]["content"][0]["text"])["playtime"]["slots"], 29)

    def test_wrong_key_and_lockout(self):
        ping = {"jsonrpc": "2.0", "id": 1, "method": "ping"}
        self.assertEqual(post(self.port, ping)[0], 401)
        self.assertEqual(post(self.port, ping, "wrong")[0], 401)
        self.assertEqual(post(self.port, ping, "wrong")[0], 401)
        self.assertEqual(post(self.port, ping, self.key)[0], 429)  # locked even with the right key
        self.server._locked_until -= 600        # the time is up; waiting for it was a race on a slow machine
        self.assertEqual(post(self.port, ping, self.key)[0], 200)

    def test_foreign_origin_or_host_is_refused(self):
        ping = {"jsonrpc": "2.0", "id": 1, "method": "ping"}
        self.assertEqual(post(self.port, ping, self.key, {"Origin": "https://evil.example"})[0], 403)
        self.assertEqual(post(self.port, ping, self.key, {"Host": "evil.example:8766"})[0], 403)
        self.assertEqual(post(self.port, ping, self.key, {"Origin": "http://localhost:3000"})[0], 200)

    def test_get_mcp_is_405_and_bad_json_is_parse_error(self):
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with self.assertRaises(urllib.error.HTTPError) as cm:
            opener.open(f"http://127.0.0.1:{self.port}/mcp", timeout=5)
        self.assertEqual(cm.exception.code, 405)
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/mcp", data=b"{nope", method="POST",
                                     headers={"Authorization": f"Bearer {self.key}"})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            opener.open(req, timeout=5)
        self.assertEqual(json.loads(cm.exception.read())["error"]["code"], -32700)

    def test_helpers(self):
        self.assertTrue(ai_server.host_allowed("127.0.0.1:8766"))
        self.assertTrue(ai_server.host_allowed("localhost"))
        self.assertTrue(ai_server.host_allowed("[::1]:8766"))
        self.assertFalse(ai_server.host_allowed("192.168.1.5:8766"))
        self.assertTrue(ai_server.origin_allowed(""))
        self.assertFalse(ai_server.origin_allowed("null"))
        self.assertFalse(ai_server.origin_allowed("http://localhost.evil.com"))
        self.assertNotIn(self.key[6:-4], ai_server.mask_key(self.key))
        self.assertEqual(ai_server.endpoint_url(8766), "http://127.0.0.1:8766/mcp")


class StdioTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_lines(self, *msgs):
        inp = io.BytesIO(b"".join(json.dumps(m).encode() + b"\n" for m in msgs) + b"\n")
        out = io.BytesIO()
        mcp_stdio.serve(inp, out, mcp_stdio.Proxy(self.folder))
        return [json.loads(x) for x in out.getvalue().splitlines() if x.strip()]

    def test_without_program_it_still_answers_and_explains(self):
        out = self.run_lines({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                             {"jsonrpc": "2.0", "method": "notifications/initialized"},
                             {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                              "params": {"name": "get_status", "arguments": {}}})
        self.assertEqual([o["id"] for o in out], [1, 2])
        self.assertTrue(out[1]["result"]["isError"])
        self.assertIn("Start the program", out[1]["result"]["content"][0]["text"])

    def test_forwards_to_the_running_program_with_key_from_config(self):
        server = ai_server.AiServer(FakeBridge(), version="9.9.9", control_allowed=lambda: False)
        port = free_port()
        key = ai_server.generate_key()
        server.start(port, key)
        try:
            (self.folder / "config.json").write_text(json.dumps({"ai_enabled": True, "ai_port": port, "ai_key": key,
                                                                 "api_key": "x" * 32}))
            out = self.run_lines({"jsonrpc": "2.0", "id": 7, "method": "tools/call",
                                  "params": {"name": "get_status", "arguments": {}}})
            self.assertFalse(out[0]["result"]["isError"])
            self.assertIn("slots", out[0]["result"]["content"][0]["text"])
            # wrong key in the file -> friendly message, no crash
            (self.folder / "config.json").write_text(json.dumps({"ai_enabled": True, "ai_port": port,
                                                                 "ai_key": "nope"}))
            out = self.run_lines({"jsonrpc": "2.0", "id": 8, "method": "tools/call",
                                  "params": {"name": "get_status", "arguments": {}}})
            self.assertIn("refused", out[0]["result"]["content"][0]["text"])
        finally:
            server.stop()

    def test_read_connection(self):
        self.assertEqual(mcp_stdio.read_connection(self.folder), (False, 8766, ""))
        (self.folder / "config.json").write_text(json.dumps({"ai_enabled": True, "ai_port": "70000", "ai_key": "k"}))
        self.assertEqual(mcp_stdio.read_connection(self.folder), (True, 65535, "k"))

    def test_data_dir_override_only_inside_temp(self):
        old = os.environ.get("SIA_DATA_DIR")
        try:
            os.environ["SIA_DATA_DIR"] = str(self.folder)
            self.assertEqual(mcp_stdio.data_dir(), Path(os.path.realpath(self.folder)))
            os.environ["SIA_DATA_DIR"] = os.path.abspath(os.sep)
            self.assertNotEqual(mcp_stdio.data_dir(), Path(os.path.abspath(os.sep)))
        finally:
            if old is None:
                os.environ.pop("SIA_DATA_DIR", None)
            else:
                os.environ["SIA_DATA_DIR"] = old

    @unittest.skipIf(sys.platform == "win32", "symlinks need admin rights on Windows")
    def test_config_link_out_of_data_folder_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "secret.json"
            outside.write_text(json.dumps({"ai_enabled": True, "ai_key": "x"}))
            (self.folder / "config.json").symlink_to(outside)
            self.assertEqual(mcp_stdio.read_connection(self.folder), (False, 8766, ""))

    def test_bridge_needs_no_further_import_after_the_start(self):
        """v1.5.0: an update swaps the program files while the AI app keeps the bridge running."""
        code = textwrap.dedent("""
            import json, sys
            from pathlib import Path
            from steam_idle import mcp_stdio
            proxy = mcp_stdio.Proxy(Path(sys.argv[1]))
            mcp_stdio._load_everything(proxy)
            late = []
            class Watch:
                def find_spec(self, name, path=None, target=None):
                    late.append(name)
            sys.meta_path.insert(0, Watch())
            def ask(method, **params):
                return proxy.forward({"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
            online = ask("tools/list")
            (Path(sys.argv[1]) / "config.json").write_text(json.dumps(
                {"ai_enabled": True, "ai_port": int(sys.argv[2]), "ai_key": "sia_wrong"}))
            refused = ask("tools/call", name="get_status", arguments={})
            (Path(sys.argv[1]) / "config.json").write_text("{}")
            offline = ask("tools/call", name="get_status", arguments={})
            ask("resources/list")
            print(json.dumps([late, len(online["result"]["tools"]), "result" in refused, "result" in offline]))
        """)
        port, key = free_port(), ai_server.generate_key()
        server = ai_server.AiServer(FakeBridge(), version="9.9.9", control_allowed=lambda: False)
        server.start(port, key)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "config.json").write_text(json.dumps(
                    {"ai_enabled": True, "ai_port": port, "ai_key": key}))
                res = subprocess.run([sys.executable, "-c", code, tmp, str(port)], capture_output=True, text=True,
                                     timeout=60, env={**os.environ, "PYTHONPATH": str(ROOT / "src")})
        finally:
            server.stop()
        self.assertEqual(res.returncode, 0, res.stderr)
        late, tools, refused, offline = json.loads(res.stdout.strip().splitlines()[-1])
        self.assertEqual(late, [])
        self.assertGreater(tools, 3)
        self.assertTrue(refused and offline)

    def test_garbage_line_gives_parse_error(self):
        inp = io.BytesIO(b"not json\n")
        out = io.BytesIO()
        mcp_stdio.serve(inp, out, mcp_stdio.Proxy(self.folder))
        self.assertEqual(json.loads(out.getvalue())["error"]["code"], -32700)


class SetupTests(unittest.TestCase):
    def test_stdio_command(self):
        cmd, args, env = mcp_setup.stdio_command(frozen=True, executable=r"C:\Apps\SIA\SteamIdleAutomation.exe")
        self.assertEqual((cmd, args, env), (r"C:\Apps\SIA\SteamIdleAutomation.exe", ["--mcp"], {}))
        cmd, args, env = mcp_setup.stdio_command(frozen=False, executable="/usr/bin/python3", src_dir=Path("/x/src"))
        self.assertEqual(args, ["-m", "steam_idle.mcp_stdio"])
        self.assertEqual(env, {"PYTHONPATH": str(Path("/x/src"))})

    def test_snippets_parse(self):
        for client in mcp_setup.CLIENTS:
            text = mcp_setup.snippet(client, r"C:\P F\x.exe", ["--mcp"], {}, "http://127.0.0.1:8766/mcp", "sia_k")
            self.assertIn(client, mcp_setup.CLIENT_NAMES)
            self.assertIn(client, mcp_setup.CLIENT_PLACES)
            if text.startswith("{"):
                data = json.loads(text)
                self.assertIn("steam-idle", json.dumps(data))
        self.assertIn('"C:\\P F\\x.exe" --mcp', mcp_setup.snippet("claude_code", r"C:\P F\x.exe", ["--mcp"], {}, "", ""))
        self.assertIn("Bearer sia_k", mcp_setup.snippet("http", "", [], {}, "u", "sia_k"))
        if sys.version_info >= (3, 11):
            import tomllib
            data = tomllib.loads(mcp_setup.snippet("codex", r"C:\P F\x.exe", ["--mcp"], {"A": "b"}, "", ""))
            self.assertEqual(data["mcp_servers"]["steam-idle"]["args"], ["--mcp"])

    def test_install_keeps_other_servers_and_backs_up(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "Claude" / "claude_desktop_config.json"
            f.parent.mkdir()
            f.write_text(json.dumps({"mcpServers": {"other": {"command": "x"}}, "theme": "dark"}))
            written = mcp_setup.install_claude_desktop("C:/sia.exe", ["--mcp"], {}, files=[f])
            self.assertEqual(written, [Path(os.path.realpath(f))])
            data = json.loads(f.read_text())
            self.assertEqual(data["theme"], "dark")
            self.assertEqual(data["mcpServers"]["other"], {"command": "x"})
            self.assertEqual(data["mcpServers"]["steam-idle"], {"command": "C:/sia.exe", "args": ["--mcp"]})
            self.assertTrue((f.parent / "claude_desktop_config.json.bak").is_file())
            self.assertTrue(mcp_setup.claude_desktop_connected([f]))

    def test_install_creates_missing_file_and_refuses_broken_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "Claude" / "claude_desktop_config.json"
            mcp_setup.install_claude_desktop("a", [], {}, files=[f])
            self.assertIn("steam-idle", json.loads(f.read_text())["mcpServers"])
            f.write_text("{broken")
            with self.assertRaises(mcp_setup.SetupError):
                mcp_setup.install_claude_desktop("a", [], {}, files=[f])
            self.assertEqual(f.read_text(), "{broken")

    def test_install_only_touches_claude_config_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            other = Path(tmp) / "Claude" / "settings.json"
            wrong_folder = Path(tmp) / "Elsewhere" / "claude_desktop_config.json"
            with self.assertRaises(mcp_setup.SetupError):
                mcp_setup.install_claude_desktop("a", [], {}, files=[other, wrong_folder])
            self.assertFalse(other.exists())
            self.assertFalse(wrong_folder.exists())
            self.assertFalse(mcp_setup.claude_desktop_connected([other]))

    def test_config_file_locations(self):
        files = mcp_setup.claude_desktop_config_files(appdata=r"C:\U\AppData\Roaming", localappdata="/nonexistent",
                                                      platform="win32")
        self.assertTrue(str(files[0]).endswith("claude_desktop_config.json"))
        mac = mcp_setup.claude_desktop_config_files(home=Path("/Users/t"), platform="darwin")
        self.assertIn("Application Support", str(mac[0]))


class ClaudeDataMoveTests(unittest.TestCase):
    """Newer Claude Desktop versions live in %LOCALAPPDATA%\\Claude-Data\\claude_<id>\\ (v1.1.1 fix)."""

    def _layout(self, tmp: str, note: str = "", new_config: bool = True):
        roaming = Path(tmp) / "Roaming"
        local = Path(tmp) / "Local"
        old = local / "Packages" / "Claude_pzs8sxrjxfjjc" / "LocalCache" / "Roaming" / "Claude"
        old.mkdir(parents=True)
        if note:
            (old / "MOVED.txt").write_text(note, encoding="utf-8")
        new = local / "Claude-Data" / "claude_pzs8sxrjxfjjc"
        new.mkdir(parents=True)
        if new_config:
            (new / "claude_desktop_config.json").write_text(json.dumps({"preferences": {"x": 1}}))
        return roaming, local, old, new

    def _files(self, roaming, local):
        return mcp_setup.claude_desktop_config_files(appdata=str(roaming), localappdata=str(local), platform="win32")

    def test_new_location_comes_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming, local, old, new = self._layout(tmp)
            files = self._files(roaming, local)
            self.assertEqual(files[0], new / "claude_desktop_config.json")
            self.assertIn(old / "claude_desktop_config.json", files)

    def test_install_writes_only_the_new_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming, local, old, new = self._layout(tmp)
            (old / "claude_desktop_config.json").write_text(json.dumps({"mcpServers": {}}))
            written = mcp_setup.install_claude_desktop("C:/sia.exe", ["--mcp"], {}, files=self._files(roaming, local))
            target = new / "claude_desktop_config.json"
            self.assertEqual(written, [Path(os.path.realpath(target))])
            data = json.loads(target.read_text())
            self.assertEqual(data["preferences"], {"x": 1})
            self.assertIn("steam-idle", data["mcpServers"])
            self.assertNotIn("steam-idle", json.loads((old / "claude_desktop_config.json").read_text())["mcpServers"])

    def test_old_entry_does_not_count_as_connected_after_the_move(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming, local, old, new = self._layout(tmp)
            (old / "claude_desktop_config.json").write_text(json.dumps({"mcpServers": {"steam-idle": {}}}))
            self.assertFalse(mcp_setup.claude_desktop_connected(self._files(roaming, local)))
            mcp_setup.install_claude_desktop("a", [], {}, files=self._files(roaming, local))
            self.assertTrue(mcp_setup.claude_desktop_connected(self._files(roaming, local)))

    def test_creates_the_file_in_an_empty_profile_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming, local, old, new = self._layout(tmp, new_config=False)
            mcp_setup.install_claude_desktop("a", [], {}, files=self._files(roaming, local))
            self.assertTrue((new / "claude_desktop_config.json").is_file())
            self.assertFalse((old / "claude_desktop_config.json").exists())

    def test_moved_note_is_followed_by_folder_name_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming, local, old, _ = self._layout(tmp)
            (old / "MOVED.json").write_text(json.dumps(
                {"movedTo": "C:\\Users\\t\\AppData\\Local\\Claude-Data\\claude_otherid1\\"}))
            (old / "evil.txt").write_text("D:/Elsewhere/Claude-Data/claude_evil/../../x")
            files = self._files(roaming, local)
            names = [f.parent.name for f in files if f.parent.parent.name == "Claude-Data"]
            self.assertIn("claude_otherid1", names)
            self.assertIn("claude_evil", names)
            for f in files:
                if f.parent.parent.name == "Claude-Data":
                    self.assertEqual(f.parent.parent, local / "Claude-Data")

    def test_note_without_new_folder_on_disk_keeps_old_behaviour(self):
        with tempfile.TemporaryDirectory() as tmp:
            roaming = Path(tmp) / "Roaming"
            (roaming / "Claude").mkdir(parents=True)
            (roaming / "Claude" / "note.txt").write_text("moved to %LOCALAPPDATA%\\Claude-Data\\claude_abc")
            files = mcp_setup.claude_desktop_config_files(appdata=str(roaming), localappdata=str(Path(tmp) / "L"),
                                                          platform="win32")
            written = mcp_setup.install_claude_desktop("a", [], {}, files=files)
            self.assertEqual(written, [Path(os.path.realpath(roaming / "Claude" / "claude_desktop_config.json"))])

    def test_checked_config_accepts_only_profile_folders_in_claude_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            ok = Path(tmp) / "Claude-Data" / "claude_pzs8sxrjxfjjc" / "claude_desktop_config.json"
            self.assertIsNotNone(mcp_setup._checked_config(ok))
            for bad in (Path(tmp) / "Claude-Data" / "claude_a b" / "claude_desktop_config.json",
                        Path(tmp) / "Claude-Data" / "other" / "claude_desktop_config.json",
                        Path(tmp) / "NotClaude" / "claude_x" / "claude_desktop_config.json",
                        Path(tmp) / "Claude-Data" / "claude_x" / "settings.json",
                        Path(tmp) / "Claude-Data" / "claude_desktop_config.json"):
                self.assertIsNone(mcp_setup._checked_config(bad), bad)

    def test_profile_folder_that_links_out_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "outside"
            outside.mkdir()
            data = Path(tmp) / "Claude-Data"
            data.mkdir()
            try:
                os.symlink(outside, data / "claude_link", target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("no symlinks here")
            self.assertIsNone(mcp_setup._checked_config(data / "claude_link" / "claude_desktop_config.json"))


class SettingsTests(unittest.TestCase):
    def test_ai_settings_are_off_by_default_and_clamped(self):
        from steam_idle import config as cfg
        s = cfg.Settings()
        self.assertFalse(s.ai_enabled)
        self.assertFalse(s.ai_control)
        self.assertEqual(s.ai_port, 8766)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "config.json"
            p.write_text(json.dumps({"ai_enabled": "yes", "ai_control": 1, "ai_port": 5, "ai_key": " k "}))
            loaded = cfg.load_settings(p)
            self.assertFalse(loaded.ai_enabled)  # only a real true turns it on
            self.assertFalse(loaded.ai_control)
            self.assertEqual(loaded.ai_port, 1024)
            self.assertEqual(loaded.ai_key, "k")


if __name__ == "__main__":
    unittest.main()
