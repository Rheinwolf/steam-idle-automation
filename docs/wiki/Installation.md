# Installation

## 1. Pick the right file

Open [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) and download the file for your system (`X.Y.Z` is the version):

| System | File | What it is |
|---|---|---|
| Windows – both programs | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | one animated installer for both programs and both architectures (x64/ARM64), tick what you want |
| Linux – both programs | `…-Linux-Setup.run` | one Setup for both programs: `sh <file>`, pick Python, Flutter or both; shows new install or update; animated, picks x86_64 or ARM64 by itself |
| macOS – both programs | `…-macOS-Setup.dmg` | both apps in one disk image: drag the one(s) you want into *Applications* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | installer / one file, no install |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | installer / one file, no install |
| Windows ARM64 (e.g. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | native ARM64 window; the Steam part runs in Windows' x64 emulation |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | drag to *Applications* / unzip and start |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | package / archive with `install.sh` / one file |
| Linux arm64 | the same with `arm64` | |
| Android | `…-Android.apk` | phone app, see [Phone remote](Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | install with Sideloadly |
| Source code | `steam-idle-automation-….zip` | start with `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | plugin for Decky Loader, do not unzip, see [Steam Deck](Phone-Remote#steam-deck-435) |

**Setup or Portable?** Setup = installed like any program, with Start menu entry and uninstaller. Portable = one file you can put anywhere (USB stick too); delete it and it's gone.

## 2. Install

- **Windows Setup:** double-click, confirm the Windows question (UAC), click *Next* until *Finish*. Running a newer Setup later simply updates the program: it skips the licence and folder pages and only shows *Keep the desktop shortcut* (ticked when the shortcut is on your desktop now – untick it to remove the shortcut). If the program is running, the Setup asks first and closes it (gently, firmly after 6 seconds).
- **Windows Setup (animated):** `…-Windows-Setup.exe` shows for each program whether it is installed new or updated, closes a running program first and copies with a live file list. If the animation cannot start (or with `/VERYSILENT`) the classic wizard runs. All other files in the table – single Setups, Portables, macOS, Linux – are inside `…-All-Files.zip` on the release page.
- **Tidier release page (3.9.4):** each platform has one row with a Setup and a Portable box. New is one `…-Portable.zip` per platform with both programs. Mac and iPhone files follow after the release.
- **Linux Setup (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Since 4.0.3 one file for x86_64 and ARM64 with the same animated window as on Windows. Without a desktop, or if the window cannot open, a simple menu asks instead (`--classic` always uses it). It shows new install or update for each program, asks which one(s) you want (window or text menu), closes a running program first and installs into your home folder (no `sudo`). Without questions: `--yes --all` (or `--python` / `--flutter`).
- **Windows Portable:** double-click the `.exe`. SmartScreen may warn ("unknown publisher") – *More info → Run anyway*.
- **macOS:** open the `.dmg`, drag the app into *Applications*. First start: right-click → **Open** (the app is not signed by Apple). Or in Terminal: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** unpack, then `./install.sh` (no `sudo` needed).
- **Linux AppImage:** `chmod +x` the file (or *Properties → Allow executing*), then double-click.

## 3. What you need besides

- The **Steam client**, running and logged in (for idling and achievements).
- Optional: a **Steam Web API key** for exact cloud playtimes – see [Getting started](Getting-Started).
- The program uses Steam's own `steamclient64.dll` (`steamclient.so` / `steamclient.dylib`) **automatically** – no game has to be installed. A game's `steam_api64.dll` is only a debug option in Settings.

## Updates

Each program checks for a newer release on start (can be turned off: `check_updates`). It shows the changes of both programs together first, then its own, and downloads only its own files.

**Since 3.6.8 – update in seconds, no installer:** a found update is downloaded in the background (`…-Update.zip`, setting `update_mode`). Then **⟳ Update now** appears; one click swaps the program files and restarts the app in a few seconds. Running Playtime and Achievement games keep running and are taken over by the new version. A portable copy moves into a folder `Steam Idle Automation (Python)` / `(Flutter)` next to it at its first update.

**Since 3.9.3 – also when installed for all users (Program Files):** Windows asks once whether the program may make changes; after *Yes* the update runs the same way, without a Setup and with the games running on. A copy with its data right next to the program and a copy run from source keep using the Setup or the download page.

**4.4.6 – Steam sign-in with the phone:** **One tap instead of a walk to the PC:** when Steam's sign-in has run out, the phone app shows which PC is asking. One tap opens the official Steam app, you approve there, and Free Packages goes on where it stopped. **Your password stays with Steam:** it never passes through this program. The link travels only over the encrypted connection to your phone, never through ntfy and never into the log. Only approve when you have just tapped yourself. **Renews itself:** the PC keeps the approved sign-in encrypted with AES-256 and renews it without a browser. You can switch that off, and also set the message to the phone, the waiting time and the name Steam shows.

**4.2.0 – Automatic updates, as on a phone:** **Three levels:** off, load only and tell you (as before), or install by itself. Running games keep going; the window is gone for a few seconds and comes back where it was, or stays hidden if it was hidden. **A good moment:** installing by itself waits until you have not used the program for a while. You can also choose: nobody at the PC, no game running, only right after the start, or at once, and only at certain hours. A notice with *Later* comes first, and a version that did not work is never tried again by itself. **When and how often it looks:** from every minute to every few months, or at a fixed time and day. With short intervals it only reads the number of the newest version, so GitHub's limit is not reached. **No more Windows question:** if the program is installed for all users, you can allow updates once in Settings. A task of the Windows Task Scheduler then does only one thing: load the newest finished version of this program from GitHub, check it and put it in place. You can take the permission back at any time, and the program itself still runs without admin rights. **One last click:** the step to 4.2.0 still needs you. All options are in `config.json` (`update_mode`, `update_check_*`, `update_install_when` and more).

**4.2.3 – Automatic updates and Free Packages:** **Free Packages no longer holds updates up:** a running Free Packages counted as busy even while it only waited for Steam's pause to end, and that often takes hours. An automatic update therefore never got its turn. It now installs during that pause; while packages are being claimed, it waits ten minutes at most. **It carries on where it was:** after the update Free Packages goes on by itself, with the rest of the pause and the number of packages already claimed.

**4.2.4 – Free Packages after an update:** **Carries on without a saved login too:** if “Remember Steam login” was off, Free Packages could stay switched off after an update, because two parts of the program read the login from the Mini-Browser at the same moment and got in each other's way. Now one waits for the other. **A slow start does no harm:** the Flutter app waits until the library and the login are there instead of silently leaving Free Packages out.

**4.2.5 – Playtime is counted once:** **After an update:** games that keep running during an update show the right hours again. Before, the time already played could be counted twice, so a game showed 29.5 hours although it only had 22. Games always ended at the right time; only the display was wrong. In the Flutter app this only happened to games started at 0 hours. **After a stop or a pause:** a run is no longer added to hours that Steam has already updated. Before, such games were taken for finished and left out at the next start, until the program was restarted.

**4.3.7 – The app watches its own playtime:** **Notices by itself:** every 10 minutes the app asks Steam for its own hours. It speaks up when nothing is added for two hours although games run, when single games are left out, or when the app and Steam are more than 3 hours apart. The message goes to the log, the PC and the phone, and an all-clear follows. **Hardly any false alarms:** Steam often reports late. So only real running time counts, an alarm needs several checks in a row, a pause, a sleeping PC or missing answers from Steam start the waiting again, and the app learns how late Steam usually is. **Your choice:** all limits are in the settings under “Tripwire”. If you like, the app starts a silent game again once. The Steam Web API key is needed; borrowed family games cannot be checked.

**4.3.9 – Good-morning report:** **Every morning on your phone:** how many hours came in since the last report and for which games, new free games, achievements, errors and what is running right now. The report arrives in the phone app, and also through ntfy if push messages are switched on. **Nothing is counted twice:** the program remembers a picture of your library and compares it the next morning. Stops, pauses and updates in between change nothing. **Little leaves your home:** what passes through the ntfy server contains only numbers. Names of games go there only if you switch that on yourself. **You decide:** time and days, what is in it, how many names, how late it may still come when the PC was off, no message when nothing has happened. A button shows the report at any time.

**4.2.6 – One place for all folders:** **Every folder at its own place:** settings and progress, caches, store pictures, savegame backups, screenshots and log files stand in one overview. Each can have a place of its own, or all of them go into one folder. *Default* brings each one back at any time. **Copy, compare, only then delete:** choose the new places and confirm. The program copies every file, compares the copy with the original and deletes the original only after that. If anything goes wrong, everything stays where it was. For settings and caches the program restarts once; running games keep going. **Ready for a new installation:** if the chosen folder already holds settings or caches of the program, it asks whether to use them or to set them aside. Caches on another drive can so be used again after Windows was installed anew.

**4.1.6 – The Setup updates while games are running:** **Games keep running:** you can start a new Windows or Linux Setup while games are idling. The program hands its games over and closes only its window, the Setup replaces the files, and the program comes back by itself in the new version and takes the games over again. **Safe way back:** if the program does not answer or two windows are open, the Setup asks and closes the program first, as before. If the Setup is cancelled or crashes, the program comes back all the same. **From the next update on:** the running program must be 4.1.6 or newer for this. The step to 4.1.6 with the Setup closes it one last time.

**4.1.4 – Update window with the whole change log:** No more empty update: a new release is on GitHub 10 to 30 minutes before its Windows files are. During that time the program could only offer the download page. It now takes the newest finished version instead, says that an even newer one is being built, and looks again by itself. Big window with every version: all versions since yours are listed first, older ones below them, with a search. It also opens without an update (Settings, "Change log"). In your language: the text comes from the translated change logs on GitHub, with English where a translation is missing. It is kept in the cache folder and stays readable offline.

**4.2.8 – Updates are announced (push):** **Told instead of asking:** new choice under *Settings → Updates → While it is running*: “As soon as a version comes out (push)”. The program keeps a line open to the free service ntfy.sh and is told once a version is ready. It still looks at GitHub itself, loads and checks everything there, and looks once a day in case a message got lost. It is off until you choose it, because ntfy.sh sees your IP address. **Every 5 minutes means every 5 minutes:** the fixed time with day, hour and minute is gone. If you had chosen it, the interval next to it now applies. **Only what counts:** the classic window hides update options that have no effect with your choice.

**4.2.9 – The window comes back the way it was:** **After an update while minimized:** if the window was minimized when an update installed itself, it came back small instead of maximized. The program now remembers how the window looked before it was minimized. **Moved or hidden:** a maximized window that was moved to another monitor with Win + Shift + arrow key opens there next time, and a window hidden next to the clock keeps its latest place.

**4.3.1 – Push messages to the phone:** **Arrives even when the phone app is closed:** a game reached its goal, everything is finished, something stopped, new free packages were added. The message now reaches you on the road too, without the phone app running. **How it works:** Apple allows no push for apps installed with Sideloadly, so the free app *ntfy* (iPhone and Android) receives the messages. Switch it on, enter the private channel in ntfy once, send a test. **Alarm when the PC falls silent:** if the PC freezes or loses power or internet, the phone rings after 30 minutes (adjustable). The alarm lies ready on the server, and the PC keeps pushing it back for as long as it lives. **From the phone too:** the phone apps have a new section that switches push on, shows and copies the channel and sends a test. **You decide:** off by default, because the messages pass through the ntfy server. What is reported, quiet hours, collecting, importance, a daily limit, an own server and more can be set, in the server mode without a window too.

**4.3.5 – Idle status on the Steam Deck:** **Right in Game Mode:** a plugin for Decky Loader shows in the Quick Access menu (the … button) what your PC is doing: playtime, achievements, Free Packages, time left and the games running now. It can start and stop them and tells you when something is finished. **Encrypted like the phone app:** the same check of the PC's certificate and the same one-time codes. You compare the fingerprint once and type the 8-character code. **Your way:** what is shown, which messages come, how often it looks and the language can be set, with recommended values. **Not tried on a real Steam Deck yet:** it was tested against the real PC program part and an imitated Steam screen. Please report what looks wrong on your Deck.

## Uninstall

Windows: *Settings → Apps → Steam Idle Automation (…) → Uninstall*. Your settings and progress in `Documents/Steam Idle Automation` stay; delete that folder by hand if you want everything gone.
