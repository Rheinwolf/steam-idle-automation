# AI assistants (MCP) 🤖

Ask an AI about your idling instead of clicking through lists: *"How far is my library?"*, *"Which 10 games are closest to done?"*, *"Why are Free Packages paused?"*, *"How does the price target work?"* – and, if you allow it, *"Stop Playtime"*.

The program speaks **MCP** (Model Context Protocol), the open standard that Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio and many more understand. One interface for every AI – none of them needs its own.

Think of MCP as a universal power socket: the program is the socket, every AI app brings the same plug.

> In both programs: Python since 3.5.3, Flutter since 3.9.9.

## Turn it on (2 clicks)

1. *Settings → AI assistants (MCP) → Allow AI assistants.*
2. Click **Connect Claude** → **Open extension in Claude** and confirm *Install* in Claude. Another AI app: **Other AI apps…**, pick it and copy the text it shows.
3. The window shows three lamps; the third turns green as soon as Claude was there. Ask Claude: *"How far is my Steam library?"*

Keep the program running: the AI talks to it while it is open. If it is closed, the AI gets a clear "please start the program" answer.

Since 3.9.9 Claude connects through its own small extension. It never starts or locks the program, so it cannot block an update. The newest file is in every release (*Claude extension*, `.mcpb`).

**Another way: as a plugin (Claude Code, Code tab):** In Claude: + → Plugins → Add marketplace, paste `Rheinwolf/steam-idle-automation`, then Install. Or in a terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Status line and `/sia-reload`

- **Status line** (Claude Code and the *Code* tab of the Claude app): above the prompt you read *Steam Idle Automation loaded and running* and a small overview, in the program's language. `/sia-bar` lists all options: compact or full, which numbers, how often it looks, language. Claude's normal chat window cannot show such a line.
- **`/sia-reload`** pings the program, and Claude tells you live, in your language, what works and what does not. In the normal chat just ask: *"Check the connection to Steam Idle Automation."*
- **Updates:** plugin and extension keep running while the program is closed or being updated and find it again by themselves. A Claude that has never heard of the program gets a short profile of it, even while it is closed.

## Which AI app, which way?

| AI app | How | Where |
|---|---|---|
| Claude Desktop | button *Connect Claude* | extension, nothing to type |
| Claude Code | one line in a terminal (`claude mcp add …`) | *Other AI apps…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | paste JSON into their `mcp.json`/`settings.json` | *Other AI apps…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Other AI apps…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Other AI apps…* |
| apps that only take a URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Other AI apps… → Other apps* |

Websites in the cloud (chatgpt.com, gemini.google.com) cannot reach your PC directly. Use the desktop or command-line apps above.

## What the AI can do

**Always (read-only):** status of all three modes with time left · search the big lists (thousands of games) by name, state, progress, hours or open achievements · statistics of a list · find one game everywhere · the log (secrets filtered) · events (run finished, target reached, packages added) · this manual in 17 languages.

**Only with *Allow control*:** start/stop Playtime, Achievements and Free Packages · reload the library · games at once · start/stop one game. Achievements additionally need a *yes* from you in the chat: the AI must ask first.

## Security

- **Off by default.** Control is a second, separate switch (asks once).
- Listens on **127.0.0.1 only** – nothing on your network or the internet can reach it.
- Needs its **own key** (not the phone code). 10 wrong keys lock it for a minute. *New key* cuts off apps that use the URL; apps connected through `--mcp` read the key from the program by themselves.
- Never hands out the Steam Web API key, login cookies, the phone code or its secret. Log lines are filtered.
- Web pages cannot misuse it (requests from foreign origins are refused).

## For the curious

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON answers), port in *Settings* |
| stdio | `SteamIdleAutomation.exe --mcp` (from source: `python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · control: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Details for developers: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
