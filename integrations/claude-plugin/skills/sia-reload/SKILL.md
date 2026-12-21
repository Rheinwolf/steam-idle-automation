---
name: sia-reload
description: SIA = Steam Idle Automation. Ping the Steam Idle Automation program on this PC and say live, in the user's language, what works and what does not. Use when there is no connection to the program, after an update of it, or when the user asks to reload, reconnect or check the connection.
---

# Reconnect Steam Idle Automation

Comment on every step **in the language the user writes in**, in short plain sentences. No error codes, no JSON, no English program messages.

1. Say that you are looking for the program (one sentence), then call `check_connection`.
2. Turn every entry of `steps` into one line with ✅ or ❌, for example "✅ program found", "❌ the key no longer fits".
3. Depending on `result`:
   - `connected`: say so and give a short overview from `overview` (what is running, progress, time left).
   - `not_found`: the program is closed or being updated. Ask the user to start **Steam Idle Automation**, then call `check_connection` with `wait_seconds: 30` and comment on the result. At most three tries, then stop and say what is still missing.
   - `not_connected` or `wrong_key`: the user has to click *Connect Claude* once in the program under *Settings → AI assistants*. Then look again the same way.
   - `busy`: say that the program is slow at the moment and look once more.
   - `foreign`: another program uses the port. Say where to change it (*Settings → AI assistants → Port*) and that *Connect Claude* must be clicked again.

Never say that Claude has to be restarted: the plugin finds the program again by itself. If the tool `check_connection` itself is missing, the plugin's connection is switched off in Claude: ask the user to turn on the connector *steam-idle*.
