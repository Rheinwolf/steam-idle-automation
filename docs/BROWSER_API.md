# Browser extension API (v2.7.8)

How `integrations/browser-extension` talks to the program. Server: `src/steam_idle/browser_link.py`; client: `background.js`. Off by default (`browser_enabled`).

## The door

* `POST http://127.0.0.1:<browser_port>/browser/<question>`, JSON in, JSON out. Default port 8767, loopback only.
* `Authorization: Bearer <browser_key>`. The key is its own (`siab_…`), not the phone's and not the AI's. It is stored encrypted like the other keys. The connection code that the person copies is `<port>:<key>`.
* `X-Sia-Client: chrome/2.7.8` or `firefox/2.7.8`: shown in the settings, decides nothing.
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
| `price` | `{"appid": 620}` | `price`: today's price and the lowest one of a game in the store (v3.2.3) |
| `market` | `{"things": [[753, "753-Sack of Gems"]], "assets": ["753_6_100"], "inventory": true}`, at most 100 and 300 | `market`: `currency`, `things` in the order of the question, `assets` by name, `inventory` (`pieces`, `value`, `unpriced`, `asked`). Only from the caches, Steam is not asked |
| `thing` | `{"app": 753, "name": "753-Sack of Gems"}` | `thing`: the line below and `currency`, `sold`, `month`, `year`, `low`, `high`. Asks Steam without a login if the price is too old |
| `cards` | `{"appid": 620, "foil": false, "do": ""}` | `cards`: `next` and `full` (`cards`, `cost`, `nowhere`), `cards`, `pages`. `do` = `read` asks for the badge and its prices, `opened` notes that Steam's purchase page was opened |

A game of the library: `{"owned": true, "name", "state", "hours", "target_hours", "progress", "ach_unlocked", "ach_total"}` with `state` = `running`, `queued`, `done` or `excluded` and `progress` from 0 to 1. A package of the free list: `{"owned": false, "free": "waiting"}`.

A line of the market: `{"price", "net", "owned", "asked", "about"}`: the lowest offer, what the seller gets after fees, how many are in the kept inventory, when it was asked (Unix time), and whether it is only the rough value from the walk through the whole market. All amounts are in the `currency` of the answer. With `browser_market` off, `market`, `thing` and `cards` are `null`. Nothing here can buy, sell or confirm: `pages` are addresses on Steam, the button there is pressed by the person.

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
