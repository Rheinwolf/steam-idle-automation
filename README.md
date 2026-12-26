# <img src="assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-17-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 **Translations:** [Deutsch](docs/i18n/de/README.md) · [Français](docs/i18n/fr/README.md) · [Español](docs/i18n/es/README.md) · [Italiano](docs/i18n/it/README.md) · [Português (BR)](docs/i18n/pt-BR/README.md) · [Nederlands](docs/i18n/nl/README.md) · [Polski](docs/i18n/pl/README.md) · [Русский](docs/i18n/ru/README.md) · [Українська](docs/i18n/uk/README.md) · [Türkçe](docs/i18n/tr/README.md) · [日本語](docs/i18n/ja/README.md) · [简体中文](docs/i18n/zh-CN/README.md) · [繁體中文](docs/i18n/zh-TW/README.md) · [한국어](docs/i18n/ko/README.md) · [العربية](docs/i18n/ar/README.md) · [हिन्दी](docs/i18n/hi/README.md)

An all-in-one desktop toolbox with a graphical interface for **your own** Steam library: it accumulates playtime, unlocks achievements at your chosen pace and order (optional, off by default), claims free Steam packages in the background and offers many more Steam helpers – without actually launching any game, without a terminal and without editing configuration files by hand. It is one program for Windows, macOS (Apple Silicon) and Linux, plus an optional phone remote (Android/iOS).

> ✅ **Current release: [GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)** for Windows (x64 & ARM64), macOS (Apple Silicon), Linux (x86_64 & ARM64), Android and iPhone.

<!-- tour:start -->
## 📸 A look inside

<a href="docs/screenshots/en/playtime.webp"><img src="docs/screenshots/en/playtime.webp" alt="Playtime" width="100%"></a>

**Playtime:** Up to 30 games run at once. Green rows are running, the bar shows how far each one is from its goal, and the tiles at the top tell you when everything is done.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/screenshots/en/achievements.webp"><img src="docs/screenshots/en/achievements.webp" alt="Achievements" width="100%"></a><br>
<b>Achievements</b><br>
See how many achievements each game still has. Unlocking is off by default; you set the pace and the order.
</td>
<td width="50%" valign="top">
<a href="docs/screenshots/en/free-packages.webp"><img src="docs/screenshots/en/free-packages.webp" alt="Free Packages" width="100%"></a><br>
<b>Free Packages</b><br>
Finds free Steam packages and claims them in the background, within Steam's limit. The filters on the right decide what you get.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/screenshots/en/statistics.webp"><img src="docs/screenshots/en/statistics.webp" alt="Statistics" width="100%"></a><br>
<b>Statistics</b><br>
Your total playtime with a countdown to the next milestone, your rank and the date you should reach it.
</td>
<td width="50%" valign="top">
<a href="docs/screenshots/en/designs.webp"><img src="docs/screenshots/en/designs.webp" alt="Designs" width="100%"></a><br>
<b>Designs</b><br>
Ten ready-made designs or your own colours. A click is enough, the window changes at once.
</td>
</tr>
</table>

<sub>Click a picture to see it large. The games and numbers in the pictures are made up.</sub>
<!-- tour:end -->

## One program for the PC

Steam Idle Automation is **one program** for Windows, macOS and Linux, with the same window everywhere.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Change log | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Only the two update files `…-Python-Tkinter-…-Update.zip` still have the old name inside, so that versions up to 5.0.8 find their update. Tkinter itself has been gone since 4.7.0.

**🧩 One Setup per system:** Windows `…-Windows-Setup.exe` (animated, picks x64 or ARM64 by itself), Linux `…-Linux-Setup.run` (animated, picks x86_64 or ARM64 by itself, start with `sh <file>`) and macOS `…-macOS-Setup.dmg`. All single files from the table above (Setups, Portables, packages) are in `…-All-Files.zip` on the release page.

**🎒 Portable on Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (or `-arm64-`) is ONE file – make it executable (`chmod +x`, or *Properties → Allow executing*) and double-click, nothing to install. On a Mac, unzip `…-macos-arm64-Portable.zip` and start `SteamIdleAutomation.app` (first time: right-click → **Open**, because it isn't signed by Apple).

The program looks for updates by itself. Since 3.6.8 it updates itself in seconds without a Setup: it downloads `…-Update.zip` in the background, and **⟳ Update now** swaps it in while running games keep going.

**The Flutter program for the PC has ended:** Its last version is v4.7.0 and stays available on [a page of its own](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app). An installed copy keeps working but gets no more updates. Settings and progress are shared: install the program from this release and carry on. The phone apps stay and come with every release.

## What it does

- Loads your complete Steam library from both the Steam Web API (`IPlayerService/GetOwnedGames`) and your local Steam client cache (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – including unplayed/low-playtime free licenses, apps and tools that the Web API omits.
- Starts one invisible background process per game. The process registers with Steam under the game's AppID through the native Steamworks library (`steam_api64.dll` on Windows, `libsteam_api.dylib` on macOS ARM64, `libsteam_api.so` on Linux via `ctypes`), so Steam shows the game as "running" and counts playtime.
- **Optional:** unlocks achievements of a game (**off by default**) – configurable maximum per game and delay in seconds between unlocks.
- Runs each game for an adjustable time (default: 12 hours), then shuts it down cleanly.
- Up to 30 games at the same time (Steam's limit is 32), adjustable.
- Skips games that are already done (progress is saved, so you can stop and continue later), games above a playtime limit, and an exclusion list (by default multiplayer/anti-cheat games such as CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege and GTA V).
- **🎁 Free Packages:** Searches free Steam packages with detailed filters (**ALL packages**, **All without Demos**, **No Demos + Achievements**, custom type/feature filters, or pasted **SteamDB** SubID lists), claims in the background while counting Steam's activation limit (about 30 per 90 minutes, adjustable) (never pausing like a browser tab) and hands every new game straight to the Playtime and Achievements lists (you start those yourself on their tabs).
- Automatically cleans up empty `steamapps/shadercache/<appid>` folders and orphaned registry keys that Steam creates for uninstalled games (without ever touching genuinely installed games), plus one-click **Clean Steam leftovers now** and **Restart Steam** buttons in Settings.
- Live log window, status line, settings stored in `config.json`, start via `start.bat` (Windows) or `./start.sh` (macOS / Linux).

## Requirements

- **Windows 10/11 (64-bit, x64 or ARM64)**, **macOS 14+ (Apple Silicon ARM64)**, or **Linux (`x86_64` — incl. Steam Deck/SteamOS — or `arm64`)**
- The Steam client, running and logged in *(required for idling and unlocking achievements; Free Packages & Web API features also work without a local Steam client; your Steam password / Steam Guard code is never needed by the app)*
- *(Optional, recommended for highest accuracy)* A Steam Web API key and your SteamID64 – see comparison below
- *(Only if running from source instead of the packaged installers)* [Python 3.10 or newer](https://www.python.org/downloads/); `start.bat` / `start.sh` install the window library (Qt) by themselves
- The native Steamworks library (`steam_api64.dll` / Universal2 `libsteam_api.dylib` / `libsteam_api.so`) is found **automatically** in your installed Steam games (you can still copy it manually into your data folder if needed; it is **not** included in this repository because it belongs to Valve)

## Local mode (no API key) vs. Steam Web API key

| Aspect | ⚡ Local Steam client (no API key) | ✔ Steam Web API key + local cache *(recommended)* |
|---|---|---|
| **Setup** | Zero setup – starts immediately, auto-detects account from `loginusers.vdf` | Free API key from <https://steamcommunity.com/dev/apikey> (non-limited account) |
| **Private Steam profile** | ✅ Works even with private Game details | ❌ Requires *Game details → Public* |
| **Library completeness** | All locally cached owned/free games, apps & tools (`packageinfo.vdf` / `appinfo.vdf`) | Full Web API + local cache combined (nothing missed) |
| **Playtime accuracy** | Local playtimes synced on **this PC** (`localconfig.vdf`) | ✅ Exact **cloud playtimes** across all PCs / Steam Deck |
| **Upfront achievement counts** | Only games already cached in `appcache/stats/*.bin` (others show `?` until run) | ✅ Exact `unlocked / total` for **every** game upfront (~3 s), auto-skips 100 % games |
| **Idling & unlocking** | ✅ 100 % identical (via running Steam client + `steam_api64.dll`) | ✅ 100 % identical (via running Steam client + `steam_api64.dll`) |

## Installation (step by step)

1. **Download:** Open [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) and pick the package for your system:

| Platform | Ready-to-use Downloads | Notes |
|---|---|---|
| **Windows (x64)** | `SteamIdleAutomation-v…-Setup.exe` *(Installer)* or `…-Portable.exe` *(single file)* | Installer, or one file without installation |
| **Windows ARM64 (e.g. Snapdragon X)** | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | Native ARM64 window. The per-game Steam worker stays x64 (Valve ships `steam_api64.dll` for x64 only) and runs in Windows' x64 emulation, like Steam itself. |
| **macOS Apple Silicon (ARM64)** | `SteamIdleAutomation-v…-macos-arm64.dmg` | Drag `.app` to *Applications*. First launch (ad-hoc signed): right-click → **Open** or run `xattr -cr /Applications/SteamIdleAutomation.app`. Local idling needs a Universal2/ARM64 `libsteam_api.dylib` (Steamworks SDK 1.52+). |
| **Linux (`x86_64` / Steam Deck)** | `SteamIdleAutomation-v…-linux-amd64.deb` or `…-linux-x86_64.tar.gz` *(incl. `install.sh`)* | Install `.deb` via `sudo apt install ./SteamIdleAutomation-…deb`, or extract `.tar.gz` and run `./install.sh` (no `sudo` needed). Supports native, Flatpak & Snap Steam. |
| **Linux (`arm64`)** | `SteamIdleAutomation-v…-linux-arm64.deb` or `…-linux-arm64.tar.gz` *(incl. `install.sh`)* | Full GUI, Free Packages & Web API natively on ARM64 Linux |
| **Source (all OS)** | `steam-idle-automation-….zip` | Extract and run `start.bat` (Windows) or `./start.sh` (macOS / Linux) |

   *(By default all variants share `Documents/Steam Idle Automation` for settings and progress – you can switch to a local portable folder, OS AppData/Application Support/`~/.config`, or a custom folder under **Settings**.)*
2. **Start right away (no API key needed):** Make sure Steam is running and logged in, then launch **Steam Idle Automation** – your local Steam library loads automatically.
3. *(Optional, for full cloud accuracy)* **Add API key & SteamID64:** Open <https://steamcommunity.com/dev/apikey>, log in, enter `localhost` as domain name and click **Register**. Enter the key under **Settings** (your 17-digit SteamID64 is auto-detected from Steam, or found under Steam → **Account details**) and click **Save**.
4. **Run:** Use **Test (2 min)** to verify Steam shows the test game as running, switch between **⏱ Playtime** and **🏆 Achievements** as desired, and click **▶ Start**. You can close the window at any time – running games stop cleanly and the next start continues where you left off.

## 📱 Phone remote (new in 3.0.0)

Control the program from your phone's browser – no app store, no account, nothing in the cloud.

1. **On the PC:** *Settings → Phone remote* → turn it on. A QR code and an 8-character pairing code appear.
2. **On the phone (same Wi-Fi):** scan the QR code with the camera. On the first start Windows asks about the firewall – click *Allow access*.
3. **Like an app:** iPhone: *Share → Add to Home Screen*; Android: *Install app*.

You get the overview with progress and time left, start/stop for ⏱ Playtime, 🏆 Achievements and 🎁 Free Packages, the lists with search, single games with one tap, the number of parallel games, the log and notifications (game reached its target, packages added, run finished).

- **On the road:** install [Tailscale](https://tailscale.com/) on the PC and the phone and use the address marked *Tailscale* (100.x.x.x).
- **Security:** off by default. Every request needs the pairing code, 10 wrong codes lock that address for a minute, *New code* disconnects every phone. Achievements only start after a confirmation on the phone.
- **Encryption (new in 3.2.1):** the connection is HTTPS with a certificate the PC makes itself; the phone app checks its fingerprint from the QR code, so nobody in between can listen in or pretend to be the PC. *New certificate* can be *never*, *at every program start* or *every X days/weeks* – paired phones take it over by themselves. A browser warns once per certificate (self-made); that is expected.
- **Developers:** the API (used by the web page and the phone app) is described in [docs/REMOTE_API.md](docs/REMOTE_API.md).

### 📱 Phone app for Android and iPhone (new in 3.0.8)

A real app instead of the browser page – same features, plus a QR scanner, several PCs, and notifications in the background. A native app on each phone: Kotlin with Google's Material 3 Expressive on Android, SwiftUI with Liquid Glass on the iPhone (`mobile/`); every release ships it with the same version number as the PC program.

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk` from the release, open it, allow *Install unknown apps* once. Updates install over the old version.
- **iPhone:** download `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` and install it with [Sideloadly](https://sideloadly.io/) and your own Apple ID (free). Apple lets such apps run for 7 days; Sideloadly renews them automatically while it runs on the PC.
- **Pair:** on the PC turn on *Settings → Phone remote*, in the app tap *Add PC → Scan QR code*.
- **Notifications – straight from the phone app (4.7.5):** The phone app keeps its own line to the PC, at home directly and on the road through your own mailbox. Android shows a small silent message for it, which you can hide. You choose what is reported. Real push needs a paid Apple developer account and a key in your own Cloudflare mailbox. Until then iOS decides when the app may look, so a message can be late.
- **Push messages to the phone (4.3.1):** a game reached its goal, everything is finished, something stopped, new free packages were added. The message now reaches you on the road too, without the phone app running. Apple allows no push for apps installed with Sideloadly, so the free app *ntfy* (iPhone and Android) receives the messages. Switch it on, enter the private channel in ntfy once, send a test.

## 🤖 AI assistants (MCP) (new in 3.5.3)

Ask an AI about your idling instead of clicking through lists: *"How far is my library?"*, *"Which 10 games are closest to done?"*, *"Why are Free Packages paused?"* – and, if you allow it, *"Stop Playtime"*.

The program speaks **MCP** (Model Context Protocol), the open standard that Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio and many more understand. One interface for every AI – none of them needs its own.

1. *Settings → AI assistants (MCP) → Allow AI assistants.*
2. Click **Connect Claude** → **Open extension in Claude** and confirm *Install* in Claude. Another AI app: **Other AI apps…**, pick it and copy the text it shows.
3. The window shows three lamps; the third turns green as soon as Claude was there. Ask Claude: *"How far is my Steam library?"*

- **Always (read-only):** status of all three modes with time left · search the big lists (thousands of games) by name, state, progress, hours or open achievements · statistics of a list · find one game everywhere · the log (secrets filtered) · events (run finished, target reached, packages added) · this manual in 17 languages.
- **Only with *Allow control*:** start/stop Playtime, Achievements and Free Packages · reload the library · games at once · start/stop one game. Achievements additionally need a *yes* from you in the chat: the AI must ask first.
- **Off by default.** Control is a second, separate switch (asks once).
- Listens on **127.0.0.1 only** – nothing on your network or the internet can reach it.
- Never hands out the Steam Web API key, login cookies, the phone code or its secret. Log lines are filtered.
- 📖 [Wiki: AI assistants (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Command line & server mode (new in 3.9.8)

Start, stop and watch everything by typing commands, or let the program run without a window, for example on a home server. Steam must run there and be logged in. Only this computer and your user account can use it.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker image:** `ghcr.io/rheinwolf/steam-idle-automation:server` with Steam and a browser window for signing in. You sign in yourself. Signing in and idling in the container are not tested with a real account yet.
- 📖 [Wiki: Command line & server mode](https://github.com/Rheinwolf/steam-idle-automation/wiki/Command-Line-and-Server)

## Roadmap

| Version | Content | Status |
|---|---|---|
| 0.1.0 | Project skeleton, license, documentation, translations | ✅ |
| 0.1.1 | Fix: release workflow for the SHA-256 repository | ✅ |
| 0.2.0 | Background worker (`steam_api64.dll` via `ctypes`, multiple SDK versions, optional achievements) | ✅ |
| 0.3.0 | Tkinter GUI, library loading, filters, queue, progress file, `start.bat` | ✅ |
| 0.4.0 | Modern dark interface with live overview: running games, time left, progress bars | ✅ |
| 0.5.0 | Target playtime: each game runs only until just past the target, shortest first | ✅ |
| 0.6.0 | “Achievements only” mode: unlock achievements without idling playtime | ✅ |
| 0.7.0 | Whole library: free licenses, installed apps/tools, own AppIDs, filters, library-wide progress | ✅ |
| 0.8.0 | Complete local Steam library (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), auto `steam_api64.dll`, Portable & Installer `.exe` | ✅ |
| 0.8.1 | Fix: Windows release smoke test in GitHub Actions | ✅ |
| 0.8.2 | Fix: achievements with Steam SDK 1.35–1.49 DLLs (via ISteamClient) | ✅ |
| 0.9.0 | Achievement pacing (max per game + delay in seconds) & selectable shared data folder (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Complete Achievements overview (`unlocked / total`, progress bars, open & finished games, live updates) | ✅ |
| 0.10.1 | Start button that knows the current mode, preview of the achievement pacing | ✅ |
| 0.11.0 | Separate Achievements concurrency (`Games at once`, default 1) independent from playtime idling | ✅ |
| 0.12.0 | Optional API key (instant local Steam client mode + Pros/Cons comparison, hybrid API mode kept active) | ✅ |
| 0.13.0 | Automatic Steam leftover cleanup (empty shader cache & orphaned registry for uninstalled games), UI tip & one-click Steam restart | ✅ |
| 0.14.0 | **🎁 Free Packages & Auto-Pipeline:** Detailed free-package search & filters (ALL / No Demos / Achievements / SteamDB import) → Claim (50/h background loop) → Reload → Achievements → Playtime | ✅ |
| 0.15.0 | **🎁 Free Packages Live Overview & Most-Achievements-First Sorting:** 6-column color-coded live table, `🏆 Most Achievements first` ranking, CookieJar session fix, `✔ Test session`, and reliable 50/h Cooldown detection | ✅ |
| 0.16.0 | **🎁 Free Packages under Overview, Settings cleanup & Cooldown Auto-Probe:** Compact Free Packages view inside Overview (`⏱` / `🏆` / `🎁`), session & pipeline settings moved to Settings, configurable 60 s Cooldown auto-test & lossless restart from front | ✅ |
| 0.17.0 | **Shared 32-Slot Pool, Independent Start/Stop, `0 = off` / Endless Mode & Live ALL Free Packages Stream + Cache:** Independent Playtime / Achievements / Free Packages runners with `32/32` warning, removed legacy Extras achievements checkbox, live real-time streaming & `free_cache.json` disk cache for ALL free packages without `x/50` batch cap | ✅ |
| 0.18.0 | **Adaptive Learning ETA in all 3 modes (`eta_stats.json`):** Completion duration & date/time in Playtime, Achievements & Free Packages (with burst-guarded multi-day rhythm learning that gets more accurate over time) + live Scan ETA | ✅ |
| 0.19.0 | **Virtualized Full-Catalog Tables (`VirtualTable`, 60 FPS for 66,000+ rows):** Removed the 450-row display limit so every single loaded Free Package is scrollable with `#` rank column & live range indicator (`Rows 1–18 of 66,122`), plus virtualized Playtime/Achievements tables & cached `packageinfo.vdf` lookup | ✅ |
| 0.20.0 | **Auto-Refresh (Start & Live) + Standby / Watch Mode:** Always refreshes library on Start, periodically while running (configurable, default 3 min), and automatically when Free Packages claims new games – finished Playtime/Achievements runners stay in **⏸ Standby** waiting for new games until manual Stop | ✅ |
| 0.21.0 | **Resilient 100 % Free Packages Scanner:** Patient `HTTP 429` auto-resume with live countdown & adaptive pacing, automatic retries for `5xx` / timeouts / `IncompleteRead` & mid-catalog empty pages so 10,000–66,000+ item scans run all the way to 100 % without stopping early | ✅ |
| 0.22.0 | **Row Highlight + Double-Click Steam Links, Worker UTF-8 Fix & Deterministic 100 % Scan:** Click any row to highlight across all columns & double-click (`Enter`) to open its Steam Store page; fixed `cp1252` worker crash on Unicode achievement names; deterministic `Released_DESC` catalog scan (no ~30 % Relevance duplicates) + non-blocking overnight session expiry warning | ✅ |
| 0.23.0 | **Built-in Steam Mini-Browser Login & Automatic 24h Session Renewal (`steam_login.py`):** One-click `🌐 Steam Login` chromeless popup (Edge/Chrome/Brave) automatically captures & verifies `sessionid` + `steamLoginSecure` without F12 DevTools, plus silent background 24h cookie auto-renewal when "Remember me" is enabled | ✅ |
| 0.23.1 | **Mini-Browser Windows 11 Edge Relaunch Fix:** Fixes early cancel caused by Edge's compat-layer relauncher (`--edge-skip-compat-layer-relaunch`), tracks browser liveness via CDP, closes cleanly via `Browser.close` with zero orphan processes, and redirects to Steam Store home instead of `/account/licenses/` | ✅ |
| 0.24.0 | **Configurable Continuous Debug Logging (`debug_log.py`):** 3 selectable file log levels (**Off** / **Important only** / **Everything** full trace incl. `worker --debug`, HTTP/CDP/pool/crash hooks) appending to one continuous `steam_idle.log` with blank-line restart breaks, automatic secret redaction & quick **📜 Log** tab toolbar | ✅ |
| 0.25.0 | **Cooldown-Safe 3× Auto-Skip & Clickable Skipped Details Dialog:** Automatically skips single unclaimable / region-locked Free Packages after 3 confirmed non-cooldown rejections (rotating cooldown probes so nothing stalls), persists exact skip reasons in `claimed_free.json`, and makes **`X skipped ↗`** under **Added** clickable with category filter, search, Steam Store link & **↻ Retry** | ✅ |
| 0.25.1 | **Always-Visible, Larger, High-Contrast Scrollbars:** Enforces a 10 % minimum thumb height (`virtual_table.py`) so 25,000–100,000+ row lists never shrink the handle to 1 px, upgrades all scrollbars to a permanent ~19 px steel-blue Steam style with grip lines, packs them first so they never clip, and replaces the Log tab's native auto-hiding scrollbar | ✅ |
| 0.26.0 | **Right-Click Manual Skip Context Menu for Free Packages:** Right-click any package row to skip (or undo skip), open its Steam page, or copy its AppID/SubID — takes effect live even during an active cooldown and appears under **👤 Manually skipped** in the clickable **`X skipped ↗`** dialog | ✅ |
| 0.26.1 | **Random Full-Catalog Sanity Probe Against 3+ Blocked Clusters:** Before declaring cooldown on 3 consecutive `HTTP 500`s, tests up to 2 fresh random packages from across the entire catalog — cleanly breaks deadlocks even with 10+ consecutive region-locked games at the top (and randomizes cooldown probes too) | ✅ |
| 0.26.2 | **Failed Random Probe Cleanup & Clearer Table Colors:** Failed random sanity & cooldown probes immediately reset to `"waiting"` at their original rank (no stuck green rows) with race-free UI updates; warm amber for in-flight requests, green strictly for added packages | ✅ |
| 0.27.0 | **Configurable Achievements Unlock & Overview Order (7 Modes + Live Reshuffle):** Selectable order dropdown in **🏆 Achievements** & Settings (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) with live queue re-sorting | ✅ |
| 0.27.1 | **1:1 Achievements Table ↔ Queue Sync & Right-Click Re-Queue:** Already-checked titles with server-protected achievements appear cleanly under `✔ checked (protected)` below genuine open games (zero jumping on Start/Stop), with right-click **↻ Re-check for achievements** | ✅ |
| 1.0.0 | **Cross-Platform Stable Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64):** Full macOS/Linux Steamworks (`libsteam_api.dylib` Universal2/ARM64 & `libsteam_api.so` ELF64), Steam folders (incl. Flatpak/Snap), macOS/Linux UI polish, `.dmg` / `.tar.gz` / `.deb` packaging & 4-OS CI/Release pipeline | ✅ |
| 1.1.0 | **Dark Unfocused Windows Titlebar, Clean Dropdowns & Right-Click Single-Item Start/Claim:** Native dark Windows 10/11 DWM caption bar that stays dark when unfocused, no sticky blue Combobox text highlight, and right-click single-game/package start & claim in all 3 modes (**⏱ Playtime**, **🏆 Achievements**, **🎁 Free Packages**) | ✅ |
| 1.2.0 | Free Packages push new games live into Playtime and Achievements | ✅ |
| 1.2.1 | Fix: closing a maximized window no longer clicks through to the window behind it | ✅ |
| 2.0.0 | New edition: native Flutter/Dart desktop app | ✅ |
| 2.1.0 | Flutter edition: all features of the Python app, plus regression tests | ✅ |
| 2.2.0 | Flutter edition: all settings, cover cache, complete debug log and a Windows installer | ✅ |
| 2.3.0 | Free Packages: live statistics, scan settings in place, 8 sort orders | ✅ |
| 2.3.1 | Free Packages list fixed: achievements, sorting, pause reasons, names, AppID and selection | ✅ |
| 2.4.0 | Flutter: settings that were only saved now really work, safety questions, "Show list" and "Test session" | ✅ |
| 2.5.0 | Flutter: right-click menus, full skipped list, explanations, own data folder, store scan order | ✅ |
| 2.6.0 | Flutter app in English and German with a language switch | ✅ |
| 2.7.0 | Python app: Free Packages list order, status tabs and clickable tiles | ✅ |
| 2.7.1 | Games Steam refuses are skipped during the Achievements run | ✅ |
| 2.7.2 | Separate installers for Python and Flutter, correct version labels | ✅ |
| 2.8.0 | Python/Tkinter and Flutter/Dart become two separate programs | ✅ |
| 2.8.1 | The whole library is found again (Steam's new split appinfo cache) | ✅ |
| 2.9.0 | Playtime order (least time left first) and a reliable stop at the target | ✅ |
| 2.9.1 | One list in start order, Achievements tabs, Flutter Portable as a single EXE | ✅ |
| 3.0.0 | 📱 Phone remote control for both programs | ✅ |
| 3.0.1 | Combo Setup for both programs; every Setup is also the updater | ✅ |
| 3.0.2 | A search box in every table column | ✅ |
| 3.0.3 | Steam's real free-license limit, HTTP 403 fix, all 84 result codes | ✅ |
| 3.0.4 | Portable versions for Linux (AppImage) and macOS (ZIP) | ✅ |
| 3.0.5 | Owned games from the Steam account, check before claiming, ignore/wishlist filters | ✅ |
| 3.0.6 | Protected achievements are skipped, refund protection | ✅ |
| 3.0.7 | Steam login cookies kept in the Windows Credential Manager | ✅ |
| 3.0.8 | 📱 Phone app for Android and iPhone | ✅ |
| 3.0.9 | Free Packages: only giveaways, demos really off | ✅ |
| 3.1.0 | Achievement view for each game: unlock or lock single achievements | ✅ |
| 3.1.1 | Natural achievement unlocking: most common first, random pauses | ✅ |
| 3.1.2 | Watcher mode: claims limited-time giveaways automatically | ✅ |
| 3.1.3 | Clean up free licenses | ✅ |
| 3.1.5 | Farm trading cards | ✅ |
| 3.1.6 | Idling pauses while you play yourself | ✅ |
| 3.1.7 | Uses Steam's own steamclient64.dll | ✅ |
| 3.1.8 | Redeem many Steam keys at once | ✅ |
| 3.1.9 | Wishlist and deal alarm | ✅ |
| 3.2.0 | Disk space and installs | ✅ |
| 3.2.1 | Encrypted phone remote (TLS with certificate pinning) | ✅ |
| 3.2.2 | Savegame manager | ✅ |
| 3.2.3 | Running games no longer show the current run twice | ✅ |
| 3.2.4 | Optional library tidy-up, smarter free-license clean-up | ✅ |
| 3.2.5 | Smarter multi-stage time-left estimate that learns your rhythm | ✅ |
| 3.2.6 | Certificates from proven libraries (no own crypto) | ✅ |
| 3.2.7 | Idle target "price per hour" | ✅ |
| 3.2.8 | Verified updates, safer phone remote, code scan reviewed | ✅ |
| 3.2.9 | Statistics dashboard with account value | ✅ |
| 3.3.0 | Community standards, templates and a wiki in 17 languages | ✅ |
| 3.3.1 | Free Packages keep going after an internet outage | ✅ |
| 3.3.3 | Complete wiki: 12 pages in 17 languages | ✅ |
| 3.3.4 | Autostart with the PC, resume after a restart, phone offline alarm | ✅ |
| 3.3.5 | DLC and mods without their base game are recognised | ✅ |
| 3.3.6 | Free base games first, paid games skipped, "Retry skipped" fixed | ✅ |
| 3.3.7 | Retry protected achievements, Free Packages reload dialog | ✅ |
| 3.3.8 | Free Packages cache saved readable (one entry per line) | ✅ |
| 3.3.9 | Retry protected achievements from a menu on its own tab | ✅ |
| 3.4.0 | Honest counters while searching, dialogs open over the app window | ✅ |
| 3.4.1 | A clear reason for every store page without a free license | ✅ |
| 3.4.2 | Setup closes the running program first, keeps the desktop shortcut, Design Alpha look | ✅ |
| 3.4.3 | Early Access recognised, Steam decides about the activation limit | ✅ |
| 3.4.4 | Design Alpha Setup shows a live list of copied files | ✅ |
| 3.4.5 | Crash-safe saving in both apps, release gate | ✅ |
| 3.4.6 | Packages are claimed in the order the list shows | ✅ |
| 3.4.7 | Every release builds exactly the commit that started it | ✅ |
| 3.4.8 | No false "session expired" at Steam's limit | ✅ |
| 3.4.9 | Settings page in up to three columns on wide screens | ✅ |
| 3.5.0 | Total time left for all three modes | ✅ |
| 3.5.1 | Combined target, change the target live during a run | ✅ |
| 3.5.2 | Achievement count like the Steam profile (switchable) | ✅ |
| 3.5.3 | 🤖 AI assistants (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … can read and (optionally) control the program | ✅ |
| 3.5.4 | "Connect Claude Desktop" finds the new Claude data folder | ✅ |
| 3.5.5 | Keeps running next to the clock (tray icon with overview), remembers the window | ✅ |
| 3.5.6 | Steam-profile check explained in the settings and can start over; profile number fixed | ✅ |
| 3.5.7 | Complete roadmap again, every release becomes a GitHub deployment | ✅ |
| 3.5.8 | Windows .exe with its own bootloader and file details (publisher Rheinwolf), fewer Defender false alarms | ✅ |
| 3.5.9 | Every release also gets its package; old releases recorded as deployments | ✅ |
| 3.6.0 | Every JSON file readable and sorted A–Z / 0–∞, new entries filed in place | ✅ |
| 3.6.1 | Native Windows ARM64 downloads for both programs (Steam worker stays x64) | ✅ |
| 3.6.2 | Cache the whole Steam catalog (update / rebuild) and a cache folder of its own | ✅ |
| 3.6.3 | The catalog indexes every app (demos, DLC, mods …) with store details and a statistics window | ✅ |
| 3.6.4 | One shared change log: shared changes written once | ✅ |
| 3.6.5 | Phone pairing encrypted with Windows, one-time codes, PC found again, own TOTP password, app start screen | ✅ |
| 3.6.6 | Flutter fix: encrypting old settings no longer blocks config.json | ✅ |
| 3.6.7 | One animated Windows Setup for both programs (x64/ARM64), single files in one ZIP | ✅ |
| 3.6.8 | Update in seconds without an installer: background download, one click, running games keep going | ✅ |
| 3.6.9 | Flutter program on Linux and macOS, one Setup each for Linux (.run) and macOS (.dmg) | ✅ |
| 3.7.0 | Steam login survives updates, closing the login window no longer jams the button | ✅ |
| 3.7.1 | Steam-profile check covers the whole catalog again (counts first, 429 slows down) | ✅ |
| 3.7.2 | Steam's own steamclient64.dll is the default everywhere (game DLL = debug option) | ✅ |
| 3.7.3 | Every deployment names its version, no more gaps | ✅ |
| 3.7.4 | All caches in one SQLite file (steam_cache.db), cache management in the settings | ✅ |
| 3.7.5 | Complete Windows release of 3.7.4 (Flutter tests also on Windows) | ✅ |
| 3.7.6 | Always the newest SQLite in both programs, version shown in the cache management | ✅ |
| 3.7.7 | Cache management live and correct, Free Packages cache with every kind | ✅ |
| 3.7.8 | Preview Windows Setup for every pull request (try before release) | ✅ |
| 3.7.9 | AES-256 encryption of all secrets on every system + transfer package (Argon2id) | ✅ |
| 3.8.0 | Stats & achievement editor (edit values like SAM/SGI, backups, 20 options) | ✅ |
| 3.8.1 | Idle schedules: when each function may run (rules, per function, date range) | ✅ |
| 3.8.2 | Save places beyond Steam Cloud from the Ludusavi database | ✅ |
| 3.8.3 | Python interface in 17 languages, follows the system language | ✅ |
| 3.8.4 | Savegame editor (JSON/INI/XML/plist/SQLite/registry/hex, backup before every change, 22 options) | ✅ |
| 3.8.5 | Native iPhone app with Liquid Glass (iOS 26), new app icons, 26 design options | ✅ |
| 3.8.6 | Flutter interface in 17 languages, follows the system language | ✅ |
| 3.8.7 | Fix: Python window froze on "Check for updates" | ✅ |
| 3.8.8 | Fix: Free Packages no longer lists unreleased ("Coming soon") games | ✅ |
| 3.8.9 | Cache & Steam catalog in one place, profile check no longer restarts at the library | ✅ |
| 3.9.0 | Own Savegames tab: search the whole library, edit, back up or open saves in one click; right-click → Edit save | ✅ |
| 3.9.1 | Fix: mouse wheel scrolled the window behind a dialog as well | ✅ |
| 3.9.2 | Store search tab: whole Steam catalog, filters, presets, hide owned games | ✅ |
| 3.9.3 | Update window shows shared changes; one-click update for all-users installations | ✅ |
| 3.9.4 | Free Packages: fine filter by rating, tags and language, playtests, pause while you play | ✅ |
| 3.9.5 | Idling pauses while you play on another device (e.g. Steam Deck) | ✅ |
| 3.9.6 | Collections fill themselves by rules (demos, 100 %, genre, tags, rating …), with preview and backup | ✅ |
| 3.9.7 | Unlock pace like a playthrough: order and pauses from the worldwide rates or a friend's public profile | ✅ |
| 3.9.8 | Command line and server mode without a window, plus a Docker image with Steam | ✅ |
| 3.9.9 | AI assistants in the Flutter program too; real Claude plugin in every release; connect window with lamps | ✅ |
| 4.0.0 | Savegames in plain words, cheat menu for 20 games, mods from their own GitHub repository (offline games only) | ✅ |
| 4.0.1 | New Python window (Qt) with designs, running light and smooth scrolling; the classic window stays available | ✅ |
| 4.0.2 | Switch between your own Steam accounts without a password; every account with its own lists and settings | ✅ |
| 4.0.3 | One animated Setup for Linux: both programs, x86_64 and ARM64 in a single file | ✅ |
| 4.0.4 | Trading cards, inventory and Community Market in one window: prices, gem values, missing cards, selling only after your yes | ✅ |
| 4.0.5 | Steam event helper: what the sale gives for free, what is still open, dates and reminders; discovery queue on request | ✅ |
| 4.0.6 | Manage screenshots (backup, restore, export, add) and Workshop files, including leftovers of uninstalled games | ✅ |
| 4.0.7 | Idle target “as long as people need to finish the game” (IGDB or your own times) with a library column | ✅ |
| 4.0.8 | Quickest 100 % in your library, guide search for every achievement, chart of your unlocks over time | ✅ |
| 4.0.9 | Use free achievement places for playtime | ✅ |
| 4.1.0 | Flutter program: usable right after an update, running games stay visible, window opens on the right monitor | ✅ |
| 4.1.1 | Missing game pictures filled in from Steam and SteamGridDB, pictures in the Python library list | ✅ |
| 4.1.2 | Steam family: borrowed games with their owner and careful rules for idling them | ✅ |
| 4.1.3 | All new functions tested together: shared places, small windows and leftover German texts fixed | ✅ |
| 4.1.4 | Update window with the whole change log in your language; unfinished releases are skipped | ✅ |
| 4.1.5 | New window: smooth scrolling, filters without waiting, pictures read ahead; games keep running when you change the window | ✅ |
| 4.1.6 | The Setup updates while games are running | ✅ |
| 4.1.7 | Pictures of the whole Steam store in advance, if you like: size measured first, pause and continue | ✅ |
| 4.1.8 | Games without a licence count as checked instead of staying open forever | ✅ |
| 4.1.9 | Row numbers on the far left of every game list, only as a guide while scrolling | ✅ |
| 4.2.0 | Automatic updates: off, load only or install by itself, with your own search times and no Windows question | ✅ |
| 4.2.1 | Store pictures load again after Steam moved its picture server, and errors name the real reason | ✅ |
| 4.2.2 | The new window is sorted and compact: own menu entries, centred settings, zoom for the lists and the window | ✅ |
| 4.2.3 | Automatic updates no longer wait for Free Packages, which carries on afterwards where it was | ✅ |
| 4.2.4 | Free Packages also carries on after an update when the Steam login is not saved | ✅ |
| 4.2.5 | Playtime is counted once: right hours after an update, a stop or a pause | ✅ |
| 4.2.6 | All folders in one overview: move each to a place of its own, safely copied and compared | ✅ |
| 4.2.7 | New free packages arrive live from Steam's list of changes and go to the front of the queue | ✅ |
| 4.2.8 | Updates can be announced by push instead of being searched for; the fixed search time is gone | ✅ |
| 4.2.9 | After an update the window comes back maximized and on its monitor, even if it was minimized | ✅ |
| 4.3.0 | The icon next to the clock is there as long as the program runs | ✅ |
| 4.3.1 | Push messages to the phone, even when the phone app is closed, plus an alarm when the PC falls silent | ✅ |
| 4.3.2 | Card market: highest buy order, new prices for own listings, making and opening booster packs, community login repaired | ✅ |
| 4.3.3 | Playthrough time, Steam Deck and ProtonDB in the store search and the collection rules, templates “Mastered” and “Abandoned” | ✅ |
| 4.3.4 | Badges show which missing cards the bot of SteamCardExchange has in stock, with a link (no trade offers are sent) | ✅ |
| 4.3.5 | Steam Deck: a Decky plugin shows the idle status in Game Mode and starts or stops the PC | ✅ |
| 4.3.6 | Inventory as a main page: filter, protect and sell everything you never use | ✅ |
| 4.3.7 | Tripwire: the app notices by itself when Steam adds no playtime or shows other hours | ✅ |
| 4.3.8 | Rank hunter on the statistics page: total playtime, live countdown to the next goal, own rank title | ✅ |
| 4.3.9 | A report every morning on your phone: hours, new free games, achievements and errors since yesterday | ✅ |
| 4.4.0 | One button stops everything, a second one also closes the program for good | ✅ |
| 4.4.1 | Year in review: your PC's personnel file with hours, shifts and a letter of reference, only from recorded data | ✅ |
| 4.4.2 | Notice when you start a 33rd game yourself; an idle game can make room | ✅ |
| 4.4.3 | Steam sign-in renews itself in time; if it does run out, only Free Packages waits | ✅ |
| 4.4.4 | Rank hunter in the classic window too, one total playtime everywhere, the Steam limit explained in your language | ✅ |
| 4.4.5 | Much less memory: the Steam catalog lies in RAM only once, or only its active part if you like | ✅ |
| 4.4.6 | Sign in to Steam from the phone: one tap opens the Steam app, Free Packages goes on | ✅ |
| 4.4.7 | Quicker start of the Python program: window, overview and running games first, the rest one by one | ✅ |
| 4.4.8 | iPhone app: every card and every game opens a page, iOS 27 design, Live Activity, widgets, Siri; same pages on Android | ✅ |
| 4.4.9 | iPhone app is now called *Idle Remote*, demo without a PC, prepared for TestFlight and AltStore PAL | ✅ |
| 4.5.0 | Smooth new window of the Python program: designs, pages and lists react at once, running games are green | ✅ |
| 4.5.1 | Playlists of up to 32 favourite games that run until you stop them, and a mode for paid games only | ✅ |
| 4.5.2 | PC lighting (RGB): keyboard, mouse and fans show the running light of the window | ✅ |
| 4.5.3 | Playtime list with the tabs All, Open, Done and Skipped, always live | ✅ |
| 4.5.4 | Store search for cheap game packs with the price per new game, and marked games go into the Steam cart together | ✅ |
| 4.5.5 | Steam Ladder in the rank hunter: your place in the world, the region and the country, and whom you overtake next | ✅ |
| 4.5.6 | Moving folders: the bar runs all the time; pop-ups open where the program is; whole change log kept offline | ✅ |
| 4.5.7 | One picture store for all windows; game list, wishlist, inventory and prices are there at once after the start; all caches in one table | ✅ |
| 4.5.8 | Connect an old data folder after a new Windows: recognised and merged, nothing overwritten | ✅ |
| 4.5.9 | Phone remote on the road without a VPN: through a mailbox in your own free Cloudflare account; Tailscale stays as an option with step-by-step help | ✅ |
| 4.6.0 | Idle games make room by themselves when you start a game, so it stays at 32; no 33 games after an update | ✅ |
| 4.6.1 | Achievements are counted once during a run; playtime and status line follow the open view; the classic window redraws without lag | ✅ |
| 4.6.2 | Package catalog: every package on Steam in the cache database, kept fresh by Steam's list of changes | ✅ |
| 4.6.3 | Change log window: unfinished versions are marked, and every older version can be brought back | ✅ |
| 4.6.4 | Table in the Achievements tab: library, free packages and every game on Steam, each with what the Steam profile counts | ✅ |
| 4.6.5 | Phone remote: the address list says how Cloudflare fits in and whether it is set up | ✅ |
| 4.6.6 | Phone remote: one card for home and the road, a fixed address, and which way is in use | ✅ |
| 4.6.7 | Phone app: opens straight with the main PC, the overview can be switched off, the way of the connection is shown | ✅ |
| 4.6.8 | Phone app: ping button with the milliseconds to the PC and back, change log by tapping the app version | ✅ |
| 4.6.9 | Shared places: the game furthest from its target pauses, a nearly finished one no longer waits after a restart | ✅ |
| 4.7.0 | One window for the PC program, the Qt one; the classic window and the Flutter program for the PC get a goodbye release | ✅ |
| 4.7.1 | One program for the PC: the Flutter program is no longer included, the phone apps stay | ✅ |
| 4.7.2 | Ping history: every measurement is kept on the PC, in both directions, and shown in the phone app | ✅ |
| 4.7.3 | Updates in plain sight: buttons in the title bar, a Windows notification with a countdown, and a card while the window is away | ✅ |
| 4.7.4 | Faults from everyday use: files in use, games Steam refuses, and the market sign-in | ✅ |
| 4.7.5 | Notifications straight from the phone app, without ntfy: at once on Android, prepared for the iPhone | ✅ |
| 4.7.6 | Inventory kept for good: contents, prices, price history, and the whole Steam market if you like | ✅ |
| 4.7.7 | The window no longer freezes when you open the change log | ✅ |
| 4.7.8 | History of every inventory item: how many you had, what it cost, and when | ✅ |
| 4.7.9 | Only two names are left: desktop app and phone app | ✅ |
| 4.8.0 | The window no longer freezes while the inventory loads; the Steam market says what it is waiting for | ✅ |
| 4.8.1 | All cache settings of the whole app stand sorted in one place in the settings | ✅ |
| 4.8.2 | Price history of every item on the Steam market if you like, and separate update intervals for your own items and the whole market | ✅ |
| 4.8.3 | Achievements of a missing DLC no longer block the run, and the program shows which DLC holds the rest and what it costs | ✅ |
| 4.8.4 | Free Packages looks for free DLCs of every game and adds them right after it | ✅ |
| 4.8.5 | Free Packages counts correctly again: no more packages “not loaded yet” that are already in the list | ✅ |
| 4.8.6 | Phone app: the log as a mini terminal | ✅ |
| 4.8.7 | Rank hunter: compare paid games only, live hours on the iPhone | ✅ |
| 4.8.8 | Android app: rebuilt from the ground up in the Pixel look | ✅ |
| 4.8.9 | Internet outage: the games keep running, afterwards the app compares with Steam, and an info board on the phone shows the result | ✅ |
| 4.9.0 | The Android app updates itself, right next to the change log; the iPhone app says when there is a new version | ✅ |
| 4.9.1 | Fewer freezes: Free Packages, inventory and statistics no longer hold up the window | ✅ |
| 4.9.2 | Unlock pace after real profiles: several profiles, preview per game, own profile per game, quiet nights | ✅ |
| 4.9.3 | Savegames of games that are not from Steam, and safer backups of saves in the Windows registry | ✅ |
| 4.9.4 | Quick start: the window opens as soon as the overview is ready, the other pages follow in a quiet moment | ✅ |
| 4.9.5 | Manage phones: a list of all paired phones, rights for each one (look only, control, admin), signing off single phones | ✅ |
| 4.9.6 | Messenger between the PC and the phones: single and group chats, end-to-end encrypted | ✅ |
| 4.9.7 | Achievement sets with bars and a goal of their own; unlocking by hand skips what is out of reach | ✅ |
| 4.9.8 | News to Discord, Telegram, Home Assistant or an address of your own, each with its own choice of messages and a test button | ✅ |
| 4.9.9 | A watch list for items on the Steam market with a price alarm on PC and phone | ✅ |
| 5.0.0 | No more rare crash while the window opens or closes | ✅ |
| 5.0.1 | iPhone app: the messenger works in the demo, and says so when the Keychain is closed | ✅ |
| 5.0.2 | Shows and reports free games at Epic, GOG and Prime Gaming, with end date and link to the store page | ✅ |
| 5.0.3 | Swap spare trading cards one for one with friends | ✅ |
| 5.0.4 | Self-destruct mode: the whole library at once | ✅ |
| 5.0.5 | Fixed: Wrong headings in the settings | ✅ |
| 5.0.6 | Year in review with a Steam Replay page: Steam's own numbers next to those of the app | ✅ |
| 5.0.7 | Fixed: Self-destruct mode on a Mac | ✅ |
| 5.0.8 | Fixed: One entry in the taskbar and Start menu of Windows | ✅ |
| 5.0.9 | Fixed: The Setup no longer gives up because of a program that has already ended | ✅ |
| 5.1.0 | Pair a phone from anywhere, over mobile data and with a VPN on | ✅ |
| 5.1.1 | The iPhone shows its own name, and the decimals you chose count everywhere | ✅ |
| 5.1.2 | The log on the phone is live and as long as you like | ✅ |
| 5.1.3 | Android app: back to an older version, and a new name | ✅ |
| 5.1.4 | Total playtime with up to 20 decimals, split down to attoseconds | ✅ |
| 5.1.5 | The year in review is now on the phone too | ✅ |
| 5.1.6 | A browser extension that shows on Steam's pages how far a game is here | ✅ |
| 5.1.7 | The PC stays awake while it idles and can go to sleep when everything is finished | ✅ |
| 5.1.8 | A die picks from your own library what you play today | ✅ |
| 5.1.9 | A release calendar shows when the games on your wishlist come out | ✅ |
| 5.2.0 | Phone app: Android 7.0 reaches GitHub again | ✅ |
| 5.2.1 | Phone app: The log no longer breaks off while loading | ✅ |
| 5.2.2 | Rank hunter: plain countdowns, a second goal and the total in days | ✅ |
| 5.2.3 | Tick off internet outages, look them up later, and see all IP addresses | ✅ |
| 5.2.4 | Tripwire: how much is missing, why, and how to fix it | ✅ |
| 5.2.5 | Phone app: Android phones show their model | ✅ |
| 5.2.6 | A phone can bring in another phone | ✅ |
| 5.2.7 | Phone remote: everything on one clear page, with one QR code | ✅ |
| 5.2.8 | Android app: demo without a PC, ready for Google Play | ✅ |
| 5.2.9 | Setup assistant: step by step through the most important settings | ✅ |

## For developers

```bat
set PYTHONPATH=src
python -m steam_idle.worker --appid 480 --minutes 2 [--achievements] [--dll PATH] [--stop-file PATH] [--parent-pid PID]
python -m steam_idle.app          # the GUI (same as start.bat)
python -m unittest discover -s tests
python packaging\build.py         # builds Portable .exe and Setup.exe (requires PyInstaller + Inno Setup)
```

Modules: `library` (Web API + local Steam cache), `freepackages` (Steam Store free search, SteamDB SubID parser & rate-limited claimer), `steam_login` (Mini-Browser CDP login & silent 24h renewal), `debug_log` (3-level continuous logger with secret redaction & crash hooks), `config` (config.json / done.json / claimed_free.json), `cleanup` (safe leftover cleanup & Steam restart), `scheduler` (selection and parallel workers), `worker` + `steamworks` (one game), `app` + `i18n` (Tkinter GUI, English/German).

The worker prints `STATUS starting|achievements|running|finished|stopped|error` lines; exit codes: `0` finished/stopped, `2` DLL problem, `3` Steam init failed. The tests use a fake Steam library compiled with gcc (Linux/macOS).

## Community

[Code of Conduct](CODE_OF_CONDUCT.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Code signing policy](CODE_SIGNING.md) · [Accessibility](ACCESSIBILITY.md) · [Support](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki)

## Disclaimer

This project is meant for use with **your own** Steam account only. Idling playtime and unlocking achievements may go against the spirit of the Steam Subscriber Agreement and individual game rules. Never use it with games that have anti-cheat protection. Use at your own risk. This project is not affiliated with Valve Corporation. Steam and the Steam logo are trademarks of Valve Corporation.

## License

[MIT](LICENSE) – translations of this README are provided for convenience; the English version is authoritative.

The packaged Python program also contains PySide6 (LGPLv3) and PySide6-Fluent-Widgets (GPLv3) and is therefore passed on under the terms of the GPLv3. The source code in this repository stays MIT. QR: [qrcodegen](third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
