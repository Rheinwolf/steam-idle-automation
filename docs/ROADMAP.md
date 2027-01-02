# Roadmap

> 🌍 **English** · [Deutsch](i18n/de/ROADMAP.md) · [Français](i18n/fr/ROADMAP.md) · [Español](i18n/es/ROADMAP.md) · [Italiano](i18n/it/ROADMAP.md) · [Português (BR)](i18n/pt-BR/ROADMAP.md) · [Nederlands](i18n/nl/ROADMAP.md) · [Polski](i18n/pl/ROADMAP.md) · [Русский](i18n/ru/ROADMAP.md) · [Українська](i18n/uk/ROADMAP.md) · [Türkçe](i18n/tr/ROADMAP.md) · [日本語](i18n/ja/ROADMAP.md) · [简体中文](i18n/zh-CN/ROADMAP.md) · [繁體中文](i18n/zh-TW/ROADMAP.md) · [한국어](i18n/ko/ROADMAP.md) · [العربية](i18n/ar/ROADMAP.md) · [हिन्दी](i18n/hi/ROADMAP.md) · [Bahasa Indonesia](i18n/id/ROADMAP.md) · [Tiếng Việt](i18n/vi/ROADMAP.md) · [ไทย](i18n/th/ROADMAP.md) · [বাংলা](i18n/bn/ROADMAP.md) · [اردو](i18n/ur/ROADMAP.md) · [Español (Latinoamérica)](i18n/es-419/ROADMAP.md) · [Português (Portugal)](i18n/pt-PT/ROADMAP.md) · [Bahasa Melayu](i18n/ms/ROADMAP.md) · [Čeština](i18n/cs/ROADMAP.md) · [Magyar](i18n/hu/ROADMAP.md) · [Română](i18n/ro/ROADMAP.md) · [Svenska](i18n/sv/ROADMAP.md) · [Ελληνικά](i18n/el/ROADMAP.md) · [Български](i18n/bg/ROADMAP.md) · [Dansk](i18n/da/ROADMAP.md) · [Suomi](i18n/fi/ROADMAP.md) · [Norsk bokmål](i18n/nb/ROADMAP.md) · [Hrvatski](i18n/hr/ROADMAP.md) · [Slovenčina](i18n/sk/ROADMAP.md) · [Lietuvių](i18n/lt/ROADMAP.md) · [Slovenščina](i18n/sl/ROADMAP.md) · [Latviešu](i18n/lv/ROADMAP.md) · [Eesti](i18n/et/ROADMAP.md) · [Gaeilge](i18n/ga/ROADMAP.md)

[← Back to the front page](../README.md)

Every version with what it brought. The details are in the [change log](../CHANGELOG.md).

| Version | Content | Status |
|---|---|---|
| 0.0.1 | Initial commit: the repository with its README | ✅ |
| 0.0.2 | Project skeleton, license, documentation, translations | ✅ |
| 0.0.3 | Fix: release workflow for the SHA-256 repository | ✅ |
| 0.0.4 | Background worker (`steam_api64.dll` via `ctypes`, multiple SDK versions, optional achievements) | ✅ |
| 0.0.5 | Tkinter GUI, library loading, filters, queue, progress file, `start.bat` | ✅ |
| 0.0.6 | Modern dark interface with live overview: running games, time left, progress bars | ✅ |
| 0.0.7 | Target playtime: each game runs only until just past the target, shortest first | ✅ |
| 0.0.8 | “Achievements only” mode: unlock achievements without idling playtime | ✅ |
| 0.0.9 | Whole library: free licenses, installed apps/tools, own AppIDs, filters, library-wide progress | ✅ |
| 0.1.0 | Complete local Steam library (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), auto `steam_api64.dll`, Portable & Installer `.exe` | ✅ |
| 0.1.1 | Fix: Windows release smoke test in GitHub Actions | ✅ |
| 0.1.2 | Fix: achievements with Steam SDK 1.35–1.49 DLLs (via ISteamClient) | ✅ |
| 0.1.3 | Achievement pacing (max per game + delay in seconds) & selectable shared data folder (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Complete Achievements overview (`unlocked / total`, progress bars, open & finished games, live updates) | ✅ |
| 0.1.5 | Start button that knows the current mode, preview of the achievement pacing | ✅ |
| 0.1.6 | Separate Achievements concurrency (`Games at once`, default 1) independent from playtime idling | ✅ |
| 0.1.7 | Optional API key (instant local Steam client mode + Pros/Cons comparison, hybrid API mode kept active) | ✅ |
| 0.1.8 | Automatic Steam leftover cleanup (empty shader cache & orphaned registry for uninstalled games), UI tip & one-click Steam restart | ✅ |
| 0.1.9 | **🎁 Free Packages & Auto-Pipeline:** Detailed free-package search & filters (ALL / No Demos / Achievements / SteamDB import) → Claim (50/h background loop) → Reload → Achievements → Playtime | ✅ |
| 0.2.0 | **🎁 Free Packages Live Overview & Most-Achievements-First Sorting:** 6-column color-coded live table, `🏆 Most Achievements first` ranking, CookieJar session fix, `✔ Test session`, and reliable 50/h Cooldown detection | ✅ |
| 0.2.1 | **🎁 Free Packages under Overview, Settings cleanup & Cooldown Auto-Probe:** Compact Free Packages view inside Overview (`⏱` / `🏆` / `🎁`), session & pipeline settings moved to Settings, configurable 60 s Cooldown auto-test & lossless restart from front | ✅ |
| 0.2.2 | **Shared 32-Slot Pool, Independent Start/Stop, `0 = off` / Endless Mode & Live ALL Free Packages Stream + Cache:** Independent Playtime / Achievements / Free Packages runners with `32/32` warning, removed legacy Extras achievements checkbox, live real-time streaming & `free_cache.json` disk cache for ALL free packages without `x/50` batch cap | ✅ |
| 0.2.3 | **Adaptive Learning ETA in all 3 modes (`eta_stats.json`):** Completion duration & date/time in Playtime, Achievements & Free Packages (with burst-guarded multi-day rhythm learning that gets more accurate over time) + live Scan ETA | ✅ |
| 0.2.4 | **Virtualized Full-Catalog Tables (`VirtualTable`, 60 FPS for 66,000+ rows):** Removed the 450-row display limit so every single loaded Free Package is scrollable with `#` rank column & live range indicator (`Rows 1–18 of 66,122`), plus virtualized Playtime/Achievements tables & cached `packageinfo.vdf` lookup | ✅ |
| 0.2.5 | **Auto-Refresh (Start & Live) + Standby / Watch Mode:** Always refreshes library on Start, periodically while running (configurable, default 3 min), and automatically when Free Packages claims new games – finished Playtime/Achievements runners stay in **⏸ Standby** waiting for new games until manual Stop | ✅ |
| 0.2.6 | **Resilient 100 % Free Packages Scanner:** Patient `HTTP 429` auto-resume with live countdown & adaptive pacing, automatic retries for `5xx` / timeouts / `IncompleteRead` & mid-catalog empty pages so 10,000–66,000+ item scans run all the way to 100 % without stopping early | ✅ |
| 0.2.7 | **Row Highlight + Double-Click Steam Links, Worker UTF-8 Fix & Deterministic 100 % Scan:** Click any row to highlight across all columns & double-click (`Enter`) to open its Steam Store page; fixed `cp1252` worker crash on Unicode achievement names; deterministic `Released_DESC` catalog scan (no ~30 % Relevance duplicates) + non-blocking overnight session expiry warning | ✅ |
| 0.2.8 | **Built-in Steam Mini-Browser Login & Automatic 24h Session Renewal (`steam_login.py`):** One-click `🌐 Steam Login` chromeless popup (Edge/Chrome/Brave) automatically captures & verifies `sessionid` + `steamLoginSecure` without F12 DevTools, plus silent background 24h cookie auto-renewal when "Remember me" is enabled | ✅ |
| 0.2.9 | **Mini-Browser Windows 11 Edge Relaunch Fix:** Fixes early cancel caused by Edge's compat-layer relauncher (`--edge-skip-compat-layer-relaunch`), tracks browser liveness via CDP, closes cleanly via `Browser.close` with zero orphan processes, and redirects to Steam Store home instead of `/account/licenses/` | ✅ |
| 0.3.0 | **Configurable Continuous Debug Logging (`debug_log.py`):** 3 selectable file log levels (**Off** / **Important only** / **Everything** full trace incl. `worker --debug`, HTTP/CDP/pool/crash hooks) appending to one continuous `steam_idle.log` with blank-line restart breaks, automatic secret redaction & quick **📜 Log** tab toolbar | ✅ |
| 0.3.1 | **Cooldown-Safe 3× Auto-Skip & Clickable Skipped Details Dialog:** Automatically skips single unclaimable / region-locked Free Packages after 3 confirmed non-cooldown rejections (rotating cooldown probes so nothing stalls), persists exact skip reasons in `claimed_free.json`, and makes **`X skipped ↗`** under **Added** clickable with category filter, search, Steam Store link & **↻ Retry** | ✅ |
| 0.3.2 | **Always-Visible, Larger, High-Contrast Scrollbars:** Enforces a 10 % minimum thumb height (`virtual_table.py`) so 25,000–100,000+ row lists never shrink the handle to 1 px, upgrades all scrollbars to a permanent ~19 px steel-blue Steam style with grip lines, packs them first so they never clip, and replaces the Log tab's native auto-hiding scrollbar | ✅ |
| 0.3.3 | **Right-Click Manual Skip Context Menu for Free Packages:** Right-click any package row to skip (or undo skip), open its Steam page, or copy its AppID/SubID — takes effect live even during an active cooldown and appears under **👤 Manually skipped** in the clickable **`X skipped ↗`** dialog | ✅ |
| 0.3.4 | **Random Full-Catalog Sanity Probe Against 3+ Blocked Clusters:** Before declaring cooldown on 3 consecutive `HTTP 500`s, tests up to 2 fresh random packages from across the entire catalog — cleanly breaks deadlocks even with 10+ consecutive region-locked games at the top (and randomizes cooldown probes too) | ✅ |
| 0.3.5 | **Failed Random Probe Cleanup & Clearer Table Colors:** Failed random sanity & cooldown probes immediately reset to `"waiting"` at their original rank (no stuck green rows) with race-free UI updates; warm amber for in-flight requests, green strictly for added packages | ✅ |
| 0.3.6 | **Configurable Achievements Unlock & Overview Order (7 Modes + Live Reshuffle):** Selectable order dropdown in **🏆 Achievements** & Settings (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) with live queue re-sorting | ✅ |
| 0.3.7 | **1:1 Achievements Table ↔ Queue Sync & Right-Click Re-Queue:** Already-checked titles with server-protected achievements appear cleanly under `✔ checked (protected)` below genuine open games (zero jumping on Start/Stop), with right-click **↻ Re-check for achievements** | ✅ |
| 0.3.8 | **Cross-Platform Stable Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64):** Full macOS/Linux Steamworks (`libsteam_api.dylib` Universal2/ARM64 & `libsteam_api.so` ELF64), Steam folders (incl. Flatpak/Snap), macOS/Linux UI polish, `.dmg` / `.tar.gz` / `.deb` packaging & 4-OS CI/Release pipeline | ✅ |
| 0.3.9 | **Dark Unfocused Windows Titlebar, Clean Dropdowns & Right-Click Single-Item Start/Claim:** Native dark Windows 10/11 DWM caption bar that stays dark when unfocused, no sticky blue Combobox text highlight, and right-click single-game/package start & claim in all 3 modes (**⏱ Playtime**, **🏆 Achievements**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages push new games live into Playtime and Achievements | ✅ |
| 0.4.1 | Fix: closing a maximized window no longer clicks through to the window behind it | ✅ |
| 0.4.2 | New edition: native Flutter/Dart desktop app | ✅ |
| 0.4.3 | Flutter edition: all features of the Python app, plus regression tests | ✅ |
| 0.4.4 | Flutter edition: all settings, cover cache, complete debug log and a Windows installer | ✅ |
| 0.4.5 | Free Packages: live statistics, scan settings in place, 8 sort orders | ✅ |
| 0.4.6 | Free Packages list fixed: achievements, sorting, pause reasons, names, AppID and selection | ✅ |
| 0.4.7 | Flutter: settings that were only saved now really work, safety questions, "Show list" and "Test session" | ✅ |
| 0.4.8 | Flutter: right-click menus, full skipped list, explanations, own data folder, store scan order | ✅ |
| 0.4.9 | Flutter app in English and German with a language switch | ✅ |
| 0.5.0 | Python app: Free Packages list order, status tabs and clickable tiles | ✅ |
| 0.5.1 | Games Steam refuses are skipped during the Achievements run | ✅ |
| 0.5.2 | Separate installers for Python and Flutter, correct version labels | ✅ |
| 0.5.3 | Python/Tkinter and Flutter/Dart become two separate programs | ✅ |
| 0.5.4 | The whole library is found again (Steam's new split appinfo cache) | ✅ |
| 0.5.5 | Playtime order (least time left first) and a reliable stop at the target | ✅ |
| 0.5.6 | One list in start order, Achievements tabs, Flutter Portable as a single EXE | ✅ |
| 0.5.7 | 📱 Phone remote control for both programs | ✅ |
| 0.5.8 | Combo Setup for both programs; every Setup is also the updater | ✅ |
| 0.5.9 | A search box in every table column | ✅ |
| 0.6.0 | Steam's real free-license limit, HTTP 403 fix, all 84 result codes | ✅ |
| 0.6.1 | Portable versions for Linux (AppImage) and macOS (ZIP) | ✅ |
| 0.6.2 | Owned games from the Steam account, check before claiming, ignore/wishlist filters | ✅ |
| 0.6.3 | Protected achievements are skipped, refund protection | ✅ |
| 0.6.4 | Steam login cookies kept in the Windows Credential Manager | ✅ |
| 0.6.5 | 📱 Phone app for Android and iPhone | ✅ |
| 0.6.6 | Free Packages: only giveaways, demos really off | ✅ |
| 0.6.7 | Achievement view for each game: unlock or lock single achievements | ✅ |
| 0.6.8 | Natural achievement unlocking: most common first, random pauses | ✅ |
| 0.6.9 | Watcher mode: claims limited-time giveaways automatically | ✅ |
| 0.7.0 | Clean up free licenses | ✅ |
| 0.7.1 | Farm trading cards | ✅ |
| 0.7.2 | Idling pauses while you play yourself | ✅ |
| 0.7.3 | Uses Steam's own steamclient64.dll | ✅ |
| 0.7.4 | Redeem many Steam keys at once | ✅ |
| 0.7.5 | Wishlist and deal alarm | ✅ |
| 0.7.6 | Disk space and installs | ✅ |
| 0.7.7 | Encrypted phone remote (TLS with certificate pinning) | ✅ |
| 0.7.8 | Savegame manager | ✅ |
| 0.7.9 | Running games no longer show the current run twice | ✅ |
| 0.8.0 | Optional library tidy-up, smarter free-license clean-up | ✅ |
| 0.8.1 | Smarter multi-stage time-left estimate that learns your rhythm | ✅ |
| 0.8.2 | Certificates from proven libraries (no own crypto) | ✅ |
| 0.8.3 | Idle target "price per hour" | ✅ |
| 0.8.4 | Verified updates, safer phone remote, code scan reviewed | ✅ |
| 0.8.5 | Statistics dashboard with account value | ✅ |
| 0.8.6 | Community standards, templates and a wiki in 17 languages | ✅ |
| 0.8.7 | Complete wiki: 12 pages in 17 languages | ✅ |
| 0.8.8 | Wiki taken back for now | ✅ |
| 0.8.9 | Free Packages keep going after an internet outage | ✅ |
| 0.9.0 | Complete wiki: 12 pages in 17 languages | ✅ |
| 0.9.1 | Autostart with the PC, resume after a restart, phone offline alarm | ✅ |
| 0.9.2 | DLC and mods without their base game are recognised | ✅ |
| 0.9.3 | Free base games first, paid games skipped, "Retry skipped" fixed | ✅ |
| 0.9.4 | Retry protected achievements, Free Packages reload dialog | ✅ |
| 0.9.5 | Free Packages cache saved readable (one entry per line) | ✅ |
| 0.9.6 | Retry protected achievements from a menu on its own tab | ✅ |
| 0.9.7 | Honest counters while searching, dialogs open over the app window | ✅ |
| 0.9.8 | A clear reason for every store page without a free license | ✅ |
| 0.9.9 | Setup closes the running program first, keeps the desktop shortcut, Design Alpha look | ✅ |
| 1.0.0 | Early Access recognised, Steam decides about the activation limit | ✅ |
| 1.0.1 | Design Alpha Setup shows a live list of copied files | ✅ |
| 1.0.2 | Crash-safe saving in both apps, release gate | ✅ |
| 1.0.3 | Packages are claimed in the order the list shows | ✅ |
| 1.0.4 | Every release builds exactly the commit that started it | ✅ |
| 1.0.5 | No false "session expired" at Steam's limit | ✅ |
| 1.0.6 | Settings page in up to three columns on wide screens | ✅ |
| 1.0.7 | Total time left for all three modes | ✅ |
| 1.0.8 | Combined target, change the target live during a run | ✅ |
| 1.0.9 | Achievement count like the Steam profile (switchable) | ✅ |
| 1.1.0 | 🤖 AI assistants (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … can read and (optionally) control the program | ✅ |
| 1.1.1 | "Connect Claude Desktop" finds the new Claude data folder | ✅ |
| 1.1.2 | Keeps running next to the clock (tray icon with overview), remembers the window | ✅ |
| 1.1.3 | Steam-profile check explained in the settings and can start over; profile number fixed | ✅ |
| 1.1.4 | Complete roadmap again, every release becomes a GitHub deployment | ✅ |
| 1.1.5 | Windows .exe with its own bootloader and file details (publisher Rheinwolf), fewer Defender false alarms | ✅ |
| 1.1.6 | Every release also gets its package; old releases recorded as deployments | ✅ |
| 1.1.7 | Every JSON file readable and sorted A–Z / 0–∞, new entries filed in place | ✅ |
| 1.1.8 | Native Windows ARM64 downloads for both programs (Steam worker stays x64) | ✅ |
| 1.1.9 | Cache the whole Steam catalog (update / rebuild) and a cache folder of its own | ✅ |
| 1.2.0 | The catalog indexes every app (demos, DLC, mods …) with store details and a statistics window | ✅ |
| 1.2.1 | One shared change log: shared changes written once | ✅ |
| 1.2.2 | Phone pairing encrypted with Windows, one-time codes, PC found again, own TOTP password, app start screen | ✅ |
| 1.2.3 | Flutter fix: encrypting old settings no longer blocks config.json | ✅ |
| 1.2.4 | One animated Windows Setup for both programs (x64/ARM64), single files in one ZIP | ✅ |
| 1.2.5 | Update in seconds without an installer: background download, one click, running games keep going | ✅ |
| 1.2.6 | Flutter program on Linux and macOS, one Setup each for Linux (.run) and macOS (.dmg) | ✅ |
| 1.2.7 | Steam login survives updates, closing the login window no longer jams the button | ✅ |
| 1.2.8 | Steam-profile check covers the whole catalog again (counts first, 429 slows down) | ✅ |
| 1.2.9 | Steam's own steamclient64.dll is the default everywhere (game DLL = debug option) | ✅ |
| 1.3.0 | Every deployment names its version, no more gaps | ✅ |
| 1.3.1 | All caches in one SQLite file (steam_cache.db), cache management in the settings | ✅ |
| 1.3.2 | Complete Windows release of 1.3.1 (Flutter tests also on Windows) | ✅ |
| 1.3.3 | Always the newest SQLite in both programs, version shown in the cache management | ✅ |
| 1.3.4 | Cache management live and correct, Free Packages cache with every kind | ✅ |
| 1.3.5 | Preview Windows Setup for every pull request (try before release) | ✅ |
| 1.3.6 | AES-256 encryption of all secrets on every system + transfer package (Argon2id) | ✅ |
| 1.3.7 | Stats & achievement editor (edit values like SAM/SGI, backups, 20 options) | ✅ |
| 1.3.8 | Idle schedules: when each function may run (rules, per function, date range) | ✅ |
| 1.3.9 | Save places beyond Steam Cloud from the Ludusavi database | ✅ |
| 1.4.0 | Python interface in 17 languages, follows the system language | ✅ |
| 1.4.1 | Savegame editor (JSON/INI/XML/plist/SQLite/registry/hex, backup before every change, 22 options) | ✅ |
| 1.4.2 | Native iPhone app with Liquid Glass (iOS 26), new app icons, 26 design options | ✅ |
| 1.4.3 | Flutter interface in 17 languages, follows the system language | ✅ |
| 1.4.4 | Fix: Python window froze on "Check for updates" | ✅ |
| 1.4.5 | Fix: Free Packages no longer lists unreleased ("Coming soon") games | ✅ |
| 1.4.6 | Cache & Steam catalog in one place, profile check no longer restarts at the library | ✅ |
| 1.4.7 | Own Savegames tab: search the whole library, edit, back up or open saves in one click; right-click → Edit save | ✅ |
| 1.4.8 | Fix: mouse wheel scrolled the window behind a dialog as well | ✅ |
| 1.4.9 | Store search tab: whole Steam catalog, filters, presets, hide owned games | ✅ |
| 1.5.0 | Update window shows shared changes; one-click update for all-users installations | ✅ |
| 1.5.1 | Free Packages: fine filter by rating, tags and language, playtests, pause while you play | ✅ |
| 1.5.2 | Idling pauses while you play on another device (e.g. Steam Deck) | ✅ |
| 1.5.3 | Collections fill themselves by rules (demos, 100 %, genre, tags, rating …), with preview and backup | ✅ |
| 1.5.4 | Unlock pace like a playthrough: order and pauses from the worldwide rates or a friend's public profile | ✅ |
| 1.5.5 | Command line and server mode without a window, plus a Docker image with Steam | ✅ |
| 1.5.6 | AI assistants in the Flutter program too; real Claude plugin in every release; connect window with lamps | ✅ |
| 1.5.7 | Savegames in plain words, cheat menu for 20 games, mods from their own GitHub repository (offline games only) | ✅ |
| 1.5.8 | New Python window (Qt) with designs, running light and smooth scrolling; the classic window stays available | ✅ |
| 1.5.9 | Switch between your own Steam accounts without a password; every account with its own lists and settings | ✅ |
| 1.6.0 | One animated Setup for Linux: both programs, x86_64 and ARM64 in a single file | ✅ |
| 1.6.1 | Trading cards, inventory and Community Market in one window: prices, gem values, missing cards, selling only after your yes | ✅ |
| 1.6.2 | Steam event helper: what the sale gives for free, what is still open, dates and reminders; discovery queue on request | ✅ |
| 1.6.3 | Manage screenshots (backup, restore, export, add) and Workshop files, including leftovers of uninstalled games | ✅ |
| 1.6.4 | Idle target “as long as people need to finish the game” (IGDB or your own times) with a library column | ✅ |
| 1.6.5 | Quickest 100 % in your library, guide search for every achievement, chart of your unlocks over time | ✅ |
| 1.6.6 | Use free achievement places for playtime | ✅ |
| 1.6.7 | Flutter program: usable right after an update, running games stay visible, window opens on the right monitor | ✅ |
| 1.6.8 | Missing game pictures filled in from Steam and SteamGridDB, pictures in the Python library list | ✅ |
| 1.6.9 | Steam family: borrowed games with their owner and careful rules for idling them | ✅ |
| 1.7.0 | All new functions tested together: shared places, small windows and leftover German texts fixed | ✅ |
| 1.7.1 | Update window with the whole change log in your language; unfinished releases are skipped | ✅ |
| 1.7.2 | New window: smooth scrolling, filters without waiting, pictures read ahead; games keep running when you change the window | ✅ |
| 1.7.3 | The Setup updates while games are running | ✅ |
| 1.7.4 | Pictures of the whole Steam store in advance, if you like: size measured first, pause and continue | ✅ |
| 1.7.5 | Games without a licence count as checked instead of staying open forever | ✅ |
| 1.7.6 | Row numbers on the far left of every game list, only as a guide while scrolling | ✅ |
| 1.7.7 | Automatic updates: off, load only or install by itself, with your own search times and no Windows question | ✅ |
| 1.7.8 | Store pictures load again after Steam moved its picture server, and errors name the real reason | ✅ |
| 1.7.9 | The new window is sorted and compact: own menu entries, centred settings, zoom for the lists and the window | ✅ |
| 1.8.0 | Automatic updates no longer wait for Free Packages, which carries on afterwards where it was | ✅ |
| 1.8.1 | Free Packages also carries on after an update when the Steam login is not saved | ✅ |
| 1.8.2 | Playtime is counted once: right hours after an update, a stop or a pause | ✅ |
| 1.8.3 | All folders in one overview: move each to a place of its own, safely copied and compared | ✅ |
| 1.8.4 | New free packages arrive live from Steam's list of changes and go to the front of the queue | ✅ |
| 1.8.5 | Updates can be announced by push instead of being searched for; the fixed search time is gone | ✅ |
| 1.8.6 | After an update the window comes back maximized and on its monitor, even if it was minimized | ✅ |
| 1.8.7 | The icon next to the clock is there as long as the program runs | ✅ |
| 1.8.8 | Push messages to the phone, even when the phone app is closed, plus an alarm when the PC falls silent | ✅ |
| 1.8.9 | Card market: highest buy order, new prices for own listings, making and opening booster packs, community login repaired | ✅ |
| 1.9.0 | Playthrough time, Steam Deck and ProtonDB in the store search and the collection rules, templates “Mastered” and “Abandoned” | ✅ |
| 1.9.1 | Badges show which missing cards the bot of SteamCardExchange has in stock, with a link (no trade offers are sent) | ✅ |
| 1.9.2 | Steam Deck: a Decky plugin shows the idle status in Game Mode and starts or stops the PC | ✅ |
| 1.9.3 | Inventory as a main page: filter, protect and sell everything you never use | ✅ |
| 1.9.4 | Tripwire: the app notices by itself when Steam adds no playtime or shows other hours | ✅ |
| 1.9.5 | Rank hunter on the statistics page: total playtime, live countdown to the next goal, own rank title | ✅ |
| 1.9.6 | A report every morning on your phone: hours, new free games, achievements and errors since yesterday | ✅ |
| 1.9.7 | One button stops everything, a second one also closes the program for good | ✅ |
| 1.9.8 | Year in review: your PC's personnel file with hours, shifts and a letter of reference, only from recorded data | ✅ |
| 1.9.9 | Notice when you start a 33rd game yourself; an idle game can make room | ✅ |
| 2.0.0 | Steam sign-in renews itself in time; if it does run out, only Free Packages waits | ✅ |
| 2.0.1 | Rank hunter in the classic window too, one total playtime everywhere, the Steam limit explained in your language | ✅ |
| 2.0.2 | Much less memory: the Steam catalog lies in RAM only once, or only its active part if you like | ✅ |
| 2.0.3 | Sign in to Steam from the phone: one tap opens the Steam app, Free Packages goes on | ✅ |
| 2.0.4 | Quicker start of the Python program: window, overview and running games first, the rest one by one | ✅ |
| 2.0.5 | iPhone app: every card and every game opens a page, iOS 27 design, Live Activity, widgets, Siri; same pages on Android | ✅ |
| 2.0.6 | iPhone app is now called *Idle Remote*, demo without a PC, prepared for TestFlight and AltStore PAL | ✅ |
| 2.0.7 | Smooth new window of the Python program: designs, pages and lists react at once, running games are green | ✅ |
| 2.0.8 | Playlists of up to 32 favourite games that run until you stop them, and a mode for paid games only | ✅ |
| 2.0.9 | PC lighting (RGB): keyboard, mouse and fans show the running light of the window | ✅ |
| 2.1.0 | Playtime list with the tabs All, Open, Done and Skipped, always live | ✅ |
| 2.1.1 | Store search for cheap game packs with the price per new game, and marked games go into the Steam cart together | ✅ |
| 2.1.2 | Steam Ladder in the rank hunter: your place in the world, the region and the country, and whom you overtake next | ✅ |
| 2.1.3 | Moving folders: the bar runs all the time; pop-ups open where the program is; whole change log kept offline | ✅ |
| 2.1.4 | One picture store for all windows; game list, wishlist, inventory and prices are there at once after the start; all caches in one table | ✅ |
| 2.1.5 | Connect an old data folder after a new Windows: recognised and merged, nothing overwritten | ✅ |
| 2.1.6 | Phone remote on the road without a VPN: through a mailbox in your own free Cloudflare account; Tailscale stays as an option with step-by-step help | ✅ |
| 2.1.7 | Idle games make room by themselves when you start a game, so it stays at 32; no 33 games after an update | ✅ |
| 2.1.8 | Achievements are counted once during a run; playtime and status line follow the open view; the classic window redraws without lag | ✅ |
| 2.1.9 | Package catalog: every package on Steam in the cache database, kept fresh by Steam's list of changes | ✅ |
| 2.2.0 | Change log window: unfinished versions are marked, and every older version can be brought back | ✅ |
| 2.2.1 | Table in the Achievements tab: library, free packages and every game on Steam, each with what the Steam profile counts | ✅ |
| 2.2.2 | Phone remote: the address list says how Cloudflare fits in and whether it is set up | ✅ |
| 2.2.3 | Phone remote: one card for home and the road, a fixed address, and which way is in use | ✅ |
| 2.2.4 | Phone app: opens straight with the main PC, the overview can be switched off, the way of the connection is shown | ✅ |
| 2.2.5 | New README: Badges, app icon and pictures | ✅ |
| 2.2.6 | Phone app: ping button with the milliseconds to the PC and back, change log by tapping the app version | ✅ |
| 2.2.7 | Shared places: the game furthest from its target pauses, a nearly finished one no longer waits after a restart | ✅ |
| 2.2.8 | One window for the PC program, the Qt one; the classic window and the Flutter program for the PC get a goodbye release | ✅ |
| 2.2.9 | One program for the PC, part 1: The Flutter program is no longer built | ✅ |
| 2.3.0 | One program for the PC, part 2: Source code removed | ✅ |
| 2.3.1 | One program for the PC, part 3: The rest is removed | ✅ |
| 2.3.2 | One program for the PC: the Flutter program is no longer included, the phone apps stay | ✅ |
| 2.3.3 | Ping history: every measurement is kept on the PC, in both directions, and shown in the phone app | ✅ |
| 2.3.4 | New pictures in the README: One program for the PC | ✅ |
| 2.3.5 | Updates in plain sight: buttons in the title bar, a Windows notification with a countdown, and a card while the window is away | ✅ |
| 2.3.6 | Faults from everyday use: files in use, games Steam refuses, and the market sign-in | ✅ |
| 2.3.7 | Notifications straight from the phone app, without ntfy: at once on Android, prepared for the iPhone | ✅ |
| 2.3.8 | Inventory kept for good: contents, prices, price history, and the whole Steam market if you like | ✅ |
| 2.3.9 | The window no longer freezes when you open the change log | ✅ |
| 2.4.0 | History of every inventory item: how many you had, what it cost, and when | ✅ |
| 2.4.1 | Only two names are left: desktop app and phone app | ✅ |
| 2.4.2 | The window no longer freezes while the inventory loads; the Steam market says what it is waiting for | ✅ |
| 2.4.3 | All cache settings of the whole app stand sorted in one place in the settings | ✅ |
| 2.4.4 | Price history of every item on the Steam market if you like, and separate update intervals for your own items and the whole market | ✅ |
| 2.4.5 | Achievements of a missing DLC no longer block the run, and the program shows which DLC holds the rest and what it costs | ✅ |
| 2.4.6 | Free Packages looks for free DLCs of every game and adds them right after it | ✅ |
| 2.4.7 | Free Packages counts correctly again: no more packages “not loaded yet” that are already in the list | ✅ |
| 2.4.8 | Phone app: the log as a mini terminal | ✅ |
| 2.4.9 | Rank hunter: compare paid games only, live hours on the iPhone | ✅ |
| 2.5.0 | Android app: rebuilt from the ground up in the Pixel look | ✅ |
| 2.5.1 | Internet outage: the games keep running, afterwards the app compares with Steam, and an info board on the phone shows the result | ✅ |
| 2.5.2 | The Android app updates itself, right next to the change log; the iPhone app says when there is a new version | ✅ |
| 2.5.3 | Fewer freezes: Free Packages, inventory and statistics no longer hold up the window | ✅ |
| 2.5.4 | Unlock pace after real profiles: several profiles, preview per game, own profile per game, quiet nights | ✅ |
| 2.5.5 | Savegames of games that are not from Steam, and safer backups of saves in the Windows registry | ✅ |
| 2.5.6 | Quick start: the window opens as soon as the overview is ready, the other pages follow in a quiet moment | ✅ |
| 2.5.7 | Manage phones: a list of all paired phones, rights for each one (look only, control, admin), signing off single phones | ✅ |
| 2.5.8 | Messenger between the PC and the phones: single and group chats, end-to-end encrypted | ✅ |
| 2.5.9 | Achievement sets with bars and a goal of their own; unlocking by hand skips what is out of reach | ✅ |
| 2.6.0 | News to Discord, Telegram, Home Assistant or an address of your own, each with its own choice of messages and a test button | ✅ |
| 2.6.1 | A watch list for items on the Steam market with a price alarm on PC and phone | ✅ |
| 2.6.2 | No more rare crash while the window opens or closes | ✅ |
| 2.6.3 | iPhone app: the messenger works in the demo, and says so when the Keychain is closed | ✅ |
| 2.6.4 | Shows and reports free games at Epic, GOG and Prime Gaming, with end date and link to the store page | ✅ |
| 2.6.5 | Swap spare trading cards one for one with friends | ✅ |
| 2.6.6 | Self-destruct mode: the whole library at once | ✅ |
| 2.6.7 | Fixed: Wrong headings in the settings | ✅ |
| 2.6.8 | Year in review with a Steam Replay page: Steam's own numbers next to those of the app | ✅ |
| 2.6.9 | Fixed: Self-destruct mode on a Mac | ✅ |
| 2.7.0 | Fixed: One entry in the taskbar and Start menu of Windows | ✅ |
| 2.7.1 | Fixed: The Setup no longer gives up because of a program that has already ended | ✅ |
| 2.7.2 | Pair a phone from anywhere, over mobile data and with a VPN on | ✅ |
| 2.7.3 | The iPhone shows its own name, and the decimals you chose count everywhere | ✅ |
| 2.7.4 | The log on the phone is live and as long as you like | ✅ |
| 2.7.5 | Android app: back to an older version, and a new name | ✅ |
| 2.7.6 | Total playtime with up to 20 decimals, split down to attoseconds | ✅ |
| 2.7.7 | The year in review is now on the phone too | ✅ |
| 2.7.8 | A browser extension that shows on Steam's pages how far a game is here | ✅ |
| 2.7.9 | The PC stays awake while it idles and can go to sleep when everything is finished | ✅ |
| 2.8.0 | A die picks from your own library what you play today | ✅ |
| 2.8.1 | A release calendar shows when the games on your wishlist come out | ✅ |
| 2.8.2 | Phone app: Android 7.0 reaches GitHub again | ✅ |
| 2.8.3 | Phone app: The log no longer breaks off while loading | ✅ |
| 2.8.4 | Rank hunter: plain countdowns, a second goal and the total in days | ✅ |
| 2.8.5 | Tick off internet outages, look them up later, and see all IP addresses | ✅ |
| 2.8.6 | Tripwire: how much is missing, why, and how to fix it | ✅ |
| 2.8.7 | Phone app: Android phones show their model | ✅ |
| 2.8.8 | A phone can bring in another phone | ✅ |
| 2.8.9 | Phone remote: everything on one clear page, with one QR code | ✅ |
| 2.9.0 | Android app: demo without a PC, ready for Google Play | ✅ |
| 2.9.1 | Setup assistant: step by step through the most important settings | ✅ |
| 2.9.2 | Rank hunter: every next place, also far below the top 100 | ✅ |
| 2.9.3 | Phone app: long values no longer squash the text | ✅ |
| 2.9.4 | Phone list: how old is Android's security update? | ✅ |
| 2.9.5 | Messenger: the same settings on all devices | ✅ |
| 2.9.6 | Notifications: one message instead of 29, and tidier settings | ✅ |
| 2.9.7 | The same settings on all devices, not only in the messenger | ✅ |
| 2.9.8 | The settings of the program on the phone | ✅ |
| 2.9.9 | Phone app: the demo no longer mixes with your real PC | ✅ |
| 3.0.0 | Ask Steam Ladder again with one tap, on the phone and on the PC | ✅ |
| 3.0.1 | Rank hunter: places and hours in one list, and the number cards on top | ✅ |
| 3.0.2 | Self-destruct mode: installed games for real, and no phone may start it | ✅ |
| 3.0.3 | Free and paid games idle one after the other, and you choose the first list | ✅ |
| 3.0.4 | Every open trading card in one sweep, with a message when a card has arrived | ✅ |
| 3.0.5 | Lists of the same size in every mode, and only whole rows | ✅ |
| 3.0.6 | One number for every change, and a page for help and contact | ✅ |
| 3.0.7 | A small party when your total playtime reaches a goal, on the PC and on the phone | ✅ |
| 3.0.8 | Catch-up calculator for the playtime ranking of a game | ✅ |
| 3.0.9 | What idling costs in electricity | ✅ |
| 3.1.0 | Android: a widget for the home screen | ✅ |
| 3.1.1 | Tell your PC what to do: voice commands in the phone app | ✅ |
| 3.1.2 | Compare your playtime with your Steam friends | ✅ |
| 3.1.3 | iPhone: the widget catches up with Android | ✅ |
| 3.1.4 | Android and iPhone apps on the same footing | ✅ |
| 3.1.5 | Phone settings in a new order, the same everywhere from the start | ✅ |
| 3.1.6 | A Save button instead of changing everything at once | ✅ |
| 3.1.7 | Playtime is built from blocks, on its own page | ✅ |
| 3.1.8 | Security findings checked and gaps closed | ✅ |
| 3.1.9 | Fixes for the Playtime plans and the phone apps | ✅ |
| 3.2.0 | Lost 100 %: finished games that got new achievements | ✅ |
| 3.2.1 | Compare your playtime with friends on the phone too | ✅ |
| 3.2.2 | Hide single games in every list | ✅ |
| 3.2.3 | Browser extension: price and lowest price on store pages | ✅ |
| 3.2.4 | News and patch notes of your own games | ✅ |
| 3.2.5 | Sell the whole inventory at your own speed | ✅ |
| 3.2.6 | Compare your achievements with your Steam friends | ✅ |
| 3.2.7 | Buy missing trading cards as one parcel | ✅ |
| 3.2.8 | Fixes for selling, friends, news and hidden games | ✅ |
| 3.2.9 | Invisible to friends | ✅ |
| 3.3.0 | Paid prices | ✅ |
| 3.3.1 | Card watch | ✅ |
| 3.3.2 | Fixes for the card watch, stopping and changing accounts | ✅ |
| 3.3.3 | Wish prices for your wishlist | ✅ |
| 3.3.4 | Savegames backed up by themselves | ✅ |
| 3.3.5 | Your Steam level and the cheapest way up | ✅ |
| 3.3.6 | Safer savegame backups, fixes for wish prices and the Steam level | ✅ |
| 3.3.7 | The Steam check notices when Steam changes something | ✅ |
| 3.3.8 | Screenshots copied into your own folder by themselves | ✅ |
| 3.3.9 | Safer screenshot copies and a gentler Steam check | ✅ |
| 3.4.0 | Which games can go when a drive is full | ✅ |
| 3.4.1 | A diary of what you really played | ✅ |
| 3.4.2 | “Make room” and “Play diary” say the same, and nothing goes without a question | ✅ |
| 3.4.3 | A trophy cabinet with your rarest achievements | ✅ |
| 3.4.4 | Work off your pile of shame | ✅ |
| 3.4.5 | “Trophy cabinet” fills without the achievements mode, and “Pile of shame” knows your real pace | ✅ |
| 3.4.6 | Steam's downloads at a glance | ✅ |
| 3.4.7 | See which of your games can no longer be bought | ✅ |
| 3.4.8 | Idling always comes back after a download, and “Stop everything” reaches every question to Steam | ✅ |
| 3.4.9 | See which DLCs your games are missing and what they cost | ✅ |
| 3.5.0 | See, change and get back the launch options of all your games | ✅ |
| 3.5.1 | Launch options stay whole, passwords stay hidden, and no DLC is left out | ✅ |
| 3.5.2 | How many people are playing your games right now | ✅ |
| 3.5.3 | See the savegames in your Steam Cloud and copy them to your PC | ✅ |
| 3.5.4 | The Steam Cloud is really copied, and player numbers know what is usual | ✅ |
| 3.5.5 | Your own notes, ratings and states for every game | ✅ |
| 3.5.6 | Your games from other stores, compared with Steam | ✅ |
| 3.5.7 | Notes are never overwritten, and no launcher loses its games | ✅ |
| 3.5.8 | Programs that start and end with your games | ✅ |
| 3.5.9 | Watch and save your Workshop mods | ✅ |
| 3.6.0 | Every language is a file of its own | ✅ |
| 3.6.1 | Choose your font: 60 included, over 1,800 more on demand | ✅ |
| 3.6.2 | Languages stay, unplugged mods are not lost, programs start reliably | ✅ |
| 3.6.3 | Five new languages: Indonesian, Vietnamese, Thai, Bengali and Urdu | ✅ |
| 3.6.4 | Browser extension: market values on Steam's pages | ✅ |
| 3.6.5 | Languages and fonts live only in their folders | ✅ |
| 3.6.6 | The font dice: another font every few minutes, hours, days, weeks or months | ✅ |
| 3.6.7 | A game night with your Steam friends | ✅ |
| 3.6.8 | Silent updates keep the desktop shortcut, a failed Setup says so | ✅ |
| 3.6.9 | Three dialects: Bavarian, Low German and Swiss German | ✅ |
| 3.7.0 | The game night knows new friends, the browser asks calmly, dialect systems get German | ✅ |
| 3.7.1 | The whole phone app in real time | ✅ |
| 3.7.2 | Both times on the phone: for the games you have now, and with all free packages | ✅ |
| 3.7.3 | Steam sign-in with the phone works again, with a warning before it ends | ✅ |
| 3.7.4 | A new front page on GitHub, readable at a glance | ✅ |
| 3.7.5 | Steam level and trading cards find your badges again | ✅ |
| 3.7.6 | Every list fills the window, whatever its size | ✅ |
| 3.7.7 | Full screen has a visible way out, and a second start opens no second program | ✅ |
| 3.7.8 | A new banner: an endless knot of steel wire | ✅ |
| 3.7.9 | The badges on the front page are back in order | ✅ |
| 3.8.0 | The banner moves now | ✅ |
| 3.8.1 | Dialects move from the front page into the wiki | ✅ |
| 3.8.2 | New language: Spanish (Latin America) | ✅ |
| 3.8.3 | One refused package no longer holds up all the other free packages | ✅ |
| 3.8.4 | You set how many random packages are checked after a refusal | ✅ |
| 3.8.5 | Twelve small things from the old window are back | ✅ |
| 3.8.6 | New language: Portuguese (Portugal) | ✅ |
| 3.8.7 | New language: Malay | ✅ |
| 3.8.8 | New language: Czech | ✅ |
| 3.8.9 | New language: Hungarian | ✅ |
| 3.9.0 | New language: Romanian | ✅ |
| 3.9.1 | New language: Swedish | ✅ |
| 3.9.2 | New language: Greek | ✅ |
| 3.9.3 | New language: Bulgarian | ✅ |
| 3.9.4 | The window stays within reach when monitors are switched off and on | ✅ |
| 3.9.5 | New language: Danish | ✅ |
| 3.9.6 | New language: Finnish | ✅ |
| 3.9.7 | New language: Norwegian Bokmål | ✅ |
| 3.9.8 | Buy missing cards: the PC reads the prices of every set | ✅ |
| 3.9.9 | Only one Live Activity per PC on the iPhone | ✅ |
| 4.0.0 | A living knot on the overview, and a new app icon | ✅ |
| 4.0.1 | Buy missing cards: finish the sets you have started, and see what it does for your Steam level | ✅ |
| 4.0.2 | The phone app tells you about new versions | ✅ |
| 4.0.3 | Turning the phone no longer loses anything | ✅ |
| 4.0.4 | 404: New features not found | ✅ |
| 4.0.5 | The program no longer freezes | ✅ |
| 4.0.6 | Demos stay out, and have a box of their own | ✅ |
| 4.0.7 | Steam Ladder: a switch for patrons, and the whole ranking | ✅ |
| 4.0.8 | New language: Croatian | ✅ |
| 4.0.9 | New language: Slovak | ✅ |
| 4.1.0 | New language: Lithuanian | ✅ |
| 4.1.1 | New language: Slovenian | ✅ |
| 4.1.2 | New language: Latvian | ✅ |
| 4.1.3 | New language: Estonian | ✅ |
| 4.1.4 | New language: Irish | ✅ |
