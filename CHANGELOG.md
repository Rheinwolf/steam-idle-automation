# Changelog

All notable changes to this project are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [2.7.2] – 2026-12-16

### Fixed – clean Windows packages, real achievement counts and the right version number
- **Python and Flutter no longer overwrite each other:** both Windows installers used the same AppId, folder and shortcut name, so installing one replaced the other and the shortcut could start the wrong app. The Python edition now has its own AppId, folder and shortcut *Steam Idle Automation (Python)*; the Flutter edition installs as *Steam Idle Automation (Flutter)* and removes old Python leftovers from its folder.
- **Clear file names:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` and `…-Python-Portable.exe`.
- **Achievement counts load for the whole library:** the Flutter app asked Steam once per game (about 1,800 requests at once); Steam throttled most of them, and those games stayed *open (?)*. It now asks for 100 games per request like the Python app, retries throttled requests with back-off, and games without achievements (dedicated servers, tools) are recognised as such.
- **Correct version everywhere:** window title and sidebar showed a fixed *v2.2* / *v2.3*; the version now comes from one constant.
- **Tests:** 2 new Flutter tests (`ach_counts_test.dart`), 43 in total.

## [2.7.1] – 2026-12-16

### Fixed – Achievements run got stuck on a game Steam refuses
- If Steam refuses to start a game for achievements (for example *SteamAPI_InitFlat failed (code=1)*), the Flutter app no longer retries that game endlessly. It is skipped for the rest of the run, the queue moves on to the next game, and one clear message explains the usual reasons (game open right now, borrowed via Family Sharing, or license not owned).

## [2.7.0] – 2026-12-15

### Added – Python app: list order, status tabs and clickable tiles for Free Packages
- **List order** with the same 8 choices as the Flutter app: achievements (most/fewest first), name A–Z / Z–A, AppID (newest/oldest first), status and random. It only re-sorts what is already loaded – no new Store scan.
- **Status tabs** above the Free Packages table: *All*, *Open*, *Added* and *Skipped*, each with its count.
- **Clickable tiles:** *Matches* shows all, *Added* jumps to the added ones, *Time left* to the open ones.
- **Separate Store scan order** (relevance, newest, best reviews) saved as `free_store_sort_by`. Old settings move over automatically, so both apps now read `free_sort_by` the same way (list order).
- **Saving keeps settings of the other app:** the Python app no longer drops keys that only the Flutter app knows when it saves `config.json`.
- **Tests:** 8 new tests (`test_free_view.py`), 154 Python tests in total.

## [2.6.0] – 2026-12-15

### Added – Flutter app in English and German with a language switch
- **Language switch** in Settings › Themes: *Automatic (system)*, *Deutsch* or *English*. The change applies immediately, no restart needed, and is saved as `language` in `config.json` (same key as the Python app).
- **Automatic** follows the system language like the Python app: German system → German, any other language → English.
- **Everything translated:** about 430 texts – menus, buttons, tables, dialogs, messages, status lines, explanation texts and the pros & cons window. Package statuses that were stored in German and live Store scan messages are shown in the chosen language, too.
- **Tests:** 6 new tests (`l10n_test.dart`), including the whole app in English across all tabs without layout overflows and switching back to German in the settings.

## [2.5.0] – 2026-12-15

### Added – Flutter: right-click menus, full skipped list, explanation texts, own data folder & Store scan order
- **Right-click menus** in the playtime, achievements and Free Packages tables: idle now / stop, unlock achievements now (with safety question), put back in the queue, claim now, skip / unskip, open Steam page, copy AppID/SubID.
- **Skipped list like in the Python app:** category filter (manual, rejected, base game missing, no free SubID, already owned), search by name/AppID/SubID, open Steam page, unskip, and **Retry all rejected**.
- **Explanation texts:** active library mode (API key or local), **Pros & Cons** dialog of both modes, live text for the playtime mode (target / per pass / endless) and a pacing preview for achievements.
- **Own data folder:** the storage choice (Documents, AppData, Portable, **own folder**) now really applies and is shared with the Python app (`location.json`). When switching, config, progress, Free Packages history and cache are copied to the new folder; the originals stay.
- **Store scan:** separate order (relevance, newest, best rated) and an optional Store search term (`free_search_term`, same key as the Python app).
- **Tests:** 8 new tests (`stage2_test.dart`) plus UI checks for the right-click menu, the skipped list and the pros & cons dialog.

## [2.4.0] – 2026-12-15

### Fixed – Flutter: settings that were only saved now really work (pipeline, batch, pauses, standby, auto-refresh, cleanup) + safety questions, "Show list" & "Test session"
- **Playtime queue keeps going:** When games finish, the next queued games start automatically until the queue is empty (before, the run could stop after the first round). Games that already reached the target are marked done instead of starting an endless run.
- **"Standby / wait for new games"** is now respected: on = wait for new games, off = the run ends when everything is done.
- **Auto-Refresh (min.)** reloads the Steam library in the background during a run; new games join the queue, running games are never interrupted (also when saving settings during a run).
- **Clean up Steam leftovers automatically** now runs after a playtime or achievements run ends.
- **Free Packages pipeline:** Claim → Reload → Achievements → Playtime → Endless loop now follows the 5 pipeline switches; **Batch size** (0 = non-stop), **Pause between requests** and **Cooldown (min.)** are used instead of fixed values; the info line shows the reason and countdown between rounds.
- **Safety questions** before unlocking achievements, resetting progress, restarting Steam and closing the app while games are running.
- **"Show list"** (playtime and achievements tab) shows every open game with playtime/run time or open achievements and the estimated total duration.
- **"Test session"** in the Free Packages settings checks whether the Steam login cookies are still valid.
- **Tests:** 10 new tests (`run_control_test.dart`) plus UI checks for the list dialog and the safety question.

## [2.3.1] – 2026-12-15

### Fixed – Free Packages list: achievement counts, sorting, pause reasons, names, AppID & selection
- **Achievement counts instead of dashes (`free_packages.dart`, `main.dart`):** Unknown counts are filled in automatically in the background – with an API key via the fast batch call, without one via Steam's public per-game endpoint. Games Steam did not answer are re-checked instead of being stored as a fake `0`. `…` = still loading, `—` = really no achievements.
- **Sorting works strictly:** All 8 sort options now sort exactly as chosen (no hidden "open first" reordering); names sort case-insensitively and ignore leading quotes/symbols; unknown counts always go last.
- **Pause reasons:** The info line above the list now explains why the Store scan (rate limit HTTP 429, server or network error) or Auto-Claim (Steam's limit of ~50 new free licenses per hour, expired login) is paused, with a live countdown.
- **Clean game names:** HTML entities such as `&amp;`, `&quot;` and `&#39;` are decoded and repaired once in `free_cache.json`.
- **AppID column & row selection:** New AppID column (SubID as tooltip); a click highlights a row instantly, a double-click opens the Steam Store page, and clicking the sidebar, top bar or settings removes the highlight.
- **CI:** Flutter tests now also run on every pull request (Line endings of the Flutter sources normalized back to LF).

## [2.3.0] – 2026-12-15

### Added – Free Packages Live Statistics Overview, Inline Scan Settings & 8 Sort Options
- **Inline Free Packages Scan & Filter Bar (`flutter_preview/lib/main.dart`, `flutter_preview/lib/core/free_packages.dart`):**
  - Moved all Store scan presets (**Alle (ALLE)**, **Ohne Demos**, **Ohne Demos + Ach.**, **Nur Spiele + Ach.**), content type toggles (**Spiele**, **Demos**, **DLCs**, **Software**, **Soundtracks**, **Mods**), and feature toggles (**Nur Achievements**, **Nur Sammelkarten**, **Besessene ausblenden**) directly above the Free Packages list in a collapsible live bar (auto-saved to `config.json` and sent directly as `category1`/`category2`/`sort_by`/`term` Store scan parameters).
- **Live Overview & Statistics Header (`flutter_preview/lib/main.dart`):**
  - Added clickable KPI cards for **Geladen** (total cached/scanned + visible count & live scan page counter), **Offen** (open in filter + overall open), **Hinzugefügt** (total claimed + live session count), **Übersprungen** (opens Skipped Details dialog with Unskip), and adaptive **ETA**, plus a compact overall progress bar (`%` processed + live phase badge) and status tabs (`Alle`, `Offen`, `Hinzugefügt`, `Übersprungen`).
- **8 Free Packages Sort Options + Row Selection Highlight (`free_packages.dart`, `models.dart`, `main.dart`):**
  - Added live sort dropdown directly above the list (**Meiste Achievements**, **Wenigste Achievements**, **Name A–Z**, **Name Z–A**, **Neueste AppID ↓**, **Älteste AppID ↑**, **Status (Offen zuerst)**, and **Zufällig** with **🔀 Shuffle** button), persisted in `free_sort_by`, applied live to both the table and the Auto-Claim queue, plus single-click row selection highlighting.

## [2.2.0] – 2026-12-15

### Added – Complete Legacy Settings Parity, Documents Cover Cache, Full Debug Log & Automated Flutter Installer
- **Documents Cover Image Cache (`flutter_preview/lib/core/cover_cache.dart`):**
  - Stores Steam cover images persistently in `Documents/Steam Idle Automation/cover_cache/` with 3 selectable modes: **`Aus (nur RAM)`**, **`Nur eigene Spiele`** *(default — caches only your owned Playtime/Achievements library)*, and **`Komplett für alle (inkl. Free Packages)`**.
  - Live cache statistics (file count, disk size in MB, failed count), **🔄 Bilder-Cache erneuern** button (in both Settings and the top bar) to immediately retry stuck/failed cover banners, **Alle Cover neu laden**, **🗑 Bilder-Cache leeren**, and **🗑 Paket-Cache (`free_cache.json`) leeren**.
- **Complete 3-Level Continuous Debug Log (`flutter_preview/lib/core/debug_log.dart`):**
  - Global unhandled Flutter & Dart crash hooks (`FlutterError.onError`, `PlatformDispatcher.instance.onError`) with automatic secret redaction (`api_key`, `sessionid`, `steamLoginSecure`), full non-secret Settings summary header when set to **`Alles (Debug)`**, live **`DEBUG im Fenster`** toggle in the Log tab, **📂 Ordner öffnen**, **📋 Kopieren**, and **🗑 Datei leeren**, plus debug traces across library, VDF, worker, cover cache, and Free Packages modules.
- **100 % Legacy Settings Parity (`flutter_preview/lib/core/config_store.dart`, `flutter_preview/lib/main.dart`):**
  - Every single setting from the classic Tkinter app is now editable and merge-safe persisted in `config.json`: Steam path, `test_appid` + **🧪 Test starten**, storage mode (`Documents` / `AppData` / `Portable`), library type filters (`include_games`, `include_free`, `include_apps`, `include_extra`), `extra_appids`, `name_filter`, `excluded`, `auto_refresh_minutes`, `watch_for_new_games`, `cleanup_steam_leftovers`, all 9 Free Packages discovery filters, `free_batch_size`, `free_cooldown_minutes`, `free_cooldown_probe_enabled`/`seconds`, `free_max_item_rejections`, `free_request_delay`, `free_save_cookies`, manual cookie fields, and all 5 Auto-Pipeline stage toggles.
- **Automated Flutter Windows Installer & Release Pipeline (`packaging/installer_flutter.iss`, `.github/workflows/release.yml`):**
  - Added official Steam Idle Automation app icon to the Flutter Windows runner, guaranteed clean process exit (`ExitProcess`), Inno Setup Windows x64 installer (`SteamIdleAutomation-v2.2.0-flutter-setup.exe`), Portable ZIP (`SteamIdleAutomation-v2.2.0-flutter-win64.zip`), and automated `build-flutter-windows` CI release job.

## [2.1.0] – 2026-12-15

### Added & Fixed – 100 % Feature Parity & Full Historical Regression Suite for Flutter + Dart
- **Independent Playtime & Achievements Stop + ⏸ Standby Mode + 32-Slot Pool Warnings (`scheduler.dart`, `main.dart`):**
  - Fixed a regression where stopping Achievements could also stop Playtime workers: `NativeWorkerManager.stopOwner('idle' | 'achievements')` strictly isolates both modes while sharing the 32-slot Steam pool, with live 32/32 warnings when no slots remain for real games.
  - Added automatic **⏸ Standby** mode for both Playtime & Achievements (waking automatically after a 2.5 s license-settle delay when Free Packages pushes a newly claimed game in real time).
- **Full Local Steam VDF Support Without API Key (`vdf_reader.dart`, `steam_library.dart`):**
  - Added binary `appinfo.vdf` (v27/v28/v29 with string table) real-name & playable-type parser, `loginusers.vdf` auto-SteamID64 detection, and `localconfig.vdf` local playtime parser (eliminating placeholder `Steam App <id>` entries and bringing full local-mode parity).
- **All 7 Achievements Orders + `✔ geprüft` + Pacing & Persistence (`main.dart`, `config_store.dart`):**
  - Added all 7 unlock/display orders (`progress`, `most_achievements`, `least_achievements`, `most_open`, `name_asc`, `name_desc`, `random` + **🔀 Neu mischen**), true `_achSlots`-parallel queue, server-protected `✔ geprüft` rows with 1-click **↻** re-queue, editable `achievements_max`, `achievements_delay_seconds`, `excluded` list, and live `done.json` / `achievements_done.json` persistence + reset button.
- **Complete Free Packages Engine (`free_packages.dart`, `steam_login.dart`):**
  - Full paginated `scanAllStorePackages()` with HTTP 429 exponential backoff & `free_cache.json` disk saves, **SteamDB SubID paste import dialog**, **random full-catalog deep sanity probe** (auto-skips clusters of 3× broken/geo-locked packages like *Easy Quiz* without deadlocking cooldown, and resets failed random probes immediately back to `waiting` at their original rank), **Unskip** button inside the Skipped Details modal, and silent **24h headless Mini-Browser cookie auto-renewal** + stale-cookie guard + **Delete Login Profile**.
- **Adaptive Learning ETAs (`eta.dart`), 3-Level Continuous Debug Log (`debug_log.dart`), Full Steam Cleanup & Restart (`cleanup.dart`), and Win11 Always-Dark Titlebar (`win32_window.cpp`):**
  - Real adaptive ETAs across all 3 modes (`eta_stats.json`, incl. `∞ (Endlos)` when both limits are `0`), 3-level continuous `steam_idle.log` with blank-line restart dividers & automatic secret redaction, HKCU Steam registry leftover cleanup + **🔄 Restart Steam**, always-dark Windows 11 `DWMWA_CAPTION_COLOR` even when unfocused + 50 ms deferred `WM_CLOSE`, and 12 automated Dart/Flutter regression tests covering every historical bug.

## [2.0.0] – 2026-12-15

### Added – Full Flutter + Dart Native Desktop Edition (`flutter_preview/`)
- **Modern GPU-Accelerated Flutter UI with 3 Live-Switchable Themes (`flutter_preview/lib/theme.dart`, `flutter_preview/lib/main.dart`):**
  - Switch instantaneously between **🎮 Steam Neon** (dark Steam blue + neon glow), **🕹️ Arcade Trophy** (playful purple/magenta/gold + XP/Level badges), and **✨ Minimal Studio** (clean slate graphite) without losing scroll position.
  - **High-Density 38 px Overview Tables** as default across **⏱ Playtime**, **🏆 Achievements**, and **🎁 Free Packages** (20–30+ games visible at once on 4K) with 1-click view switching (**Compact Table** · **Medium Cards** · **Large Covers**), quick status filters, click-to-highlight, and double-click Steam Store links.
  - **📊 MSI Afterburner / RTSS OSD-Safe-Zone** (1-click `OSD-Safe` toggle + top/sidebar spacing sliders) and **Ambient Pulse Animations** (keeps GPU FPS overlays responsive in foreground, automatically pauses to 0 % GPU when minimized/backgrounded).
  - **Crash-Safe Throttled Disk Cover Cache (`flutter_preview/lib/core/cover_cache.dart`):** Loads official Steam game banners (`header.jpg`) without an API key, with max 6 concurrent downloads, 45 ms scroll debounce, 64 MB memory cap, and local disk caching for smooth 60/120 FPS scrolling across 500+ games and 60,000+ Free Packages.
- **100 % Pure-Dart Native Steam Engine (`flutter_preview/lib/core/`, `flutter_preview/bin/steam_worker.dart`):**
  - **Native Dart-FFI Steamworks Worker (`steam_worker.exe`):** Compiled standalone Dart binary using `dart:ffi` (`SteamAPI_InitFlat` + legacy `SteamAPI_Init` + `ISteamUserStats` paced achievement unlocking + `SteamOverlayGameId` leftover protection) managed by a shared **32-Slot Steam Pool**.
  - **Steam Library + Real Achievement Progress (`steam_library.dart`, `vdf_reader.dart`):** Merges Steam Web API (`GetOwnedGames` + parallel `GetPlayerAchievements`), local `appmanifest_*.acf`, and binary `appcache/packageinfo.vdf`.
  - **Free Packages + Live Store Scan + Mini-Browser Login (`free_packages.dart`, `steam_login.dart`):** Reads & writes `Documents/Steam Idle Automation/` (`config.json`, `free_cache.json`, `claimed_free.json`) with 100 % compatibility to `v1.x`, supports real `AddFreeLicense`, 3× Auto-Skip, manual skip, 1-minute cooldown probe, 0 ms real-time push into Playtime & Achievements, and built-in CDP WebSocket Mini-Browser Steam Login.
  - **Steam Leftover Cleanup & Live Log Tab (`cleanup.dart`):** Clean empty `shadercache` folders and monitor live timestamped events directly in the app.

## [1.2.1] – 2026-12-14

### Fixed
- **Maximized Close Button Click-Through on Windows 10/11 HiDPI & Multi-Monitor Setups (`src/steam_idle/app.py`):**
  - Enabled native Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` with fallback) before `tk.Tk()` creation and scaled window geometry & table row heights cleanly via `get_ui_scale()`. This eliminates the Windows 10/11 mixed-DPI non-client hit-test mismatch where clicking the top-right **X** button of a maximized window could click through and close a maximized window behind it (e.g. a browser), while also making the UI crisp on 4K/HiDPI displays.
  - Added a re-entry guard (`_closing`) and a 50 ms deferred `root.destroy()` in `on_close()` so Windows always finishes the `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` event cycle on our window before unmapping it.

## [1.2.0] – 2026-12-14

### Added & Improved
- **Real-Time Free Packages → Playtime & Achievements Live Push (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Every package successfully claimed by the **🎁 Free Packages** thread — whether from the continuous batch pipeline, an early cooldown-unlock probe, or a right-click single-package claim — is now pushed **immediately in real time (0 ms)** directly into `self.games` and both the **⏱ Playtime** and **🏆 Achievements** overview tables, KPI counters, and ETAs (even when Playtime/Achievements are idle, without waiting for a manual reload or Steam's Web API cache).
  - Running **⏱ Playtime** and **🏆 Achievements** schedulers receive the newly claimed game directly into their live queues (honoring the active Achievements sort order); idle **⏸ Standby** schedulers wake automatically after a short 2.5 s license-settle delay so the local Steam client has registered the new license before `SteamAPI_Init`.
  - `_merge_live_library()` preserves freshly pushed real-time games across lagging Steam Web API responses so a newly claimed game never flickers out, and SubID-only imports automatically schedule a background library reconciliation.

## [1.1.0] – 2026-12-14

### Added & Improved
- **Dark Windows 10/11 Titlebar That Stays Dark When Unfocused (`src/steam_idle/app.py`):**
  - Applied native Windows DWM attributes (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) to the main window and every dialog (`tk.Toplevel`), eliminating the bright white top bar when the window loses focus.
- **Clean Dropdown / Combobox Selection Without Sticky Blue Highlight (`src/steam_idle/app.py`):**
  - Styled `TCombobox` `selectbackground` / `selectforeground` to match the dark field theme and automatically clear text selection after `<<ComboboxSelected>>` across every dropdown (Achievements order, Free Packages sort, Settings, Debug level, etc.).
- **Right-Click Single-Item Start & Claim Across All 3 Modes (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Playtime:** Right-click any game → **▶ Idle this game now** (starts a focused single-game run, or promotes it to the very front of an active playtime queue via `enqueue_games(..., front=True)`).
  - **🏆 Achievements:** Right-click any game → **🏆 Unlock achievements for this game now** (starts immediately or promotes to the front of an active achievements queue).
  - **🎁 Free Packages:** Right-click any package → **➕ Claim this package now** (resolves SubID if needed, claims directly in the background, updates the live table & `claimed_free.json`, and wakes running Playtime/Achievements).

## [1.0.0] – 2026-12-14

### Added – First Stable Cross-Platform Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Full macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64) Support:**
  - **Cross-Platform Steamworks Discovery (`src/steam_idle/steamworks.py`):** Automatically locates and validates native Steamworks libraries matching host OS & CPU architecture — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (descending cleanly into `.app` & Unity `.bundle` trees), and **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Cross-Platform Steam Folders, Config & Cleanup (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Auto-detects Steam on **macOS** (`~/Library/Application Support/Steam`) and **Linux** (native `~/.steam/steam`, `~/.local/share/Steam`, plus **Flatpak** and **Snap** installations).
    - Native OS config paths (`~/Library/Application Support/Steam Idle Automation` on macOS, `$XDG_CONFIG_HOME/steam-idle-automation` on Linux, macOS `.app` bundle-aware `app_dir()`).
    - Cross-platform Steam client detection (`pgrep`) and graceful **Restart Steam** on macOS (`Steam.app`) and Linux (native & Flatpak).
    - Extended macOS & Linux Chromium/Chrome/Edge/Brave/Vivaldi Mini-Browser discovery and safe POSIX stale-profile cleanup.
  - **macOS & Linux Tkinter UI Polish (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Native macOS right-click (`<Button-2>` and `Ctrl+Click`), smooth macOS trackpad scrolling & Linux X11 `<Button-4>`/`<Button-5>` mouse-wheel scrolling everywhere, OS-appropriate fonts, PNG window icons (`root.iconphoto`), platform-neutral `dll_missing` messages, and an executable `start.sh` source launcher.
- **Automated Multi-Platform Packaging & 4-OS CI (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Pure-stdlib icon generator producing `assets/icon.ico`, `assets/icon.png` (256×256), and Apple `assets/icon.icns` (16–512 px).
  - Every release now builds, smoke-tests, and publishes **8 assets** across 4 native GitHub Actions runners (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v1.0.0-portable.exe` & `SteamIdleAutomation-v1.0.0-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v1.0.0-macos-arm64.dmg` (ad-hoc signed `.app` bundle + `Applications` symlink + first-launch note)
    - **Linux x86_64:** `SteamIdleAutomation-v1.0.0-linux-x86_64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v1.0.0-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v1.0.0-linux-arm64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v1.0.0-linux-arm64.deb`
    - **Source ZIP & GHCR Package:** `steam-idle-automation-1.0.0.zip` & `ghcr.io/rheinwolf/steam-idle-automation:1.0.0`

## [0.27.1] – 2026-12-14

### Fixed
- **Achievements Table & Start Queue Now Match 1:1 (No Jumping When Clicking Start) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Previously, games already stored in `achievements_done.json` that still had remaining server-protected / DLC achievements (e.g. `244 / 1001`) were still displayed as **`○ open`** at the top of the **🏆 Achievements** table before clicking Start — then skipped when clicking Start, making the entire list jump to a completely different set of games and jump back again on Stop.
  - Those already-processed titles now get their own clear **`✔ checked (protected)`** (`ROW_CHECKED`) state directly below genuine open titles, so the open rows shown before Start match `select_achievement_games()` 1:1 (in the exact selected order) and never jump when starting or stopping, and the **Done** KPI card matches the exact remaining count.
- **Right-Click Context Menu in Overview Table (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Right-clicking any **`✔ checked (protected)`** / **`✔ done`** game in **🏆 Achievements** offers **↻ Re-check for achievements** (removes it from `achievements_done.json` and live-enqueues it if the Achievements runner is active), alongside **🌐 Open Steam Store page** and **📋 Copy AppID**.

## [0.27.0] – 2026-12-14

### Added
- **Configurable Achievements Unlock & Overview Order (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - New **Order** dropdown right above the **🏆 Achievements** table (and synchronized in **Settings → Extras**), persisted as `achievements_order` in `config.json`, supporting **7 sorting modes**:
    - **📈 Progress (closest to 100 %)** *(default)*
    - **🏆 Most achievements first (high → low)** — highest total trophies per game down to fewest
    - **🏆 Fewest achievements first (low → high)**
    - **🎯 Most open achievements first**
    - **🔤 Name (A → Z)** and **🔤 Name (Z → A)**
    - **🎲 Random** — stable across refreshes with a dedicated **🔀 Reshuffle** button that generates a fresh random order on click
  - **Live queue reordering & exact table sync:** Changing the order (or clicking **🔀 Reshuffle**) immediately updates the overview table, queue preview dialog, and any **currently running** Achievements queue (`Scheduler.reorder_pending`) without interrupting active games; newly claimed/discovered games auto-slot into the chosen order, and waiting rows display in exact execution order.

## [0.26.2] – 2026-12-14

### Fixed
- **Failed Random Sanity & Cooldown Probes Immediately Return to Original Rank (No Stuck Green Rows) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Previously, random sanity probes in `run_deep_sanity_probe()` emitted `CLAIM_CLAIMING` (pinning the package at the top of the **🎁 Free Packages** list in green) and never reset it when the probe failed, causing rejected random probes to pile up permanently at the top of the list across cooldown cycles.
  - Failed random sanity probes (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) and failed background cooldown probes from deep in the catalog now immediately emit `"waiting"`, snapping each rejected probe right back to its exact original sorted rank (`○ Waiting`) without pinning it at the top.
  - Eliminated a worker-vs-UI race condition in `_upsert_free_row(..., update_state=False)` so a queued `CLAIM_CLAIMING` paint can never overwrite a state that the worker already reset to `"waiting"`, and cleared any lingering `CLAIM_CHECKING` / `CLAIM_CLAIMING` states when restarting after cooldown or stopping the pipeline.
- **Clearer Status Colors in Free Packages Table (`src/steam_idle/app.py`):**
  - **Warm Amber (`#f0b429`)** is now used for in-flight requests (`⏳ Checking…` / `▶ Adding…`), while **Green (`#a4d007`)** is reserved strictly for packages that were **actually added** (`✔ Added`) — preventing in-flight probes from looking like added packages.

## [0.26.1] – 2026-12-14

### Improved
- **Random Full-Catalog Sanity Probe Against Clusters of 3+ Blocked Free Packages (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Before entering a 50/h cooldown after 3 consecutive Steam rejections (`HTTP 500`), the claimer now tests up to **2 fresh random packages** drawn from across the **entire** remaining catalog (picking a brand-new random package on every attempt, never repeating previously tried items).
  - If a random package succeeds (`CLAIM_OK`), Steam is 100 % proven **not** in cooldown: all 3 consecutive failures immediately increment toward their 3× auto-skip limit and claiming continues without a false cooldown — even when 3, 10, or more region-locked / age-gated packages sit back-to-back at the very top of the catalog (and even if random probe #1 unluckily hits another blocked item!).
  - Cooldown auto-probes also sample randomly across the full pending catalog so no cluster at the front can ever stall early cooldown detection.
- **Cleaner `debug_log.py` Settings Summary:** Refined the `sessionid=` / `steamLoginSecure=` redaction regex so sanitized placeholders like `free_sessionid=<set len=24>` aren't double-rewritten while still redacting every real credential value.

## [0.26.0] – 2026-12-14

### Added
- **Right-Click Manual Skip Context Menu for Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Right-clicking any row in **🎁 Free Packages** immediately selects it and opens a dark Steam-themed context menu with **⏭ Skip package** (or **↻ Undo skip** if already skipped), **🌐 Open Steam Store page**, and **📋 Copy AppID / SubID**.
  - **Works live even during an active Cooldown:** A thread-safe live overlay syncs manual skips directly into any running Free Packages pipeline / cooldown probe loop so a stuck package is skipped on the very next probe without stopping or restarting.
  - **Dedicated „👤 Manually skipped“ category (`SKIP_CAT_MANUAL`):** Persisted in `claimed_free.json`, shown accurately as *Skipped – Manually skipped* in the main table (even after restart), and listed under its own color-coded category & filter inside the clickable **`X skipped ↗`** details dialog (with one-click **↻ Retry selected**).

## [0.25.1] – 2026-12-14

### Improved
- **Always-visible, larger, high-contrast scrollbars for giant catalogs (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Minimum 10 % thumb size (`MIN_THUMB_FRACTION = 0.10`):** Even with 25,000–100,000+ rows in **🎁 Free Packages**, the draggable scrollbar handle stays generously sized (~35–45 px tall) instead of shrinking to a microscopic 1–2 px sliver, while mapping the full list linearly from row #1 to the very last row.
  - **Permanent, wider (~19 px), high-contrast styling:** Steel-blue handle (`#5a84ab` with 3 grip lines, brightening to `#7cc7f4` / `#66c0f4` on hover/drag) on a dark `#12161d` track — never blends into the panel or auto-hides.
  - **Clip-proof layout everywhere:** Packed vertical scrollbars first (`side="right"`) in `VirtualTable`, Settings, Skipped dialog, queue dialogs, and replaced the Log tab's native auto-hiding `ScrolledText` scrollbar with the same permanent `ttk.Scrollbar`.

## [0.25.0] – 2026-12-14

### Added
- **Auto-Skip Unclaimable / Region-Locked Free Packages After 3 Confirmed Rejections (`src/steam_idle/freepackages.py`):**
  - If a single free package fails individually with a Steam error (e.g. `HTTP 500` due to a regional restriction, age gate, or broken license) **3 times** (configurable via `Auto-skip after failures`, `0 = off` in **Settings → Free Packages**), it is automatically skipped and saved to `claimed_free.json` so it no longer blocks the front of the queue.
  - **100 % cooldown-safe:** Rejection counts are **only** incremented when a subsequent claim in the same run succeeds (`CLAIM_OK`), proving Steam is not in a 50/h cooldown — valid packages rejected together during a real cooldown are never falsely skipped. Single-fail retries are interleaved safely with working packages, and cooldown probes rotate past previously failed items so no broken package can stall early cooldown detection.
- **Clickable „Skipped ↗“ Detail Dialog under „Added“ (`src/steam_idle/app.py`):**
  - Clicking **`X skipped ↗`** directly below the **Added** card in **🎁 Free Packages** opens a searchable, category-filterable overview listing **every** skipped package along with its AppID/SubID, category (**✖ Rejected (3×)**, **🔒 Base game req.**, **– No free SubID**, **● Already owned**), exact reason, and timestamp.
  - Includes **double-click / `Enter`** to open the package's Steam Store page plus one-click **↻ Retry selected** and **↻ Retry all rejected** buttons.

## [0.24.0] – 2026-12-14

### Added
- **Configurable Continuous Debug Logging (`src/steam_idle/debug_log.py`):**
  - **Three log levels** selectable in **Settings → Extras** and directly in the **📜 Log** tab toolbar (takes effect immediately and persists in `config.json`):
    - **Off (`off`):** Writes nothing to disk at all (zero log file created).
    - **Important only (`important`, default):** Records session start/end, settings/storage changes, library loads, starts/stops/standby/summaries, warnings, errors, and uncaught exceptions.
    - **Everything (`all`):** Full diagnostic trace across every subsystem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` Store HTTP/retries/429/SubID/claim/cooldown probes, `cleanup`, `crash`/`tk` exception hooks).
  - **Single continuous file with blank-line session breaks:** All logs append continuously to `steam_idle.log` (never overwritten on restart); every new launch inserts **3 blank lines** and a clear session banner (version, PID, OS, Python, level, data folder).
  - **Automatic secret redaction:** Steam Web API keys, `sessionid`, `steamLoginSecure`, and raw Steam tokens are always scrubbed (`<REDACTED>`) before writing to disk or displaying in the UI.
  - **Upgraded 📜 Log tab toolbar:** Live level switcher, optional **Show debug details here** checkbox (for watching `[DEBUG/...]` traces in-window), live file path & size display, plus one-click **📄 Open log file**, **📂 Open folder**, **🧹 Clear window**, and **🗑 Clear file** buttons.

## [0.23.1] – 2026-12-14

### Fixed
- **Mini-Browser Login cookie capture on Windows 11 Microsoft Edge (`src/steam_idle/steam_login.py`):**
  - On Windows 11, Edge's compat-layer relauncher spawned a child process (`--edge-skip-compat-layer-relaunch`) and exited the initial launcher PID after ~0.3 s, causing `capture_steam_login()` to report "cancelled" while the login window remained open and never capture the cookies after sign-in.
  - Now passes `--edge-skip-compat-layer-relaunch`, `--disable-background-mode`, and `--no-service-autorun`, tracks Mini-Browser liveness via CDP (`/json/list` & WebSocket) instead of trusting the launcher PID, closes the isolated instance gracefully via CDP `Browser.close` (leaving zero orphan processes and flushing cookies cleanly), clears any stale `steam_login_profile` lock before launch, and opens the regular Steam Store landing page instead of `/account/licenses/` before auto-closing.

## [0.23.0] – 2026-12-14

### Added
- **Built-in Steam Mini-Browser Login & Automatic 24h Session Renewal (`src/steam_idle/steam_login.py`):**
  - **One-click `🌐 Steam Login` button** directly in **🎁 Free Packages** and under **Settings → Free Packages** – no more manually digging for `sessionid` and `steamLoginSecure` in browser DevTools (F12)!
  - Opens a clean chromeless Mini-Browser popup (using Windows' pre-installed Microsoft Edge, or Chrome/Brave) directly on Valve's official `store.steampowered.com/login/` page with an isolated profile (`Documents\Steam Idle Automation\steam_login_profile`). Works with password, Steam Guard, and Steam Mobile QR code; captures & verifies both cookies automatically via localhost-only CDP and closes the Mini-Browser on its own.
  - **Automatic overnight 24-hour cookie renewal:** When you tick Steam's *"Remember me"* box once in the Mini-Browser, the Free Packages pipeline automatically renews expired 24-hour `steamLoginSecure` tokens silently in the background (`--headless=new`) and keeps running 24/7 without interruption. Includes a **✖ Clear login profile** button in Settings to sign out cleanly anytime.

## [0.22.0] – 2026-12-14

### Added
- **Full-row selection highlight & double-click Steam Store link across all overview tables (`VirtualTable`):**
  - Clicking any row in **🎁 Free Packages**, **⏱ Playtime**, or **🏆 Achievements** highlights the entire row from left to right (`#2e5c8a`) and keeps the selection glued to that exact game even while scrolling or live re-sorting.
  - Double-clicking a row (or pressing `Enter`) opens the game's or package's Steam Store page directly in your browser (`store.steampowered.com/app/<appid>/` or `/sub/<subid>/`).

### Fixed
- **Worker `UnicodeEncodeError: 'charmap'` crash in packaged `.exe` (`entry.py` & `worker.py`):** Forced UTF-8 with `errors="replace"` on `stdout`/`stderr`, added a UTF-8 buffer fallback in `say()`, and guarded `--worker` startup so non-Latin / emoji achievement names never trigger a PyInstaller exception popup again.
- **Complete 100 % Free Packages catalog coverage (`29,082 / 29,082` instead of `20,704 / 29,082`):** Switched full-catalog pagination for Relevance / Most-Achievements scans to Valve's deterministic `Released_DESC` ordering (eliminating the ~15–35 % cross-page duplicates from Steam's shifting Relevance index) and automatically upgrades incomplete legacy cache entries while keeping all cached achievement counts.
- **Non-blocking overnight Steam session expiry & auto `sessionid` refresh:** Before stopping on `CLAIM_AUTH_ERROR`, `claim_free_license` now re-checks `verify_session()` once to refresh rotated `sessionid` cookies or rule out transient glitches; if cookies genuinely expire overnight (~24 h Steam limit), Free Packages displays an inline status/badge warning instead of freezing the UI with a modal popup while Playtime & Achievements keep running.

## [0.21.0] – 2026-12-14

### Fixed
- **Free Packages scanner no longer stops after a few thousand items (`src/steam_idle/freepackages.py`):**
  - **Patient `HTTP 429` auto-resume with live countdown:** Valve's Store search rate-limits rapid requests after ~20–30 pages for 1–3 minutes (which previously exceeded the 30 s backoff cap and aborted the scan). The scanner now saves the cache immediately, slows page pacing adaptively (`0.4 s` base, gently backing off after 429s), waits out Valve's rate limit automatically (`15 s → 30 s → 60 s …`) with a live status countdown, and resumes seamlessly until 100 % complete (or manual Pause).
  - **Transient network, `IncompleteRead` & mid-catalog empty-page recovery:** Now catches `http.client.HTTPException` (e.g. `IncompleteRead`), retries `5xx` / timeout / truncated-JSON responses automatically, retries empty pages received mid-catalog instead of falsely marking the scan complete early, and catches any unexpected scan exception in the UI worker so scans never terminate silently.

## [0.20.0] – 2026-12-14

### Added
- **Auto-Refresh on Start & While Running + Standby / Watch Mode for New Games:**
  - **Fresh library on Start:** Clicking **▶ Start** in **⏱ Playtime** or **🏆 Achievements** now always fetches your latest Steam library first (including up-to-date achievement progress for Achievements) so newly added games are picked up right away.
  - **Live periodic Auto-Refresh (`auto_refresh_minutes`, default `3 min`, `0 = off`):** While Playtime or Achievements is active or in Standby, the library refreshes automatically in the background (with safe delta merging so progress never double-counts or flickers backwards) and immediately queues newly discovered games into running schedulers.
  - **Instant Free Packages wakeup:** When **🎁 Free Packages** claims new games, a debounced background refresh automatically wakes **🏆 Achievements** and **⏱ Playtime** so new games are unlocked and idled seamlessly.
  - **Standby / Pause Mode (`watch_for_new_games`, on by default):** When Playtime or Achievements finishes all open games (or starts with 0 open games), it stays armed in **⏸ Standby** (amber header pill + live next-check countdown) waiting for new games until you manually click **■ Stop**. **Reload** now also works live during runs and Standby.

## [0.19.0] – 2026-12-14

### Added
- **Virtualized full-catalog tables (`src/steam_idle/virtual_table.py`) – ALL packages scrollable at 60 FPS:**
  - **🎁 Free Packages:** Completely removed the old 450-row display cap (`active`/`pending`/`done` limits). Every single loaded and imported package (10,000–66,000+ entries) is now in the scrollable list – ordered Active → all Open/Waiting → all Added/Skipped → all Already Owned – with a new **`#`** rank column and a live viewport range indicator (`Rows 1–18 of 66,122`).
  - **⏱ Playtime & 🏆 Achievements:** Backed the library overview table with `VirtualTable` as well, keeping libraries with 10,000+ titles smooth without lag.
  - **Fast cached ownership lookup:** Cached local Steam `packageinfo.vdf` ownership lookups (30 s TTL, invalidated on library reload) so real-time streaming of 66,000+ packages never stalls the UI thread.

## [0.18.0] – 2026-12-14

### Added
- **Adaptive ETA across all 3 modes (`src/steam_idle/eta.py` + persistent `eta_stats.json`):**
  - **⏱ Playtime:** Shows remaining duration and expected completion date/time (`Today HH:MM`, `Tomorrow HH:MM`, weekday or date) both upfront and live while running, taking the shared 32-slot pool and calibrated worker overhead into account (or `∞` in endless mode).
  - **🏆 Achievements:** Uses known open achievement counts per game + configured delay + learned per-game Steam client overhead, showing estimated duration, finish timestamp, games/hour rate, and accuracy tier (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** Dedicated **ETA (all open)** KPI card with an immediate rough ballpark estimate at start, burst protection during the first 90-second 50/h window, and Empirical-Bayes rhythm convergence across hours & multi-day runs persisted in `Documents\Steam Idle Automation\eta_stats.json` (so after 2+ days of running, the ETA reflects your exact long-term rhythm across restarts), plus a live **Scan ETA** during `⚡ Load ALL`.

## [0.17.0] – 2026-12-13

### Added
- **Shared 32-slot Steam pool (`SteamSlotPool`) & fully independent Start / Stop:**
  - **⏱ Playtime**, **🏆 Achievements**, and **🎁 Free Packages** can now be started and stopped completely independently – stopping one no longer stops the others, and Playtime + Achievements can run concurrently while sharing Valve's hard 32-process limit without AppID collisions.
  - Live **32-slot warning** in both Settings and the top header pill whenever the combined allocation reaches `32 / 32` (e.g. `31 Playtime + 1 Achievements`) warning that any additional real game launched on Steam will not track playtime.
- **Unlimited per-pass hours (`hours_per_game = 0`) & Endless mode:**
  - Setting **Max. hours per pass** to `0` disables the per-pass cap so only **Target playtime** applies (each game runs straight to target + 6 min).
  - Setting both **Max. hours per pass** and **Target playtime** to `0` enables endless idling (`∞`) until Stop, accompanied by a clear warning in Settings that games will not rotate automatically.
- **Load ALL Free Packages in real time + persistent disk cache (`Documents\Steam Idle Automation\free_cache.json`):**
  - Streams **all** matching free packages (no 250-item cap!) in 100-item pages with live achievement fetching, live descending re-sorting right in the table as higher-achievement titles arrive, instant cache hydration on restart/filter switch, and pause/resume support (`⚡ Load ALL` / `🔄 Rescan`).
  - Claiming now runs continuously (`free_batch_size = 0` default) straight from the live-sorted catalog while new pages stream in, replacing `Batch x/50` with an overall progress bar across all matching packages.

### Changed
- **Removed legacy "Unlock achievements" checkbox from Settings → Extras:** Playtime idling and Achievements unlocking are now 100 % cleanly separated via their dedicated Overview sub-views.

## [0.16.0] – 2026-12-13

### Added
- **Automatic Cooldown Probe (`free_cooldown_probe_enabled`, every 60 s by default):**
  - Configurable under **Settings → 🎁 Free Packages – Auto-Pipeline & Cooldown**: tests the first rejected package every N seconds (default 60 s) during Valve's rolling 50/hour cooldown. If slots free up early (e.g., after adding packages earlier in a browser or SteamDB), claiming resumes immediately instead of waiting a full 61 minutes.
- **Lossless restart from the front after cooldown (`probe_cooldown_ready` & `rejected_items`):**
  - Every package rejected during or right before cooldown (whether explicit rate-limit or consecutive HTTP 500 rejections) is preserved and retried from index 0 in descending achievement order once cooldown ends – no game is ever left behind.

### Changed
- **🎁 Free Packages moved into Overview as a 3rd sub-view (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Cleaner top-level navigation (`Overview`, `Settings`, `Log`) and a sleek, compact Free Packages overview + search/filter section leaving maximum room for the live 6-column table.
- **Web session & Auto-Pipeline settings moved into Settings:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, cookie storage, batch/cooldown/delay limits, auto-probe interval, and pipeline stages now live cleanly under **Settings**, reachable in one click via **⚙ Session & Pipeline**.

## [0.15.0] – 2026-12-13

### Added
- **Detailed Live Overview on the 🎁 Free Packages tab:**
  - Full 6-column color-coded overview table (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) updating live in-place (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`) with a batch progress bar and prominent Cooldown countdown banner.
- **🏆 Most Achievements first sorting (`achievements_desc`, default for achievement presets):**
  - Fetches exact total achievement counts for unowned free packages in ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` in batches of 100 with API key, or parallel public `GetGlobalAchievementPercentagesForApp/v2` without key) and ranks candidates strictly descending so games with the most achievements are claimed first.
- **✔ Test session button & automatic startup verification (`verify_session`):** Confirms your `sessionid` + `steamLoginSecure` cookies against `store.steampowered.com/account/licenses/`, shows your signed-in account name, and refreshes `g_sessionID` automatically.

### Fixed
- **CookieJar session handling (fixes 302 redirect loop that caused all Store pages to be skipped):** `SteamWebSession` now uses a real `http.cookiejar.CookieJar` so Steam's `Set-Cookie` redirects succeed cleanly and every logged-in Free-to-Play store page resolves its exact `AddFreeLicense(subid)`.
- **Accurate Steam 50/hour Cooldown detection:** Recognizes HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, English & German rate-limit messages, and 3 consecutive rejections (e.g. HTTP 500) as Cooldown – and never permanently buries rate-limited or errored items in `claimed_free.json`.

## [0.14.0] – 2026-12-13

### Added
- **🎁 Free Packages & Auto-Pipeline tab (runs continuously in background – never pauses like a browser tab):**
  - **Detailed Steam Store free-package search & filters:**
    - 1-click presets: **📦 ALL packages** (~66k+), **🎮 All without Demos** (~29k+), **🏆 No Demos + Achievements** (~10k+), and **🎯 Games + Achievements** (~7.6k+).
    - Granular type checkboxes (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), feature filters (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), optional keyword search, sorting (`Relevance`, `Newest first`, `Best rated`), and live preview table.
  - **SteamDB / SubID import:** Paste SubIDs or the script from `https://steamdb.info/freepackages/` – extracts SubIDs cleanly and skips already-owned packages directly via `appcache/packageinfo.vdf` (<10 ms).
  - **Rate-limit-aware `AddFreeLicense` claimer:** Respects Valve's 50 free packages/hour limit with configurable batch size (default 45), cooldown (default 61 min), request delay, HTTP 429 handling, and `claimed_free.json` persistence.
  - **End-to-end Auto-Pipeline:** Seamlessly chains **1. Add Free Packages → 2. Reload library → 3. Unlock Achievements → 4. Idle Playtime** with an optional **Continuous loop** that waits out the hourly cooldown in the background and automatically grabs the next batch.
  - **Privacy-first Steam web session handling:** `sessionid` and `steamLoginSecure` stay in RAM only by default (never logged, never written to `config.json` unless the user explicitly enables *Save cookies*).

## [0.13.0] – 2026-12-13

### Added
- **Automatic Steam leftover cleanup (`cleanup_steam_leftovers`, on by default):**
  - After a worker finishes an **uninstalled** game (no `appmanifest_<appid>.acf` in any Steam library), the app automatically cleans up the empty `steamapps/shadercache/<appid>` skeleton folder (0 files) and the orphaned `HKCU\Software\Valve\Steam\Apps\<appid>` registry key created by Steam – genuinely installed games and non-empty caches are never touched.
- **One-click Steam maintenance buttons under Settings:**
  - **🧹 Clean Steam leftovers now** cleans up any previously accumulated empty shader cache folders and orphaned registry keys across all Steam libraries.
  - **🔄 Restart Steam** gracefully restarts the Steam client (`steam.exe -shutdown` → relaunch without signing out) to immediately clear Steam's in-memory "installed" display quirk.
- Clear UI tip (on the Dashboard, in Settings, and in the log after a run) explaining that uninstalled games temporarily appearing as "installed" in Steam use 0 bytes on disk and reset immediately upon restarting Steam.

### Changed
- Workers no longer set `SteamOverlayGameId` so Steam's game overlay renderer does not needlessly hook the headless background worker.

## [0.12.0] – 2026-12-13

### Added
- **Optional API key & SteamID64 (works out of the box without setup):**
  - When no Steam Web API key is entered, the app automatically detects the active Steam account from `config/loginusers.vdf` (with `userdata/` fallback), loads the entire library directly from the local Steam client cache, and reads locally cached achievement counts from `appcache/stats/*.bin` using a fast skip-parser (<1 s for hundreds of games).
  - When an API key is configured, it stays active in **Hybrid mode** (Steam Web API + local cache) for full cloud playtimes across all devices and 100 % complete upfront achievement counts.
- Live **Active mode** indicator and **ℹ️ Pros & Cons** comparison dialog under **Settings → Steam account (optional)**, plus a detailed comparison table in `README.md`.

### Changed
- First launch no longer forces the Settings tab when no API key is configured – the library loads immediately from the local Steam client.

## [0.11.0] – 2026-12-13

### Added
- Separate **Games at once (1–32)** setting for Achievements mode (`achievements_max_parallel`, default: **1**), completely independent from playtime idling's parallel game limit.
- The live pacing preview, confirmation dialog, and **Running now** card (`0 / 1` in Achievements view vs. `0 / 30` in Playtime view) now reflect the dedicated Achievements concurrency limit.

## [0.10.1] – 2026-12-13

### Fixed
- Clicking **Start** while on the **🏆 Achievements** overview now starts the Achievements mode directly (instead of switching back to Playtime), and the button label adapts automatically (**▶ Start (Playtime)** / **▶ Start (Achievements)**).
- Added a live plain-text preview under **Settings → Achievement pacing** so `Max. per game (0 = all)` vs. `Delay (sec.)` is immediately clear at a glance.
- Playtime idling with achievements enabled now skips querying stats on games without open achievements, and server-protected achievements no longer keep games uncompleted forever.

## [0.10.0] – 2026-12-13

### Added
- Complete **Achievements overview** alongside the playtime overview, toggled directly on the Overview tab (**⏱ Playtime** | **🏆 Achievements**):
  - Shows every title in your library – running games first, then games with open achievements (closest to 100 % first), finished games (100 %), games without achievements, excluded, and filtered titles – with `unlocked / total`, per-game progress bar and status.
  - Overall achievement progress bar across all counted games with achievements, showing both finished games and total `unlocked / total` achievements.
  - Automatic background loading of achievement counts across your entire library via Steam's batch API (`IPlayerService/GetTopAchievementsForGames/v1/`), plus live table and progress updates as each achievement unlocks.
- **Show list** now adapts to the active overview mode (showing either the playtime queue or games with open achievements and remaining counts).

### Changed
- **🏆 Achievements only** automatically skips games that are already at 100 % achievements (and games with 0 achievements) without launching unnecessary workers, prioritizes games closest to 100 %, and switches the overview to **🏆 Achievements**.

## [0.9.0] – 2026-12-13

### Added
- Achievement pacing settings (for both **Achievements only** and playtime idling):
  - **Max. per game** (`--achievements-max`, `0 = all`): cap how many achievements are unlocked per game in one run. Games with remaining locked achievements are not marked done in `achievements_done.json`, so the next run continues cleanly.
  - **Delay (sec.)** (`--achievements-delay`, `0 = instant`): wait a configurable number of seconds between each unlocked achievement, calling `StoreStats()` after every individual unlock so Steam records distinct timestamps while Stop still reacts immediately.
- Selectable shared **Data folder** in Settings (default: `Documents\Steam Idle Automation` – shared across Installer, Portable `.exe` and source runs), switchable between **Documents (shared)**, **Next to program (portable)**, **AppData**, and **Custom folder…** with **Browse…** and **Open** buttons. Existing `config.json` / `done.json` / `achievements_done.json` files are imported automatically on first start without deleting originals.

### Changed
- The Settings tab is now scrollable so Save and Reset remain reachable on smaller screens or high Windows DPI scaling.

## [0.8.2] – 2026-12-13

### Fixed
- Achievements now work with SDK 1.35–1.49 `steam_api64.dll` copies that do not export `SteamAPI_SteamUserStats_v011` or `SteamUserStats()`: the wrapper now acquires `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` using the exact ABI version detected from the DLL's exports (preventing vtable mismatches).
- `load_stats()` now waits until the user's achievement state is actually received from Steam (not just the schema count), retries `StoreStats()` once after pumping callbacks if needed, and skips ancient pre-1.24 DLLs without flat achievement exports during automatic DLL discovery.

## [0.8.1] – 2026-12-13

### Fixed
- Windows release workflow now runs the executable smoke tests via `python packaging/build.py --smoke-test` (`subprocess.run`) instead of PowerShell, ensuring Portable `.exe` and Setup `.exe` are uploaded reliably to GitHub Releases.

## [0.8.0] – 2026-12-13

### Added
- Local Steam client library reader (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` and `userdata/<id>/config/localconfig.vdf`): finds free licenses, low-playtime or unplayed games, and owned apps/tools that Steam's Web API omits, together with their real local playtime and achievement flags.
- Ready-to-use Windows executables – no Python installation needed:
  - **Portable** (`SteamIdleAutomation-v0.8.0-portable.exe`): single standalone `.exe` that stores settings, progress and logs right next to itself.
  - **Installer** (`SteamIdleAutomation-v0.8.0-setup.exe`): Inno Setup installer with Start Menu entry, optional Desktop shortcut, uninstaller, and clean user data storage in `%APPDATA%\Steam Idle Automation`.
- Automatic `steam_api64.dll` discovery from your installed Steam games (preferring a modern 64-bit DLL with achievement support; a manually placed DLL next to the program still takes priority).
- App icon (`assets/icon.ico`), local build script (`packaging/build.py`) and automatic Windows release builds in GitHub Actions.

### Changed
- Packaged executables run background workers via `--worker` instead of `python -m steam_idle.worker`.
- Library summary in the log now counts all locally discovered apps and tools, not only installed ones.

## [0.7.0] – 2026-12-13

### Added
- More sources: free licenses (`include_free_sub`), titles Valve has not reviewed yet, every app/tool/software installed in any Steam library folder, and your own AppIDs.
- Filters on the overview: Games, Free, Apps & tools, Own AppIDs, plus a name search. Only titles that pass the filters are idled.
- 🔄 Reload button; the library loads automatically when the window opens.

### Changed
- The overview always shows the whole library: type, hours (played / target), progress in percent and status (running, waiting, open, done, excluded, filtered out) for every title. Running titles are listed first.
- The overall progress bar now covers the whole library (excluded and filtered titles do not count).

### Fixed
- An error message when loading the library could crash the window instead of being shown.

## [0.6.0] – 2026-12-13

### Added
- “🏆 Achievements only” button: unlocks all achievements of every game that has any, without idling playtime. Each game is open for only a few seconds, up to the set number at the same time. The exclusion list still applies; games without achievements are skipped.
- Separate progress file `achievements_done.json`; the finished list shows the unlocked achievements per game, and the log shows the total for the run.
- Worker option `--achievements-only`.

## [0.5.0] – 2026-12-13

### Changed
- “Skip games above” is now the **target playtime**: each game runs only until it is just past the target (+6 minutes buffer), e.g. 12.5 h played and target 13 h → runs 0.6 h. “Hours per game” is now the upper limit for one run.
- The queue starts with the games closest to the target. The list view shows how long each game will run, and the time-left estimate uses each game's own run time.
- A game cut short by the upper limit is not marked as done, so the next run continues it.

## [0.4.0] – 2026-12-13

### Added
- Live overview: table of running games with status, time run, time left and a progress bar; cards for running, waiting, done and total time left; overall progress bar; lists “Up next” and “Finished in this run”.
- Modern dark design with tabs (Overview, Settings, Log).

### Changed
- Settings are grouped and explained; the test AppID field is clearly marked as only for the Test button, and the overview says that Start loads the whole library automatically.

## [0.3.0] – 2026-12-13

### Added
- Graphical interface (`start.bat`): fields for API key (hidden), SteamID64, hours per game, games at the same time, playtime limit, exclusion list, achievements and language; buttons Test, Show list, Start, Stop and Reset done list; live log and status line.
- Library loading via `IPlayerService/GetOwnedGames` including played free-to-play games, with clear messages for a wrong key or a private profile.
- Queue with up to 32 parallel games, skipping done, excluded and long-played games; progress saved in `done.json`, settings in `config.json`.
- Estimated total duration in the list view.
- Clean shutdown of all games on Stop and when the window is closed.
- Log files `steam_idle.log` (interface) and `test_worker.log` (test script).

## [0.2.0] – 2026-12-13

### Added
- Background worker `steam_idle.worker`: registers with Steam under a game's AppID via `steam_api64.dll` (ctypes), runs for a set time and shuts down cleanly.
- Support for different SDK versions (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 and the legacy accessor; optional `RequestCurrentStats`).
- Optional unlocking of all achievements (`--achievements`, off by default).
- Stop via stop file, parent process watchdog or Ctrl+C.
- `test_worker.bat`: double-click test with AppID 480 (Spacewar) for 2 minutes.
- Automated tests with fake Steam libraries and a test workflow.

## [0.1.1] – 2026-12-13

### Fixed
- Release workflow now checks out the code with plain git, because `actions/checkout` does not support SHA-256 repositories.

## [0.1.0] – 2026-12-13

### Added
- Project skeleton: README, MIT license, `.gitignore`, changelog.
- Automatic release and package workflow (GitHub Actions).
- Installation guide and roadmap.
- Translations of README and changelog into 16 languages (`docs/i18n/`).
