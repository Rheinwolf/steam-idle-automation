# Browser extension API (v5.1.6)

How `integrations/browser-extension` talks to the program. Server: `src/steam_idle/browser_link.py`; client: `background.js`. Off by default (`browser_enabled`).

## The door

* `POST http://127.0.0.1:<browser_port>/browser/<question>`, JSON in, JSON out. Default port 8767, loopback only.
* `Authorization: Bearer <browser_key>`. The key is its own (`siab_…`), not the phone's and not the AI's. It is stored encrypted like the other keys. The connection code that the person copies is `<port>:<key>`.
* `X-Sia-Client: chrome/5.1.6` or `firefox/5.1.6`: shown in the settings, decides nothing.
* `Host` must be this PC (against DNS rebinding). `Origin` must be missing or a browser extension: a web page is turned away before its key is looked at, and never gets a CORS header.
* After `browser_lock_tries` wrong keys everything is locked for `browser_lock_seconds`.
* A body holds at most 16 KB.

## Questions

| Question | Body | Answer |
| --- | --- | --- |
| `hello` | – | `name`, `version`, `control`, `language` |
| `status` | – | `version`, `control`, `library`, `playtime`, `achievements`, `free`, `active` (running games) |
| `games` | `{"appids": [620, 440]}`, at most 300 | `control`, `games`: only those the program knows, by AppID |
| `action` | `{"action": "game_start", "appid": 620}` | `ok`, `message` |

A game of the library: `{"owned": true, "name", "state", "hours", "target_hours", "progress", "ach_unlocked", "ach_total"}` with `state` = `running`, `queued`, `done` or `excluded` and `progress` from 0 to 1. A package of the free list: `{"owned": false, "free": "waiting"}`.

Actions: `game_start`, `game_stop` (with `appid`), `playtime_start`, `playtime_stop`, `library_reload`. Starting what already runs is no error and changes nothing. Achievements cannot be started or unlocked here, on purpose.

## When it says no

| Status | `error` | Meaning |
| --- | --- | --- |
| 401 | `key` | wrong key |
| 403 | `origin` | a web page, or not addressed to this PC |
| 429 | `locked` | too many wrong keys |
| 400 | `bad question` | |
| 503 | `busy` | the window did not answer in time |
| 200 | `control_off` | `browser_control` is off: only looking |
| 200 | `excluded`, `unknown_game` | the game was left out by hand, or is not in the library |
| 200 | `failed` | see `message` |

## The folder with the files

The settings page writes `<folder of the main key>/browser-extension/chrome` or `…/firefox`. The browser loads the extension from there. After an update the program writes the new files at its start; the extension sees the newer number in `status` and reloads itself once.
