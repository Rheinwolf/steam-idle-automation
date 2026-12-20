# Claude skill for Steam Idle Automation

`steam-idle-automation/SKILL.md` teaches Claude how to use the program's MCP tools well: start with the status, use the search and statistics tools instead of paging through thousands of games, read the manual for "how does … work?" questions, and always ask before unlocking achievements.

The skill is optional – the MCP server already works without it – but answers get better and safer with it.

## Install

- **Claude (claude.ai / Claude Desktop):** *Settings → Capabilities → Skills → Upload skill*, choose a ZIP of the `steam-idle-automation` folder.
- **Claude Code:** copy the folder to `~/.claude/skills/steam-idle-automation/`.

First connect the program itself: *Settings → AI assistants (MCP)* in Steam Idle Automation (see the [wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants)).

Other AI apps (ChatGPT, Gemini, Cursor …) do not need a skill: the MCP server sends the same rules as its `instructions` when an app connects.
