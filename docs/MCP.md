# AI assistants – MCP server

Since 3.5.3 the Python program is an **MCP server** ([Model Context Protocol](https://modelcontextprotocol.io/)), the open standard AI apps use to talk to tools. Any MCP client – Claude Desktop, Claude Code, ChatGPT/Codex CLI, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, your own script – gets the same tools. There is no AI-specific interface to build: an AI that speaks MCP can use the program.

User guide: [wiki → AI assistants](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants). Phone remote API (a different, older interface): [REMOTE_API.md](REMOTE_API.md).

## Architecture

```
 AI app ──stdio──► SteamIdleAutomation.exe --mcp  (mcp_stdio: tiny bridge, reads port+key from config.json)
                                │ HTTP POST, Bearer <ai key>
 AI app ──HTTP──────────────────┴──► http://127.0.0.1:8766/mcp  (ai_server, inside the running program)
                                            │
                                     mcp_core.McpCore ──► the app's remote bridge (UI thread)
                                                          remote_status / remote_list / remote_log / remote_action
```

| Module | Job |
|---|---|
| `src/steam_idle/mcp_core.py` | JSON-RPC 2.0 / MCP: `initialize`, tools, resources, prompts, redaction of secrets |
| `src/steam_idle/ai_server.py` | Streamable HTTP endpoint on `127.0.0.1`, key check, lockout, Host/Origin check |
| `src/steam_idle/mcp_stdio.py` | stdio transport for apps that start a program; forwards to the endpoint, answers "please start the program" when it is closed |
| `src/steam_idle/mcp_setup.py` | ready-made settings per AI app, *Connect Claude Desktop* (merges into `claude_desktop_config.json`, keeps a `.bak`) |

Everything is the Python standard library – no extra package.

## Settings (`config.json`)

| Key | Default | Meaning |
|---|---|---|
| `ai_enabled` | `false` | serve the endpoint |
| `ai_control` | `false` | allow the control tools (read-only without it); asked at every call, no restart |
| `ai_port` | `8766` | port on `127.0.0.1` (1024–65535) |
| `ai_key` | made on first start | `sia_` + 32 URL-safe characters; *New key* replaces it |

## Transports

**Streamable HTTP** – `POST http://127.0.0.1:<ai_port>/mcp`, header `Authorization: Bearer <ai_key>`, body one JSON-RPC message (a batch array is accepted too). The answer is `application/json`; notifications get `202 Accepted` without a body. `GET /mcp` and `DELETE /mcp` answer `405` (no server-sent stream, no sessions: the server is stateless). `GET /` is a small health answer.

**stdio** – `SteamIdleAutomation.exe --mcp` (packaged; also works in the windowed `.exe`, which gets its pipes as Windows standard handles) or `python -m steam_idle.mcp_stdio` with `PYTHONPATH=src`. One JSON message per line. `SIA_DATA_DIR` overrides the data folder (tests, build smoke test), but only for a folder inside the system temp folder; a `config.json` that links out of the data folder is ignored. *Connect Claude Desktop* only ever touches files named `claude_desktop_config.json` in a folder called `Claude`, or (since 3.5.4) in a `claude_<id>` folder directly inside `%LOCALAPPDATA%\Claude-Data` – where newer Claude Desktop versions moved – found via the Windows known-folder API (not environment variables). Once a `Claude-Data\claude_<id>` folder exists, only that one is written and checked: the old `Roaming\Claude` and Store `Packages\Claude_*\LocalCache\Roaming\Claude` folders then hold just a "moved" note. The note is read only for a `claude_<id>` folder name (regex-checked), never for a path. The bridge reads only `ai_enabled`, `ai_port` and `ai_key` from `config.json`, at every message.

Protocol versions: `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05` (the client's version is echoed when known).

## Security

- Bound to `127.0.0.1` only. Use from another computer is deliberately not offered; if you really need it, put an authenticated tunnel in front (e.g. Tailscale) and keep the key secret.
- Own key, constant-time comparison; 10 wrong keys → `429` for 60 seconds.
- DNS-rebinding protection: a `Host` other than `127.0.0.1`/`localhost`/`[::1]` or a foreign `Origin` → `403`.
- Never returned: Steam Web API key, login cookies (`sessionid`, `steamLoginSecure`), phone pairing code and secret, the AI key itself. Log lines go through `mcp_core.redact()` (32-hex keys, `key=…`/`token=…`/`cookie=…` values, `Bearer …`, JWTs, long base64).
- Control tools check `control_allowed()` at every call. `start_mode` with `mode=achievements` additionally needs `confirm: true`; the tool description and the server instructions tell the AI to ask the user first.
- Errors never contain exception text (it can name folders on the PC).

## Tools

| Tool | Read-only | Arguments | Returns |
|---|---|---|---|
| `get_status` | ✔ | – | the overview (same as `GET /api/v1/status` of the phone API) + `ai_control_allowed`, `program_version` |
| `search_games` | ✔ | `list` (`playtime`/`achievements`/`free`), `query`, `state`, `min_progress`, `max_progress`, `min_hours`, `max_hours`, `min_open_achievements`, `sort_by`, `offset`, `limit` ≤ 200 | `total`, `next_offset`, `items` |
| `find_game` | ✔ | `query`, `limit` | hits in all three lists |
| `library_stats` | ✔ | `list`, `top` | counts per state/tab, hours, achievements, `closest_to_done` |
| `get_log` | ✔ | `lines` ≤ 1000, `contains` | redacted lines, newest first |
| `get_events` | ✔ | `since` | `{seq, events}` like `GET /api/v1/events` |
| `get_help` | ✔ | `topic`, `language` | wiki page (Markdown) or the page list |
| `start_mode` | – | `mode`, `confirm` | `{ok, message}` |
| `stop_mode` | – | `mode` | `{ok, message}` |
| `reload_library` | – | – | `{ok, message}` |
| `set_playtime_slots` | – | `value` 1–32 | `{ok, message}` |
| `toggle_game` | – | `appid` | `{ok, message}` |

Results come as one `text` content item with JSON (help pages: Markdown). A refused or failed call is a normal result with `isError: true` and a sentence the AI can repeat to the user (e.g. how to allow control).

Item fields are those of the phone API (`appid`, `name`, `state`, `hours`, `target_hours`, `progress`, `ach_unlocked`, `ach_total`, `ach_tab`; free: `subid`, `detail`, `achievements`).

## Resources and prompts

- `sia://status` – live overview (JSON).
- `sia://help/<lang>/<page>` – manual pages from `docs/wiki/` (bundled into the executables), 17 languages; `resources/list` names the English ones.
- Prompts: `status_report`, `what_next` (read-only suggestion).

## Try it

```bash
# endpoint (program running, AI assistants on)
curl -s http://127.0.0.1:8766/mcp -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_status","arguments":{}}}'

# stdio
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | PYTHONPATH=src python -m steam_idle.mcp_stdio

# official inspector
npx @modelcontextprotocol/inspector SteamIdleAutomation.exe --mcp
```

Tests: `tests/test_mcp.py`. The release build runs `--mcp` once per executable (`packaging/build.py`, smoke test).
