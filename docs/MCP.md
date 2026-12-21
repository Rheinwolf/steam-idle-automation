# AI assistants – MCP server

Both programs are an **MCP server** ([Model Context Protocol](https://modelcontextprotocol.io/)), the open standard AI apps use to talk to tools: Python since 3.5.3, Flutter since 3.9.9. Any MCP client – Claude Desktop, Claude Code, ChatGPT/Codex CLI, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, your own script – gets the same tools. There is no AI-specific interface to build: an AI that speaks MCP can use the program.

User guide: [wiki → AI assistants](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants). Phone remote API (a different, older interface): [REMOTE_API.md](REMOTE_API.md).

## Architecture

```
 Claude ──stdio──► integrations/claude-plugin/server/index.js  (Node bridge in the extension / plugin,
                                │                               reads port+key from ai-connection.json)
                                │ HTTP POST, Bearer <ai key>
 AI app ──HTTP──────────────────┼──► http://127.0.0.1:8766/mcp  (AI server, inside the running program)
 AI app ──stdio──► SteamIdleAutomation.exe --mcp ┘          │
          (Python only: bridge, reads port+key       MCP core ──► the app's remote bridge (UI thread)
           from config.json)                                      status / list / log / action
```

| Python | Flutter | Job |
|---|---|---|
| `src/steam_idle/mcp_core.py` | `lib/core/mcp_core.dart`, `lib/core/mcp_tools.dart` (generated) | JSON-RPC 2.0 / MCP: tools, resources, prompts, header checks, redaction of secrets |
| `src/steam_idle/ai_server.py` | `lib/core/ai_server.dart` | Streamable HTTP endpoint on `127.0.0.1`, key check, lockout, Host/Origin check, self test |
| `src/steam_idle/mcp_setup.py` | `lib/core/mcp_setup.dart` | ready-made settings per AI app, `ai-connection.json`, handing the extension to Claude |
| `src/steam_idle/ai_connect.py` | `lib/ai_panel.dart` | *Connect Claude* window with the three lamps |
| `src/steam_idle/mcp_stdio.py` | – | stdio transport for apps that start a program |

Python uses only the standard library here, Flutter only `dart:io`, the bridge only Node's own modules.

**One source:** tools, texts and prompts live in `mcp_core.py`. `python packaging/gen_mcp_files.py` makes the rest from it: `mcp_tools.dart`, the bridge's `offline.json` and the extension `steam-idle.mcpb` for both programs. `--check` compares (tests), `--mcpb` writes only the extension, named like on the release page.

## Claude extension and plugin

`integrations/claude-plugin/` is both at once: a Claude plugin (`.claude-plugin/plugin.json`, listed in `.claude-plugin/marketplace.json` at the root of the repository) and the source of the Claude Desktop extension (`manifest.json` → `.mcpb`). Both start the same `server/index.js`.

- The bridge **never starts the program and never opens one of its files**, so Claude cannot block an update.
- Port and key come from `ai-connection.json` in the folder of the master key (Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation`, Linux `~/.config/SteamIdleAutomation`), readable only for the user account. The program writes it when the user clicks *Connect Claude* and removes it when AI access is turned off. It is read for every message, so a new key or port needs no restart of Claude.
- While the program is closed, the bridge still lists the tools and answers calls with "please start the program".
- Every release carries the current file as `SteamIdleAutomation-v<version>-Claude-Extension.mcpb`, with its own row in the download table.

## Settings (`config.json`)

| Key | Default | Meaning |
|---|---|---|
| `ai_enabled` | `false` | serve the endpoint |
| `ai_control` | `false` | allow the control tools (read-only without it); asked at every call, no restart |
| `ai_port` | `8766` | port on `127.0.0.1` (1024–65535) |
| `ai_key` | made on first start | `sia_` + 32 URL-safe characters; *New key* replaces it |
| `ai_blocked_tools` | `[]` | tools no AI may see or call |
| `ai_max_page` | `200` | most entries per answer (10–1000) |
| `ai_lock_tries` | `10` | wrong keys until the lock (3–100) |
| `ai_lock_seconds` | `60` | lock time in seconds (10–3600) |
| `ai_plugin_link` | `false` | keep `ai-connection.json` for the Claude extension/plugin; set by *Connect Claude* |

## Transports

**Streamable HTTP** – `POST http://127.0.0.1:<ai_port>/mcp`, header `Authorization: Bearer <ai_key>`, body one JSON-RPC message (a batch array is accepted too). The answer is `application/json`; notifications get `202 Accepted` without a body. `GET /mcp` and `DELETE /mcp` answer `405` (no server-sent stream, no sessions: the server is stateless). `GET /` is a small health answer.

**stdio (Python program)** – `SteamIdleAutomation.exe --mcp` (packaged; also works in the windowed `.exe`, which gets its pipes as Windows standard handles) or `python -m steam_idle.mcp_stdio` with `PYTHONPATH=src`. One JSON message per line. `SIA_DATA_DIR` overrides the data folder (tests, build smoke test), but only for a folder inside the system temp folder; a `config.json` that links out of the data folder is ignored. The bridge reads only `ai_enabled`, `ai_port` and `ai_key` from `config.json`, at every message.

**Older direct entry of Claude Desktop** – up to 3.9.8 *Connect Claude Desktop* wrote the `--mcp` command into `claude_desktop_config.json`. That entry keeps working; the connect window removes it as soon as Claude has come in through the extension, so nothing appears twice.

Protocol versions: `2026-07-28` (stateless: version and client in `_meta` of every request, matching `MCP-Protocol-Version`/`Mcp-Method`/`Mcp-Name` headers, `server/discover`) and with `initialize` `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05` (the client's version is echoed when known). An unknown version answers `-32022` and a header that does not match `-32020`, both with HTTP `400`; an unknown method `-32601` with `404`.

## Security

- Bound to `127.0.0.1` only. Use from another computer is deliberately not offered; if you really need it, put an authenticated tunnel in front (e.g. Tailscale) and keep the key secret.
- Own key, constant-time comparison; 10 wrong keys → `429` for 60 seconds (`ai_lock_tries`, `ai_lock_seconds`).
- DNS-rebinding protection: a `Host` other than `127.0.0.1`/`localhost`/`[::1]` or a foreign `Origin` → `403`.
- Never returned: Steam Web API key, login cookies (`sessionid`, `steamLoginSecure`), phone pairing code and secret, the AI key itself. Log lines go through `mcp_core.redact()` (32-hex keys, `key=…`/`token=…`/`cookie=…` values, `Bearer …`, JWTs, long base64).
- Control tools check `control_allowed()` at every call. `start_mode` with `mode=achievements` additionally needs `confirm: true`; the tool description and the server instructions tell the AI to ask the user first.
- Errors never contain exception text (it can name folders on the PC).

## Tools

| Tool | Read-only | Arguments | Returns |
|---|---|---|---|
| `get_status` | ✔ | – | the overview (same as `GET /api/v1/status` of the phone API) + `ai_control_allowed`, `program_version`, `language` (of the program) |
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

Only in the plugin and the extension (answered by the bridge `server/index.js` itself, so they work while the program is closed):

| Tool | Arguments | Returns |
|---|---|---|
| `about_program` | – | what the program is, can do and must not do (`mcp_core.ABOUT`) |
| `check_connection` | `wait_seconds` 0–45 | `result` (`connected`, `not_found`, `not_connected`, `wrong_key`, `busy`, `foreign`), `steps` with `ok`, `what_to_do`, `overview` |

The prompt `sia-reload` (extension) and the skill `/sia-reload` (plugin) make Claude call `check_connection` and comment on every step in the user's language. The status line (`hooks/register.tsx`, options with `/sia-bar`) runs `server/index.js --status` every 15 seconds; it draws in Claude Code and the Code tab only.

Results come as one `text` content item with JSON (help pages: Markdown). A refused or failed call is a normal result with `isError: true` and a sentence the AI can repeat to the user (e.g. how to allow control).

Item fields are those of the phone API (`appid`, `name`, `state`, `hours`, `target_hours`, `progress`, `ach_unlocked`, `ach_total`, `ach_tab`; free: `subid`, `detail`, `achievements`).

## Resources and prompts

- `sia://status` – live overview (JSON).
- `sia://help/<lang>/<page>` – manual pages from `docs/wiki/`, 17 languages (Python: bundled into the executable; Flutter: loaded from the repository when asked, the pages of its own version first); `resources/list` names the English ones.
- Prompts: `status_report`, `what_next` (read-only suggestion).

## Try it

```bash
# endpoint (program running, AI assistants on)
curl -s http://127.0.0.1:8766/mcp -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_status","arguments":{}}}'

# stdio (Python)
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | PYTHONPATH=src python -m steam_idle.mcp_stdio

# official inspector
npx @modelcontextprotocol/inspector node integrations/claude-plugin/server/index.js
```

Tests: `tests/test_mcp.py`, `tests/test_mcp_plugin.py` (bridge, extension, generated files), `claude plugin test integrations/claude-plugin` (status line), `flutter_preview/test/mcp_test.dart`. The release build runs `--mcp` once per executable (`packaging/build.py`, smoke test).
