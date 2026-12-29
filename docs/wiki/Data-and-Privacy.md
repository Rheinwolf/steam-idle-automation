# Data and privacy

## Where is my data?

By default in **`Documents/Steam Idle Automation`** – shared by all versions. *Settings → Data folder* can switch to: next to the program (portable), the system's app-data folder, or any folder you choose. Existing files are copied over, nothing is deleted.

## Files

| File | Content |
|---|---|
| `config.json` | all settings |
| `done.json` / `achievements_done.json` | finished games (so you can stop and continue) |
| `claimed_free.json` | claimed and skipped free packages, activation counter |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches of Steam store data; `free_cache.json` and `appdetails_cache.json` are saved readable, one entry per line (0.9.5) |
| `steam_catalog.json` (1.1.9) | all caches, in their own folder (default `<data folder>\cache`, changeable in the settings); new in 1.1.9: `steam_catalog.json` = every app on Steam with its achievement count |
| `steam_cache.db` (1.3.1) | every cache in one SQLite file in the cache folder (catalog, profile check, Free Packages search, store details, prices, tags, license kinds); the JSON caches above are taken over once and then deleted. *Settings → Cache management*: refresh, delete, export as JSON, memory only |
| `store_pictures.db` (2.1.4) | Game pictures (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Game list, Steam Family, Wishlist, Inventory, Market prices, Stock of the trading bot, Newest mod versions |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping history. How long phone and PC needed to answer each other. The phone app shows it. It only exists here, so "Refresh" changes nothing and deleting it is final. |
| `net_history` / `steam_cache.db` (2.8.5) | Outages of the internet: start, end, length and what the comparison with Steam found. It only exists here, so deleting it is final. |
| `store_pictures.db` (1.7.4) | Pictures of the whole Steam store, only if you switched them on |
| `family.json` (1.6.9) | Steam family: members, shared games, last played |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Change log, loaded from GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Package catalog: every package of Steam: name, price, contents, also those outside the Store. Refresh asks for prices and changes and deletes nothing. |
| `price_history` / `steam_cache.db` (2.3.8) | Price histories: what items used to cost and what your inventory was worth. Refresh marks them as old, the next look asks Steam again; nothing is lost. |
| `inventory_log` / `steam_cache.db` (2.4.0) | History of the inventory: How many of each item you had and when, with prices. It only exists here, so "Refresh" changes nothing and deleting it is final. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam market: every item of the Steam market with price and offers. Refresh walks through the market again and deletes nothing. |
| `market_history.db` (2.4.4) | Price histories of the market: What every item on the Steam market used to cost, in a file of its own (market_history.db). Refreshing goes on loading what is missing. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Your friend list and the trading cards of the people you compared with. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Your friend list and the hours of your friends in their games, as Steam shows them to everybody. Names and hours of your friends then go from this PC to the phone, always over the encrypted line. The phone stores none of it. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | How many achievements your friends have in their games, as Steam shows them to everybody. Names of your friends and their achievements then go from this PC to the phone, always over the encrypted line. Steam shows both to everybody anyway, and the phone stores none of it. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Your saved groups for the game night: a name and the SteamIDs of the friends in it, and who was ticked last. What the store says about a game is kept for a few hours. It stays on this PC. The names of your friends and which games they have then go from this PC to the phone, always over the encrypted line. Steam shows both to everybody anyway, and the phone stores none of it. |
| `purchases.json` (3.3.0) | Your Steam purchases: day, name, price and number of the transaction, and which game you chose for a name. No payment details. It stays on this PC. |
| `card_watch.json` (3.3.1) | For each Steam account: when the card watch last looked, which games had cards left and which ones you stopped by hand. It stays on this PC. |
| `wish_prices.json` (3.3.3) | For each Steam account: your wish prices, the lowest prices of the games on your wishlist and which offers you were told about. It stays on this PC. |
| `steam_level.json` (3.3.5) | For each Steam account: your level, your XP day by day and how many badges you have. It stays on this PC. |
| `steam_check.json` (3.3.7) | What became of each question to Steam, how long the answer took, when it was last fine and for which Steam account. Never what the answers say. It stays on this PC. |
| `shot_guard.json` (3.3.8) | Which screenshots were copied, under which names, and the folder of each game. No pictures. It stays on this PC. |
| `room_guard.json` (3.4.0) | Which drives were reported as nearly full, and when. It stays on this PC. |
| `play_diary.json` (3.4.1) | Which games you played yourself, from when to when. It stays on this PC; paired phones can look at it unless you turn that off. |
| `trophies.json` (3.4.3) | Your unlocked achievements with their names and how rare they are, one list per Steam account. It stays on this PC; paired phones can look at it unless you turn that off. |
| `shame_pile.json` (3.4.4) | The states you set by hand and how high the pile was each day, per Steam account. It stays on this PC; paired phones can look at it unless you turn that off. |
| `gone_games.json` (3.4.7) | What Steam's shop last said about each of your games, since when a game is gone and the latest changes, per Steam account. It stays on this PC; paired phones can look at the list unless you turn that off. |
| `addons.json` (3.4.9) | The DLCs of your games, their last known prices, which of them you own and which are new, per Steam account. It stays on this PC; paired phones can look at the lists unless you turn that off. |
| `launch_options.json` (3.5.0) | Steam's launch options as the program last read them, what waits to be written and the changes of the last year, per Steam account. The folder `launch_backups` next to it holds copies of Steam's file from before every write. Both can contain passwords if you put some into a launch option. They stay on this PC. |
| `players_now.json` (3.5.2) | How many people were playing each of your games: the last number, the best number of each day, the highest one seen and the messages about them. Steam is only asked about the number of a game, never with your account. |
| `cloud_saves.json` (3.5.3) | Which of your games have files in the Steam Cloud, how many and how large, and which of them were copied when. The copies themselves are in the folder you chose. The program asks Steam's own page with your web login, and nobody else learns of it. |
| `jotter.json` (3.5.5) | What you wrote about each game, your rating, whether it is pinned and when you changed it last. For deleted notes only the time stays, so that an older copy does not bring them back. Nothing of it goes to Steam or anywhere else. |
| `other_shops.json` (3.5.6) | The games of the other stores as they were read last: name, store, whether installed, your hours there, and which matches you were already told about. No folders and no logins. Nothing of it goes to Steam, to the stores or anywhere else. |
| `companions.json` (3.5.8) | The programs you added: name, file, start options, folder, games and what happens at the end, plus the history of starts and ends. Stays on this PC; phones get only names and states. |
| `mod_watch.json` (3.5.9) | Your Workshop mods: number, name, game, size, last change, since when one has vanished, and which ones have a copy. Stays on this PC; Steam is only asked with the numbers of the mods. The copies lie in the folder you chose. |
| `languages/` (3.6.0) | Languages you fetched later. The program loads them from GitHub. You can put language files of your own there, and updates leave them alone (3.6.5). |
| `downloads.json` (3.4.6) | Which games Steam has downloaded, with size, duration and speed, for a year unless you choose otherwise. It stays on this PC; paired phones can look at it unless you turn that off. |
| `friend_status.json` (3.2.9) | Your Steam status from before the run, for each Steam account, so that it comes back even after a crash. It stays on this PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Your badges, the cards in them and what the missing ones cost on the market. |
| `game_news` / `steam_cache.db` (3.2.4) | titles and first words of the latest posts about your games. Emptied, it fills itself again; read marks and stars stay. |
| `market_watch.json` (2.6.1) | Watch list / Price alarm |
| `own_games.json` (1.7.2) | your own games of the last minutes, so that the next program does not take them for another device |
| `eta_stats.json` | what the time estimate has learned |
| `window_python.json` | where the window was last time (monitor, position, size, maximized/fullscreen) |
| `first_seen.json` | when a game first appeared (refund protection) |
| `own_prices.json` | your own prices (price-per-hour target) |
| `own_times.json` (1.6.4) | your own playthrough times |
| `rank_hunter.json` (1.9.5) | measured total playtime and the last answer of Steam Ladder; your place at every look (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | watcher and deal alarm memory |
| `release_calendar.json` (2.8.1) | dates of the release calendar, what was already reported, muted games |
| `news_marks.json` (3.2.4) | News of your games: which posts you have read, games with a star and hidden games |
| `perfect_games.json` (3.2.0) | games at 100 % with their number of achievements, and which of them lost it |
| `free_live.json` (1.8.4) | live finds and free packages that are not out yet (Steam's list of changes) |
| `phone_push.json` (1.8.8) | push messages still waiting, today's count and the time of the offline alarm |
| `morning_report.json` (1.9.6) | Picture of your library for the good-morning report, and the last report |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: keys and chats of this PC, encrypted, and sealed letters still waiting for their reader |
| `rgb_restore.json` (2.0.9) | The old PC lighting, so that it can come back; only there while the program controls it |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam sign-in with the phone: Keep this sign-in encrypted and renew it by itself |
| `keys_redeemed.json` | redeemed keys, **masked** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | phone remote certificate |
| `steam_idle.log` (+ parts) | log file |
| `self_destruct_….log` (2.6.6) | Self-destruct mode: crash logs, one per run |
| `self_destruct_backup/` (2.6.6) | Self-destruct mode: copies of settings, lists and databases from before the last three starts |
| `accounts/` (1.5.9) | lists and settings of the accounts not in use, one folder per account, secrets encrypted; `steam_backup/` holds the backups of the Steam settings. The transfer package only contains the login data of the account in use |
| `version_backups/`, `version_back_*.json` (2.2.0) | Downgrade: Copy settings and lists before a downgrade |
| `screenshots/` (1.6.3) | backups of deleted screenshots (`shots_backup_dir` changes the folder). Names of Workshop items are asked from Steam without your account and cached |
| `control_….json` (1.5.5) | how the command line finds the running program (port and one-time key, only readable by you, deleted when the program ends) |
| `savegames/`, `collections_backup/` | backups, also the automatic ones (3.3.4) |
| `location.json` (per user) | which data folder is active |

## Readable, sorted files (1.1.7)

All JSON files are saved readable, one entry per line, with their entries sorted A to Z and 0 to infinity (AppIDs by value: 9, 10, 100). A new entry, for example a newly checked game, is filed in its place instead of at the end. Lists whose order matters (collection rules, search results, timelines) keep their order. The log file is not changed.

## Safe saving and recovery (1.0.2)

- Every file is first written to a temporary file with a unique name, checked, and only then swapped in. A crash, power cut or full disk leaves the previous version untouched.
- Before each save, the last good version is kept as `<file>.bak` (one copy per file). If a file is damaged on start, the program restores it from `.bak` automatically, keeps the damaged one as `<file>.corrupt` and tells you so.
- If a save fails (disk full, no write access), you see a clear message – it is never shown as saved.

## What goes where

- The program talks **only** to Steam (store, community, Web API) and – if you use it – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder and GitHub (update check).
- If you choose push for updates (1.8.5), also to ntfy.sh: it sees your IP address and the program's version. It gets nothing else from the program.
- No telemetry, no account with us, no cloud.
- Phone remote: phone ↔ PC directly, encrypted.
- Phone remote on the road (2.1.6, only if you set it up): sealed messages pass through your own Cloudflare account. Cloudflare sees internet addresses, time and size, but not the content.
- Internet and IP addresses (2.8.5): Asks Cloudflare from which address this PC comes, and only while somebody looks at the overview on the PC or the phone. Nothing else is sent.
- Notifications – straight from the phone app (2.3.7): Notifications are optional. The app asks your PC for news by itself. Only if you put an Apple push key into your own Cloudflare mailbox, that mailbox keeps this iPhone's push address and Apple delivers a short general message; names of games are not in it. The separate app ntfy is another way, with its own rules.
- Messenger (2.5.8): Every message is sealed on the sending device and only opens on the receiving ones (HPKE with X25519 and AES-256, signed with Ed25519). Neither Cloudflare can read it nor, between two phones, the PC in the middle. The PC sees who writes to whom and when, and about how much. Cloudflare only sees that something passes by.
- The settings of the program on the phone (2.9.8): **Still only on the PC:** tables, sign-ins, buttons, the design and a few things that could lock you out. Passwords and keys never travel, the phone only sees whether one is stored. More will follow step by step.
- Messenger (2.9.5): With the same settings on all devices, those that take part tell each other their settings, sealed like every message. Nobody takes part without a yes on the device itself. Whoever takes part can also change settings for the others, for example when old messages are deleted.
- News to Discord, Telegram, Home Assistant or your own address (2.6.0, only if you set it up): the message goes there directly from your PC. Discord and Telegram can read it and see your IP address. Names of games can be left out.
- Free games at Epic, GOG and Prime Gaming (2.6.4, can be switched off): the app reads public pages of Epic, GOG and Amazon, without signing in and without cookies. The stores see your IP address; Epic and GOG also get the two letters of your country.
- Steam Replay (2.6.8, can be switched off): when you open the year in review, the app asks Steam for your Replay, with your Steam sign-in or your Web API key. The request goes only to Steam, and nothing of the answer is saved.
- Loading a font (3.6.1): only when you press “Load” does the program fetch the file from Google (fonts.gstatic.com, and fonts.google.com if it has moved). Google then sees your IP address and which font it is. Without that click nobody is asked.

## Secrets

- **Steam password:** never needed, never stored.
- **All other secrets** (API key, phone pairing, AI key, IsThereAnyDeal/SteamGridDB key, remembered Steam login): in `config.json`, encrypted with AES-256-GCM (`sia1:…`). The master key lives in the system vault (Windows DPAPI, macOS keychain, Linux Secret Service) or, without one, in a key file only you can read (`master_key.json`). The log hides keys, cookies and codes automatically.
- **New PC or account (1.3.6):** *Settings → Encryption & transfer → Create transfer package*, choose a password, copy the data folder and the package, then *Import transfer package* on the new PC.
- Don't share `config.json` or screenshots of the settings.

## Delete everything

Uninstall the program, then delete `Documents/Steam Idle Automation` and the master key folder: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus the keychain entry `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Looking inside steam_cache.db (1.3.1)

`steam_cache.db` is an ordinary SQLite file, so any SQLite viewer can open it. The free [DB Browser for SQLite](https://sqlitebrowser.org) works well:

1. Install DB Browser for SQLite and choose *File → Open Database Read Only…*, then pick `steam_cache.db` in your cache folder (*Settings → Cache folder → Open*). Read-only is safe while the app runs.
2. Tab *Browse Data*, table `docs`: `doc` is the cache (for example `steam_catalog`), `key` the entry (often an AppID), `value` the entry as JSON. Type into the filter row above a column to search, for example `steam_catalog` under `doc` and `620` under `key`.
3. Table `doc_info` shows when each cache last changed, table `meta` the format version and the time of each cache's last refresh.
4. Tab *Execute SQL* answers questions, for example `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Prefer one plain file? *Settings → Cache management → Export as JSON* writes the selected cache to `<cache folder>\export\<cache>.json`. Do not edit the database while the app runs.
