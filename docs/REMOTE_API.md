# Phone remote – API v1

Both programs (Python/Tkinter and Flutter/Dart) serve the same page and the same JSON API, so one phone remote works with either of them. This file is the contract for every client: the built-in web page and the phone app for Android and iPhone (`mobile/`, since 3.0.8).

**Stability promise:** inside API version 1, fields and endpoints are only ever *added*. A client must ignore fields it does not know. Anything that would break a client raises `api` to 2 and moves to `/api/v2/`. New features are announced in `capabilities` (see `/api/v1/ping`), so a client can show a button only when the PC can do it.

## Turning it on

Settings → *Phone remote* → *Turn on*. The PC shows a QR code, an 8-character pairing code (`K7QM-3XRP`) and its addresses. Default port `8765` (allowed 1024–65535). Config keys in `config.json`: `remote_enabled` (default `false`), `remote_port`, `remote_token`.

## Pairing (QR code / link)

```
http://<ip>:<port>/?t=<CODE>
```

- `<CODE>`: 8 characters from `ABCDEFGHJKMNPQRSTUVWXYZ23456789` (no 0/O, 1/I/L). Clients may accept it with dashes, spaces or in lower case; the server normalises it (upper case, letters and digits only).
- The web page stores the code in `localStorage` and removes `?t=` from the address bar. A native app should keep it in the platform's secure storage (Keychain / Keystore) together with host and port.
- *New code* on the PC invalidates every paired phone at once.

## Transport and security

- Plain HTTP on all IPv4 interfaces. In the home network that is enough for a pairing code; on the road use **Tailscale** (WireGuard, encrypted). Tailscale addresses (`100.64.0.0/10`) are labelled on the PC.
- Every `/api/v1/*` call except `ping` needs `Authorization: Bearer <CODE>`. The comparison is constant-time.
- After **10 wrong codes** from one address, that address gets `429` for **60 seconds**.
- CORS: `/api/` answers `OPTIONS` preflights and sends `Access-Control-Allow-Origin: *`, `Access-Control-Allow-Headers: Authorization, Content-Type`, `Access-Control-Allow-Methods: GET, POST, OPTIONS`. (The code is still required; CORS only lets a client from another origin ask.)
- POST bodies: JSON, at most 4 KB.

## Endpoints

| Method | Path | Auth | Answer |
| --- | --- | --- | --- |
| GET | `/` | – | the web page |
| GET | `/icon.png` · `/manifest.webmanifest` | – | icon and PWA manifest (home screen) |
| GET | `/api/v1/ping` | – | who is this PC (see below) |
| GET | `/api/v1/status` | ✔ | everything the overview shows |
| GET | `/api/v1/games?list=…` | ✔ | one page of a list |
| GET | `/api/v1/log?n=100` | ✔ | `{"lines": […]}`, newest first (`n` 1–1000) |
| GET | `/api/v1/events?since=N` | ✔ | events after sequence number `N` |
| POST | `/api/v1/action` | ✔ | run a command |

Errors: `{"error": "…"}` with `400`, `401` (wrong code), `404`, `413`, `429`, `500`.

### `GET /api/v1/ping`

```json
{"app": "python", "version": "3.0.0", "api": 1, "name": "GAMING-PC",
 "capabilities": ["status", "games", "log", "events", "action:playtime_start", "…"]}
```

`app` is `python` or `flutter`. Use it to recognise a PC before pairing and to check `api`.

### `GET /api/v1/status`

```json
{
  "api": 1, "app": "python", "version": "3.0.0", "host": "GAMING-PC", "time": 1766000000,
  "library": {"total": 1532, "loading": false, "source": "Steam Web API"},
  "playtime": {"running": true, "standby": false, "slots": 32, "active": 32, "open": 410,
               "done": 1100, "total": 1510, "progress": 0.73, "eta": "3 d 4 h", "eta_sub": "…"},
  "achievements": {"running": false, "standby": false, "slots": 4, "active": 0, "open_games": 12,
                   "unlocked": 3400, "total": 5100, "eta": "–", "eta_sub": ""},
  "free": {"running": false, "available": true, "waiting": 0, "claimed": 120, "skipped": 3,
           "total": 123, "claimed_session": 0, "pause_reason": "", "pause_until": null},
  "active": [{"appid": 440, "name": "Team Fortress 2", "mode": "playtime", "state": "running",
              "hours": 25.4, "target_hours": 26.0, "progress": 0.97,
              "ach_unlocked": 0, "ach_total": -1, "ach_tab": "open"}]
}
```

`eta` and `eta_sub` are already translated into the PC's language; everything else is language-neutral.

### `GET /api/v1/games`

Query: `list` = `playtime` | `achievements` | `free`, `filter`, `q` (name or app ID), `offset` (default 0), `limit` (default 50, max 200).

| list | filter values |
| --- | --- |
| playtime | `all`, `running`, `open` (running + queued), `done` |
| achievements | `all`, or an achievements tab: `open`, `done`, `checked`, `skipped` |
| free | `all`, `waiting` (waiting + claiming), `claimed`, `cooldown`, `skipped` |

Answer: `{"total": 410, "offset": 0, "items": [ … ]}`. Playtime and achievements items look like the `active` entries above; `state` is `running`, `queued`, `done` or `excluded`. Free items: `{"appid", "subid", "name", "state", "detail", "achievements"}` with `state` `waiting`, `claiming`, `cooldown`, `claimed` or `skipped`.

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
| `game_finished` | `appid`, `name`, `mode` |
| `free_claimed` | `count` (new), `total` (this run) |

This feed is what a native app turns into push notifications.

### `POST /api/v1/action`

Body `{"action": "…", …}`. Answer `{"ok": true, "message": "…"}` or `{"ok": false, "error": "…"}` (HTTP 400). `message` is translated. When the PC would normally ask in a dialog, the dialog is not shown and its text comes back as `error`.

| action | body | note |
| --- | --- | --- |
| `playtime_start` / `playtime_stop` | – | |
| `achievements_start` | `"confirm": true` | required: unlocks real achievements; without it → `confirm required` |
| `achievements_stop` | – | |
| `free_start` / `free_stop` | – | needs the Steam login set up on the PC |
| `library_reload` | – | |
| `set_playtime_slots` | `"value": 1–32` | parallel playtime games |
| `game_toggle` | `"appid": 440` | starts one game for playtime, or stops it if it runs |

## Native app checklist

The phone app in `mobile/` follows these steps (`lib/api/`, `lib/app_state.dart`, `lib/background.dart`). For development without Steam, `python mobile/tool/fake_pc.py` runs the real Python server with made-up games.


1. Scan the QR code → host, port, code. Call `ping`, check `api == 1`.
2. Store host, port and code securely; several PCs are fine.
3. Poll `status` every few seconds while visible; `events` in the background for notifications.
4. Show buttons only for actions listed in `capabilities`.
5. Ask the user before `achievements_start` and send `confirm: true`.

## Planned: encryption (TLS with certificate pinning)

Next step, announced through a new capability so old clients keep working: the PC creates its own TLS certificate on first start and also listens with HTTPS; the QR code then carries the certificate's SHA-256 fingerprint (`&fp=…`) and the phone accepts only that certificate (pinning). TLS encrypts with AES-256-GCM, so nobody on the same Wi-Fi can read or change the traffic. For the road, a private tunnel (Tailscale / WireGuard) stays the recommendation instead of opening a port to the internet.
