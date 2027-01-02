# Phone remote – API v1

The program for the PC serves a web page and a JSON API for the phone. (Up to 2.2.8 the second PC program, Flutter/Dart, served the same ones.) This file is the contract for every client: the built-in web page and the phone app for Android and iPhone (`mobile/`, since 0.6.5).

**Stability promise:** inside API version 1, fields and endpoints are only ever *added*. A client must ignore fields it does not know. Anything that would break a client raises `api` to 2 and moves to `/api/v2/`. New features are announced in `capabilities` (see `/api/v1/ping`), so a client can show a button only when the PC can do it.

## Turning it on

Settings → *Phone remote* → *Turn on*. The PC shows a QR code, an 8-character pairing code (`K7QM-3XRP`) and its addresses. Default port `8765` (allowed 1024–65535). Config keys in `config.json`: `remote_enabled` (default `false`), `remote_port`, `remote_address` (2.2.3, the address in the QR code, empty = the first one), `remote_token`, and since 0.7.7 `remote_tls` (default `true`), `remote_cert_renew` (`never` | `start` | `interval`, default `start`), `remote_cert_every` (1–999, default 30), `remote_cert_unit` (`days` | `weeks`) and `remote_pair_secret`.

## Pairing (QR code / link)

```
https://<ip>:<port>/?t=<CODE>&fp=<FINGERPRINT>&s=<SECRET>     (encrypted, default since 0.7.7)
http://<ip>:<port>/?t=<CODE>                                  (encryption turned off)
```

- `<CODE>`: 8 characters from `ABCDEFGHJKMNPQRSTUVWXYZ23456789` (no 0/O, 1/I/L). Clients may accept it with dashes, spaces or in lower case; the server normalises it (upper case, letters and digits only).
- The web page stores the code in `localStorage` and removes `?t=` from the address bar. A native app should keep it in the platform's secure storage (Keychain / Keystore) together with host and port.
- `<FINGERPRINT>`: SHA-256 of the PC's certificate (DER), base64url without padding (43 characters). The app accepts only this certificate (pinning).
- `<SECRET>`: pairing secret, 32 random bytes as base64url. It lets the phone take over a *new* certificate without scanning again (see *Certificate renewal*). Keep it secret like the code.
- *New code* on the PC invalidates every paired phone at once (it also makes a new pairing secret).
- Not in the home network, or is a VPN in the way? With *At home and on the road* the QR code on the PC pairs through the mailbox, see [Pairing from anywhere](#pairing-from-anywhere-272).
- Since 2.5.7 the code and the secret only let a phone *in*. The phone then brings a key of its own, which can be taken away from it alone, see [Phones and rights](#phones-and-rights-257).

## Transport and security

- **HTTPS** (TLS 1.2 or newer) on all IPv4 interfaces since 0.7.7. The PC makes its own certificate (ECDSA P-256, valid 10 years, CN `Steam Idle Automation`) and stores it next to `config.json` as `remote_tls_cert.pem`, `remote_tls_key.pem` and `remote_tls.json` (`created`, `fingerprint`). With `remote_tls` off it is plain HTTP as before.
- **Pinning:** no certificate authority is involved. The phone app compares the SHA-256 of the certificate it gets with the fingerprint from the QR code and refuses everything else, so nobody in between can read or change the traffic or pretend to be the PC. A browser shows a one-time warning per certificate (self-made); that is expected.
- `ping` reports `"tls": true` and the capability `tls` when the connection is encrypted.
- On the road use the **mailbox** (see [On the road](#on-the-road-the-mailbox-216)) or **Tailscale** (WireGuard, encrypted) instead of opening a port to the internet. Tailscale addresses (`100.64.0.0/10`) are labelled on the PC.
- Every `/api/v1/*` call except `ping` and `cert` needs `Authorization: Bearer <CODE>`. The comparison is constant-time.
- After **10 wrong codes** from one address, that address gets `429` for **60 seconds**.
- CORS: `/api/` answers `OPTIONS` preflights and sends `Access-Control-Allow-Origin: *`, `Access-Control-Allow-Headers: Authorization, Content-Type`, `Access-Control-Allow-Methods: GET, POST, OPTIONS`. (The code is still required; CORS only lets a client from another origin ask.)
- POST bodies: JSON, at most 4 KB; `/api/v1/action` at most 12 KB (3.5.5).

## Endpoints

| Method | Path | Auth | Answer |
| --- | --- | --- | --- |
| GET | `/` | – | the web page |
| GET | `/icon.png` · `/manifest.webmanifest` | – | icon and PWA manifest (home screen) |
| GET | `/api/v1/ping` | – | who is this PC (see below) |
| GET | `/api/v1/cert` | – | `{"fingerprint", "proof"}` of the current certificate (`404` without encryption). `?phone=<id>` (2.5.7): the proof is made with that phone's secret |
| GET | `/api/v1/pairing` | ✔ | `{"fingerprint", "secret"}` – for a phone paired by typing the address |
| GET | `/api/v1/status` | ✔ | everything the overview shows |
| GET | `/api/v1/<page>?…&known=<rev>&wait=S` (3.7.1) | ✔ | the same page, but only what changed, as soon as it changes ([live pages](#live-pages-known-and-wait-371)) |
| GET | `/api/v1/games?list=…` | ✔ | one page of a list |
| GET | `/api/v1/log?n=100` | ✔ | `{"lines": […]}`, newest first (`n` 1–1000) |
| GET | `/api/v1/log?page=1&n=25&after=N` (2.4.8) | ✔ | the log in numbered pieces, `src` and `wait` since 2.7.4 (see below) |
| GET | `/api/v1/events?since=N&wait=S` | ✔ | events after sequence number `N`; `wait` (2.3.7) holds the answer until there is news |
| GET | `/api/v1/push` (1.8.8) | ✔ | push messages through ntfy (see below) |
| GET | `/api/v1/steam_login` (2.0.3) | ✔ | the Steam sign-in handed to the phone (see below) |
| GET | `/api/v1/details` (2.0.5) | ✔ | statistics, playtime goals, schedule, playtime check, Steam events (see below) |
| GET | `/api/v1/game?appid=N` (2.0.5) | ✔ | everything about one game (`404`: not in the library) |
| GET | `/api/v1/achievements?appid=N` (2.0.5) | ✔ | names, unlock times and worldwide rates of one game's achievements |
| GET | `/api/v1/review?year=N` (2.7.7) | ✔ | the year in review, with Steam Replay (see below) |
| GET | `/api/v1/friends?view=…` (3.2.1) | ✔ | the playtime beside that of the Steam friends (see below) |
| GET | `/api/v1/friend_ach?view=…` (3.2.6) | ✔ | the achievements beside those of the Steam friends (see below) |
| GET | `/api/v1/night?with=…&kind=…&show=…&sort=…&played=…&open=1&roll=1&text=1&offset=…&limit=…` (3.6.7) | ✔ | what a group of Steam friends can play together (see below) |
| GET | `/api/v1/paid?show=…` (3.3.0) | ✔ | what was paid for the games, from the Steam purchase history (see below) |
| GET | `/api/v1/wishes?show=…` (3.3.3) | ✔ | the Steam wishlist with today's prices, lowest prices and wish prices (see below) |
| GET | `/api/v1/saves?show=…` (3.3.4) | ✔ | which games have savegame backups, from when and how large (see below) |
| GET | `/api/v1/level?goal=…` (3.3.5) | ✔ | the Steam level and the cheapest badges on the way to the next one (see below) |
| GET | `/api/v1/steamcheck?lang=…` (3.3.7) | ✔ | does Steam still answer the PC as expected, and what needs each answer (see below) |
| GET | `/api/v1/shots?show=…&q=…&offset=…&limit=…` (3.3.8) | ✔ | which game has how many screenshots and copies of them; with `game=…` those of one game (see below) |
| GET | `/api/v1/room?show=…&drive=…&q=…&offset=…&limit=…` (3.4.0) | ✔ | how full the drives are and which installed games could go (see below) |
| GET | `/api/v1/diary?show=…&period=…&q=…&offset=…&limit=…` (3.4.1) | ✔ | what was really played, without the idling (see below) |
| GET | `/api/v1/trophies?show=…&own=…&game=…&q=…&offset=…&limit=…&open=…` (3.4.3) | ✔ | the rarest unlocked achievements of the whole library (see below) |
| GET | `/api/v1/pile?show=…&q=…&offset=…&limit=…` (3.4.4) | ✔ | the pile of shame: which games still wait, and how long that takes (see below) |
| GET | `/api/v1/gone?show=…&q=…&offset=…&limit=…` (3.4.7) | ✔ | the games that can no longer be bought (see below) |
| GET | `/api/v1/addons?show=…&game=…&q=…&offset=…&limit=…` (3.4.9) | ✔ | the DLCs of the own games: missing, on sale, new, and how complete every game is (see below) |
| GET | `/api/v1/launch?show=…&q=…&offset=…&limit=…` (3.5.0) | ✔ | Steam's launch options, only to read (see below) |
| GET | `/api/v1/ladder?area=…&q=…&offset=…&limit=…` (4.0.7) | ✔ | the whole ranking of Steam Ladder (see below) |
| GET | `/api/v1/players?show=…&q=…&offset=…&limit=…` (3.5.2) | ✔ | how many people are playing the own games (see below) |
| GET | `/api/v1/cloud?show=…&q=…&offset=…&limit=…` (3.5.3) | ✔ | the games with files in the Steam Cloud (see below) |
| GET | `/api/v1/jotter?show=…&q=…&offset=…&limit=…` (3.5.5) | ✔ | the own notes about the games (see below) |
| GET | `/api/v1/shops?show=…&q=…&offset=…&limit=…&open=1` (3.5.6) | ✔ | the games from other stores (see below) |
| GET | `/api/v1/companions` (3.5.8) | ✔ | the programs that start and end with the games (see below) |
| GET | `/api/v1/downloads?q=…&offset=…&limit=…` (3.4.6) | ✔ | what Steam loads, what waits and why, and what it has loaded (see below) |
| GET · POST | `/api/v1/buy` (3.2.7) | ✔ | missing trading cards, their prices and the addresses of Steam's pages for buying them (see below) |
| GET · POST | `/api/v1/pings` (2.3.3) | ✔ | history of the pings, and measuring from the PC to the phone (see below) |
| GET · POST | `/api/v1/news` (3.2.4) | ✔ | news and patch notes of the PC's games, one post, read marks and stars (see below) |
| GET · POST | `/api/v1/net` (2.8.5) | ✔ | history of the PC's internet outages, IP addresses of the PC and of the phone (see below) |
| GET · POST | `/api/v1/phones` (2.5.7) | ✔ | the paired phones, bringing a key of one's own, managing (see below) |
| GET · POST | `/api/v1/settings` (2.9.8) | ✔ | read, search and change the settings of the program (see below) |
| GET · POST | `/api/v1/chat/…` (2.5.8) | ✔ | the messenger: sealed letters between the PC and the phones (see below) |
| GET | `/api/v1/voice?q=…` (3.1.1) | ✔ | what a spoken command means, without running it (see below) |
| POST | `/api/v1/action` | ✔ | run a command |

Errors: `{"error": "…"}` with `400`, `401` (wrong code, or `"signed_out": true`), `403` (this phone's rights are not enough), `404`, `413`, `429`, `500`.

### `GET /api/v1/log?page=1`

Announced as `log_page` in `capabilities` (2.4.8). Every line has a number that only grows, so a client can load the log piece by piece, show a true percentage and later ask only for what is new.

```json
{"lines": ["02:53:50  Moto Racer 4: Running for 2:50:09", "…"], "from": 787, "to": 812, "start": 0, "end": 812, "run": "9f3ab2c1"}
```

`lines` (newest first) are the numbers `from` up to but not including `to`; `start` … `end` is what the PC still has. With `after=N` the piece begins at number `N`, without it the newest `n` lines come. Begin with `n=1` to learn `end`, then go up from `end - wanted` with `after=<to of the last piece>`. When `run` changes, the PC program was started again and the numbers began anew: load again. After a start the last lines of the run before are there too, read from the log file. An older PC ignores `page` and answers without `run`.

**Live, and the whole file (2.7.4, capability `log_live`):**

- `src=file` reads the log file of the PC (`steam_idle.log`, split parts included) instead of the lines in the program window, cleaned of secrets like everything that leaves the PC. The answer then also holds `"src": "file"`, `size` (bytes) and `level` (`important` or `all`). When the PC writes no log file, it answers with `"src": "app"` and the lines of its window. Each source has a `run` and numbers of its own.
- `n` may be up to 5000. A piece can hold fewer lines than asked for, because an answer has to fit into a letter: always go on from `to`.
- When an answer stays away while you load, ask again from the same `to`, with a smaller `n` and growing pauses. Nothing is lost by that: the numbers stay the same as long as `run` does.
- `wait=S` (at most 12 seconds) together with `after=<end>`: the PC answers as soon as the next line is written, or after `S` seconds with an empty list. This also works through the mailbox. If an empty answer comes back at once, the PC did not wait (an older one, or 16 requests are waiting already): then ask every few seconds instead. Through the mailbox leave some time between two questions, because a free Cloudflare account has a daily limit.

### Live pages: `known` and `wait` (3.7.1)

Announced as `live` in `capabilities`. A client that shows a page does not have to ask every few seconds: it says what it has, the PC waits until its answer is a different one, and then sends only the fields that changed.

`known=<rev>` and `wait=<seconds>` can be added to `status`, `details`, `games`, `game`, `friends`, `friend_ach`, `night`, `paid`, `wishes`, `level`, `shots`, `room`, `diary`, `trophies`, `gone`, `players`, `jotter`, `companions`, `shops`, `addons`, `launch`, `cloud`, `mods`, `pile`, `downloads`, `steamcheck`, `saves`, `news`, `buy`, `net` and `phones` (always `GET`), beside whatever the page takes anyway. The answer is wrapped:

```json
{"rev": "active~1f0c9a2b.free~77ab01d3.playtime~c04d11e8", "live": 1.0,
 "part": {"time": 1766000003, "playtime": {"running": true, "active": 31}}, "drop": ["sale"], "all": false}
```

- Begin with `known=0`. The PC answers at once with everything (`"all": true`).
- After that send the last `rev` back as `known`, unchanged and URL-encoded. Its form is nobody's business: it may change with any version.
- Put `part` over what you have, field by field at the top of the answer, and remove the fields named in `drop`. A field always comes whole. With `"all": true` throw away what you have first.
- `wait` is the longest wait in seconds, at most 50. If nothing has changed by then, the answer has the old `rev` and only the clocks (`time`, `now`). Clocks travel with every answer but are never news themselves, so let seconds and countdowns run on by yourself.
- `wait=0` answers at once. That is right for the first question after opening a page, also with a `rev` from before.
- `live` is the pace in seconds: the PC does not answer a waiting question sooner than that. It is 1 on the direct way. On the road it grows when a day gets busy (see below), and the client should not ask faster either.
- Use a read timeout longer than `wait`. The phone apps wait 15 seconds on the direct way and 45 on the road.
- A new waiting question of the same phone for the same page ends the older one. If a phone loses a right or is signed off while it waits, the PC notices that too.
- At most 40 questions wait at the same time. One more is answered the old way, without `rev`. An older PC does the same. So: **no `rev` in the answer = a normal answer; ask again after a pause, as before 3.7.1.**
- Questions that start something or fetch something once (`open`, `again`, `roll`, `text`, `id`) are answered at once and in full.

`tests/fixtures/shared/live_vectors.json` holds the shared test cases of the PC and both apps.

### `GET /api/v1/ping`

```json
{"app": "python", "version": "0.7.7", "api": 1, "name": "GAMING-PC", "tls": true,
 "capabilities": ["status", "games", "log", "events", "tls", "action:playtime_start", "…"]}
```

`app` is `python` (`flutter`: the second PC program, up to 2.2.8). Use it to recognise a PC before pairing and to check `api`.

### `GET /api/v1/status`

```json
{
  "api": 1, "app": "Desktop app (Windows 11)", "os": "Windows 11", "version": "2.4.1", "host": "GAMING-PC", "time": 1766000000,
  "library": {"total": 1532, "loading": false, "source": "Steam Web API"},
  "playtime": {"running": true, "standby": false, "paused": "", "slots": 32, "active": 32, "open": 410,
               "done": 1100, "total": 1510, "progress": 0.73, "eta": "3 d 4 h", "eta_sub": "…",
               "eta_all": "~38 d 6 h", "eta_all_sub": "…", "coming": 18200, "progress_all": 0.06},
  "achievements": {"running": false, "standby": false, "paused": "", "slots": 4, "active": 0, "open_games": 12,
                   "unlocked": 3400, "total": 5100, "eta": "–", "eta_sub": ""},
  "free": {"running": false, "available": true, "waiting": 0, "claimed": 120, "skipped": 3,
           "total": 123, "claimed_session": 0, "pause_reason": "", "pause_until": null,
           "login": "ok", "login_ends": 0},
  "active": [{"appid": 440, "name": "Team Fortress 2", "mode": "playtime", "state": "running",
              "hours": 25.4, "target_hours": 26.0, "progress": 0.97,
              "ach_unlocked": 0, "ach_total": -1, "ach_tab": "open"}]
}
```

`app` is a name to show, `os` the operating system of the PC (both since 2.4.1; before, `app` was `python` as in the
ping and `os` was missing). To recognise the program use the ping, it does not tell the system because it needs no code.

`eta`, `eta_sub`, `eta_all` and `eta_all_sub` are already translated into the PC's language; everything else is language-neutral.

`eta_all`, `eta_all_sub`, `coming`, `progress_all` (3.7.2): the same with everything Free Packages still brings. `eta` counts only the games of now. `coming` = packages still to come; the estimate takes each for one
game. Without anything to come (Free Packages is off or done) the texts are `""` and the numbers 0; in older versions they are missing.

`paused` (since 1.9.2; missing in older versions) says why a running mode waits: `own_play` (you are playing on the PC),
`other_device`, `schedule`, `steam` (Steam is closed, server mode only), `cards` (3.0.4: one game collects its trading cards alone), `downloads` (3.4.6: it makes way for Steam's downloads) or `""` when it does not wait.

`net` (since 2.5.1; missing in older versions) tells about the PC's internet:

```jsonc
"net": {
  "state": "online",        // off (not watched), online, offline, checking (back, still comparing with Steam)
  "seconds": 0,             // how long it has been offline, 0 while it is not
  "checked": 1766000000, "check_minutes": 1,
  "board": true,            // show a finished report over the app, once per "id"
  "report": {               // null: no outage in the last 7 days, or it is not over yet
    "id": 1766000000, "start": 1766000000, "end": 1766000821, "seconds": 821,
    "state": "done",        // checking, done
    "verdict": "good",      // good, partly (something did not arrive), unsure (Steam gave no answer), "" while checking
    "title": "net_good", "sub": "net_good_sub",
    "lines": [["ok", "net_li_games", 32], ["ok", "net_li_time_ok", 0]]
  }
}
```

A client only translates: `title`, `sub` and the second value of each line are names of texts (`mobile/shared/strings/<language>.tsv`), the
third value fills the text's `%s`. The first value is the mark: `ok`, `waiting`, `missing`, `unsure` or `info`. The report has more numbers
(`games`, `minutes`, `missing_minutes`, `ach`, …) for clients that word it themselves.

`report` is also `null` as soon as somebody marked it as read, on the PC or on a phone (`POST /api/v1/net`, 2.8.5).

`me` (since 2.5.7; missing in older versions) tells the phone who it is and what it may do. Hide what is not allowed, but
do not rely on it: the PC checks every request itself. With the shared code `id` is `""`. `login` and `log`: may this phone
sign in to Steam and see the log. When `road` changes, the phone asks `GET /api/v1/relay` again: its key to the mailbox is a new one.

```json
"me": {"id": "k3v9x0q2m7ab", "name": "Tobi's Pixel", "role": "control", "login": true, "log": true, "road": "6f1c0a52be93", "friends": true, "friend_ach": true, "night": true, "paid": true, "wishes": true, "saves": true, "level": true, "steam_check": true, "shots": true, "shot_pics": false, "room": true, "diary": true, "trophies": true, "pile": true, "gone": true, "addons": true, "launch": true, "players": true, "cloud": true, "jotter": true, "shops": true, "companions": true, "mods": true, "downloads": true}
```

**`sale`** (3.2.5, offered when `capabilities` contains `sale`) is `null` unless the PC is listing items on the Steam market right now:

```jsonc
{"kind": "sell", "done": 41, "total": 340,             // kind: sell, or reprice = own listings get a new price
 "held": false, "why": "pause", "next": 7,             // why: pause, rest (longer break), full (too many unconfirmed), held, "" = one goes out right now; next: seconds
 "left": 2990, "pause": 10.0, "sent": 41,              // seconds until everything is listed; seconds between two items
 "open": null, "limit": 0}                            // listings waiting for the owner's confirmation, null = not counted; from limit on the PC waits (0 = off)
```

A phone can slow a sale down, pause or stop it. There is no action that starts one, and none that confirms anything: that happens only in the Steam app.

### `GET /api/v1/games`

Query: `list` = `playtime` | `achievements` | `free`, `filter`, `q` (name or app ID), `offset` (default 0), `limit` (default 50, max 200).

| list | filter values |
| --- | --- |
| playtime | `all`, `running`, `open` (running + queued), `done` |
| achievements | `all`, or an achievements tab: `open`, `done`, `checked`, `skipped` |
| free | `all`, `waiting` (waiting + claiming), `claimed`, `cooldown`, `skipped` |

Answer: `{"total": 410, "offset": 0, "items": [ … ]}`. Playtime and achievements items look like the `active` entries above; `state` is `running`, `queued`, `done` or `excluded`. Free items: `{"appid", "subid", "name", "state", "detail", "achievements"}` with `state` `waiting`, `claiming`, `cooldown`, `claimed` or `skipped`.

**Hidden games** (3.2.2, offered when `capabilities` contains `action:game_hide`): games hidden for phones are missing in every list, in `active` and among the top games of `details`; the sums count them unless the person wants it otherwise. `status` has `"hidden": 3` (how many), `game` has `"hidden": true`, and
`list=hidden` returns `{"appid", "name", "hours"}` for each of them, also for games that left the library (`filter` is ignored, `q` works).

### `GET /api/v1/friends` (3.2.1)

Announced as `friends` in `capabilities`. Names of other people, so only for a paired phone on an encrypted line, and only when the PC allows it to this phone
(`remote_friends` = `all`, `control`, `admin` or `off`): show the page only while `me.friends` in the status is `true`; otherwise the answer is `403`. Keep nothing of
it on the phone.

| query | values |
| --- | --- |
| `view` | `friends` (the ranking), `games` (each of my games beside the friend who played it most), `together` (one friend, with `with`) |
| `by` | `total` or `recent` (the last two weeks) |
| `played` | `1`: only games both have played |
| `with` | `together`: ID of the friend |
| `show` | `together`: `all`, `ahead` (I have more hours) or `behind` (the friend has) |
| `q`, `offset`, `limit` | search by name, paging (default 50, max 200) |
| `open` | `1` on the first question of a page: the PC reads again what is too old, if it is set to do so |

What is left out is as set on the PC; asking changes nothing there.

```jsonc
{
  "view": "friends", "by": "total", "played": false, "now": 1798459657,
  "reading": {"running": false, "done": 6, "total": 6, "error": "", "at": 1798459657, "open": 3, "closed": 2},
  "counted": 4, "me": {/* a row */}, "above": {/* a row or null */}, "below": {/* a row or null */},
  "total": 6, "offset": 0,
  "items": [{"id": "7656119…", "name": "Captain Toast", "me": false, "state": "ok", "at": 1798459657, "place": 1,
             "minutes": 298080, "recent": 4455, "games": 12, "shared": 12, "ahead": 104580}]
}
```

- `reading`: `at` is when the PC read the own hours (0 = never), `open` friends show their hours, `closed` do not. `error` is empty, `key` (no Steam Web API key),
  `closed` (the own friend list is private), `limit`, `offline` or `unknown`. Ask every few seconds while `running` is `true`.
- `state` of a person: `new` (not read yet), `ok`, `private`, `no_hours` (Steam hides the hours) or `error`. Without `ok` the hours are unknown and `place` is 0.
- `ahead` is what this person has more than me, in minutes, by the chosen measure; negative = I have more. My own row has an empty `name`.
- `games`: `{"appid", "name", "mine", "place", "owners", "best", "best_minutes"}`; `place` among the `owners` is 0 while I have not played the game.
- `together`: `friend` is `{"id", "name", "state", "at"}`, or `null` when the PC does not know this ID; `common`, `more` and `less` count the games both own, those I have
  more hours in and those the friend has. Items: `{"appid", "name", "mine", "theirs"}`.

### `GET /api/v1/friend_ach` (3.2.6)

Announced as `friend_ach` in `capabilities`. The same rules as for `/api/v1/friends`: only over an encrypted line, only while `me.friend_ach` in the status is `true`
(`remote_friend_achievements` = `same` as `remote_friends`, `all`, `control`, `admin` or `off`), otherwise `403`, and nothing of it stays on the phone.

| query | values |
| --- | --- |
| `view` | `friends` (the ranking), `games` (each game beside the friend with the most), `together` (one friend, with `with`), `game` (every achievement of one game) |
| `by` | `friends`: `unlocked`, `perfect` (games at 100 %) or `average` (average completion of the games that were started) |
| `played` | `1`: only games both have started |
| `with` | ID of the friend; `game` without it takes the friend with the most |
| `show` | `together`: `all`, `ahead` (I have more) or `behind` (the friend has) |
| `appid`, `has`, `lang` | `game`: which one; `all`, `theirs`, `mine`, `both` or `nobody`; language of the texts |
| `again` | `game`: `1` asks Steam once more |
| `q`, `offset`, `limit`, `open` | as for `/api/v1/friends` |

- Every answer has `view`, `by`, `played`, `now`, `reading`, `total`, `offset` and `items`; `reading` is the one of `/api/v1/friends`, here for the achievements.
- `friends`: `counted`, `me`, `above` and `below`; a row is `{"id", "name", "me", "state", "place", "unlocked", "perfect", "average", "started", "shared", "ahead"}`. `ahead` is in
  what `by` counts and may have decimals. `state` is `new`, `ok`, `private` or `error`.
- `games`: `{"appid", "name", "total_ach", "mine", "place", "owners", "best", "best_count", "best_id"}`.
- `together`: `friend`, `common`, `more` and `less` as for the hours. Items: `{"appid", "name", "total_ach", "mine", "theirs"}`.
- `game`: `loading` is `true` while the PC asks Steam, so ask again after a second. `error` is empty, `key`, `limit`, `offline` or `unknown`. `friends` are those who own the
  game, `{"id", "name", "unlocked"}`, `friend` the chosen one or `null`. `all`, `mine`, `theirs` and `both` are counts; `mine_closed` and `theirs_closed` mean that Steam does not
  show them. Items: `{"name", "text", "secret", "percent", "mine", "theirs"}`; the last two are the time of unlocking, 0 = unlocked without a date, -1 = not unlocked. With
  `secret` the text of a hidden achievement stayed on the PC.

### `GET /api/v1/night` (3.6.7)

Announced as `night` in `capabilities`. The same rules as for `/api/v1/friends`: only over an encrypted line, only while `me.night` in the status is `true` (`remote_night` = `same` as `remote_friends`, `all`,
`control`, `admin` or `off`), otherwise `403`; the actions follow the same rule, and nothing of it stays on the phone. Hidden games are not in it.

`with`: SteamIDs with commas in between, `none` = nobody; without it the group that was ticked last on the PC. `kind` = `any`, `online`, `coop`, `versus`, `couch`, `lan`. `show` = `any`, `all`, `share`, `buy`.
`sort` = `played`, `fresh`, `liked`, `name`, `price`. `played` = `any`, `new`, `known`. What is missing comes from the options of the PC, which the phone does not change. `open=1`: the group has just changed, the PC
may read what it lacks. `roll=1`: draw one game. `text=1`: the list as text for a chat, in the language of the PC.

```jsonc
{"kind": "any", "show": "any", "sort": "played", "played": "any", "now": 1798700160, "most": 20,   // most: friends at once
 "groups": [{"name": "Friday", "ids": ["7656119…", "7656119…"]}],
 "people": [{"id": "7656119…", "name": "Mia", "state": "ok", "chosen": true}],   // all friends; state: ok, no_hours (games, but no hours), private, error or new (never read)
 "me": "ok", "left": 0,                                // left: games beyond the limit, about which the store is not asked
 "counts": {"all": 14, "share": 9, "buy": 3},          // before `show`
 "reading": {"running": false, "step": "people", "done": 0, "total": 0, "error": ""},   // step: people, store or prices; error "key" = no Steam key on the PC
 "drawn": null, "total": 26, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "state": "buy", "owners": 2, "missing": ["Mia"], "free": false, "minutes": 4210, "mine": 1200, "best": "Jo", "best_minutes": 2600, "never": 1,
            "reviews": 98, "price": "9,75€", "cut": 0, "kinds": ["online", "coop"]}]}
```

`state`: `all` = everybody has it, `share` = one copy is enough (Remote Play Together), `buy` = somebody lacks it. An empty name in `missing` is the owner of the PC. `minutes`: of the whole group together. `never`: how
many of them never played it. Whoever hides their games on Steam is `private` and counts nowhere.

### `GET /api/v1/paid` (3.3.0)

Announced as `paid` in `capabilities`. Only over an encrypted line and only while `me.paid` in the status is `true` (`remote_paid` = `all`, `control`, `admin` or `off`;
`admin` unless the person chose otherwise), else `403`. The phone keeps nothing of it. The PC reads the purchase history of the person's own Steam account; numbers of
transactions and ways of payment never leave the PC.

| query | values |
| --- | --- |
| `show` | `all`, `refund` (Steam still takes it back, the nearest deadline first) or `unknown` (no game found for the name) |
| `q` | part of the name |
| `offset`, `limit` | as for `/api/v1/friends` |

```jsonc
{"at": 1798700000,           // when Steam's page was read, 0 = never
 "running": false,           // it is being read right now
 "error": "",                // login (web login missing or expired), page (Steam's page looks different), net, other (the login belongs to another account)
 "now": 1798700100, "show": "all", "currency": "EUR",
 "spent": 123456, "refunded": 1999,       // cents
 "years": [{"year": 2026, "cents": 45600}],
 "games": 212, "unknown": 3, "refundable": 1,
 "per_hour": 0.42,           // over all games with a known price that were played, -1 = unknown
 "total": 240, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "of": "", "at": 1798600000, "kind": "buy", "cents": 199, "currency": "EUR",
            "guess": false, "back": false, "extra": false, "known": true, "hours": 1.2, "per_hour": 1.66, "until": 1799800000}]}
```

`kind` is `buy`, `gift` (for somebody else) or `ingame`. `of` is the name of the game when the item is called differently, `appid` 0 means none. `guess`: the share of a
cart, because Steam shows only its sum. `back`: refunded. `extra`: DLC or soundtrack. `known`: `false` while nobody knows which game it is. `until`: last moment for a
refund, 0 = no longer possible. `paid_look` reads the page again; watch `running`.

### `GET /api/v1/downloads` (3.4.6)

Announced as `downloads` in `capabilities`. Only over an encrypted line and only while `me.downloads` in the status is `true` (`remote_downloads` = `all`, `control`, `admin` or `off`; `all` unless the person
chose otherwise), else `403`; the two actions follow the same rule. `q` searches the names of the finished ones. Hidden games are not in it, and no folder is. Sizes are in bytes, speeds in bytes a second.
While `on` is `true` and `loaded` is `false` without an `error`, ask again soon.

```jsonc
{"on": true, "loaded": true, "error": "",            // "nosteam" = no Steam found, "failed" = its files could not be read
 "now": 1798700160, "looked": 1798700155,
 "unit": "bytes",                                    // or "bits": how the person wants to read a speed
 "way": false, "until": 0,                           // idling makes way, until then at the latest
 "allow": null, "hours": [2, 6], "limit": 0,         // Steam's own settings: may it load while a game runs (null = not said, then usually not), updates only between these hours, the most a second
 "open": [{"appid": 1245620, "name": "ELDEN RING", "state": "held", "need": 6200000000, "have": 2700000000, "share": 43, "install": false, "planned": 0}],
 "sums": {"games": 1, "need": 6200000000, "have": 2700000000, "speed": 0, "seconds": -1},
 "all": {"games": 214, "size": 3900000000000, "name": "Baldur's Gate 3", "big": 122000000000},   // everything finished, and the biggest of them
 "total": 214, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "at": 1798600000, "size": 12000000000, "install": true, "secs": 136, "speed": 88000000}]}
```

`state` = `running`, `unpacking` (being installed), `held` (Steam waits because something is running), `waiting` or `paused` (by the person, in Steam); read an unknown one as `waiting`. `share` and
`seconds` -1 = nobody knows yet. `planned`: Steam wants to load it then. `secs` and `speed` 0 = nobody watched it. While idling makes way, `playtime.paused` and `achievements.paused` in the status say
`downloads`.

### `GET /api/v1/mods` (3.5.9)

Announced as `mods` in `capabilities`. Only over an encrypted line and only while `me.mods` in the status is `true` (`remote_mods` = `all`, `control`, `admin` or `off`), else `403`; the actions follow the same rule and
need the role `control`. `show` = `all`, `gone` (vanished from the Workshop), `waits` (update not on the PC yet), `fresh` (recently updated), `since` (changed since the game was played last), `open` (without an up-to-date copy)
or `left` (only in the copies). `q` searches the names of mods and games. `open=1`: the page has just been opened, the PC asks Steam if its list is old. Mods of hidden games are not in it, and folders are never named.

```jsonc
{"at": 1798700100, "now": 1798700160,                // when Steam was asked, 0 = never; the clock of the PC
 "running": true, "copying": true, "done": 3, "todo": 9, "mod": "HD Loading Bar",      // copying = false: Steam is being asked
 "error": "", "show": "all", "auto": false,          // error: net, limit, page, doubt (all mods gone at once, not believed), nosteam, inside, full or failed; auto: new ones are copied by themselves
 "mods": 80, "games": 4, "size": "12.4 GB", "gone": 2, "copied": 70,                   // on this PC; vanished; with an up-to-date copy
 "last": {"at": 1798690000, "mods": 5, "size": "300 MB", "problems": 0},               // the last copying
 "counts": {"all": 82, "gone": 2, "waits": 3, "fresh": 4, "since": 5, "open": 10, "left": 1},
 "total": 82, "offset": 0,
 "items": [{"item": "123456789", "appid": 620, "name": "HD Loading Bar", "game": "Portal 2",
            "state": "waits", "sure": true,          // gone, waits, fresh, ok, left or unknown; sure = false: only one look says so
            "changed": 1798600000, "gone_at": 0, "size": "5 MB", "here": true,         // here = the files are on the PC
            "copy": "old", "copied": 1798500000, "since": true}]}                      // copy: none, old or good
```

### `GET /api/v1/companions` (3.5.8)

Announced as `companions` in `capabilities`. Only over an encrypted line and only while `me.companions` in the status is `true` (`remote_companions` = `all`, `control`, `admin` or `off`), else `403`; the action follows the same
rule and needs the role `control`. A phone can switch a program on or off, nothing else: there is no action that adds, changes or starts one, and files, folders and start options are never named. Hidden games are not in it.

```jsonc
{"loaded": true, "now": 1798700160,                  // false = the PC is still reading its list; the clock of the PC
 "auto": true, "watch": true,                        // auto: programs start by themselves; watch = false: this system does not say which game is running
 "items": [{"id": "3f9a1c", "name": "OBS", "on": true,
            "state": "running", "trouble": "",       // running, waiting, ready, off or failed; why it did not start: a word as in `what` below
            "scope": "only", "games": ["Portal 2"], "more": 0,      // all, but (all except these) or only; at most 5 names, `more` = how many are left out
            "when": "start", "wait": 5, "end": "close"}],           // start = with the game, stop = after it; seconds; leave, close or force
 "past": [{"at": 1798700100, "name": "OBS", "game": "Portal 2", "what": "started"}]}     // newest first, at most 40; game "" = started by hand
```

`what`: `started`, `there` (was running already), `closed`, `forced`, `stays` (did not want to close), `missing`, `denied`, `admin` (wants administrator rights), `args` (a quotation mark is never closed) or `broken`.

### `GET /api/v1/shops` (3.5.6)

Announced as `shops` in `capabilities`. Only over an encrypted line and only while `me.shops` in the status is `true` (`remote_shops` = `all`, `control`, `admin` or `off`), else `403`; the actions follow the same rule and
need the role `control`. `show` = `all`, `steam` (also in the Steam library), `wish` (on the Steam wishlist), `only` (not in the Steam library), `twice` (in several other stores) or `here` (installed). `q` searches the names.
`open=1`: the page has just been opened, the PC reads the files if its list is old. Hidden games are not in it, and folders are never named.

```jsonc
{"at": 1798700100, "now": 1798700160,                // when the files were read, 0 = never; the clock of the PC
 "running": false, "error": "", "show": "all",       // error: "failed" = the old list stays
 "launchers": [{"name": "GOG Galaxy", "state": "ok", "games": 41}],     // ok, missing (not on this PC) or broken (games from last time)
 "counts": {"all": 96, "steam": 12, "wish": 3, "only": 81, "twice": 5, "here": 7},
 "total": 96, "offset": 0,
 "items": [{"name": "Portal 2", "shops": ["GOG", "Epic Games"], "here": true, "minutes": 200, "appid": 620, "wish": 0, "sure": true}]}
```

`appid`: the game of the same name in the Steam library, `wish`: … on the Steam wishlist; both are app ids, `0` = none. `sure` = `false`: only the edition differs, so it is probably the same game. `minutes`: hours in the other
stores, as far as the launchers know them.

### `GET /api/v1/jotter` (3.5.5)

Announced as `jotter` in `capabilities`. Only over an encrypted line and only while `me.jotter` in the status is `true` (`remote_jotter` = `all`, `control`, `admin` or `off`), else `403`; the action follows the same
rule and needs the role `control`. `show` = `noted`, `pinned`, `rated`, `open` (finished, but not rated) or `all` (every game of the library). `q` searches names and notes. Hidden games are not in it.

```jsonc
{"loaded": true,                                     // false: the PC has not read its file yet, ask again soon
 "show": "noted", "scale": "stars",                  // stars, ten or hundred: only how a rating is shown
 "average": 72, "max": 2000,                         // of all ratings, 0 = none; characters a note may have
 "counts": {"noted": 12, "pinned": 2, "rated": 31, "open": 4, "all": 412},
 "total": 12, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "text": "Stopped at the bridge.", "rating": 80, "pin": true, "at": 1798700100, "minutes": 200, "here": true, "state": "stalled", "hand": false}]}
```

`rating`: always 1 to 100, `0` = none, whatever the scale. `at`: when the note was changed last. `here`: the game is in the library. `state` and `hand`: as in `/api/v1/pile`, `""` = the pile of shame does not know the
game. Long notes make an answer end early: ask on from `offset` + the number of items until `total`.

`jot_set`: `rating` 0 to 100, `state` as in `pile_mark`. Send the `at` you have read as `seen`: if the note was changed since, nothing is written and the answer is an error with the reason in the language of the PC. Read
again then. A phone keeps no note.

### `GET /api/v1/cloud` (3.5.3)

Announced as `cloud` in `capabilities`. Only over an encrypted line and only while `me.cloud` in the status is `true` (`remote_cloud` = `all`, `control`, `admin` or `off`), else `403`; the actions follow the same
rule. `show` = `all`, `open` (no copy that is up to date), `absent` (not installed on the PC) or `gone` (only in the copies any more, not part of `all`). `q` searches the names. Hidden games are not in it. `open=1`: the page has just
been opened. Nothing in the cloud is ever changed, and no file name, content or folder of the PC is sent.

```jsonc
{"at": 1798700100, "now": 1798700160,                // at: the last look, 0 = never
 "running": true, "copying": true, "done": 3, "todo": 9, "game": "Portal 2",   // games copied so far, and the one it is at
 "error": "",                                        // login, other (login of another account), net, limit, page (an answer nobody understands), full (the drive), inside or failed
 "show": "all", "auto": false,                       // auto: the PC copies by itself
 "games": 80, "files": 2011, "size": "1.1 GB", "copied": 2,      // copied: games whose copy is up to date
 "last": {"at": 1798613700, "files": 12, "size": "8.0 MB", "problems": 0},
 "counts": {"all": 80, "open": 78, "absent": 60, "gone": 1},
 "total": 80, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "files": 14, "size": "3.2 MB", "copied": 1798613700, "fresh": true, "gone": false, "installed": false}]}
```

`copied`: when this game was copied last, `0` = never. `fresh`: nothing has changed in the cloud since.

### `GET /api/v1/ladder` (4.0.7)

Announced as `ladder` in `capabilities`. Everybody Steam Ladder named in its last answer, best first; asking anew is the action `ladder_load`. `area` = `country`, `region` or `world` (one without names: the area
chosen on the PC, else the first one with names). `q` searches the names, `limit` is at most 200. The page must link to <https://steamladder.com/>.

```jsonc
{"at": 1798700100, "area": "world", "areas": ["country", "world"],   // at: when Steam Ladder said this, 0 = nothing known; areas: those with names
 "names": 1000, "missing": 49620.0,                  // all names of this area; hours to the last one, 0 = the own account is among them
 "total": 1000, "offset": 0,                         // what the search leaves
 "items": [{"place": 1, "id": "76561190000000000", "name": "Nordlicht 1", "hours": 180000.0, "gap": 170000.0, "speed": 25.0, "me": false}]}
```

`gap`: to the own hours, above 0 = ahead, `null` = the profile is private and Steam Ladder knows no own hours. `speed`: hours a day, `null` = not known yet.

### `GET /api/v1/players` (3.5.2)

Announced as `players` in `capabilities`. Only over an encrypted line and only while `me.players` in the status is `true` (`remote_players` = `all`, `control`, `admin` or `off`), else `403`; the actions follow the
same rule. `show` = `all`, a state (`crowd`, `alive`, `tiny`, `alone`, `empty`, `unknown`), a mood (`wake`, `fall`) or `news` (the messages so far). `q` searches the names. Hidden games are not in it. `open=1`: the
page has just been opened.

```jsonc
{"at": 1798700100, "now": 1798700160,                // at: the last look, 0 = never
 "running": false, "done": 0, "todo": 0, "error": "",  // net, limit (Steam wants a break) or changed (an answer nobody understands)
 "show": "all", "players": 1204331, "waiting": 1,    // all people in these games; games whose second look is still to come
 "counts": {"all": 412, "crowd": 31, "alive": 260, "tiny": 84, "alone": 2, "empty": 20, "unknown": 15, "wake": 1, "fall": 0, "news": 3},
 "total": 412, "offset": 0,
 "items": [{"appid": 440, "name": "Team Fortress 2", "state": "crowd", "mood": "", "n": 61234, "usual": 58000, "peak": 71002, "peak_at": 1798610000, "at": 1798700100, "minutes": 1240}]}
```

`n`: people playing now, `-1` = Steam does not count this game, which is not the same as `0` = nobody. `usual`: `-1` = the PC has noted fewer than three days. `alone`: nobody but the PC that is idling. `peak`: the
highest number this PC has seen, not the highest ever. With `show=news`, `state` is `wake` or `fall`, `n` and `usual` are those of that moment `at`, and there is no `mood`, `peak` or `minutes`.

### `GET /api/v1/launch` (3.5.0)

Announced as `launch` in `capabilities`. Only over an encrypted line and only while `me.launch` in the status is `true` (`remote_launch` = `control`, `all`, `admin` or `off`; `control` unless the person chose
otherwise), else `403`; the action follows the same rule. A launch option can start any program, so no phone can change one, whatever its role. `show` = `set` (every game that has some or will get some, unless given),
`planned` (a change waits until Steam is closed) or `odd` (looks like a slip). `q` searches the names. Hidden games are not in it. `open=1`: the page has just been opened, so the PC may read the file again.

```jsonc
{"at": 1798700100, "now": 1798700160,                // at: when Steam's file was last read, 0 = never
 "running": false, "error": "",                      // nosteam, noaccount, nofile, changed, write or running (Steam is still open)
 "auto": true,                                       // a waiting change is written by itself as soon as Steam is closed
 "games": 412, "using": 23,                          // games in the library, and how many of them have launch options
 "show": "set", "counts": {"set": 24, "planned": 1, "odd": 2},
 "total": 24, "offset": 0,
 "items": [{"appid": 440, "name": "Team Fortress 2", "text": "+connect 192.0.2.7 +password ••••", "planned": null, "minutes": 1240, "hints": []}]}
```

`planned`: what the launch options will be, `""` = they will be removed, `null` = nothing waits. `hints`: `quote` (a quotation mark is open), `twice` (a word stands there twice), `command` (`%command%` is missing),
`linux` (only works on Linux). Passwords, keys and the like are blacked out as `••••` in `text` and `planned` before they leave the PC.

### `GET /api/v1/addons` (3.4.9)

Announced as `addons` in `capabilities`. Only over an encrypted line and only while `me.addons` in the status is `true` (`remote_addons` = `all`, `control`, `admin` or `off`; `all` unless the person chose
otherwise), else `403`; the two actions follow the same rule. `show` = `all` (unless given: every missing DLC), `sale`, `free`, `news` (new for a game, or announced before and out now, newest first) or `games`.
`game` = an AppID: only the DLCs of this game (not with `games`). `q` searches the names of the DLCs and of their games. Hidden games are not in it. `open=1`: the page has just been opened, so the PC may look at
Steam if its answers are old.

```jsonc
{"at": 1798700100, "now": 1798700160,                // at: when Steam was last asked about everything, 0 = never
 "running": false, "done": 0, "todo": 0, "error": "", // nogames, net, limit or changed
 "show": "all", "asked": 412,                        // games Steam has named the DLCs of
 "known": true,                                      // false: the PC does not know what is on the account, so the list also names DLCs that are
 "left": 57, "cost": "412,30 €", "full": "790,10 €", // games with a missing one; all of them together today and without the discounts ("" = no difference)
 "counts": {"all": 163, "sale": 41, "free": 6, "news": 3, "games": 88},
 "total": 163, "offset": 0,
 "items": [{"appid": 304212, "name": "Euro Truck Simulator 2: Scandinavia", "title": "Scandinavia", "game": "Euro Truck Simulator 2", "state": "paid", "price": "4,49 €", "full": "17,99 €", "cut": 75,
            "ends": 1799000000, "released": 1430956800, "at": 0}]}
```

Prices are finished texts in the currency of the shop; `price` "" = free of charge, or without a price because of its `state`: `paid`, `free`, `soon` (announced) or `off` (cannot be bought). `full`, `cut` and `ends`
only during a sale, `ends` 0 = Steam does not say. `at`: when it was noticed, only in `news`. With `show=games` the items are
`{"appid": 227300, "name": "Euro Truck Simulator 2", "have": 3, "all": 9, "left": 6, "percent": 33, "price": "31,40 €", "full": "70,20 €"}`: `price` is what the missing ones cost together, `percent` is rounded down.

### `GET /api/v1/gone` (3.4.7)

Announced as `gone` in `capabilities`. Only over an encrypted line and only while `me.gone` in the status is `true` (`remote_gone` = `all`, `control`, `admin` or `off`; `all` unless the person chose
otherwise), else `403`; the two actions follow the same rule. `show` = `all` (unless given), `unsold` (the store page is there, but nothing to buy), `page` (no store page any more), `region` (still sold in another
country) or `news` (noticed lately, newest first). `q` searches the names. Hidden games are not in it. `open=1`: the page has just been opened, so the PC may look at Steam if its answers are old.

```jsonc
{"at": 1798700100, "now": 1798700160,                // at: when Steam was last asked about everything, 0 = never
 "running": false, "done": 0, "todo": 0, "error": "", // nogames, net, limit or changed
 "show": "all", "asked": 412,                        // games the shop has said something about
 "waiting": 1,                                       // missing right now, a second look decides
 "counts": {"all": 23, "unsold": 14, "page": 6, "region": 3, "news": 2},
 "total": 23, "offset": 0,
 "items": [{"appid": 241560, "name": "The Crew", "state": "unsold", "since": 1798500000, "seen": 1796000000, "minutes": 1240, "wish": false}]}
```

`since` 0 = it was gone before the first look, which was at `seen`. `wish`: on the wishlist, not in the library. In `news` the `state` can also be `back` (for sale again), and `seen`, `minutes` and `wish` are missing.

### `GET /api/v1/pile` (3.4.4)

Announced as `pile` in `capabilities`. Only over an encrypted line and only while `me.pile` in the status is `true` (`remote_pile` = `all`, `control`, `admin` or `off`; `all` unless the person chose
otherwise), else `403`; the two actions follow the same rule. `show` = `next` (what to finish next, unless given), one of the states or `all`. `q` searches the names. Hidden games are not in it. All times
are in minutes and without the idling. While `running` is `true`, or `loaded` and `failed` are both `false`, ask again soon.

```jsonc
{"loaded": true, "running": false, "failed": false, "now": 1798700160,
 "looked": 1798700100,                               // when the pile was worked out
 "beat": "",                                         // why playthrough times could not be fetched, "" = nothing to say
 "show": "next", "order": "near",                    // near, short, old or long, set on the PC
 "counts": {"next": 41, "new": 30, "going": 3, "stalled": 12, "done": 55, "full": 9, "dropped": 4, "endless": 6, "all": 119},
 "share": 58,                                        // finished, in percent
 "pile": {"games": 45, "left": 31200, "unknown": 7,  // left: of the games whose time is known
          "pace": 420, "source": "diary",            // minutes a week; own, diary or steam
          "until": 44928000},                        // seconds until it is gone at that pace, -1 = never
 "trend": {"since": "2026-11-29", "games": -2},      // null = nothing to compare with yet
 "total": 41, "offset": 0,
 "items": [{"appid": 1245620, "name": "ELDEN RING", "state": "going", "hand": false, "own": 2400, "need": 3480, "guess": false, "left": 1080, "share": 68,
            "last": 1798600000, "lately": true, "hidden": false, "have": 20, "ach": 42}]}
```

`need` 0 and `left` or `share` -1 = nobody knows. `guess`: the options at the PC assume the time. `hand`: the person set the state. `last` = when it was really played, 0 = unknown; `lately`: played in the last
weeks, the day is not known; `hidden`: only the idling is known, which hides the day.

### `GET /api/v1/trophies` (3.4.3)

Announced as `trophies` in `capabilities`. Only over an encrypted line and only while `me.trophies` in the status is `true` (`remote_trophies` = `all`, `control`, `admin` or `off`; `all` unless the
person chose otherwise), else `403`; the two actions follow the same rule. `show` = `rarest` (unless given), `games` or `news`. `own=1` leaves out the games in which the achievements mode ever ran, `own=0`
does not; without it the option of the PC (`trophy_own`) counts. `game` = AppID, only for `rarest` and `news`. `q` searches the names. `open=1`: the page has just been opened, so the PC looks again if its
numbers are old. Hidden games are not in it. While `running` is `true`, ask again soon.

```jsonc
{"at": 1798700100, "now": 1798700160,                // the last complete look, 0 = never
 "running": false, "done": 0, "todo": 0,             // games asked about, while it runs
 "error": "",                                        // nokey, noid, nogames, key, net, limit, changed or private
 "show": "rarest", "own": false, "game": 0,
 "unlocked": 4210, "points": 61840, "perfect": 12,   // points: 100 divided by the percentage, 1000 at most for one achievement
 "left_out": 3,                                      // games the options leave out
 "steps": [{"to": 1, "n": 9}, {"to": 5, "n": 120}, {"to": 10, "n": 310}, {"to": 25, "n": 900}, {"to": 100, "n": 2871}],
 "counts": {"rarest": 3000, "games": 212, "news": 14},
 "total": 3000, "offset": 0,
 "items": [{"id": "1245620/3/17", "appid": 1245620, "name": "Legendary Armaments · ELDEN RING", "title": "Legendary Armaments", "game": "ELDEN RING",
            "text": "Acquired all legendary armaments", "percent": 0.4}]}
```

`news` lines also have `at`, when the PC saw the achievement for the first time. The lines of `games`: `{"appid", "name", "unlocked", "of", "points", "rare", "rarest"}`, `rare` = how many of up to 5 %,
`rarest` = the lowest percentage, -1 = Steam has none. `percent` can be 0.0 for something brand new. The list `rarest` holds the 3000 rarest and at most 50 of each game; the sums count all of them.

### `GET /api/v1/diary` (3.4.1)

Announced as `diary` in `capabilities`. Only over an encrypted line and only while `me.diary` in the status is `true` (`remote_diary` = `all`, `control`, `admin` or `off`; `all` unless the person
chose otherwise), else `403`. `show` = `games`, `days`, `sessions` or `library`, `period` = `today`, `week` (unless given), `month`, `year` or `all`, `q` searches the names. Hidden games are not in it.
While `running` is `true`, or `loaded` and `failed` are both `false`, the PC still reads the library: ask again soon.

```jsonc
{"on": true,                 // the PC keeps the diary
 "watch": true,              // false = this system does not say which game is running, so there are no sessions
 "loaded": true, "running": false, "failed": false,   // the hours of the library
 "now": 1798700100, "since": 1798000000,              // the diary began then, 0 = not yet
 "idle_since": 1790000000,                            // idling from before that is not known and counts as played
 "show": "games", "period": "week",
 "playing": [{"appid": 1245620, "name": "ELDEN RING", "start": 1798697000}],
 "sum": {"seconds": 27120, "sessions": 6, "days": 4, "longest": 9300,
         "before": 19800},                            // the same time before, -1 = the diary does not reach that far back
 "counts": {"games": 3, "days": 4, "sessions": 6, "library": 412},
 "library": {"total": 1204000, "idled": 1098000},     // minutes
 "total": 3, "offset": 0,
 "items": [{"appid": 1245620, "name": "ELDEN RING", "seconds": 16200, "sessions": 3, "longest": 9300,
            "end": 1798700100,                        // last played
            "own": 5520}]}                            // real hours in all, in minutes, -1 = unknown
```

The lines of the other lists: `days` `{"day": "2026-12-29", "name": "ELDEN RING, Hades", "seconds": 9300}`, `sessions` `{"appid", "name", "start", "end", "seconds"}` (`seconds` is less than the
time between them when there was a break), `library` `{"appid", "name", "total_min", "idled", "own"}` in minutes, `own` = `total_min` − `idled`. A day begins at the hour set on the PC (`diary_day`).

### `GET /api/v1/room` (3.4.0)

Announced as `room` in `capabilities`. Only over an encrypted line and only while `me.room` in the status is `true` (`remote_room` = `all`, `control`, `admin` or `off`; `all` unless the person
chose otherwise), else `403`. `show` = `picks` (what makes the room), `could` (everything that might go) or `all` (every installed game), `drive` = the name of one drive, `q` searches the names.
Hidden games and drives the person has left out are not in it, and the phone never learns a folder. While `loaded` is `false` the PC is still reading: ask again soon.

```jsonc
{"on": true,                 // the PC warns by itself when a drive is nearly full
 "loaded": true, "running": false, "error": "",       // "", nosteam, failed or stopped (3.4.2: somebody pressed "Stop everything"; room_look starts it again, otherwise it tries again after a quarter of an hour)
 "now": 1798700100, "at": 1798700000, "show": "picks", "drive": "",
 "counts": {"picks": 2, "could": 5, "all": 12},       // for this drive, or for all of them
 "drives": [{"name": "D:", "total": 2000381018112, "free": 34037760000, "low": true,
             "goal": 161061273600, "need": 127023513600,        // so much should be free, so much is missing
             "left": 4939212390,                                // leftovers of games that are gone; they count first
             "picks": 2, "gain": 137653911552, "games": 9, "size": 437522530304}],
 "total": 2, "offset": 0,
 "items": [{"appid": 1245620, "name": "ELDEN RING", "size": 92664000000, "drive": "D:",
            "played": 1670540000,       // when it was really played; 0 = never, as far as known
            "lately": false,            // in the last two weeks; Steam does not say when
            "idled": false,             // it was idled since, so the real date is unknown
            "minutes": 192,             // own playtime without idling, -1 = unknown
            "pick": true, "keep": "",   // why it stays: tool, running, updating, never, recent, fresh, hours, small
            "backup": 0}]}              // the newest savegame backup, 0 = none, -1 = not known yet
```

Sizes are in bytes and do not fit into 32 bits. An app should treat an unknown `keep` as “stays”.

### `GET /api/v1/shots` (3.3.8)

Announced as `shots` in `capabilities`. Only over an encrypted line and only while `me.shots` in the status is `true` (`remote_shots` = `all`, `control`, `admin` or `off`; `all` unless
the person chose otherwise), else `403`. `show` = `all`, `open` (games with screenshots that have no copy) or `saved` (games with copies), `q` searches the names. Hidden games are left out, and the
phone never learns where a file lies on the PC. While `loaded` is `false` the PC is still reading Steam's folders: ask again soon.

```jsonc
{"on": true,                 // the PC copies new screenshots by itself
 "loaded": true, "running": false, "error": "",       // "", nosteam, account, inside, full or failed
 "now": 1798700100, "show": "all",
 "pics": false,              // this phone may see Steam's small pictures (me.shot_pics)
 "games": 4, "open": 2, "copied": 3, "shots": 27, "saved": 23, "size": 55350000,
 "last": {"at": 1798700000, "done": 2, "size": 4100000, "bad": 0},          // the last look, at 0 = none since the start
 "total": 4, "offset": 0,
 "items": [{"game": "1245620", "name": "ELDEN RING", "last": 1798690000, "n": 17, "saved": 15,
            "kept": 0, "size": 34850000}]}            // kept: copies whose original is gone from Steam
```

`game` is text, because the number of a game that is not from Steam does not fit into 32 or 53 bits. `size` is in bytes and counts the originals.

With `game=1245620&offset=0` the answer holds the screenshots of this game, the newest first, twelve at a time:

```jsonc
{"game": "1245620", "name": "ELDEN RING", "pics": true, "total": 17, "offset": 0,
 "items": [{"at": 1798690000, "size": 2050000, "w": 1920, "h": 1080, "saved": true, "up": false, "pic": "/9j/4AAQ…"}]}
```

`pic` is Steam's own small copy (about 200 pixels wide) as base64, `""` if there is none or the phone may not see it. The large picture never leaves the PC. `remote_shot_pics` is `off` until the
person allows it. An app must not store the pictures and should check their size before it shows them.

### `GET /api/v1/steamcheck` (3.3.7)

Announced as `steamcheck` in `capabilities`. Only over an encrypted line and only while `me.steam_check` in the status is `true` (`remote_steam_check` = `all`, `control`, `admin` or `off`;
`all` unless the person chose otherwise), else `403`. The phone learns whether an answer of Steam is as expected, never what stands in it: no key, no sign-in, no SteamID. The check only reads.
All texts come from the PC in the language `lang` (the name of a file in `languages/`, such as `de`; without it the PC's own), so a question added later needs no new app.

```jsonc
{"at": 1798700000,           // the last look, 0 = never
 "now": 1798700100,
 "running": true, "asking": "Prices on the market", "n": 10, "of": 26,        // the question on its way
 "on": true, "hours": 24,    // the PC looks by itself every so many hours
 "good": 24, "changed": 1, "trouble": 1, "skipped": 0,
 "groups": {"public": "Open to everybody", "key": "With your Web API key", "login": "With your login at Steam's website"},
 "items": [{"id": "market", "group": "public", "name": "Prices on the market", "uses": "Buy missing cards, …",
            "state": "changed", "text": "Steam answers differently", "why": "Steam has probably …",       // why: only when something is wrong or was not asked
            "tech": "HTTP 200 · json · 2 kB · 180 ms", "n": 0, "slow": false,
            "at": 1798700000, "since": 1798690000, "good": 1798600000}],         // asked, in this state since, as expected for the last time
 "report": "Steam check …"}  // the whole result as text to copy, without anything personal
```

`state`: `ok`, `empty` (as expected, but the list is empty), `changed` (Steam rebuilt something), `refused`, `private`, `login`, `key`, `busy`, `down`, `net`; not asked: `nokey`, `nologin`, `off`, `new`.
Within its group, what needs a look comes first. An unknown state counts as trouble.

### `GET /api/v1/level` (3.3.5)

Announced as `level` in `capabilities`. Only over an encrypted line and only while `me.level` in the status is `true` (`remote_level` = `all`, `control`, `admin` or `off`;
`all` unless the person chose otherwise), else `403`. The phone only gets the result: no key, no sign-in and no SteamID. Nothing can be bought through it. Hidden games are left out as in the other lists.

| query | values |
| --- | --- |
| `goal` | the wanted level, 1–5000; left out or 0 = the goal chosen on the PC. It changes no option there |
| `open` | `1` = the page has just been opened: the PC may ask Steam again when its answer is too old |
| `offset`, `limit` | as for `/api/v1/friends` |

```jsonc
{"at": 1798700000,           // when Steam answered last, 0 = never
 "now": 1798700100, "running": false,
 "error": "",                // nokey, noid, key (not accepted), net, private, or empty
 "level": 58, "xp": 20100, "into": 300, "span": 600,       // 300 of the 600 XP between level 58 and 59
 "gained": 1500, "days": 24, "on": "2027-02-14",           // XP of the last days, and when the goal is reached at this pace
 "goal": 60, "need_xp": 900, "need": 9,                    // so many badge levels are missing, 100 XP each
 "steps": 9, "free": 2, "cost": 889, "pieces": 61,         // what the list holds: badge levels, those without buying, price in cents, cards
 "short": 0, "reaches": 60, "held": false,                 // still missing after the list, the level it leads to, true = the price limit ends it
 "unpriced": 1, "opened": 0,                               // sets without a price, sets whose page at Steam was opened and not read again
 "out": {"drops": 12, "foil": 3},                          // 3.7.5: why the list is shorter than the way, see below; {} = it is not, or the price limit ends it
 "friends": 300, "showcases": 6, "booster": 120,           // what the goal gives; booster packs in % more often
 "badges": 91, "cards_xp": 9200, "foil_xp": 700, "other_xp": 10200, "rare": "Portal 2", "rare_people": 412,
 "login": true,              // the PC is signed in at Steam's website; without it there is no list
 "job": "", "done": 0, "of": 0, "wait": 0, "trouble": "",  // reading cards and prices, as in `/api/v1/buy`
 "cards_at": 1798690000, "currency": "EUR",
 "total": 4, "offset": 0,
 "items": [{"key": "620", "appid": 620, "name": "Portal 2", "foil": false, "level": 1, "more": 2, "cost": 32, "pieces": 2, "current": true}]}
```

`key` names the set for `/api/v1/buy`. `more` = how many levels this badge goes up, `cost` 0 = the cards are already there, `current` = its prices are young enough to buy by them.

`out` (3.7.5) counts the badges that are left out, one reason each: `drops` (the game still drops free cards), `foil`, `level` (the person's own badge level limit), `skipped`
(left out by hand), `dear` (over the limit for one level), `sale` (not enough cards for sale). Hidden games are not counted. An older PC leaves `out` out.
`trouble` (here) and `error` (in `/api/v1/buy`) can be `changed` since 3.7.5: Steam's page looks different and this version cannot read it. An older app shows that as `unknown`.

### `GET /api/v1/saves` (3.3.4)

Announced as `saves` in `capabilities`. Only over an encrypted line and only while `me.saves` in the status is `true` (`remote_saves` = `all`, `control`, `admin` or `off`;
`all` unless the person chose otherwise), else `403`. Names, dates and sizes only: no file and no folder is ever sent, and nothing can be restored or deleted from the phone.
Hidden games are left out as in the other lists.

| query | values |
| --- | --- |
| `show` | `all`, `auto` (games with automatic backups) or `hand` (games with others) |
| `q` | part of the name |
| `offset`, `limit` | as for `/api/v1/friends` |

```jsonc
{"on": true,                 // the PC backs up after playing (`asv_on`)
 "watch": true,              // it can tell which game is running; false on a Mac, where only the button works
 "loaded": true,             // the list has been read; false = ask again in a moment
 "running": false,           // a backup is being made right now
 "error": "",                // nosteam (no Steam folder), failed, or empty
 "now": 1798700100, "show": "all",
 "playing": 1,               // so many games are running
 "games": 12, "auto": 9, "hand": 4, "size": 48213004,
 "last": {"at": 1798700000, "done": 2, "same": 10, "none": 0, "size": 1204000, "bad": 0},   // the last round; at 0 = none since the start
 "total": 12, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "last": 1798700000, "n": 6, "auto": 5, "size": 7340032,
            "copies": [{"at": 1798700000, "tag": "auto", "files": 14, "size": 1223338}]}]}
```

`size` is in bytes. `copies` holds the newest 50, `n` counts all of them. `tag`: `auto` = made by itself, `before-restore` = made in front of a restore, `manual` or anything else = by hand.
In `last`, `same` games had not changed, `none` had no savegames on the PC and `bad` could not be backed up.

### `GET /api/v1/wishes` (3.3.3)

Announced as `wishes` in `capabilities`. Only over an encrypted line and only while `me.wishes` in the status is `true` (`remote_wishes` = `all`, `control`, `admin` or `off`;
`all` unless the person chose otherwise), else `403`. The phone keeps nothing of it. Hidden games are left out as in the other lists. The program never buys anything.

| query | values |
| --- | --- |
| `show` | `all`, `sale`, `fits` (a wish or a rule is met today) or `own` (games with a wish of their own) |
| `q` | part of the name |
| `offset`, `limit` | as for `/api/v1/friends` |

```jsonc
{"at": 1798700000,           // when the PC last had prices, 0 = never
 "running": false,           // it is asking right now
 "error": "",                // net, empty (the wishlist is empty or private), noid (no Steam account known)
 "now": 1798700100, "show": "all", "currency": "EUR",
 "games": 84, "sale": 12, "fits": 2, "own": 5,
 "total": 84, "offset": 0,
 "items": [{"appid": 620, "name": "Portal 2", "price": 199, "text": "1,99€", "was": "9,99€", "cut": 80, "free": false, "until": 1799000000,
            "currency": "EUR", "lowest": 99, "low_kind": "ever", "low_at": 1735000000, "low_since": 0, "why": "wish",
            "most": 250, "most_in": "EUR", "wish_cut": 0, "wish_low": false, "mute": false}]}
```

`price`, `lowest` and `most` are cents, `text` and `was` the prices as Steam writes them (empty = no price). `until` is the end of the offer, 0 = unknown. `low_kind`: `ever` = the
lowest price at Steam according to IsThereAnyDeal, reached at `low_at`; `seen` = the lowest the PC saw itself since `low_since`; empty = unknown. `why` says why the game fits:
`wish`, `cut`, `new` (lower than ever), `low` (its lowest price), `rule` (the rules for all games) or empty. A wish in another currency than today's price is never met.

### `GET · POST /api/v1/buy` (3.2.7)

Announced as `buy` in `capabilities`. The PC works out which trading cards are missing for the badges and what they cost. **Nothing here buys anything:** the phone gets the address of
Steam's own page for several items with the numbers filled in, and the person presses the button there.

`GET /api/v1/buy?q=…&offset=0&limit=50&open=1` is the list of the sets, `open=1` lets the PC read the badges again if they are too old (when that option is on).
Since 4.0.1 `goal=set|level` and `order=fewest|cheap|played|name` say how this phone wants to see it, without them the options of the PC count: `set` = only what the next badge of each set
lacks, `level` = everything up to the badge level of the options. The PC's options stay as they are. An answer without `goal` comes from an older PC, which ignores both.

```jsonc
{"ok": true, "login": true, "job": "", "done": 0, "total": 0, "wait": 0,   // job: "", load (badges) or prices; wait: seconds until Steam is asked again
 "error": "",                                                             // login | limit | offline | refused | unknown
 "at": 1798000000, "now": 1798000900, "currency": "EUR", "level": 5, "sets": 12, "library": true,    // library false: the hours are not known yet
 "suggest": {"sets": 3, "pieces": 11, "cost": 74},                        // what the options of the PC pick; cents, null = not all prices are known
 "rows": 12, "offset": 0, "items": [
  {"key": "900001", "appid": 900001, "name": "Cheese Cellar Tycoon", "foil": false, "level": 0, "target": 1, "have": 5, "total": 10, "drops": 0, "hours": 12.5,
   "need": 5, "cost": 34, "nowhere": 0, "current": true, "opened": 0, "take": true, "xp": 100}],     // xp (4.0.1): what its badges bring
 "goal": "set", "order": "fewest",                                        // 4.0.1: what the numbers above are for
 "gain": {"sets": 12, "xp": 1200, "cost": 905, "open": 2, "short": 1, "made": 1, "made_xp": 100, "cards": 7, "games": 3, "full": 1, "full_xp": 100},
 "steam": {"level": 57, "xp": 17340, "next": 58, "left": 1460, "badges": 15, "cost": 1230, "reaches": 58}}
```

`gain` (4.0.1, not with `key`) is about every set of the list: `cost` counts only known prices, `open` sets have none yet, `short` ones need a card nobody sells. `made` sets are complete
and only have to be crafted; their XP are in `xp`. `cards` still drop for free in `games` games and would complete `full` sets. `steam` (4.0.1) is the way to the next Steam level:
`left` XP or `badges` badges whose cards cost `cost` cents (`null` = not every price is known), `reaches` is the level after the whole list. It is missing when the level is not known yet
or this device may not see it (see `/api/v1/level`).

`need` and `cost` are `null` until the PC has read the set; `nowhere` cards are for sale nowhere, `current` means the prices are fresh, `opened` is when its page was last opened.
`GET /api/v1/buy?key=900001` has `set` (such an item or `null`) and `cards` instead of `items`: `{"name", "owned", "need", "cost", "gone"}`.

`POST` needs the right to control the PC (`403`). It takes `{"do": …}`, for `prices`, `cart` and `opened` with `"keys": ["900001"]` or without them for the suggestion,
and since 4.0.1 with the same `goal` and `order` as the list:
`load` reads the badges, `prices` the sets and their prices, `stop` ends either. `cart` answers `{"ready": true, "missing": [], "currency": "EUR", "pages": [{"url", "pieces", "cards",
"cost", "keys"}]}`, or `"ready": false` with the sets in `missing` whose prices have to be asked first. `opened` notes that the page of these sets was opened. Errors (`400`):
`nothing`, `login`, `keys`, `unknown action`.

### `GET · POST /api/v1/news` (3.2.4)

Announced as `news` in `capabilities`. The PC collects the posts of the games in its library from Steam; a phone only ever talks to the PC.

`GET /api/v1/news?view=all&q=…&offset=0&limit=40&unread=1&stars=1` is one page of the list, newest first. `view` is `all`, `patch`, `news` or `press`, `limit` goes up to 100. With `appid=N` it is the list of one game, and the PC asks Steam for it first unless it did so in the last ten minutes (`404`: not in the library).

```jsonc
{"ok": true, "total": 214, "offset": 0, "unread": 12, "press": false,      // press: articles of the press are switched on
 "items": [{"appid": 900001, "game": "Cheese Cellar Tycoon", "id": "5124", "title": "Update 1.4", "date": 1798000000, "kind": "patch",
            "source": "", "text": "The first words …", "url": "https://…", "read": false, "star": true}],
 "games": 1200, "read": 340, "last": 1798000500, "running": false, "done": 0, "all": 0,     // games looked at, asked so far, last answer, the round that runs
 "error": "", "star": false, "on": true, "open_reads": true}                // error: net | busy | changed; star: of the game asked for; open_reads: a phone marks a post as read when it opens it
```

`GET /api/v1/news?appid=N&id=…` is the whole post: the fields of an item plus `blocks` (`[["h", "Heading"], ["p", "Text"], ["li", "Point"], ["q", "Quote"]]`, plain text without any markup), `cut` (longer on Steam) `translated` (Steam has it in the PC's language) and `open_reads`. `404`: unknown post, `502`: Steam did not answer, with `error` ready to show.

`POST` takes `{"do": "read"|"unread", "appid": N, "id": "…"}`, `{"do": "read", "all": true}`, `{"do": "star", "appid": N, "on": true}` or `{"do": "look"}`. Read marks are open to every phone; stars and `look` need the right to control the PC (`403`). Marks and stars are kept on the PC, so every phone and the window show the same.

### `GET /api/v1/review?year=N` (2.7.7)

Announced as `review` in `capabilities`. The numbers of the PC's "personnel file", without any words: what the PC recorded, nothing estimated. Without `year`, or with a year nothing is known about, the PC picks the one to look back on; `year` in the answer says which.

```jsonc
{
  "year": 2026, "years": [2026, 2025],                              // years to choose from
  "options": {"names": true, "humor": true, "animate": true, "steam": true, "compare": true},   // set on the PC
  "since": "2026-07-19", "until": "2026-12-26", "from_log": false,  // null = no records; from_log: the oldest runs come from the log
  "seconds": 75384000, "clock": 10548000, "factor": 7.15,           // playtime of all games · time that really went by · their ratio
  "runs": 1861, "games": 15, "most": 15, "longest": 126000,         // most games at once · longest shift in seconds or null
  "days": {"2026-07-19": 210394}, "best_day": {"day": "2026-12-12", "seconds": 746411},
  "hours": [/* 24 × seconds, by time of day */],
  "top": [{"appid": 570, "name": "…", "seconds": 5043600}],
  "unlocked": 127, "unlocked_games": 9, "unlock_months": [/* 12 numbers */], "unlock_day": {"day": "2026-08-04", "count": 6},
  "unlock_read": 9, "unlock_total": 9, "free": 47,                  // unlock times known for so many of so many games · free packages
  "replay": {"state": "ready", "page": "https://store.steampowered.com/replay/2026", "seconds": 61200000, "sessions": 9120, "games": 912,
             "new_games": 143, "achievements": 2210, "streak": 214, "months": [/* 12 × seconds */], "top": [/* as above */]}
}
```

- Days are days of the PC's clock and go out as text. Do not turn them into a moment, or a phone in another time zone shows the wrong day.
- When the PC hides the names (`names: false`), `appid` is 0 and `name` is empty.
- `replay` is `null` when it is switched off on the PC. Its `state` is `ready`, `loading`, `signin` (the PC is not signed in to Steam), `none` (no Replay for this year), `network` or `changed` (Steam answered in an unknown way); only `ready` has numbers. The PC asks Steam beside the answer, because that can take longer than a phone waits: while it says `loading`, ask again every 3 seconds.
- `months` is empty when it is switched off on the PC. The page only ever leads to `store.steampowered.com/replay/…`.

### Detail pages (2.0.5)

Announced as `details`, `game` and `achievements` in `capabilities`. The PC answers from its own files; only `achievements` may ask Steam, and it remembers the answer for 30 minutes. Hours are decimal hours, times are Unix seconds, money is in `currency`. **Any part can be `null`** when the PC does not know it (no price loaded, no library yet).

`GET /api/v1/details`

```jsonc
{
  "stats": {
    "games": 1284, "by_kind": {"paid": 1131, "free": 118, "family": 35}, "played": 902, "unplayed": 382,
    "hours": 18420.43, "avg_hours": 14.35, "median_hours": 3.1, "recent_hours": 5210.5,   // recent: last two weeks
    "buckets": [{"key": "h1_5", "from": 1, "to": 5, "count": 263}],                       // to: null = no upper end
    "top": [{"appid": 440, "name": "…", "hours": 812.4}],
    "achievements": {"games": 811, "unlocked": 21340, "total": 48912, "perfect": 146, "started": 498, "percent": 47.6},
    "value": {"currency": "EUR", "source": "current", "priced": 1066, "regular": 18211.4, "current": 11384.2,
              "lowest": 4102.9, "chosen": 11384.2, "unplayed": 3920.8, "per_hour": 0.618, "at_goal": 377},
    "closest": [{"appid": 440, "name": "…", "hours": 9.5, "price": 9.99, "per_hour": 1.05}], "worst": []
  },
  "rank": {"total_hours": 18420.433333, "decimals": 3, "split": true, "rate": 10,      // 2.7.6: 0 to 20 decimals, split into units, so often a second (2.7.3: 0 to 6)
           "running": 32, "games": 1249,                                    // 2.4.9
           "title": 3, "per_day": 768.0, "source": "measured", "reached": 18000, "limit": null,
           "steps": [{"hours": 20000, "name": "", "place": 0, "missing": 1580.0, "days": 2.1, "beyond": false}],
           "paid": {/* 2.4.9: the same fields for the games that cost money; null = no prices on the PC yet */},
           "known": {"left_out": 412 /* 2.7.3: the same fields without the games Steam "is learning about" (so many); null = nothing checked yet */},
           "ladder": {"at": 1798165012, "hours": 12185.92,                   // 2.4.9: what Steam Ladder knows; null = off
                      /* 2.9.2: the own places, `gain` places climbed since then (null = nothing to compare with), and the next ones in `area`.
                         `measured`: since when the real climb is known, 0 = `hours` and `days` are estimated */
                      "area": "country", "measured": 1798000000,
                      "ranks": [{"area": "country", "place": 8685, "gain": 132, "since": 1798078612}],
                      "next": [{"place": 8650, "ahead": 35, "hours": 63.2, "days": 0.08}],
                      "areas": {"region": {"measured": 0, "next": []}}},    // 3.0.0: `measured` and `next` of country, region and world
           "ladder_ask": {"busy": false, "error": "", "wait": 0, "fresh_at": 1798040000,    // 3.0.0: see below; null = off, or no key
                          "requests": 26, "most": 1000, "rereads": true}},      // 4.0.7: `rereads`
  "party": {"reached": [{"hours": 20000, "name": "", "at": 1798500000, "total": 20000.4, "games": 902, "view": "all"}],   // 3.0.7: see below; null = none yet, or off
            "animate": true, "humor": true,
            "picture": {"form": "wide", "look": "auto", "name": "", "date": true, "days": true, "games": true}},
  "schedule": {"enabled": true, "rules": 2, "modes": {"playtime": {"allowed": true, "next": 1798040000}}},
  "tripwire": {"state": "ok", "checked": 1798014000, "games": 32, "problems": [], "learned_minutes": 4,
               /* 2.8.6: see below */ "wait_minutes": 120, "missing": 211, "cases": [], "unknown": [], "fixed": [],
               "auto": {"restart": true, "catch_up": true}, "tries": 2, "actions": ["tripwire_fix", "…"]},
  "steam_events": {"mode": "sale", "running": true, "items_total": 14, "items_earned": 6, "ends": 1798700000, "events": []},
  "cards": {/* 3.0.4: every open trading card in one sweep, see below */},
  "perfect": {/* 3.2.0: games that lost their 100 %, see below */},
  "invisible": {/* 3.2.9: hidden from the Steam friends while games idle, see below */},
  "cost": {"currency": "EUR", "main": "month", "typical": false, "since": 1797200000,    // 3.0.9: see below; null = switched off
           "watts": 85, "price": 0.373, "extra_watts": 5, "around": 15.42, "per_thousand": 0.9127,
           "periods": {"today": {"cost": 0.26, "kwh": 0.71, "seconds": 30070, "game_seconds": 923000}, "week": {}, "month": {}, "year": {}, "all": {}}},
  "review": 2026                                                            // 2.7.7: the year to look back on, only around New Year; else null
}
```

Live hours on the phone (2.4.9): `total_hours + running × seconds since the answer / 3600`, for `rank`, `rank.paid` and `rank.known` alike. Show it with
`decimals` places, the setting of the PC program (missing before 2.7.3: 2; up to 20 since 2.7.6, an older app shows 6 at most). With `split`, four or more are
shown as hours, minutes, seconds, ms, µs, ns, ps, fs, as (rules: `tests/fixtures/shared/rank_digits.json`), `rate` times a second. Ask again
once a minute and stop counting after ten minutes without an answer. A page that shows `ladder` or a step with `place > 0` must link to
<https://steamladder.com/> (a condition of their API).

`rank.ladder_ask` (3.0.0) belongs to the action `ladder_ask`: the PC asks Steam Ladder again on a thread of its own, so read the details again until
`busy` is false. `error`: how the last look went (`key`, `unknown`, `throttled`, `network` or empty). `wait`: seconds until the action works again.
`fresh_at`: when Steam Ladder can read the hours again, 0 = right away. `requests` of `most`: what this program has sent in the last hour; Steam
Ladder does not tell its own count, so other programs with the same key are not in it. The action `ladder_load` (4.0.7) only loads the numbers as they
are and never has the profile read again. `rereads` (4.0.7, missing = true): whether `ladder_ask` may do that; false for patrons and when it is switched
off, then `ladder_load` is the only button to show.

`party` (3.0.7): the goals of the total playtime that are behind, the biggest first. The PC decides when a goal is celebrated and does it exactly once; the
note on the phone is an ordinary `notice`. `at` in Unix seconds, 0 = unknown. `view`: which total reached it (`all`, `paid`, `known`). `picture`: how the
person wants the picture to share, `form` is `wide`, `square` or `story`, `look` is `auto`, `dark` or `light`. Each phone draws the picture itself and
remembers which goal it has shown.

`perfect` (3.2.0): the games that were at 100 % and lost it, because achievements were added or reset. Missing or `null` on an older PC.

```jsonc
{"on": true, "perfect": 146, "open": 3,               // on: the PC looks by itself; perfect: games at 100 %; open: games that lost it
 "good": 1798014000, "busy": false, "error": "",      // good: the last answer of Steam, 0 = never; error: net, hidden (nothing is unlocked at all: private profile?) or empty
 "again": "wait", "wait_days": 7,                     // run: the achievements mode takes them at once, wait: after so many days, hand: only on request
 "games": [{"appid": 620, "name": "…", "kind": "new", // new: achievements were added, gone: reset, old: was open before the PC began to watch
            "before": 51, "total": 54, "unlocked": 51, "at": 1797990000,
            "back": 0, "free": 0, "muted": false}]}   // back: at 100 % again since; free: handed to the achievements mode; both in Unix seconds, 0 = no
```

`perfect_look` answers at once and asks Steam on a thread of its own, so read the details again until `busy` is false. `perfect_again` hands one game
(`appid`) or, without a number, every open one to the achievements mode, which really unlocks what is missing. It needs `"confirm": true`, so ask the
person first. `perfect_mute` with `appid` and `value` stops the messages about one game.

`invisible` (3.2.9): whether the Steam friends see the person as offline while games idle. Missing on an older PC.

```jsonc
{"on": true,                 // the function is switched on
 "phase": "hidden",          // idle, hiding, hidden, back (the old status comes back in `left` seconds), showing, failed
 "status": "invisible",      // the Steam status the program has asked for: invisible, offline, online, away, busy
 "before": "online",         // the status from before the run, empty = unknown
 "sure": true,               // Steam has confirmed `status`
 "why": "",                  // with failed: unknown (Steam does not tell the old status, so nothing was hidden), refused, open (no contact), stuck (the old one did not come back)
 "skip": false,              // the person wants to be seen until this run is over
 "since": 1798014000, "left": 0}
```

`inv_show` puts the old status back until the run is over, `inv_hide` takes that back. Both answer at once; Steam needs a few seconds, so read the details
again after that.

`cards` (3.0.4, capability `cards`) shows the sweep through all games that still have trading cards, one after the other:

```jsonc
{"on": true, "stopping": false, "paused": false, "loading": false, "loaded": true, "error": "",     // loaded: the list was read, so an empty one means none are left
 "ready": true,                                       // false: the PC is not signed in to Steam on the web
 "mode": "sweep", "hold": true, "held": true,         // hold: playtime and achievements wait meanwhile (a setting); held: they do right now
 "games": [{"appid": 220, "name": "…", "drops": 2, "hours": 4.2,
            "state": "running", "warm": null, "next": 12}],    // running, warming (warm: minutes until cards can drop) or waiting; next: minutes until the next card, a guess
 "count": 5, "drops": 13, "minutes": 372, "pace": 30, // all games and cards (games holds 200 at most), minutes until everything is done, minutes per card so far
 "arrived": 3, "today": 3,                            // cards in this run, cards today
 "came": [{"at": 1798370000, "appid": 220, "name": "…", "card": "Alyx Vance", "left": 2}]}    // the newest first; card is empty when Steam did not say which
```

The actions `cards_start`, `cards_stop` and `cards_load` (reads the list without starting) answer at once; the PC works on a thread of its own, so read the details again.

`cards.watch` (3.3.1) is the card watch, which looks for open cards by itself. `at` and `next` are Unix seconds, `0` = not yet. `games` and `drops` count what the last look found:

```jsonc
"watch": {"on": true, "do": "start", "which": "all", "min": 1,        // do: start or tell; which: all or new; min: so many cards must be open
          "at": 1798370000, "next": 1798413200, "games": 3, "drops": 9,
          "why": "play"}   // what it waits for: play (playtime or achievements run), schedule, refund, few (less than min), stopped (by hand) or ""
```

`cards_load` makes it look at once, `cards_stop` leaves those games alone until more cards come.

`cost` (3.0.9) is what idling costs in electricity: running time × `watts` × `price` per kWh. It is always an estimate, so show it as one.
`main`: the period to show first. `week`: today and the six days before. `seconds`: the PC was running games, `game_seconds`: the same, every game for
itself. `typical`: nobody has entered own values yet. `extra_watts`: what counts while the PC would be on anyway, `null` = it only runs for idling.
`since`: the oldest run that is known, 0 = none. `around`: 30 days day and night. `per_thousand`: 1,000 game hours, `null` = too little to tell.

`tripwire.state`: `ok`, `bad` (Steam counts less than expected), `no_key`, `error`, `wait`, `idle`, `off`.

Since 2.8.6 the tripwire explains itself. `missing` is the sum of all missing minutes, `wait_minutes` how long the PC waits for Steam before an alarm. One entry of `cases` for every game that is wrong, all numbers in minutes, times in Unix seconds:

```jsonc
{"appid": 1492610, "name": "…", "kind": "diff", "running": false, "app": 1566, "steam": 1355, "missing": 211,   // missing < 0: Steam has more
 "stopped": 1798273965,                              // since when Steam does not count, 0 = unknown
 "why": "outage", "outage": [1798273860, 1798274000], // or "one" (only this game), "all" (no game at all), "ahead"; outage may be null
 "tries": 0, "can_fix": true, "next": "auto"}         // what comes next: "auto" the PC repairs it, "you" a person has to, "gave_up", "" nothing
```

`unknown` names running games Steam gives no number for. `fixed` lists the last repairs: `{"appid", "name", "minutes", "at", "restart", "ok"}`, with `ok` as soon as Steam counts again. `auto` says what the PC does by itself. Offer only what `actions` names.

`GET /api/v1/game?appid=N`

```jsonc
{
  "appid": 1245620, "name": "…", "kind": "paid", "hours": 12.5, "recent_hours": 11.4,
  "playtime":     {/* like a row of /games */ "protected": 0, "detail": "", "counts": true,
                   "run": {"elapsed": 5400, "remaining": 48600, "unlocked_now": 0}},     // run: null = not running
  "achievements": {/* same shape */},
  "price":  {"currency": "EUR", "free": false, "regular": 29.99, "current": 8.99, "lowest": 5.99, "own": null,
             "chosen": 8.99, "per_hour": 0.72, "target_hours": 18.0},
  "beat":   {"main": 24.5, "extra": 51.0, "full": 103.0, "own": null, "chosen": 24.5},
  "proton": {"tier": "platinum", "reports": 1893},
  "chase":  {"pace": 24.0,                             // catch-up calculator (3.0.8): the own hours a day; null = nobody typed in on the PC
             "players": [{"name": "Place 1", "hours": 17268.0, "gap": 16068.0, "pace": 6.0,      // pace: null = unknown
                          "cases": [{"case": "still", "kind": "reached", "days": 669.5},         // still: the other one stops
                                    {"case": "same", "kind": "reached", "days": 892.7},          // same: goes on as before
                                    {"case": "nonstop", "kind": "keeps", "days": null}]}]}       // kind: "passed" already, "reached" in so many days, "keeps"/"grows" never, "unknown"
}
```

`GET /api/v1/achievements?appid=N`

```jsonc
{
  "appid": 1245620,
  "error": "",            // why the list is empty or incomplete: "", "no_data", "no_times" or a code of Steam's answer
  "items": [{"name": "ACH_1", "display": "First steps", "desc": "…", "hidden": false,
             "icon": "https://…jpg", "icon_locked": "https://…jpg",
             "unlocked": true,      // null = the PC does not know
             "time": 1797900000, "percent": 81.3}]
}
```

### `GET /api/v1/push`

Announced as `push` in `capabilities` (1.8.8). A phone app installed with Sideloadly gets no push from Apple, so the PC posts its messages to a private channel of the free app [ntfy](https://ntfy.sh/).

```json
{"enabled": true, "server": "https://ntfy.sh", "topic": "sia-…", "subscribe": "ntfy://ntfy.sh/sia-…",
 "encrypted": true, "state": "a ready-made line in the language of the PC program", "error": ""}
```

- The channel is a secret like a password. Without encryption `topic` and `subscribe` are empty and `encrypted` is `false`.
- `subscribe` opens the channel in the ntfy app on Android. On the iPhone the name has to be pasted.
- Actions: `push_on` (makes a channel if there is none), `push_off`, `push_test`.

### `GET /api/v1/steam_login`

Announced as `steam_login` in `capabilities` (2.0.3). The PC starts Steam's own QR sign-in, shows its code on the screen (3.7.3) and hands its link to the phone. The user scans the code with the official Steam app. After the approval there the PC gets the login from Steam itself; nothing goes back through the phone.

```json
{"enabled": true, "encrypted": true, "login": "running", "state": "code", "url": "https://s.team/q/1/1234567890",
 "device": "Steam Idle Automation (GAMING-PC)", "seconds_left": 287, "screen": true, "text": ""}
```

- `login` is also in `status.free.login`: `off` (switched off, or the server mode), `ok`, `none` (not signed in), `needed` (Free Packages is waiting for it) or `running`.
- `status.free.login_ends` (3.7.3): a time stamp when the sign-in works but can no longer renew itself, so a new one is needed by then; 0 = all is well. Missing in older versions.
- `screen` (3.7.3): the PC shows the code itself. The Steam app refuses a sign-in link another app opens and starts its own scanner instead, so send the user to the PC's screen. `false` or missing: draw `url` as a QR code, for a Steam app on a second device.
- `state`: `idle`, `starting`, `code` (waiting for the scan), `scanned`, `offline` (the PC cannot reach Steam and keeps trying), `finishing`, `done` or `failed`. `text` then holds the result in the language of the PC program.
- `url` changes about every 20 seconds, so ask every 2 seconds. Without encryption it stays empty and starting is refused. Use it only if it matches `https://s.team/q/<number>/<number>`, and only in the Steam app, never in a browser.
- `device` is the name the Steam app shows. Show it, so that nobody approves a sign-in somebody else has started.
- Actions: `steam_login_start`, `steam_login_cancel`.
- The link is never written to the log and never sent as an event or through ntfy. When a sign-in is needed, the phone only gets a `notice` without a link.

### `GET /api/v1/events?since=N`

```json
{"seq": 42, "events": [{"seq": 42, "time": 1766000000, "kind": "game_finished",
                        "appid": 440, "name": "Team Fortress 2", "mode": "playtime"}]}
```

The PC compares its status every 5 seconds and records what changed (ring buffer of the last 500). Start with `since=0`, then pass the highest `seq` you have. If the answer's `seq` is **lower** than yours, the program was restarted: start again from 0.

| kind | extra fields |
| --- | --- |
| `playtime_started` / `achievements_started` / `free_started` | – |
| `playtime_finished` / `achievements_finished` / `free_finished` | – (nothing left to do) |
| `playtime_stopped` / `achievements_stopped` / `free_stopped` | – (stopped with work left) |
| `playtime_standby` / `achievements_standby` | – (waiting for new games) |
| `game_finished` | `appid`, `name`, `mode`; several in one (2.9.6): also `count` and `names`, `name` is then "A, B …" |
| `free_claimed` | `count` (new), `total` (this run), `names` (2.9.6, the first ones) |
| `notice` (1.6.2) | `title`, `text`: a ready-made message in the language of the PC program (Steam events); `test` (2.9.6) = asked for by the user, show it whatever is switched off |
| `version` (4.0.2) | a new version of this program is ready: `count`, `names` (the versions, newest first); `single` = wanted as a message of its own; `again` = the last one once more, because the program was restarted |

This feed is what a native app turns into notifications.

**One by one or combined (2.9.6, capability `action:notify_when`):** the PC holds free packages and finished games back and hands them over as one event. `GET push` answers `"when": {"way", "kinds", "quiet_minutes", "max_minutes", "every_minutes", "hour", "names"}`, the action `notify_when` takes any of these fields. `way` is `calm` (nothing new for `quiet_minutes`, at the latest after `max_minutes`), `every`, `daily` or `each`. It counts for all phones. With `each` the answer of `events` holds `"single": true`: then the phone shows every event on its own; otherwise it may combine what it fetches at once.

**New versions (4.0.2):** the PC reports a version once its files are finished, never while they are being built. `when` also holds `"ver_way"`, `"ver_hours"` and `"ver_hour"`; without them the PC is older and reports no versions. `ver_way` is `pace` (the first one at once, then at most one message every `ver_hours`), `daily` (at `ver_hour`) or `each`. The event carries only numbers: the phone takes the line about what is new from the change log, in its own language. It remembers the highest version it has told about and skips everything up to there, for several PCs find the same version and a restarted PC reports the last one `again` (up to 12 hours later). After a restart, when the answer's `seq` is lower than yours, ask once with `since=0` and use only the events of this kind.

**`wait` (2.3.7, capability `events_wait`):** with `wait=S` (at most 300 seconds) the PC answers as soon as its `seq` differs from `N`, or after `S` seconds with an empty list. The answer then also holds `"wait"`: the seconds that counted, or `0` if the PC did not wait, because 16 requests are waiting already. After a `0` pause as with an older PC; otherwise ask again at once. Use it only on the direct way. The mailbox gives up on an answer after some seconds; on the road listen on `GET /phone` instead.

### `/api/v1/pings` (2.3.3)

Capability `pings`. Two directions, each timed by the side that starts it, so no two clocks have to agree. Both are round trips, connection and encryption included.

- **`up`** (phone → PC): the phone times `GET ping` itself and sends the result afterwards.
- **`down`** (PC → phone): the PC hands out a *mark* and starts its stopwatch; the phone sends the mark straight back.

`POST` body, everything but `phone` is optional:

| key | meaning |
| --- | --- |
| `phone` | random name the app made up for itself, 4–16 characters `a-z0-9` (else `400`) |
| `name` | shown in the history, e.g. `iPhone` |
| `way` | `home`, `tailscale`, `cloudflare` or `direct` |
| `shots` | up to 20 measurements `{"t": <ms since 1970>, "ms": 184.2}` of the direction `up` |
| `mark` | the mark of the last answer |
| `next` | `true`: hand out another mark |

Answer `{"ok": true, "ms": 191.4, "mark": "…"}`: `ms` is what the PC measured with the returned mark (missing when it is unknown, used up or older than 10 seconds), `mark` the next one. So `n` measurements take `n + 1` calls. A measurement that arrives twice (same phone, `t` and direction) counts once. A `POST` is allowed on the road even when commands are switched off there.

`GET ?since=<ms since 1970>&phone=<name>&limit=200` (all optional, `limit` 1–1000) answers

```json
{"ok": true, "keep": true, "total": 2,
 "up": {"count": 1, "best": 184.2, "mean": 184.2, "slowest": 184.2}, "down": {"count": 1, "best": 191.4, "mean": 191.4, "slowest": 191.4},
 "pings": [{"t": 1798081200000, "dir": "up", "ms": 184.2, "way": "home", "phone": "abcdefgh", "name": "iPhone"}]}
```

`pings` holds the newest `limit` entries, oldest first; `total`, `up` and `down` cover all of them. `keep` is `false` when the user switched the history off: measuring still works, nothing is written down. The PC keeps `ping_keep_days` days and at most 4,000 entries.

### `/api/v1/net` (2.8.5)

Capability `net`. `GET ?limit=100&since=<seconds since 1970>` (both optional) answers

```json
{"ok": true,
 "pc": {"name": "GAMING-PC", "public_on": true, "public": {"ip": "203.0.113.20", "country": "DE", "at": 1798081200},
        "addresses": [{"ip": "192.168.178.20", "kind": "lan", "net": "Ethernet"}, {"ip": "10.2.0.2", "kind": "vpn", "net": "ProtonVPN"}]},
 "history": {"keep": true, "total": 1, "seconds": 821, "longest": 821,
             "outages": [{"start": 1798000000, "end": 1798000821, "seconds": 821, "games": 32, "verdict": "good", "missing": 0}]}}
```

- `kind`: `wifi`, `lan`, `home`, `mobile`, `vpn`, `tailscale` or `other`; the name of the text is `net_ip_` + `kind`. `public` is the address the internet sees, `null` when the PC does not know it or may not ask (`public_on` is `false`).
- `outages` holds the newest `limit` entries, newest first; `total`, `seconds` and `longest` cover all of them. `verdict` is `good`, `partly`, `unsure`, `checking` or `""` (too short to compare with Steam). `keep` is `false` when the user switched the history off.

`POST {"do": "read", "id": 1798000000}` marks the report with this `id` as read: `net.report` of `/api/v1/status` becomes `null`, for the PC and all phones.

`POST {"do": "addresses", "addresses": [{"ip": "192.168.178.31", "kind": "wifi"}], "public": "203.0.113.20", "country": "DE"}` tells the PC the addresses of this phone, for the overview on the PC. Only a phone with a key of its own can do that. The PC keeps only the last ones, in its cache database; empty values make it forget them, and so does removing the phone. Send them when they change, else at most every 15 minutes.

### `GET /api/v1/voice?q=…&lang=de` (3.1.1)

What a spoken or typed sentence means. It never runs anything: the phone shows the answer and sends the matching action once the user agrees. Capability `voice`.

```json
{"ok": true, "heard": "Starte Portal", "kind": "game_start", "sure": true, "note": "",
 "games": [{"appid": 620, "name": "Portal 2", "state": ""}]}
```

- `kind`: `game_start`, `game_stop`, `start`, `stop`, `stop_all`, `slots`, `status`, `reload`, `open` (show a game) or `unknown`. A client treats any other word as `unknown`.
- `sure` is `false` when the sentence or the name was ambiguous. Never run such a command without asking.
- `part` belongs to `start` and `stop`: `playtime`, `achievements` or `free`. `value` belongs to `slots`: 1 to 32.
- `games`: the best match first, then others that sound alike. `state` is `running`, `excluded` or empty.
- `note`: `already` if there is nothing to do, `excluded` if the game may not start.
- `lang` is one of the languages of the program, else the language of the PC. English always works too.
- Without `q`: `{"ok": true, "hints": ["Portal 2", …]}`, up to 100 names of games that the speech recognition should expect.

The sentence is neither stored nor written to the log.

### `POST /api/v1/action`

Body `{"action": "…", …}`. Answer `{"ok": true, "message": "…"}` or `{"ok": false, "error": "…"}` (HTTP 400). `message` is translated. When the PC would normally ask in a dialog, the dialog is not shown and its text comes back as `error`.

| action | body | note |
| --- | --- | --- |
| `playtime_start` / `playtime_stop` | – | |
| `achievements_start` | `"confirm": true` | required: unlocks real achievements; without it → `confirm required` |
| `achievements_stop` | – | |
| `free_start` / `free_stop` | – | needs the Steam login set up on the PC |
| `library_reload` | – | |
| `friends_load` (3.2.1) | `with`: a friend's ID (left out: everybody) | the PC reads the hours from Steam on a thread of its own; watch `reading` |
| `friends_stop` (3.2.1) | – | stops the reading |
| `friend_ach_load`, `friend_ach_stop` (3.2.6) | as `friends_load` and `friends_stop` | the same for the achievements |
| `night_load`, `night_stop` (3.6.7) | `with` (list of SteamIDs) | read the games of these friends, the store and the prices; watch `reading` |
| `night_save` (3.6.7) | `name`, `with` | saves this group on the PC, for everybody who may see the game night; the same name replaces the old group |
| `night_forget` (3.6.7) | `name` | deletes a saved group |
| `paid_look` (3.3.0) | – | the PC reads the purchase history from Steam; watch `running` of `/api/v1/paid` |
| `wish_look` (3.3.3) | – | the PC asks Steam for the wishlist and its prices; watch `running` of `/api/v1/wishes` |
| `wish_set` (3.3.3) | `appid`, `most` (cents), `cut` (%), `low`, `mute` | what a game of the wishlist may cost; what is left out is 0 or `false`, and all of them empty removes the wish |
| `saves_look` (3.3.4) | – | the PC reads the list of its savegame backups again |
| `saves_all` (3.3.4) | – | backs up every game whose savegames have changed; watch `running` and `last` of `/api/v1/saves` |
| `saves_one` (3.3.4) | `appid` | the same for one game; refused while a backup is running |
| `level_look` (3.3.5) | – | the PC asks Steam for the level again; watch `running` and `error` of `/api/v1/level` |
| `level_prices` (3.3.5) | `goal` | reads the badges and the prices of sets that may be cheaper on the way to `goal` (left out or 0 = the goal chosen on the PC); watch `job` |
| `level_stop` (3.3.5) | – | stops that reading; what has been read stays |
| `check_look` (3.3.7) | `probe` | the PC asks Steam all chosen questions, or only `probe` (an `id` of `/api/v1/steamcheck`); watch `running`. Refused while a look is running |
| `check_stop` (3.3.7) | – | stops that look; what was found stays |
| `shots_look` (3.3.8) | – | the PC reads the list of the screenshots again, without copying |
| `shots_save` (3.3.8) | – | the PC copies the screenshots that have no copy yet into the folder chosen there; watch `running`. Refused while it is copying |
| `room_look` (3.4.0) | – | the PC reads the drives and the installed games again; watch `running` |
| `room_keep` (3.4.0) | `appid`, `on` | `on` = `true`: never suggest this game, `false`: do it again. A game can only be uninstalled at the PC |
| `diary_look` (3.4.1) | – | the PC works out the real hours of the library again; watch `running`. Sessions can only be deleted at the PC |
| `trophy_look`, `trophy_stop` (3.4.3) | – | the PC asks Steam for the unlocked achievements now, or stops after the question that is on its way; watch `running` |
| `pile_look` (3.4.4) | – | the PC works the pile out anew; watch `running`. Already running counts as done (since 3.4.5) |
| `pile_mark` (3.4.4) | `appid`, `state` | what the person says about a game: `done`, `full`, `dropped`, `endless`, `stalled` or `new`; `""` = the PC decides again |
| `gone_look`, `gone_stop` (3.4.7) | – | ask Steam's shop about every game now, or stop asking; watch `running` |
| `addon_look`, `addon_stop` (3.4.9) | – | ask Steam's shop about every missing DLC now, or stop asking; watch `running` |
| `launch_look` (3.5.0) | – | read Steam's file with the launch options again; watch `running`. There is no action that changes one |
| `players_look`, `players_stop` (3.5.2) | – | ask Steam about every game now; watch `running`, `done` and `todo` |
| `cloud_look`, `cloud_stop` (3.5.3) | – | read the list at Steam now, or end what is running; watch `running` |
| `cloud_save` (3.5.3) | `appid` (optional) | the PC copies the files of this game into its folder, without `appid` everything new; watch `copying`, `done` and `todo` |
| `jot_set` (3.5.5) | `appid`, `text`, `rating`, `pin`, `state`, `seen` | change the note of a game, see below. Everything but `appid` is optional: what is missing stays as it is |
| `shops_look` (3.5.6) | – | read the files of the launchers again |
| `shops_stop` (3.5.6) | – | stop reading; the old list stays |
| `comp_set` (3.5.8) | `id`, `on` | switch one program for the games on or off |
| `down_look` (3.4.6) | – | look at Steam's downloads right now |
| `down_way` (3.4.6) | `on` | `true`: idling makes way for the downloads, for at most the time set at the PC; `false`: it goes on |
| `set_playtime_slots` | `"value": 1–32` | parallel playtime games |
| `game_toggle` | `"appid": 440` | starts one game for playtime, or stops it if it runs; with `"want": "start"` or `"stop"` (3.1.1) it only does that and leaves a game alone that is already there |
| `game_hide` (3.2.2) | `"appid": 440` | hides a game from the lists; it goes on running and counting unless the settings of the PC say otherwise |
| `game_unhide` (3.2.2) | `"appid": 440`, or `"all": true` | shows one game again, or all of them |
| `sale_hold`, `sale_go_on` (3.2.5) | – | pauses the running sale of the inventory, or lets it go on |
| `sale_stop` (3.2.5) | – | ends the running sale; what is listed stays listed |
| `sale_pace` (3.2.5) | `"seconds": 15` | one item every so many seconds, 2 to 3600; counts at once and stays the setting of the PC |
| `stop_all` (3.1.1) | – | stops playtime, achievements, free packages, trading cards and every single game (what exactly: settings of the PC, "Stop everything") |
| `tripwire_fix` (2.8.6) | `"appid": 440`, or nothing for every open case | ends the game, starts it again and makes up the missing time |
| `perfect_look`, `perfect_again`, `perfect_mute` (3.2.0) | see `perfect` in the details | games that lost their 100 % |
| `ladder_ask` (3.0.0), `ladder_load` (4.0.7) | – | ask Steam Ladder again, or only load its numbers; see `ladder_ask` in the details |
| `inv_show`, `inv_hide` (3.2.9) | – | show the person to the Steam friends until this run is over, or hide them again |
| `tripwire_check` (2.8.6) | – | asks Steam right now |
| `tripwire_auto` (2.8.6) | `"value": true` | the PC repairs by itself, or no longer |
| `tripwire_ignore` (2.8.6) | `"appid": 440` | never check this game again |
| `boom_arm`, `boom_start`, `boom_cancel`, `boom_stop`, `boom_seen` | see "Self-destruct mode" | the whole library at once (2.6.6) |
| `notify_test` (2.3.7) | – | records a `notice`, so every phone that listens shows a test message |

## Self-destruct mode (2.6.6)

Starts the entire library at the same time. Offered when `capabilities` contains `boom`; phones that may only look get `403` as usual.

1. `{"action": "boom_arm"}` → `{"ok": true, "token": "…", "seconds": 120, "open": 600, "count": 1284, "need_mb": 57780, "ram_free_mb": 9216, "ram_total_mb": 16384, "what": "idle", "real": 0}`.
   The PC's timer runs from now on, never less than 120 seconds. Show the warning and keep "Start" locked for `seconds`.
2. `{"action": "boom_start", "token": "…"}` works once, from `seconds` to `seconds + open` after arming. Too early, unknown, used up or
   without a token: `400` with `error`. The PC measures the time itself and forgets every token when the program restarts.
3. `{"action": "boom_cancel", "token": "…"}` when the person leaves the page. `{"action": "boom_stop"}` ends the mode at any time.
   `{"action": "boom_seen"}` puts the crash report away.

While it is on, `playtime_start`, `achievements_start` and `game_toggle` are refused.

**May a phone start it? (3.0.2)** `boom.phone` in the status says so; when it is missing (an older PC), it may. It is `false` until somebody
switches on `boom_phone` at the PC, and that goes for admin phones too: `/api/v1/settings` shows the switch, but locked (`only_pc`). `boom_arm` and `boom_start` then
answer `400` with `"denied": "boom_phone"` and a calming `error`. Do not even ask: show a green page (`boom_safe_title`, `boom_safe_text`) instead of the
warning. Stopping always works. Once a phone has armed the mode, the window of the PC shows the warning too, with the name of the phone and a
button that throws the key away.

**What starts (3.0.2):** `what` is `idle` (the library idles, `boom_warning` with `count`), `real` (all installed games really start, `boom_warning_real`
with `count`) or `both` (`boom_warning_both` with `count` and `real`). `real` counts the games that really start. A key only works for the `what` it was
made for: if the setting changes in between, `boom_start` is refused.

`GET /api/v1/status` has a `boom` object: `phase` (`""` = off, `clearing`, `running`, `stopping`), `count`, `ready` (the library is loaded),
`timer`, `what`, `real`, `phone`, `need_mb`, `ram_free_mb`, `ram_total_mb`, `cpu` (`-1` = unknown); while it is on also `running`, `starting`, `failed`, `waiting`, `peak`,
`last`, `seconds` and `log`. After a run there is `before`: `crashed`, `rebooted` (the whole PC went down, not only the program), `began`, `seconds`,
`peak`, `launched`, `total`, `last`, `ram_free_mb`, `end`, `log`. Show it when `crashed` is true.

## Phones and rights (2.5.7)

Announced as `phones` in `capabilities`, only on an encrypted line. Every phone has an ID and a secret of its own (32 random
bytes, base64url) instead of the code all phones share. That is what makes signing off a single phone possible.

**Bringing a key.** Paired as always (code or one-time code), the phone makes its secret itself and sends it once:

```jsonc
POST /api/v1/phones
{"do": "join", "secret": "<43 chars>", "name": "Tobi's Pixel", "model": "Pixel 9", "os": "Android 17", "patch": "2026-12-05", "app": "2.5.7"}
→ {"ok": true, "phone": {"id": "k3v9…", "role": "control", …}}
```

The same secret sent again is the same phone, so a lost answer does no harm. From then on the phone signs in with
`Authorization: SIA-PHONE <id> <8 digits>`; the digits are the [one-time code](#one-time-codes-totp) made from its own secret.
A phone whose name, system or app version changed sends `join` again with the same secret; the PC then shows the new facts (the iPhone
app does so since 2.7.3, the Android app since 2.8.7). `model` is the name the phone is sold under ("Galaxy S24 Ultra"), if the app knows it. `patch` (2.9.4, Android only,
optional) is the day of the security update as `YYYY-MM-DD`; anything else is ignored. A name given on the PC (`alias`) stays in front.
Phones paired before 2.5.7 do the same on their first contact, nobody has to scan again. A client that never joins keeps
working with the shared code and has the rights of `remote_new_role`.

**Rights** (`role`): `read` may look, `control` may also run commands, `admin` may also manage phones. New phones get
`remote_new_role` (`control` or `read`, never `admin`). Only the PC or an admin phone makes a phone an admin.

| Request to `/api/v1/phones` | Who | What it does |
| --- | --- | --- |
| `GET` | admin | `{"phones": […], "shared": {…}, "me": "<id>", "max": 32, "invite": {…}}` |
| `{"do": "leave"}` | every phone with its own key | signs this phone off |
| `{"do": "rename", "id", "name"}` | admin | another name; an empty one brings the phone's own back |
| `{"do": "role", "id", "role"}` | admin | other rights |
| `{"do": "remove", "id"}` | admin | signs that phone off; the ID `shared` renews the shared code |
| `{"do": "invite", "role", "minutes", "count"}` (2.8.8) | admin | makes an [invitation](#pairing-from-anywhere-272) for another phone |
| `{"do": "invite_end"}` (2.8.8) | admin | makes the invitation invalid |

A phone in the list: `{"id", "name", "own_name", "model", "os", "patch", "app", "role", "paired", "seen", "way"}`. `patch` is empty when the phone did not say it. `seen` and `paired`
are Unix times, `way` is how it came last. `shared` stands for browsers and older apps that use the shared code.

**Letting another phone in** (2.8.8): `invite` lets an admin phone pair another one while nobody is at the PC. `role` is `read` or `control`,
never `admin` (`400`, `invalid`), so a photo of the QR code makes nobody an admin; `minutes` is 1 to 1440 and `count` 1 to 32. What is left out
comes from the settings of the PC. The answer is `{"ok": true, "invite": {…}}`, the same object that `GET` has:

```jsonc
{"why": "", "link": "https://<mailbox>/#a=<access>&i=<key>", "role": "read", "until": 1766760000, "left": 1, "minutes": 10, "count": 1}
```

`link` goes into the QR code and is empty while there is no invitation; `left` is how many phones it still lets in, `minutes` and `count` are
what the PC would take by itself. `why` is the reason why there can be none, for example no mailbox; `invite` then answers `409` with
`"code": "road"`. There is one invitation at a time, no matter who made it. It is void as soon as the phone that made it is signed off or no
admin any more. An older PC sends no `invite` at all, so hide the button there.

Signing a phone off, or taking rights away from it, also renews the shared code where the phone could use it to get back in.
Phones with a key of their own do not notice.

**Signed off:** the phone gets `401` with `{"error": "signed out", "signed_out": true}`, but only if its one-time code is right;
everybody else gets the usual `401`. It should say so kindly, stop asking and offer to pair again. **Not allowed:** `403` with
`{"ok": false, "error": "<text>", "role": "read", "denied": "only_read"}`. Other errors carry a `code`: `invalid`, `unknown`
(`404`), `full` (`409`, too many phones), `busy` (`429`, too many new phones in a minute), `invite` (`410`, the invitation
is used up, expired or was replaced by a new one).

## Settings of the program (2.9.8)

Announced as `settings` in `capabilities`, only on an encrypted line. The PC describes its settings completely, in the language
the phone asks for (`lang`), so the app only draws them and a new setting needs no new app. `me.settings` in the status says
whether this phone may change them. That takes the right `control` while `remote_control_settings` is on, otherwise `admin`.

| Question | Answer |
|---|---|
| `GET /settings?lang=de` | `{"ok", "change", "admin", "hidden", "areas": [{"title", "groups": [{"key", "title"}]}]}`; `hidden` counts the pages only admin phones see |
| `GET /settings?group=run&lang=de` | `{"ok", "key", "title", "hint", "change", "sections": [{"title", "hint", "advanced", "items"}], "rest"}`; `rest`: the window has tables, sign-ins or buttons there as well |
| `GET /settings?q=words&lang=de` | `{"ok", "found": [{"key", "title", "items"}], "more"}` |

```jsonc
{"key": "tripwire_minutes", "kind": "number", "name": "…", "hint": "…", "lock": "", "on": true,
 "value": 60, "default": 120, "default_text": "120", "low": 30, "high": 1440, "step": 1, "digits": 0}
```

- `kind`: `switch`, `number`, `choice` and `multi` (with `choices: [{"v", "text"}]`), `text`, `ids` and `words` (one string),
  `secret` (only `set: true/false`, never the value) and `note` (`text`, `warn`). Show an unknown kind, but do not let it be changed.
- `lock`: why it cannot be changed from here, `pc`, `admin`, `look` or `long`; empty when it can. `on: false`: another setting makes it do nothing.

**Buttons and the rest of a page** (3.1.5): an app that knows them adds `parts=1` (in a `POST`: `"parts": true`). Then a page also holds
`{"kind": "action", "key": "net:net_check", "name", "lock"}`, a button, and `{"kind": "pc", "name", "text"}`, what of it exists only on the PC.
The menu then lists pages without a single option too, and `rest` is always `false`. `POST /settings {"action": "net:net_check", "lang"}` presses
the button and answers with the page and a `message`; `404 unknown` for anything that is not offered, and the same rights as for a change.
Keys, sign-ins, deleting and exporting are never buttons here. The page `look` is the design of the PC; it can be managed, but it is never shared.

**Save button** (3.1.6): an app that has one adds `saves=1` (in a `POST`: `"saves": true`). An option that builds the running list anew then carries
`"save": true`, and the app keeps such a change to itself until the person saves. `POST /settings {"try": {key: value}, "group": page, "lang"}` answers
with the page as it would look, stores nothing, and names in `open` which of the values differ from the PC. `{"values": {key: value}, "group": page}`
stores all of them in one go or, if one is refused, none; the running games then stop once and begin again (`run_save_restart`: `all` or `needed`), and
`message` says so. Only options with `save` are taken here (400 otherwise). An app without `saves` changes them one by one, as before.

**The Playtime plan** (3.1.7): the page `run` holds a plan made of blocks. `plan_active` says which plan runs, its other choices (`new:mix`, `new:empty`, …)
make a new one. The options of a block have keys such as `plan.plan1.b2.goal` (plan, block, option); they all carry `"save": true` and go through `try` and
`values` like any other. Drop the waiting `plan.*` values when the person picks another plan. An app that can move blocks adds `steps=1` (in a `POST`:
`"steps": true`). Then the page also has `{"kind": "action", "step": "up", "key", "value", "save": true, "name", "lock"}` with `step` = `up`, `down`,
`drop`, `add` or `gone` (delete the plan): a button that puts `value` under `key` among the values to save. Such an app gets this page from its
Playtime page, so the menu leaves the group out. `{"action": "plan_dice:plan_roll"}` rolls the random hours again. The older keys
(`target_mode`, `skip_above_hours`, `playlist_active`, …) still work for `config set` and older apps: the plan follows them.

**Change one:** `POST /settings {"key", "value", "lang"}` answers with the page as it is now, sometimes with a `message`. If the
PC wants to be sure first, it answers `{"ok": true, "ask": "question"}` and nothing has changed: ask the person, then send the same with `"sure": true`.
Errors are `{"ok": false, "error", "code"}` with `invalid` (400), `only_admin` and `no_settings` (403), `unknown` (404), `only_pc` and `busy` (409).

## Messenger (2.5.8)

The PC is the post office: it hands sealed letters on and cannot open those between two phones. Announced as `chat` in
`capabilities`, only on an encrypted line and while the messenger is switched on. Every device is one member: the PC has the ID
`pc`, a phone its ID from [Phones and rights](#phones-and-rights-257). A client with the shared code cannot take part (`403`).

| Call | Body | Answer |
| --- | --- | --- |
| `GET /api/v1/chat/people` | – | `{"me": "k3v9…", "days": 14, "write": true, "card": {…}, "people": [{"id", "name", "kind": "pc"/"phone", "card"}]}` |
| `POST /api/v1/chat/hello` | `{"card": {…}}` | shows the own card, answers like `people` |
| `POST /api/v1/chat/send` | `{"to", "n", "l", "quiet"}` | `{"ok": true, "refused": ""}` |
| `GET /api/v1/chat/box` | – | `{"letters": [{"q": 7, "from": "pc", "l": "…"}]}`, at most 40, oldest first |
| `POST /api/v1/chat/got` | `{"q": [7]}` | removes letters that are safely stored |

`n` is a random number of the letter: sent twice it arrives once. `quiet` letters (read receipts and the like) ring nobody.
`refused` is `rights`, `unknown`, `letter` or `full`: such a letter need not be sent again. Any other failure means: keep it and
try later. `403` with `"denied": "chat"`: switched off, or not over this way. New letters show up as the event `chat`, without any
content; `to` holds the IDs it concerns.

**Card.** `{"s", "k", "t", "g"}`: public signing key (Ed25519), public letter key (X25519), Unix time of the letter key, and the signature
over `"sia-chat-v1|key|"` + letter key (bytes) + `t` (as decimal text). All binary values are base64url without padding.
The first signing key of a device is trusted. A changed one must be accepted by the user, and until then nothing is sent to that device.
The safety number (60 digits) lets people compare the signing keys of two devices.

**Letter.** `base64url(0x01 | SHA-256(letter key)[:8] | enc (32) | ciphertext)`, sealed with HPKE (RFC 9180, base mode, DHKEM X25519 with
HKDF-SHA256, AES-256-GCM) for exactly one device, `info` = `"sia-chat-v1|letter|"` + signing key of the sender + signing key of the reader,
at most 9000 bytes. Inside: an Ed25519 signature that covers both devices and the letter
key, then the content as JSON, padded to 256 bytes. The letter key is replaced every 1, 7 or 30 days; old ones are thrown away as soon as no
letter can be waiting for them. Exact bytes: `src/steam_idle/chat_letters.py` and the test cases in `tests/fixtures/shared/chat_vectors.json`.

**Content** (`k`): `text` with ID `i`, text `x` (up to 4000 bytes), `sec` (covered), `burn` (seconds after reading) and time `t`;
`read` and `del` with `ids`; `group` with `name`, members `m` and number `rev` (only from the founder); `leave`; `sync` and `gset` see below. `c` names the chat: empty for
two, `g:` and 16 hex digits for a group. A group letter is sealed once for every member.

### The same settings everywhere (2.9.5, beyond the messenger 2.9.7)

Devices that agree to it form a circle and keep their settings in step. The PC is one of them, not the master; every
letter is sealed like a message. Two more kinds of content, both with the time `t`:

| `k` | Fields | Meaning |
| --- | --- | --- |
| `sync` | `on`, `since`, `v`, `w`, `g`, `m`, `to` | offer, answer and every later change |
| `sync` | `on`: `false` | the sender does not take part (any more) |
| `gset` | `c`, `name`, `ids` | asks the founder of the group `c` to change it |

- `v` holds the values as texts, `w` for each of them the Unix time of the last change. Names: `note`, `receipts`, `secret`, `burn`, `keep`,
  `keys` everywhere, `shade` on both phones and `shots` only on Android. A name is `[a-z]{1,16}(_[a-z]{1,16})?`, a value `[a-z0-9_-]{0,16}`, and there are at
  most 72 (before 2.9.7: no underscore, 24). What a client does not know it keeps and passes on; what is malformed it leaves out.
- **Names with an underscore** (2.9.7) are the settings beyond the messenger: a topic the user can leave out, and the setting. All devices:
  `news_others`, `news_tests`, `net_ask`. PC and Android: `update_told`, `update_back`. Phones: `note_game`, `note_done`, `note_stop`,
  `note_standby`, `note_free`, `note_start`, `note_news`, `road_way`, `log_lines`, `log_source`, `log_every`, `log_replay`, `log_speed`,
  `ping_count`, `ping_jokes`, `ping_both`, `ping_dir`, `ping_period`, `net_share`, `app_maker`, `voice_button`, `voice_ask`, `voice_lang`
  (lower case: `pt-br`), `voice_auto`, `voice_local` (3.1.1), and since 3.1.4 also
  `island_*` (what the live progress shows), `app_refresh`, `app_confirm`, `app_rank`, since 3.7.1 `app_live` (`on`, `home` = only on the direct way, `off`). Android: `line_*`, the other `update_*`.
  iPhone: `app_tell`. Never shared: design, colours, sizes, the name of a device, what belongs to
  one PC, folders, and anything secret.
- **Asked once more** (2.9.7): a device that agreed when there was only the messenger treats names with an underscore like settings it keeps
  to itself (it still stores them and passes them on) until the user says yes to them too. It asks as soon as the circle has such a value.
  Starting or joining a circle with 2.9.7 is a yes to everything.
- A device that lacks something or has an older value gets the full state, but only once per state: 2.9.5 drops names with an underscore and would
  otherwise be told for ever. What counts is the newest `w` here at the time it was last told.
- **On from the start** (3.1.5): the PC invites its paired phones by itself while `remote_sync_phones` is on, but only those that may change its
  settings. A phone says yes to its own PC (`pc`) by itself if nobody there ever said no. It keeps what was set before, shows one notice, and
  *undo* leaves the circle and puts the old values back. Phones never do this with each other, an older app asks as before, and the letters are the same.
- **The later change wins** by (`w`, `v`), so all of them arrive at the same result in any order. An own change gets the time
  `max(now, old + 1)`.
- `since` is when the circle began. Where two circles meet, the values of the older one apply; whoever is new adds only values the circle does not have yet.
- `m` lists the members with their signing keys. One yes on a device is a yes to the whole circle: later offers from members with the same key are
  accepted without asking. `to` names everybody who gets this letter, so that nobody passes it on to them again.
- An offer from outside the circle waits for the user. Nothing changes on that device before the yes. An offer whose `t` is not later than the
  last no is ignored. Only the first offer rings, every other letter is `quiet`.
- After a new key (`people` shows another `s`) the device counts as a stranger and is asked again. If nothing was sent for longer than `days`,
  everybody gets the full state once more, because letters may have expired.
- `g` says that the sender lets others change its groups. `gset` counts only if both take part, both share their groups, the sender is in the
  group, and the receiver founded it. The founder then sends the usual `group`. `ids` also names members the sender cannot write to itself.
- A phone with several PCs has one circle per PC but only one set of settings. A value from one PC goes to the others with its original time.

All three clients replay the same recording, `tests/fixtures/shared/chat_sync_play.json`, written by `packaging/gen_chat_sync_play.py`.

**What the PC still learns:** who writes to whom, when, and roughly how much. It also hands out the cards, so a manipulated PC could
slip in a wrong first key. Comparing the safety number uncovers that.

## Native app checklist

Both phone apps in `mobile/` follow these steps (`android-native`: `core/`, `AppModel.kt`, `watch/`; `ios-native`: `Core/`). For development without Steam, `python mobile/tool/fake_pc.py` runs the real Python server with made-up games.


1. Scan the QR code → host, port, code (and `fp`, `s`). Call `ping` over HTTPS with the pinned fingerprint, check `api == 1`.
2. Store host, port and code securely; several PCs are fine.
3. Follow `status` with [`known` and `wait`](#live-pages-known-and-wait-371) while visible, or poll it every few seconds if there is no `rev`; `events` in the background for notifications.
4. Show buttons only for actions listed in `capabilities`.
5. Ask the user before `achievements_start` and send `confirm: true`.

## Certificate renewal

Setting *New certificate* (`remote_cert_renew`): `never`, `start` (at every program start, default) or `interval` (every `remote_cert_every` `days`/`weeks`; checked every 10 minutes while running). A new certificate means a new fingerprint. Paired phones take it over without scanning again:

1. The pinned fingerprint does not match → the app stops (no data sent).
2. It asks `GET /api/v1/cert` (certificate check skipped for this one call) and gets `fingerprint` and `proof`.
3. It checks that `fingerprint` is the certificate it just saw and that `proof == HMAC-SHA256(secret, "sia-cert-v1|" + fingerprint_hex_lowercase)` (constant-time). Only the real PC knows the pairing secret, so an attacker cannot make a valid proof.
4. Then it stores the new fingerprint and repeats the call. Without a secret, or with a wrong proof, the app shows *certificate changed – scan the QR code again*.

Pairing by typing the address: the app reads the certificate, shows its fingerprint (`AB12 CD34 …`, the PC shows the same in *Settings → Phone remote*) and asks the user to compare; after pairing it fetches the secret from `/api/v1/pairing`.

## One-time codes, stored secrets and finding the PC again (1.2.2)

### One-time codes (TOTP)

- Capability `otp`. Instead of `Bearer <CODE>` a client may send `Authorization: SIA-OTP <8 digits>`.
- The code is TOTP as in RFC 6238: HMAC-**SHA256**, step 30 seconds, 8 digits, key = the pairing secret `s` as UTF-8 bytes (not base64-decoded). The PC accepts the steps now−1, now and now+1 and compares in constant time.
- `ping` and every `401` answer carry `"time": <unix seconds>`. A client keeps `time − its own clock` per PC and uses it for the next code, so a phone with a wrong clock still works.
- The `401` answer also carries `"otp": true|false`. `false` means the PC has no pairing secret (very old setups); the client then falls back to `Bearer <CODE>`.
- `Bearer <CODE>` keeps working (browser page, older apps); the lock after 10 wrong tries counts both kinds.
- Test vectors shared by all three implementations: `tests/fixtures/shared/otp_vectors.json` (plus the RFC 6238 SHA-256 vectors).

### Pairing secret / own password

- New pairings get a random 128-character password from `ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789-_.~`. The user may set an own one: 16–128 visible ASCII characters (33–126). Secrets of older versions (43 characters base64url) stay valid.
- In the pairing link `s=` is percent-encoded (`quote(safe="")` / RFC 3986 unreserved characters stay as they are). Clients must decode it.

### Stored encrypted (Windows)

`api_key`, `itad_key`, `igdb_client_secret`, `remote_token`, `remote_pair_secret` and `ai_key` are written to `config.json` as `dpapi1:<base64>`: `CryptProtectData` with the user's Windows login, entropy `SteamIdleAutomation/config-secrets/v1`, no UI. Both PC programs read each other's values; a value that cannot be opened (copied from another PC or user) is treated as empty and logged. Linux/macOS keep plain text. Phone apps keep their pairings in Keystore / Keychain.

### Finding the PC again (UDP discovery)

Capability `discover`. Used by the phone app when a paired PC stops answering (at most once per minute per PC):

1. The phone sends a UDP broadcast to `255.255.255.255:<remote port>`: `SIA-DISCOVER/1`, padded with spaces to at least **64 bytes** (shorter requests are ignored, so the answer is never larger than the request).
2. A PC with remote control on and a pairing secret answers from the same port with compact JSON: `{"sia":1,"port":8765,"id":"<16 hex>","tls":true}`. `id` = first 16 hex characters of `HMAC-SHA256(secret, "sia-pc-id-v1")` – it identifies the pairing without revealing anything. At most 5 answers per second.
3. The phone compares `id` with the one it computes from its own secret and switches to the sender's address. Certificate pinning and the one-time code still apply, so a fake answer leads nowhere.

iOS needs the multicast entitlement for broadcasts; sideloaded apps may not have it, so there the user types the new address.

## On the road: the mailbox (2.1.6)

PC and phones meet at a small relay in the user's **own** Cloudflare account: a Worker with one SQLite Durable Object, one Worker per PC (`src/steam_idle/relay_worker.js`). It passes sealed letters on and keeps none. Both PC programs and both phone apps use the same format; `tests/fixtures/shared/relay_vectors.json` holds the shared test cases.

### `GET /api/v1/relay`

How a phone learns the way. It asks at home, over the encrypted line only; the capability `relay` in `ping` says that the PC knows this call.

```json
{ "enabled": true, "encrypted": true, "url": "https://steam-idle-relay-ab12c.example.workers.dev", "access": "<43 chars>", "key": "<43 chars>" }
```

`access` opens the mailbox for phones, `key` seals the letters. Both are 32 bytes in base64url without padding. With `"enabled": false` the phone forgets the way. The key of the PC itself is never handed out; the phone's `access` is made from it. Since 2.5.7 (mailbox version 3) it is different for every phone:

```
name   = first 8 bytes of SHA-256("sia-relay-name|" + phone ID)
access = base64url(name | first 24 bytes of HMAC-SHA256(PC key, "sia-relay-phone-v2|" + name))
```

The mailbox can check that by itself, and the PC tells it which names are signed off. The shared code has a name there as well (`shared|` and a random number in place of the phone ID). A mailbox of version 1 or 2 knows only one
`access` for all phones, `base64url(HMAC-SHA256(PC key, "sia-relay-phone-v1"))`; the PC then asks its user to set it up once more.

### The mailbox

| Call | Who | Meaning |
| --- | --- | --- |
| `GET /pc` | PC | WebSocket; text `ping` is answered with `pong`. A new PC connection replaces the old one (close code `4001`) |
| `POST /call` | phone | one letter in the body, the PC's letter as the answer |
| `GET /phone` (version 2) | phone | WebSocket that only listens: `pc:1` / `pc:0` (is the PC connected?) and `ring` (there is news). At most 16 phones; the oldest line is closed with `4002` |
| `GET /live` (version 4) | phone | WebSocket for a page somebody is looking at, see below. At most 32; the oldest line is closed with `4002` |
| `POST /device` (version 2) | iPhone | registers for Apple's push, see below |
| `GET /health` | both | `{"relay": 1, "version": 4, "pc": true, "push": false}`; `push`: Apple's key is there |

All with `Authorization: Bearer <access>`. Answers: `404` wrong or missing access, `410` this phone was signed off (version 3), `409` the PC cannot open the letter, `413` too large, `429` daily limit, `503` PC not connected, `504` PC did not answer in time. Phones follow no redirects.

### An open line for live pages (version 4 of the mailbox, 3.7.1)

`/call` costs one of the 100,000 requests a free Cloudflare account has per day, every time. A question every second would use up most of them. Over `/live` letters travel as WebSocket messages instead. Cloudflare counts twenty incoming ones as one request and outgoing ones not at all.

| Direction | Message | Meaning |
| --- | --- | --- |
| phone → mailbox | tag (8 bytes) + letter | a question; the phone picks the tag |
| mailbox → phone | tag (8 bytes) + 1 byte + letter | the answer. The byte: `0` a letter follows, `1` the PC cannot open the letter, `2` the PC is not connected |
| mailbox → phone | text `pc:1`, `pc:0` | the PC's line is there, or gone |
| both | text `ping` → `pong` | is the line alive? This does not wake the mailbox |

- The letters are the same as for `/call`, sealed in the same way. A phone needs one line for all its questions.
- The apps open it when a page is shown on the road, and hang up after 30 seconds without a question.
- If the line breaks, a `GET` is asked once more through `/call`, without waiting. A `POST` is not.
- A mailbox of version 1 to 3 answers `404`. The phone then uses `/call` and does not wait for news; the PC asks its user to set the mailbox up once more. The keys stay, no phone has to be paired again.
- **The PC keeps an eye on the limit.** It counts the messages of the day (UTC, as Cloudflare does) and slows live pages down: 1 second between two answers, 5 seconds from 50,000 messages on, 30 seconds from 70,000 on. Cloudflare's page does not say whether the free limit counts twenty messages as one as well, so these numbers hold even if it does not.

### News on the road (version 2 of the mailbox, 2.3.7)

When something happens, the PC sends the text `ring kind,kind` (the kinds of the new events, nothing else) over its line. The mailbox passes `ring` on to every phone on `/phone`, without the kinds. The phone then fetches the events with a sealed letter through `/call`, as always. So Cloudflare learns that something happened and of which kind, but no names and no numbers.

A mailbox of version 1 keeps working and answers `404` on `/phone`. The PC then asks its user to set it up once more. The two keys stay, so no phone has to be paired again.

### Apple's push (optional, only with your own key)

An iPhone sleeps and cannot hold a line. If the owner of the mailbox adds the three secrets from [`docs/APPLE.md`](APPLE.md), `push` in `/health` is `true` and the app registers:

```json
{ "id": "<the app's own name for this PC>", "token": "<device token, hex>", "texts": { "game_finished": "A game has reached its target." } }
```

`texts` holds the wanted kinds with a general text in the phone's language. Empty `texts` make the mailbox forget the phone, and so does signing it off (version 3: the entry belongs to the phone's `access`). At most 8 phones; without the secrets the answer is `409`. On `ring` the mailbox sends that text through Apple. The push also wakes the app, which fetches the sealed news and puts them in its place.

### The letter

`0x01 | nonce (12 bytes) | AES-256-GCM ciphertext and tag`. Keys: `HKDF-SHA256(key, salt = SHA-256(pairing secret), info = "sia-relay-v1|up")` for phone → PC, `…|down` for PC → phone. Additional data: `sia-relay-v1|ask` for a question, `sia-relay-v1|answer|` + the nonce of the question for its answer, so an answer cannot be passed off as another one. Since 2.5.7 a phone with a key of its own puts its own secret in the place of the pairing secret, also for finding the PC again and for the proof of `cert`. The pairing secret never travels through the mailbox. A phone that was never paired can only make a valid letter with an [invitation](#pairing-from-anywhere-272), and only to be paired.

```json
{ "v": 1, "t": 1766500000, "m": "POST", "p": "/api/v1/action", "b": { "action": "playtime_stop" } }
{ "v": 1, "t": 1766500001, "s": 200, "b": { "ok": true } }
```

`t` may differ by 120 seconds. Special statuses: `408` the clock is off (set it by the answer's `t`, send once more), `409` this letter was used before, `403` switched off on the road (`remote_relay_actions`, `_login`, `_log`).

### Pairing from anywhere (2.7.2)

*Settings → Phone remote → At home and on the road*, `steam-idle relay pair` or, since 2.8.8, an [admin phone](#phones-and-rights-257) makes an **invitation** and shows it as a QR code. It needs a mailbox of version 3.

```
https://<mailbox>/#a=<access>&i=<key>
```

`access` opens the mailbox under a name of its own (`invite|` and the invitation's ID in place of the phone ID), `key` is made only for this invitation. Both are 32 bytes in base64url. They stand behind the `#`, so a browser would not send them to anybody. Neither the pairing code nor the pairing secret nor the `key` of the other phones is in it.

The phone makes its own secret and sends one letter, sealed with `HKDF-SHA256(key, salt = SHA-256(access), …)`:

```jsonc
POST /api/v1/phones
{"do": "join", "secret": "<43 chars>", "name": "Tobi's Pixel", "model": "Pixel 9", "os": "Android 17", "app": "2.7.2"}
→ {"ok": true, "phone": {"id": "k3v9…", "role": "control", …},
   "pc": {"name": "GAMING-PC", "host": "192.168.1.5", "port": 8765, "fp": "<fingerprint, hex>", "relay": {…}, "road": "6f1c0a52be93", "friends": true, "friend_ach": true, "night": true, "paid": true, "wishes": true, "saves": true, "level": true, "steam_check": true, "shots": true, "shot_pics": false, "room": true, "diary": true, "trophies": true, "pile": true, "gone": true, "addons": true, "launch": true, "players": true, "cloud": true, "jotter": true, "shops": true, "companions": true, "mods": true, "downloads": true}}
```

`relay` is the answer of `GET /api/v1/relay` for this phone, `host` may be empty. From then on it is a phone like every other one, with rights and a key that can be taken away. It never learns the shared code, so it must not accept a certificate proof made with an empty secret.

- Any other request with an invitation gets `403`.
- It ends after `remote_invite_minutes` (10), lets in `remote_invite_phones` (1) and is void as soon as a new one is made, *End* is pressed or the pairing code is renewed. `remote_relay_pair` switches all of this off.
- The same secret sent again is the same phone, so a lost answer does no harm.
- An expired invitation is unknown to the mailbox: `404`. One that is used up answers `410` with `"code": "invite"`.

### Which way a phone takes

1. The way that worked last counts for 60 seconds.
2. Otherwise it knocks at the PC directly (`ping`, 2.5 s). If the PC answers, the call goes directly, else through the mailbox. While the mailbox is in use, the app looks for the direct way in the background.
3. A `GET` that fails directly is asked again through the mailbox. A `POST` is **never** sent twice.
4. In the mailbox a live page goes over the open line (`/live`), everything else over it as well if it is open, else through `/call` (3.7.1).
