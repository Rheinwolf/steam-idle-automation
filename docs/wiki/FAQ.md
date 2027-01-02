# FAQ and troubleshooting

## Questions

**Can I get banned?**
Yes, that can happen. Section 4 of the [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/) forbids automated programs and names faked playtime as an example. Valve may therefore restrict or close an account, even without a warning. Single games can have rules of their own, too. So use the program only with **your own** account and **never with games that have anti-cheat protection**: there it can lead to a ban. Unlocking achievements is switched off by default.

**Does the game have to be installed?**
No. Only *one* installed game is useful, because its `steam_api64.dll` is borrowed – and even that isn't needed any more since 0.7.3 (Steam's own `steamclient64.dll`).

**Can I play normally in the meantime?**
Yes. Since 0.7.2 idling pauses while you play yourself. Steam may show the idled game as "playing" for friends. Since 1.5.2 also while you play on another device, e.g. a Steam Deck.

**Can I use several Steam accounts?**
Yes, since 1.5.9: *Settings → Steam accounts* switches between accounts Steam already remembers, without a password. Only one account is signed in at a time, so only one idles at a time.

**Why 30 games and not more?**
Steam allows 32 at once per account. 30 leaves room for you.

**Does the PC have to stay on?**
Yes, playtime only counts while the program runs. Stop and continue any time – progress is saved.

**The Flutter program for the PC has ended**
Its last version is v2.2.8 and stays available on [a page of its own](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). An installed copy keeps working but gets no more updates. Settings and progress are shared: install the program from this release and carry on. The phone apps stay and come with every release.

**Where did the program go when I closed it?**
With *Window X button: Keep running next to the clock* it keeps idling and sits as a small icon in the notification area at the bottom right of the taskbar (maybe behind the ^ arrow). Click it for the overview, use the menu to open the window again or *Quit*. Change it under *Settings → Extras*.

**I found a bug / a security problem.**
Bugs: write to us, see [Help and contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/SUPPORT.md). Security problems: report them privately, see the [security policy](https://github.com/Rheinwolf/steam-idle-automation/blob/main/.github/SECURITY.md).

**Can I ask Claude, ChatGPT or another AI about the progress?**
Yes: *Settings → AI assistants (MCP)*, see [AI assistants](AI-Assistants).

**Which languages does the program speak?**
The Python program speaks 17: English, German, French, Spanish, Italian, Portuguese (Brazil), Dutch, Polish, Russian, Ukrainian, Turkish, Japanese, Chinese (Simplified and Traditional), Korean, Arabic and Hindi (1.4.0). With *Settings → Language: Auto / System* it follows the Windows display language and uses English if that language is missing. A change applies after a restart. **Change your mind any time:** under “Settings → Languages → Manage languages” you fetch more languages with one click or remove those you do not need, without a new Setup and without an administrator. A language that is chosen but missing is fetched by itself; that can be switched off. (3.6.0) **35 languages instead of 17:** the program now also speaks Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. So do the apps for Android and iPhone and the browser extension, and each language has its own README. (3.6.3) **Drop it in and it is there:** put a language file into `languages` or a font into `fonts`, and you can choose it after the next start. Delete it and it is gone. Nothing else has to be changed. (3.6.5)

## Problems

| Problem | Solution |
|---|---|
| Two Live Activities on the iPhone, and one is frozen | Open the app once, then the old one disappears. (3.9.9) |
| Buy missing cards: price unknown | The PC now reads the prices of all matching sets bit by bit, whether or not the phone is open. It asks slowly enough for Steam, so a long list takes some hours, and after a restart it carries on where it stopped. (3.9.8) |
| The window cannot be moved after a monitor was switched on | It comes back by itself after about three seconds. If it does not: Esc, then Windows + left arrow. (3.9.4) |
| The window covers the whole screen | **Leave full screen** – Back to the window: this button, F11, Esc, a double click on the title bar, or pull the title bar. (3.7.7) |
| Test shows nothing in Steam | Is Steam running and logged in? Same Windows user? Look in the 📜 Log tab. |
| "Steam init failed" (exit code 3) | Steam not running, or this game refuses it (some games). It is skipped. |
| "DLL problem" (exit code 2) | Steam's `steamclient64.dll` not found → check the Steam folder in Settings, or switch `steam_library` to `game` and install any small Steam game. |
| Only ~600 games instead of all | Update to 0.5.4+ (Steam's new appinfo shards). Add an API key for full accuracy. |
| Playtimes look too high | Display only – fixed in 0.7.9. Steam's own number is right. |
| Free Packages: "rate limited" | Steam's limit (≈30 per 90 min). The program waits by itself. |
| Free Packages: HTTP 403 | Package blocked for your account/region; it is skipped. If *all* fail: log in again. |
| Login window closes at once | Edge/Chrome update; try again, or another browser. |
| Window freezes on *Check for updates* (Python, 1.2.5–1.4.3) | Fixed in 1.4.4. Install 1.4.4 once with the Windows Setup from the release page (not via the update window). |
| Steam-profile check starts over at my library again and again | Fixed in 1.4.6: answers stay fresh for at least 7 days. *Themes & Settings → Cache & Steam catalog* ③ shows both stages. |
| Achievement count too high during a run (Python, up to 2.1.7) | Fixed in 2.1.8. The wrong number was only shown, nothing extra was unlocked. |
| "App details" cache has only a few dozen entries | Normal: it fills only on demand when claiming free packages, for apps the Steam catalog cannot answer. |
| Phone can't connect | Same Wi-Fi? Firewall allowed? Remote turned on? Right address (not 127.0.0.1)? On the road: *On the road: over Cloudflare (without a VPN)* / Tailscale. |
| Browser warns about certificate | Expected (self-made certificate). Continue once. |
| Defender / SmartScreen / antivirus warns ("Trojan", "Wacatac") | A false alarm: the program is not code-signed and packed with PyInstaller. Download only from the official Releases page and compare the SHA-256 shown there. Then *Allow* it in Windows Security and report it at [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: "app is damaged" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

📜 Log tab → *Open log file*. Set the level to *Everything* (`debug_log_level: all`) to see every step. Secrets are hidden automatically, so you can send log excerpts along, see [Help and contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/SUPPORT.md).
