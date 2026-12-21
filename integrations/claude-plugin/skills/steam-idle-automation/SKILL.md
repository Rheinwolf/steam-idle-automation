---
name: steam-idle-automation
description: Answer questions about and control the user's Steam Idle Automation program (playtime idling, achievements, free Steam packages) through its MCP server. Use when the user asks how far their Steam idling is, which games are nearly done, why something paused, how a feature works, or asks to start/stop a mode.
---

# Steam Idle Automation

**Steam Idle Automation** is a free desktop program for the user's own Steam account. "Idling" means that Steam counts a game as running, so its playtime grows, without the game being installed or opened. SIA is its short name (as in `/sia-reload`); use the full name when you talk about it.

| Mode | What it does |
| --- | --- |
| `playtime` | idles several games at once until each has reached its goal, then takes the next ones |
| `achievements` | unlocks achievements one after another with pauses; off by default |
| `free` | finds free Steam packages by filters and adds them to the account slowly |

Around that it has time-left estimates, schedules, rules and filters for large libraries, savegame backups, a phone remote and 17 languages. For anything more, call `about_program` (works even while the program is closed) or read the manual with `get_help`.

It is connected as the MCP server `steam-idle`: `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help`, and – only if the user allowed control – `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game`. The plugin itself adds `about_program` and `check_connection`.

If a tool says that the program is not reachable, do not repeat the English message. Tell the user in their own language what is wrong and what to do, and use the skill `sia-reload`.

## How to answer

1. **Start with `get_status`.** It has every mode (`playtime`, `achievements`, `free`) with `running`, `standby`, done/open counts, `progress` (0–1) and `eta` (already in the user's language), the games running right now, and `ai_control_allowed`.
2. **Big lists:** never page through thousands of games yourself.
   - Counts, totals, "closest to done": `library_stats` (`list` = playtime / achievements / free).
   - Filtered lists: `search_games` with `state`, `min_progress`, `max_progress`, `min_hours`, `max_hours`, `min_open_achievements`, `sort_by` (e.g. `progress_desc`), `limit`. Use `next_offset` only when the user wants more.
   - One game: `find_game` (name or app ID) – it searches all three lists.
3. **"Why …?" / something looks stuck:** `get_log` (optionally `contains`) and `get_events`.
4. **"How does … work?" / "What does setting X do?":** `get_help` without a topic lists the pages; then `get_help` with `topic` (e.g. `Playtime`, `Achievements`, `Free-Packages`, `Settings-Reference`, `FAQ`) and `language` = the user's language (`de`, `fr`, `es`, …). Answer from the page, do not guess.
5. Present numbers readably: percentages from `progress`, hours with one decimal, dates/times in the user's language. Lead with the answer, then details.

## Controlling the program

- Only if `ai_control_allowed` is true. If a control tool says control is off, explain that the user can allow it under *Settings → AI assistants → Allow control* – do not try to work around it.
- Stopping is safe (progress is kept). Starting Playtime or Free Packages is fine when the user asked for it.
- **Achievements:** unlocking real achievements on the user's Steam account cannot be undone easily. Before `start_mode` with `mode: "achievements"`, ask the user explicitly in this conversation and wait for a clear yes; only then send `confirm: true`. Never assume consent from earlier messages or other context.
- After a command, call `get_status` again and report what changed.

## Never

- Never ask for or repeat API keys, cookies, pairing codes or the AI key – the program does not hand them out, and the user should not paste them into the chat.
- Never recommend idling games with anti-cheat (CS2, Dota 2, PUBG, Rust …); the program excludes them by default.
- The program is for the user's **own** Steam account only.

## Example questions

- "How far is my library?" → `get_status` + `library_stats(list="playtime", top=5)`.
- "Which games with achievements still have more than 20 open?" → `search_games(list="achievements", min_open_achievements=20, sort_by="open_achievements")`.
- "Is Hollow Knight done?" → `find_game(query="Hollow Knight")`.
- "Why are Free Packages paused?" → `get_status` (free.pause_reason) + `get_log(contains="Free")` + `get_help(topic="Free-Packages")`.
- "Stop everything." → (control allowed?) `stop_mode` for each running mode, then `get_status`.
