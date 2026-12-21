# Claude plugin and extension for Steam Idle Automation

Ask Claude how far your Steam library is, which games are nearly done or how a feature works – and, if you allow it in the program, start and stop modes.

## Install

First turn on *Settings → AI assistants (MCP) → Allow AI assistants* in Steam Idle Automation.

- **Claude app (Windows, macOS):** click *Connect Claude* in the program, then *Open extension in Claude* and confirm *Install*. Without the program at hand: every [release](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) has the newest *Claude extension* (`.mcpb`) – double-click it.
- **Claude Code / Code tab:** *+ → Plugins → Add marketplace*, paste `Rheinwolf/steam-idle-automation`, then *Install*. Or in a terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`. Click *Connect Claude* once in the program so the plugin finds address and key.

Nothing to type in. The key stays on this PC, the plugin only talks to `127.0.0.1` and never sees the Steam key, cookies or password.

## What is inside

| File | Job |
|---|---|
| `server/index.js` | bridge between Claude and the running program (Node, no packages); never starts or locks the program |
| `server/offline.json` | what Claude sees while the program is closed (generated) |
| `skills/steam-idle-automation/SKILL.md` | teaches Claude to use the tools well: status first, statistics instead of paging through thousands of games, always ask before achievements |
| `.claude-plugin/plugin.json`, `.mcp.json` | the plugin |
| `manifest.json`, `icon.png` | the Claude Desktop extension (`python packaging/gen_mcp_files.py --mcpb <file>`) |

Other AI apps (ChatGPT, Gemini, Cursor …) need none of this: *Other AI apps…* in the program shows the text to copy. More: [wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants) · [docs/MCP.md](../../docs/MCP.md).
