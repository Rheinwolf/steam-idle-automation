# Command line & server mode ⌨️

Start, stop and watch everything by typing commands, or let the program run without a window, for example on a home server. Steam must run there and be logged in. Only this computer and your user account can use it.

Think of the window as the dashboard of a car. The command line is the remote key, and the server mode is the same engine without a dashboard.

> Python program only (since 1.5.5), Windows, macOS and Linux. It uses the same settings and the same progress as the window.

## Where is the command?

*Settings → Command line & server mode* shows the exact line for your computer. In general:

| | Command |
|---|---|
| Windows (in the program folder) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (from the source code) | `python -m steam_idle.cli status` |

## Commands

| Command | What it does |
|---|---|
| `steam-idle status` | shows what runs, how far it is and when it will be done |
| `steam-idle start playtime` | starts playtime |
| `steam-idle start achievements --yes` | starts unlocking achievements, only with `--yes` |
| `steam-idle stop` | stops one function or everything |
| `steam-idle game 220` | starts a single game, or stops it when it runs |
| `steam-idle slots 10` | idles 10 games at the same time |
| `steam-idle list` | lists the games; also `running`, `open`, `done`, `checked` |
| `steam-idle log` | shows the latest log lines |
| `steam-idle remote on` | switches the phone remote on, shows address, code and QR code |
| `steam-idle relay show` | phone remote on the road: also `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR code that pairs a phone from anywhere (`--no-qr`: only the link) |
| `steam-idle notify-test` | test message to Discord, Telegram, Home Assistant or your own address (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | lists the paired phones; also `role`, `rename` and `remove` for a single one |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | lists settings, or changes one |
| `steam-idle check` | checks Steam, login and data folder |
| `steam-idle quit` | ends the server mode and closes its games cleanly |

`--json` prints the answer for scripts, `--help` explains every command.

## Exit codes for scripts

| Code | Meaning |
|---|---|
| 0 | done |
| 1 | refused, or an error happened |
| 2 | wrong command |
| 3 | neither the window nor the server mode is running |
| 4 | Steam is not there or nobody is logged in |
| 5 | the program is already running |

## Server mode: no window at all

Steam must be open and signed in on this computer. Then:

```bash
steam-idle serve playtime
```

Everything else comes from the settings; `steam-idle serve --help` lists the options for a single run. If Steam closes or signs out, the server pauses and carries on by itself afterwards. *Ctrl+C* or `steam-idle quit` ends it cleanly.

`steam-idle serve playtime --playlist "Name"` starts a playlist by its name. `paid` takes only paid games, `library` the whole library. (2.0.8) `free` takes only free games, `free-first` and `paid-first` one kind after the other. `touch` plays every game for a few minutes. (3.0.3)

Start by itself on Linux: save this as `~/.config/systemd/user/steam-idle.service`, then run `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Download [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) and start it with `docker compose up -d`.
2. `docker compose logs` shows the password of the browser window.
3. Open `http://localhost:6080/vnc.html`, agree to the installation of Steam and sign in yourself, with “Remember me”. The program never does these steps for you and never sees your password.
4. From now on it works by itself. Look with `docker compose exec steam-idle steam-idle status`.
5. Update: `docker compose pull && docker compose up -d`. Steam, sign-in and progress stay in the volume.

## What does not work

- **Not tested with a real account:** start, Steam window, sign-in page and clean stop are tested in the container. Signing in and idling there are not, because the developers' test machine has no Steam account.
- Without Steam nothing works: Steam itself must run and be signed in, on a server too. Sometimes Steam wants a new sign-in, then step 3 is due again.
- Free Packages and trading cards need the window, because they use a sign-in in the browser.
- The image needs an x86-64 processor. A Raspberry Pi cannot run it.
- Steam builds its own sandbox, so the container needs `seccomp=unconfined` (on Ubuntu 24.04 also `apparmor=unconfined`). That makes the container's walls a little thinner.

## Safety

- Only this computer and your user account can use the command line.
- Unlocking achievements needs `--yes` every time and can be forbidden completely in the settings.
- Never open port 6080 to the internet: whoever gets in sits in front of your Steam account. From another computer use `ssh -L 6080:localhost:6080 user@server`.
- Keys and passwords are never shown. Enter one with `steam-idle config set KEY --stdin`, so it does not end up in the command history.
