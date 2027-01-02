# Settings reference

All settings are stored in `config.json` in the data folder. The name in `code` is the key in the file.

On a wide screen the Settings page shows its groups in up to three columns: Python from about 2100 px window width (two from 1300 px). Narrower windows keep one column.

## General
| Key | Default | Meaning |
|---|---|---|
| `api_key` | empty | Steam Web API key (optional, 32 characters) |
| `steam_id` | auto | your 17-digit SteamID64 |
| `language` | auto | program language: empty = system language (else English), or one of `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; applies after a restart (1.4.0) |
| `language_autofetch` | on | Fetch missing languages automatically. The chosen language, one that is out of date after an update, and the language of a phone that asks. Without this only when you say so. (3.6.0) |
| `setup_show` | `first` | Show the setup assistant: `first` (Only the first time), `always` (At every start), `never` (Never). It goes through the most important settings step by step. After a start with the computer or an update it never opens by itself. (2.9.1) |
| `steam_path` | auto | Steam folder |
| `steam_library` | `steamclient` | `steamclient` = Steam's own `steamclient64.dll` (recommended); `game` = debug: a game's `steam_api64.dll`, else Steam's own. The old `auto` becomes `steamclient` |
| `check_updates` | on | `update_mode` = `off`: Still look for new versions and only tell me |
| `update_mode` | `load` | Automatic updates: `off` = Off, `load` = Only load, and tell me when the update is ready (recommended), `auto` = Install by itself, running games keep going (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Look for updates when the program starts / While it is running, look for updates: `every` = Again and again after a while (recommended), `push` = As soon as a version comes out (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Look every (1–999) / Unit: `minutes` = minutes, `hours` = hours, `days` = days, `weeks` = weeks, `months` = months (30 days) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: to be safe, still look every (hours) / Push: after the message, wait a random time of up to (seconds) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Good moment: `unused` = When I have not used this program for a while (recommended), `away` = When nobody is at the PC (no mouse, no keyboard), `no_games` = When no game is running here, `start` = Only right after the program was started, `now` = At once, as soon as it is loaded / Wait for this long without use (minutes) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Only install at certain hours of the day / From (hour, 0 to 23) / Until (hour, 0 to 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Announce it this long before (seconds, 0 = not at all) / “Later” means: ask again after (hours) / Tell me afterwards what was installed (1.7.7) |
| `qt_update_note` | `system` | Show update notices: `system` = As a Windows notification, `window` = In the program window, `both` = Both. If Windows keeps the notification to itself (switched off, focus session), it appears in the window. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Update button in the title bar / Changelog button in the title bar (2.3.5) |
| `qt_title_click` | `now` | A click on “Update to v…”: `now` = Updates right away, `window` = Shows first what is new (2.3.5) |
| `qt_update_card` | true | Small card while the window is away for an update. Says that an update is running. Not shown if the window was hidden or minimised. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Only install versions that have been out for at least (hours) / Leave at least this much time between two automatic updates (hours) (1.7.7) |
| `update_unfinished` | `previous` | When the newest version is still being built: `previous` = Take the newest finished version (recommended), `wait` = Wait for the newest version, `early` = Take it as soon as the file for this PC is there (1.7.1) |
| `update_pending_minutes` | 15 | While a version is being built, look again every (minutes) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Language of the change log ("" = Same as the program) / Change log: also show the phone app / Change log: also show the lines about new tests (1.7.1) |
| `update_back_updates` | "stay" | Automatic updates after a downgrade: `stay` = Off, but still tell me about new versions / `quiet` = Off, and do not look for new versions / `keep` = Leave as they are (may pull the program up again at once) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copy settings and lists before a downgrade / Keep this many of these copies, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | A Setup you start yourself may update the program while it runs: games keep going, the program restarts by itself. Off: the Setup asks and closes the program first, as before. The games stop then. / Wait this long for the Setup at most (minutes), 1–60 (1.7.3) |
| `autostart` | off | start with the PC (one sign-in entry per edition) |
| `autostart_resume` | on | after a restart, continue the modes that were running |
| `autostart_minimized` | on | start minimized when started with the PC |
| `autostart_delay` | 60 | seconds to wait after sign-in before continuing (0–900); also waits for Steam |
| `start_order` | `staged` | `staged` = window and overview first, the rest one by one, `together` = everything at once (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: seconds to wait after the overview is there (0–120) |
| `start_pause_seconds` | `2` | `staged`: seconds between two parts (0–60) |
| `start_limit_seconds` | `90` | `staged`: go on without the overview after this many seconds (10–600) |
| `start_pages` | `quiet` | Pages behind the overview: `quiet` = Build them in a quiet moment after the start (recommended) · `needed` = Only when I open them (saves memory) · `together` = All of them before the window appears (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Mouse must rest this long before the next page (seconds) (0–30) (2.5.6) |
| `close_action` | ask | what the window's X does: `ask`, `tray` (keep running next to the clock) or `quit` |
| `minimize_to_tray` | off | the minimize button also hides the window next to the clock |
| `tray_always` | on | Always show the icon next to the clock while the program runs (1.8.7) |
| `tray_keep_shown` | on | Keep the icon switched on in the taskbar settings (2.7.0) |
| `remember_window` | on | reopen on the same monitor, spot and size, maximized/fullscreen like last time |
| `stop_all_buttons` | `both` | Buttons in the window (1.9.7): `both` = Both (recommended) / `stop` = Only "Stop everything" / `quit` = Only "Stop everything and quit" / `none` = None (still in the menu next to the clock) |
| `stop_all_hold` | `manual` | Automatic starts afterwards: `manual` = Rest until I start something (recommended) / `minutes` = Rest for a set time / `none` = Allowed right away (a schedule may start again) |
| `stop_all_hold_minutes` | 60 | Minutes of rest |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | What "Stop everything" stops: `playtime` = Playtime / `achievements` = Achievements / `free` = Free Packages / `cards` = Trading cards / `tools` = Market, keys and licence clean-up / `events` = Event helper / `pictures` = Loading store pictures / `scans` = Searches (catalog, free list, prices, wishlist) |
| `stop_all_ask` | `never` | Ask before stopping: `never` = Never, one click is enough (recommended) / `running` = Only while something is running / `always` = Always |
| `stop_quit_ask` | `never` | Ask before stopping and quitting: `never` = Never, one click is enough (recommended) / `running` = Only while something is running / `always` = Always |
| `stop_quit_wait_seconds` | 15 | Seconds games get to end cleanly when quitting |
| `stop_quit_resume` | on | The next automatic start continues what was running |
| `stop_quit_server` | on | Also end a server mode running in the background |
| `ui_window` | `qt` | Python (1.5.8 to 2.2.7): which window opened. Without effect since 2.2.8, there is only the Qt window |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, own colours and the light running around (place, style, colours, speed, width …) |
| `rgb_sync` (2.0.9) | off | Python: Sync the PC lighting with the app. Experimental: not tested with real RGB devices yet. Whether it works for you or not, please tell us in a GitHub issue. |
| `rgb_source` | `auto` | Connection: `auto` = Automatic: OpenRGB, otherwise Windows, `openrgb` = Only OpenRGB, `windows` = Only Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Address of the OpenRGB server / Port of the OpenRGB server |
| `rgb_effect` | `app` | Effect: `app` = Like in the window, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Colours: `app` = Like in the window, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | How the light is spread: `device` = Every device shows a full lap, `chain` = One light runs through all devices, `same` = All lamps in the same colour |
| `rgb_when` | `always` | When the PC lights up: `always` = Always, `window` = Only while this window is in front, `games` = Only while games are running |
| `rgb_brightness` | 100 | Brightness (percent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Seconds per lap (0 = like in the window) / Pictures per second (30 recommended) |
| `rgb_reverse` / `rgb_restore` | off / on | Run the other way round / Put the old lighting back afterwards |
| `rgb_skip` | [] | Devices that take part: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): smooth scrolling, stop on whole rows, rows per wheel notch, row height, text size |
| `qt_font` | `""` | Fonts – Font of the text (3.6.1) |
| `qt_font_title` | `""` | Fonts – Font of the headings (3.6.1) |
| `qt_font_list` | `""` | Fonts – Font of the lists (3.6.1) |
| `qt_font_mono` | `""` | Fonts – Font of code and running digits (3.6.1) |
| `font_folders` | `[]` | Fonts – Own folders (3.6.1) |
| `font_web` | on | Fonts – Show free fonts that can be loaded (3.6.1) |
| `font_shuffle` | `false` | Fonts – Change the font at random (3.6.6) |
| `font_shuffle_every` | `1` | Fonts – Change every (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fonts – Unit (3.6.6) |
| `font_shuffle_from` | `"program"` | Fonts – From which fonts (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fonts – What changes (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fonts – Which kinds (3.6.6) |
| `font_shuffle_start` | `false` | Fonts – At every start of the program too (3.6.6) |
| `font_shuffle_fair` | `true` | Fonts – None twice before all have had a turn (3.6.6) |
| `font_shuffle_tell` | `true` | Fonts – Briefly say which font it is now (3.6.6) |
| `font_favourites` | `[]` | Fonts – Favourites (3.6.6) |
| `font_sample` | `""` | Fonts – Your test text (3.6.6) |
| `font_sample_size` | `22` | Fonts – Your test text (px) (3.6.6) |
| `font_sample_list` | `false` | Fonts – In the list too (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom of the lists and of the whole window in percent, menu with its names |
| `qt_zoom_snap` | `true` | Zoom steps snap to whole rows (recommended) (3.0.5) |
| `qt_zoom_rows` | `1` | Rows more or fewer per zoom step (1 recommended), 1–5 (3.0.5) |
| `review_top` | 8 | Year in review: Games on the duty list (3–12) (Python, 1.9.8) |
| `review_ach_runs` | on | Year in review: Count runs that only unlock achievements (Python, 1.9.8) |
| `review_names` | on | Year in review: Show names of games (also in saved pictures) (Python, 1.9.8) |
| `review_humor` | on | Year in review: Reference letter with a wink (Python, 1.9.8) |
| `review_animate` | on | Year in review: Pages and stamp move (Python, 1.9.8) |
| `review_remind` | on | Year in review: Point to it around New Year (Python, 1.9.8) |
| `review_steam` | on | Year in review: Page with the numbers of Steam Replay. Asks Steam for your Replay when you open the year in review. Nothing of it is saved. (2.6.8) |
| `review_steam_compare` | on | Year in review: Show the app's own numbers next to it (2.6.8) |
| `review_steam_months` | on | Year in review: Hours per month, counted by Steam (2.6.8) |
| `review_steam_top` | 5 | Year in review: Most played games, counted by Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Year in review: Open Steam's own page: `browser` = in the browser, `steam` = in Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / on | Python: Feel of the glide: `direct` = Starts at once, ends gently (recommended), `soft` = Starts and ends gently / Keep drawn rows ready (smoother scrolling, recommended) (1.7.2) |
| `row_numbers` | on | Python: Number the rows of the game lists (only a guide while scrolling, sorts nothing) (1.7.6) |
| `test_appid` | 480 | game for the test button |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | on / off / off | Ask before switching / Show login names / Also allow accounts without a remembered login (Steam then asks for the password) |
| `account_after` | `none` (`same`, `last`) | Steam accounts – After the switch: `none` = Start nothing, `same` = Continue what was running before, `last` = Start what ran last on that account |
| `account_parts` | `lists, free, targets, library` | Separate for each account: `lists` = Finished games, `free` = Free Packages history, `targets` = Playtime and achievement settings, `library` = Exclusions and library filters |
| `account_start_steam` / `account_silent` / `account_go_online` | on / on / on | Start Steam again afterwards / Start Steam minimized / Turn off Steam's offline mode for the account |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | off / 60 / 120 / 10 | End Steam by force if it does not close (cloud saves may be incomplete) / Seconds to wait until Steam has closed / Seconds to wait for the sign-in / Backups to keep (0 = all) |
| `shots_show` | `all` | Screenshots: `all` = All pictures, `local` = Only those not uploaded, `uploaded` = Only uploaded ones, `unlisted` = Only those missing in Steam's list |
| `shots_sort` | `newest` | Screenshots – Order: `newest` = Newest first, `oldest` = Oldest first, `largest` = Largest first, `smallest` = Smallest first |
| `shots_double` / `workshop_double` | `open` / `web` | Double-click: `open` = Open, `folder` = Open folder, `steam` = Steam's screenshot manager / `web` = Workshop page, `steam` = Open in Steam, `folder` = Open folder |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / on / off | Preview width in pixels / Read when the page is opened / Show all Steam accounts of this PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / on / on | Export: `zip` = One ZIP file, `folder` = A folder / Name files after game and date / One folder per game |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Adding pictures: `file` = Use the date of the file, `now` = Use today's date / JPG quality in percent / Longest side in pixels (0 = as large as Steam allows) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Backup folder / Backups to keep (0 = all) |
| `workshop_show` / `workshop_titles` | `all` / on | Workshop: `all` = All items, `outdated` = Only with an update waiting, `problems` = Only with a problem, `orphan` = Only games that are not installed / Ask Steam for names and newest versions |
| `event_mode` | `remind` (`off`, `auto`) | Steam events – What the app may do: `off` = Nothing, `remind` = Only remind me (changes nothing on Steam), `auto` = Go through the queue and take free items by itself |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam events – Which queue: `new` = New for you, `soon` = Coming soon, `releases` = All new releases |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | on / off / on / on / on | Steam events – Go through the discovery queue when the sale gives something for it / Also without a sale (gives nothing) / Take the free sticker of the day, if the sale has one / Message on this PC / Message on the phone |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam events – Hours between two checks [1–48] / Not before this hour of the day (0–23) [0–23] / Queues per day at most [1–10] / Pause per game in seconds [1–60] / Announce this many days ahead (0 = only at the start) [0–14] / Warn this many days before the end (0 = never) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam events – Tell me about: `sale` = Start of a big sale, `open` = Items still open today, `ending` = End of a sale with open items, `awards` = Steam Awards, `nextfest` = Next Fest with free demos, `fest` = Themed fests |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | on / on / on / on / on | Free games at other stores – Look for free games at other stores / Look again shortly after an announced game starts / Also show announced games / Message on this PC / Message on the phone |
| `gw_stores` | `epic, gog, prime` | Free games at other stores – Stores: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Free games at other stores – Tell me about: `new` = new free games, `ending` = offers that end soon, `next` = announced games |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Free games at other stores – Look every (hours) [1–168] / "Ends soon" from (hours before the end) [1–72] |
| `gw_prime_days` | 34 | Free games at other stores – Keep Prime games in the list for (days) [7–120]. Amazon only names the day a game begins, never the end. After this many days the game leaves the list; it may still be available. |
| `gw_extras` / `gw_hide_done` | off / off | Free games at other stores – Also show free add-ons (DLC) / Hide games I already have |
| `gw_country` | – | Free games at other stores – Store country. Two letters, decides the currency (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | on / on / on / on | Release calendar – Watch the release dates of the wishlist / Look again shortly after the planned hour of a release / Message on this PC / Message on the phone |
| `cal_tell` | `soon, out, moved, dated` | Release calendar – Tell me about: `soon` = Release is close, `out` = Is out now, `moved` = Date was moved, `dated` = Date was announced |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Release calendar – Remind me this many days before [1–60] / Extra reminder, days before (0 = none) [0–180] / Reminders not before (hour) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | on / on / on / on | Release calendar – Also DLCs, soundtracks and software / Also Early Access releases / Also games with only a month, quarter or year / Also games without any date |
| `cal_hours` / `cal_past_days` | 12 / 30 | Release calendar – Look every (hours) [1–168] / Keep released games listed for (days) [0–365] |
| `cal_view` | `month` | Release calendar – The calendar opens as: `month` = Month, `list` = List |
| `cal_week` | `auto` | Release calendar – The week begins on: `auto` = As in your system, `monday` = Monday, `sunday` = Sunday |
| `gn_on` | on | News of your games – Collect the news of my games (3.2.4) |
| `gn_games` | `all` | News of your games – Look at: `all` = all games of the library / `played` = games I have played / `recent` = games of the last two weeks (3.2.4) |
| `gn_notify` | `star` | News of your games – Tell me about news of: `off` = no game / `star` = games with a star / `recent` = games of the last two weeks and with a star / `played` = all games I have played / `all` = all games (3.2.4) |
| `gn_tell` | `patch, news` | News of your games – Tell me about: `patch` = Patch notes / `news` = News / `press` = Press (3.2.4) |
| `gn_hours_recent` | 6 | News of your games – Games with a star and of the last two weeks: every (hours) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | News of your games – Other games I have played: every (hours) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | News of your games – All the rest: every (hours) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | News of your games – Questions to Steam per hour at most [10–1200] (3.2.4) |
| `gn_pause` | 2 | News of your games – Pause between two questions (seconds) [1–60] (3.2.4) |
| `gn_each` | 5 | News of your games – Newest posts per game [1–20] (3.2.4) |
| `gn_keep_days` | 90 | News of your games – Posts leave the list after (days) [7–730] (3.2.4) |
| `gn_bundle` | 60 | News of your games – Collect news for one message (minutes, 0 = at once) [0–1440] (3.2.4) |
| `gn_press` | off | News of your games – Also articles of the press (3.2.4) |
| `gn_guess` | on | News of your games – Titles like "Update 1.2" count as patch notes, also without Steam's mark (3.2.4) |
| `gn_translate` | on | News of your games – Show the translated text where there is one (3.2.4) |
| `gn_open_reads` | on | News of your games – Opening a post marks it as read (3.2.4) |
| `gn_unread` | off | News of your games – Start with unread posts only (3.2.4) |
| `gn_view` | `all` | News of your games – Show first: `all` = Everything / `patch` = Patch notes / `news` = News / `press` = Press (3.2.4) |
| `gn_desktop` | on | News of your games – Message on this PC (3.2.4) |
| `gn_phone` | on | News of your games – Message on the phone (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | on / on / on | Tripwire – Watch the playtime (recommended) / Tell me when Steam adds no playtime / Tell me when the app and Steam show different hours |
| `tripwire_minutes` | 120 | Tripwire – Minutes without new playtime before an alarm (30–1440, recommended 120) |
| `tripwire_diff_hours` | 3 | Tripwire – Allowed difference in hours (0.5–100, recommended 3) |
| `tripwire_check_minutes` | 10 | Tripwire – Ask Steam every … minutes (5–120, recommended 10) |
| `tripwire_confirm` | 3 | Tripwire – Checks in a row before an alarm (1–20, recommended 3) |
| `tripwire_repeat_hours` | 24 | Tripwire – Remind me of the same problem after … hours (0 = never, recommended 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | on / on / on / on | Tripwire – Learn how late Steam usually reports, and wait longer if needed (recommended) / Also tell me when it is fine again / Message on this PC / Message on the phone |
| `tripwire_restart` | on | Tripwire – End and restart a game Steam no longer counts (2.8.6) |
| `tripwire_catch_up` | on | Tripwire – Make up the time that is missing at Steam (2.8.6) |
| `tripwire_tries` | 2 | Tripwire – Attempts per game before the app gives up (2.8.6) |
| `tripwire_done_minutes` | 30 | Tripwire – Finished games: allowed offset in minutes (2.8.6) |
| `tripwire_ignore` | empty | Tripwire – Never check these games (AppIDs, separated by commas) |
| `dice_state` | `any` | What do I play today? – Which games (2.8.0): `any` = all, `new` = never really played, `started` = started, `forgotten` = forgotten |
| `dice_players` | `any` | What do I play today? – Who plays: `any` = doesn't matter, `solo` = alone, `coop` = together (co-op), `couch` = on one couch, `multi` = multiplayer |
| `dice_installed` / `dice_genres` | `any` / `[]` | What do I play today? – Installed: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | What do I play today? – Finished in at most … hours [0–500] / Finished in at least … hours [0–500] / At least … % positive reviews [0–100]; 0 = doesn't matter |
| `dice_count` | 1 | What do I play today? – Games per throw [1–6] |
| `dice_weight` | `equal` | What do I play today? – Comes up more often: `equal` = all alike, `new` = hardly played, `reviews` = well reviewed, `short` = quickly finished, `forgotten` = long untouched |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | What do I play today? – “Never really played” up to … hours [0–100] / “Forgotten” after … days without playing [1–3650] / Do not repeat the last … suggestions [0–500] |
| `dice_real` / `dice_free` / `dice_family` | on / on / on | What do I play today? – Only count real playing: take off the time this app idled / Free games too / Games of the Steam family too |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | off / off / off / off / off / on | What do I play today? – Programs too / Tools too / Demos too / Soundtracks and other extras too / Also games whose details are missing / Let the die tumble |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Catch-up calculator – My hours a day (3.0.8): `nonstop` = around the clock, `weeks` = as in the last two weeks, `own` = own number [1–24] |
| `chase_lead` | 1 | Catch-up calculator – So many hours ahead count as passed |
| `chase_still` / `chase_same` / `chase_nonstop` | on / on / on | Catch-up calculator – Show these cases: If they stop / If they go on as before / If they run it 24/7 |
| `chase_sort` | `hours` | Catch-up calculator – Order: `hours` = most hours first, `soon` = passed soonest first |
| `chase_refresh_hours` | 12 | Catch-up calculator – Read public profiles again after … hours (0 = only with the button) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Catch-up calculator – Find a game (AppID) / Player |
| `dice_conds` / `dice_match` | `[]` / `all` | What do I play today? – Own conditions / A game fits if it meets: `all` = all conditions, `any` = at least one condition |
| `dice_never` / `dice_last` | `[]` / `[]` | What do I play today? – Never suggested (AppIDs) / Do not repeat the last … suggestions (AppIDs) |
| `awake_on` | on | PC sleep – Keep the PC awake while something runs (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PC sleep – Keep awake for: `playtime` = Playtime, `achievements` = Achievements, `free` = Free Packages, `cards` = Card farming |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | off / on / off / off | PC sleep – Keep the screen on as well / Also while something only waits (own game, schedule, internet, Steam) / Also while it only waits for new games / Also on battery |
| `awake_battery_min` | 30 | PC sleep – On battery only down to (percent) [5–100] |
| `inv_on` | off | Invisible to friends – Hide me from friends while games idle (3.2.9) |
| `inv_status` | `invisible` | Invisible to friends – Status while idling: `invisible` = Invisible, chat keeps working (recommended) / `offline` = Offline, without chat (3.2.9) |
| `inv_after` | `before` | Invisible to friends – Status afterwards: `before` = As before (recommended) / `online` = Online / `away` = Away / `busy` = Busy / `nothing` = Stay hidden (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invisible to friends – Hide me during: `playtime` = Playtime / `achievements` = Achievements / `cards` = Card farming (3.2.9) |
| `inv_paused` | on | Invisible to friends – Stay hidden while the games are paused (3.2.9) |
| `inv_own` | off | Invisible to friends – Show me while I play a game myself (3.2.9) |
| `inv_delay` | 60 | Invisible to friends – Come back after the last game (seconds) [0–3600] (3.2.9) |
| `inv_respect` | on | Invisible to friends – Leave my status alone if I changed it meanwhile (3.2.9) |
| `inv_strict` | off | Invisible to friends – Start games only once I am hidden (3.2.9) |
| `inv_window` | off | Invisible to friends – Only at certain hours (3.2.9) |
| `inv_from` | 8 | Invisible to friends – From (hour) [0–23] (3.2.9) |
| `inv_to` | 18 | Invisible to friends – To (hour) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invisible to friends – Message on PC and phone: `trouble` = Only if something goes wrong / `all` = Every time / `none` = Never (3.2.9) |
| `after_action` | `none` | PC sleep – When everything is finished: `none` = Stay on, `sleep` = Sleep, `hibernate` = Hibernate, `shutdown` = Shut down |
| `after_parts` | `playtime, achievements, free, cards` | PC sleep – These have to be finished |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PC sleep – Nobody at mouse and keyboard for (minutes, 0 = do not look) [0–240] / Countdown to cancel it (seconds) [30–3600] / "Later" waits (minutes) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | off / on / off | PC sleep – The end of a schedule's hours counts as finished / Wait while another program keeps the PC awake (film, download) / Every time (otherwise only once, then it stays on again) |
| `after_window` / `after_from` / `after_to` | off / 22 / 7 | PC sleep – Only at certain hours / From (hour) / To (hour) |
| `after_desktop` / `after_phone` | on / on | PC sleep – Message on this PC / Message on the phone |
| `cost_on` | on | Electricity costs – Show the electricity costs (3.0.9) |
| `cost_watts` | 60 | Electricity costs – Power draw of the PC while idling (watts) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Electricity costs – Price per kWh [0–10000] / Currency (3.0.9) |
| `cost_anyway` | `never` | Electricity costs – Would the PC be on anyway?: `never` = No, it only runs for idling, `hours` = Yes, at certain hours, `always` = Yes, always (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Electricity costs – On anyway from (hour) / On anyway until (hour) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Electricity costs – On these days: `0` = Mon, `1` = Tue, `2` = Wed, `3` = Thu, `4` = Fri, `5` = Sat, `6` = Sun (3.0.9) |
| `cost_extra_watts` | 5 | Electricity costs – Extra draw of idling while the PC is on anyway (watts) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Electricity costs – What counts: `playtime` = Playtime, `achievements` = Achievements (3.0.9) |
| `cost_main` | `month` | Electricity costs – Large number: `today` = Today, `week` = Last 7 days, `month` = This month, `year` = This year, `all` = All recorded (3.0.9) |
| `cost_night` | off | Electricity costs – Second price at certain hours (night rate) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Electricity costs – Second price per kWh [0–10000] / Second price from (hour) / Second price until (hour) (3.0.9) |
| `net_watch` | on | Internet outage – Notice when the internet is gone (recommended) (2.5.1) |
| `net_check_minutes` | 1 | Internet outage – Check every … minutes whether the internet is there (1–60, recommended 1) (2.5.1) |
| `net_compare` | on | Internet outage – Compare with Steam afterwards (recommended) (2.5.1) |
| `net_compare_minutes` | 120 | Internet outage – Give Steam this many minutes to report (30–720, recommended 120) (2.5.1) |
| `net_catch_up` | on | Internet outage – Catch up on missing playtime and achievements (recommended) (2.5.1) |
| `net_min_minutes` | 2 | Internet outage – Only report outages from this many minutes (0–120, recommended 2) (2.5.1) |
| `net_note_back` | on | Internet outage – Tell me when the internet is back (recommended) (2.5.1) |
| `net_note_result` | on | Internet outage – Tell me what the comparison found (recommended) (2.5.1) |
| `net_board` | on | Internet outage – Show the result once as a board in the phone app (recommended) (2.5.1) |
| `net_desktop` | on | Internet outage – Message on this PC (2.5.1) |
| `net_phone` | on | Internet outage – Message on the phone (2.5.1) |
| `net_keep` | on | Internet outage – Keep a history of the internet outages. Every outage is written into the cache database of this PC with its start, end and length, and with what the comparison with Steam found. PC and phone show it under "Internet and IP addresses". (2.8.5) |
| `net_keep_days` | 365 | Internet outage – Keep outages for (days). 0 = forever. At most the newest 5,000 outages are kept. (2.8.5) |
| `net_keep_short` | on | Internet outage – Also write down short outages without a message (2.8.5) |
| `net_public_ip` | on | Internet outage – Look up the address on the internet. Asks Cloudflare from which address this PC comes, and only while somebody looks at the overview on the PC or the phone. Nothing else is sent. (2.8.5) |

## Library
| Key | Default | Meaning |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | on | what counts as library |
| `include_demos` | off | Demos. Off: no demo gets playtime, however it would be started. Steam itself says what is a demo, not the name. (4.0.6) |
| `include_unclear` | off | Titles Steam does not identify. Steam does not say whether these are demos. As long as this is off, they get no playtime. (4.0.6) |
| `extra_appids` | empty | AppIDs added by hand |
| `excluded` | anti-cheat games | never started |
| `hidden_games` | `[]` | Hidden games (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Hide in: `library` = Playtime and achievements, `tools` = Statistics, reports and tools, `files` = Saves, screenshots and Workshop, `phone` = Phone apps, voice and AI (3.2.2) |
| `hide_running` | off | Show a hidden game while it is running (3.2.2) |
| `hide_alone` | off | Do not idle hidden games or unlock their achievements (3.2.2) |
| `hide_sums` | on | Count hidden games in totals and progress (3.2.2) |
| `hide_note` | on | Show below the list how many games are hidden (3.2.2) |
| `auto_refresh_minutes` | 3 | reload library while running, 0 = off |
| `watch_for_new_games` | on | standby instead of ending |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | on / on / on | Game pictures – Show pictures in the library list / Look up the picture of newer games at Steam / Fill the gaps from SteamGridDB (1.6.8) |
| `sgdb_key` | empty | SteamGridDB key. Free: sign in there with Steam and copy the key from the API page. It is stored encrypted. |
| `pic_sgdb_style` | `any` | Style of SteamGridDB pictures: `any` = Best rated, any style, `alternate` = Other artwork, `blurred` = Blurred background, `white_logo` = White logo, `material` = Flat and simple, `no_logo` = Without logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | off / off | Allow joke pictures / Allow pictures marked as adult |
| `pic_retry_days` | 14 | Search again for missing pictures after (days), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | on / on / 256 | Python: Read all saved pictures into memory after the start (recommended) / Quietly fetch missing pictures of the whole library from Steam (recommended) / Memory for pictures (MB, 256 recommended), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | on | Show pictures in the Store search and Free Packages, too (1.7.4) |
| `spic_on` / `spic_paused` | off / off | Pictures of the whole Steam store / Paused by you (1.7.4) |
| `spic_scope` | `store` | Which pictures: `store` = The whole store (library and wishlist first), `library` = Only my library, `wishlist` = Only my wishlist (1.7.4) |
| `spic_size` | `normal` | Picture size: `small` = Small, 231 x 87 (about 12 KB each), `normal` = Normal, 460 x 215 (about 42 KB each, recommended), `large` = Large, 920 x 430 (about 95 KB each) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | on / on / on / on / on / on | Pictures of games / Pictures of DLC / Pictures of demos / Pictures of software / Everything else (soundtracks, videos, mods, hardware) / Also what is not released yet (1.7.4) |
| `spic_min_reviews` | 0 | Only games with at least this many reviews (0 = all) (1.7.4) |
| `spic_folder` | "" | Where these pictures are kept (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Room for these pictures at most (GB, 0 = no limit) / Always leave this much free on the drive (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Pictures at the same time (6 recommended) / Pictures per second at most (20 recommended, spares Steam's servers) / Speed limit (Mbit/s, 0 = none) (1.7.4) |
| `spic_when` | `always` | When to load: `always` = Always, in the background (recommended), `idle` = Only when the app does nothing else, `window` = Only at certain hours (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | From (hour, 0–23) / Until (hour, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | on / 90 | Pause while I am playing (recommended) / Look for changed pictures after (days, 0 = never) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | on / on / on / on / on | Steam family (borrowed games) (1.6.9) – Read the Steam family / Family (borrowed) / Also list borrowable games I never played / Show the "Owner" column in the library / Read who played which game and when |
| `family_idle` / `family_achievements` | off / off | Idle borrowed games (playtime) / Unlock achievements in borrowed games |
| `family_quiet_days` | 14 | Leave a game alone if others played it in the last … days (0 = off) [0–365] |
| `family_min_copies` | 1 | Only games the family owns at least … times [1–6] |
| `family_max_parallel` | 0 | Borrowed games at the same time (0 = no extra limit) [0–32] |
| `family_guard_own_days` | 0 | Also leave my own shared games alone if others played them in the last … days (0 = off) [0–365] |
| `family_skip_members` | empty | Never idle games of these people (Names or SteamID64, separated by commas) |
| `family_refresh_hours` | 24 | Ask Steam again after … hours [1–720] |

## Playtime
| Key | Default | Meaning |
|---|---|---|
| `skip_above_hours` | 100 | target playtime, 0 = no target |
| `hours_per_game` | 12 | upper limit per run, 0 = none |
| `max_parallel` | 30 | games at once (1–32) |
| `slot_share` | off | Use free achievement places for playtime |
| `slot_share_total` | 32 | Places for both modes together (1–32) |
| `slot_share_pick` | `most_left` | Which game makes room: `most_left` = Furthest from its target / `least_left` = Closest to its target / `newest` = Started last / `longest_run` = Running the longest |
| `slot_share_same_game` | on | If the waiting game is idling itself, it uses its own place |
| `playlist_active` | `""` | What runs (2.0.8): `""` = Whole library / `@paid` = Paid games only / `@free` = Free games only / `@free_first` = Free games first, then paid games / `@paid_first` = Paid games first, then free games / `@touch` = Play every game for a few minutes (3.0.3) / `id` = Playlists |
| `playlists` | `[]` | Playlists: `name`, `games` (≤ 32), `goal` = `endless` (until you stop it) / `total` (until every game has X h) / `each` (X h per game, then stop) / `app` (target from the settings), `hours`, `parallel` (Games at the same time (0 = automatic)), `order` = `list` (as in this list) / `app` (as chosen above the library), `excluded` (Also run games from the exclusion list) |
| `playlist_paid` | `goal: app` | Paid games only: `goal`, `hours`, `parallel`, `unsold` (Also games Steam no longer sells (price unknown)) |
| `playlist_split` | `goal: app` | Free games first, then paid games / Paid games first, then free games / Free games only: `goal`, `hours`, `parallel`, `fill` (Let the lower table use places the upper one leaves empty), `unknown` (Games without a price), `family` (Games borrowed from the family) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Play every game for a few minutes: Minutes per game, 1–600 (3.0.3) |
| `touch_games` | `all` | Which games: `all` = All games together / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Extra minutes, 0–30. Steam counts whole minutes and a little late. With a small reserve the goal is surely reached. (3.0.3) |
| `touch_parallel` | `0` | Play every game for a few minutes: Games at the same time (0 = automatic), 0–32 (3.0.3) |
| `run_save_restart` | `all` | When you save while games are running: `all` = Stop all games, then start again / `needed` = Restart only games whose time changes. For the settings with a Save button. The time the games ran counts either way. (3.1.6) |
| `plan_active` | `""` | Which plan runs: `id` (3.1.7) |
| `plans` | `[]` | A plan is made of blocks that run one after the other. Every block says which games, how long and in which order. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | First list of a view: `all` = All / `open` = Open / `done` = Done / `skipped` = Skipped (3.0.3) |
| `list_start_when` | `switch` | When to select it: `switch` = Every time you switch to a view / `start` = Only at program start, then each view remembers its list (3.0.3) |
| `list_start_playtime` | `""` | First list of a view – Playtime: `""` = Same as for all views (3.0.3) |
| `list_start_achievements` | `""` | First list of a view – Achievements: `""` = Same as for all views / `checked` = Checked (3.0.3) |
| `list_start_free` | `""` | First list of a view – Free Packages: `""` = Same as for all views (3.0.3) |
| `slot_share_resume` | `first` | Paused games continue: `first` = first, before all others / `queue` = in the normal order |
| `slot_share_batch` | 1 | Make room once this many games wait |
| `slot_share_wait_minutes` | 60 | … or after this many minutes of waiting (0 = never) |
| `slot_share_keep_minutes` | 5 | Do not pause games that finish within (minutes) |
| `slot_share_min_run_minutes` | 0 | Let every game run at least (minutes) |
| `slot_share_return_seconds` | 30 | Give the place back after (seconds) |
| `slot_share_slow_minutes` | 30 | Unlocking counts as slow from (minutes per game) |
| `slot_share_slow_max` | 0 | Slow unlocks at the same time (0 = no extra limit) |
| `playtime_order` | `least_left` | order |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / empty | price-per-hour target |
| `paid_on` | off | Paid prices – Read the purchase history by itself (3.3.0) |
| `paid_days` | 1 | Paid prices – Read again after days [1–30] (3.3.0) |
| `paid_else` | `regular` | Paid prices – Games without a known purchase: `regular` = Use the normal Steam price / `current` = Use today's Steam price / `none` = Leave them out (3.3.0) |
| `paid_split` | `price` | Paid prices – Several games in one purchase: `price` = Share by normal prices / `even` = Share evenly (3.3.0) |
| `paid_dlc` | off | Paid prices – Add DLCs and soundtracks to the price of their game (3.3.0) |
| `paid_gifts` | on | Paid prices – Count gifts for others as spent (3.3.0) |
| `paid_ingame` | on | Paid prices – Count purchases inside games as spent (3.3.0) |
| `paid_guard` | on | Paid prices – Refund protection counts from the real day of purchase (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Paid prices – Tell me about: `deadline` = The refund period ends soon / `cheaper` = A game I can still return got cheaper (3.3.0) |
| `paid_tell_days` | 2 | Paid prices – Tell me days before the deadline [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Paid prices – Tell me from this many percent cheaper [1–90] (3.3.0) |
| `paid_desktop` | on | Paid prices – Message on this PC (3.3.0) |
| `paid_phone` | on | Paid prices – Message on the phone (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | playthrough time as the target (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB access, library column, days until IGDB is asked again (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | on / 14 / 2.0 | refund protection |
| `licence_check` / `licence_retry_days` | on / 7 | Leave out games without a licence / Ask Steam again after (days) [1–365] (1.7.5) |
| `dlc_check` | on | Leave out achievements of DLCs that are not on the account (2.4.5) |
| `dlc_archived` | on | Also leave out archived achievements (2.4.5) |
| `dlc_button` | on | Show "Missing DLCs" above the list (2.4.5) |
| `dlc_prices` | on | Look up what the missing DLCs cost (2.4.5) |
| `dlc_retry_days` | 7 | Check such games again after (days) (2.4.5) |
| `dlc_click_minutes` | 10 | Check again after a DLC was opened in Steam (minutes) (2.4.5) |
| `dlc_price_hours` | 24 | Keep prices of missing DLCs for (hours) (2.4.5) |
| `achs_on` | on | Page "Sets" in the achievements window (2.5.9) |
| `achs_run` | on | The automatic run keeps to the goals (2.5.9) |
| `achs_goal` | 100 | Goal per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Goal per DLC set (%) (2.5.9) |
| `achs_pick` | common | Which come first below 100 %: `common` = Most common first (recommended), `rare` = Rarest first, `order` = In the game's order, `random` = Random (2.5.9) |
| `achs_sort` | steam | Order of the sets: `steam` = As on Steam, `name` = By name, `least` = Least progress first, `most` = Most progress first, `size` = Biggest set first (2.5.9) |
| `achs_show` | all | Sets shown at first: `all` = All sets, `open` = Still to do, `done` = At their goal, `closed` = Out of reach (2.5.9) |
| `achs_single` | on | Also for games with a single set (2.5.9) |
| `achs_column` | on | Column "Set" in the list of achievements (2.5.9) |
| `achs_english` | off | Names of the sets in English (2.5.9) |
| `pause_when_playing` / `pause_ignore` | on / empty | pause while you play |
| `limit_watch` | on | Tell me when I start a game myself and all Steam places are taken (1.9.9) |
| `limit_watch_action` | `room` | What happens then: `tell` = Only tell me / `room` = Tell me, and an idle game makes room |
| `limit_watch_pick` | `most_left` | Which game makes room: `most_left` = Furthest from its target / `least_left` = Closest to its target / `newest` = Started last / `longest_run` = Running the longest |
| `limit_watch_total` | 32 | Counts as full above this many games (1–32) |
| `limit_watch_seconds` | 5 | Check every (seconds) |
| `limit_watch_after_seconds` | 0 | Only once my game has run for (seconds) |
| `limit_watch_repeat_minutes` | 0 | Remind me every (minutes, 0 = once per game) |
| `limit_watch_desktop` | on | Notification on this PC |
| `limit_watch_phone` | on | Message in the phone app |
| `limit_watch_room_default` | on | The one-time switch to `room` (2.1.7) is done |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | on / `pause` (`notify`) / `playtime, achievements, cards` | Playing on another device |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Seconds between two checks / Minutes to wait after the game ends / Continue after this many minutes without an answer (0 = keep waiting) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | on / on / off / empty | Ask my signed-in Steam devices (Steam login) / Ask the Steam profile (Web API key) / Also count non-Steam games (device list only) / Devices that do not count |
| `rank_card` | on | Show the rank hunter on the statistics page (1.9.5) |
| `rank_cards_first` | on | Show the number cards above the rank hunter (3.0.1) |
| `rank_view` | `all` | Countdown and goals for: `all` = Everything / `paid` = Paid games only / `known` = Steam counts (2.4.9) |
| `rank_table` | on | Show the table "everything / paid games only" (2.4.9) |
| `rank_goal_mode` | `list` | Goals: `list` = from a list / `step` = every so many hours |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | List of goals. Separated by semicolons, 50k is fine. A name makes it a rival: Friend = 40k. Rivals count in both modes. |
| `rank_step_hours` | 2000 | A goal every … hours |
| `rank_step_rows` | 5 | How many of them to show |
| `rank_far_goal` | 100000 | Second goal beside it, in hours (0–100000000). A far goal with a countdown of its own, next to the one of the next step. 0 turns it off; once reached it disappears. |
| `rank_stripes` | `rows` | Shade the list of places and goals: `rows` = every other row / `columns` = every other column / `both` = rows and columns / `off` = not at all (3.0.1) |
| `rank_clock` | `seconds` | Countdown: `seconds` = to the second / `minutes` = to the minute / `days` = in days |
| `rank_titles` | on | Show my rank title |
| `rank_decimals` | 3 | Decimals of the total playtime (0–20). For the big number on the statistics page and in the phone app; small cards stay short. Steam itself only counts minutes, the program counts everything finer live. Its clock ends at nanoseconds: ps, fs and as below that are pure show. |
| `rank_split` | on | From 4 decimals on, split into hours, minutes, seconds, milliseconds and so on |
| `rank_live_rate` | 10 | Updates per second while split (1–30) |
| `rank_days` | `total` | Convert the total playtime to days below it: `total` = Days with a decimal (730.4 days) / `split` = Days, hours, minutes and seconds / `off` = Off |
| `rank_pace` | `auto` | Pace: `auto` = automatic / `measured` = measured by the app / `two_weeks` = Steam's last two weeks / `plan` = best case (all slots around the clock) |
| `rank_window_days` | 7 | Measure over the last … days |
| `rank_min_hours` | 12 | Trust the measurement after … hours |
| `rank_history_days` | 0 | Keep the measured history for … days. 0 = forever. The history is one number an hour, later one a day. |
| `rank_count_free` | on | Count free games |
| `rank_count_apps` | on | Count programs |
| `rank_count_tools` | on | Count tools (4.0.6) |
| `rank_count_family` | off | Count borrowed family games |
| `rank_paid_unsold` | off | Count games that are no longer sold as paid (2.4.9) |
| `rank_ladder` | off | Ask Steam Ladder for my place. Sends your Steam ID and your key to steamladder.com, nothing else. Everything above works without it. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder key. Comes from your account on steamladder.com. It is stored encrypted. |
| `rank_ladder_area` | `country` | Show rivals from: `country` = my country / `region` = my region (3.0.0) / `world` = the whole world |
| `rank_ladder_minutes` | 10 | Load the numbers from Steam Ladder again every … minutes. 0 = only with the button. (3.0.0) |
| `rank_ladder_rows` | 5 | How many rivals to show |
| `rank_ladder_patron` | off | I am a Steam Ladder patron. Steam Ladder then updates your profile by itself every hour. The app no longer sets that off, it only loads the numbers. (4.0.7) |
| `rank_ladder_refresh` | on | Have Steam Ladder read my profile again before asking. Without this, your place can be based on old hours. At most every 4 hours. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Have my hours read again every … hours. At fixed times, counted from midnight. 4 = at 0, 4, 8, 12, 16 and 20 o'clock. If Steam Ladder refuses, the app tries again every minute. (3.0.0) |
| `rank_places` | on | Show the next places, also far below the top 100 (2.9.2) |
| `rank_place_rows` | 5 | How many next places to show (2.9.2) |
| `rank_place_step` | 0 | Steps between the places. 1 = every single place. 0 = automatic: round numbers that suit your place. (2.9.2) |
| `rank_place_since` | `day` | Compare my place with: `day` = the day before, `week` = a week ago, `month` = a month ago, `start` = the very first look (2.9.2) |
| `party_on` | on | Celebrate when the total playtime reaches a goal (3.0.7) |
| `party_goals` | `20000` | Goals to celebrate. Separate them with ; and give them a name if you like: 20k; Halfway = 50000 (3.0.7) |
| `party_source` | `own` | Celebrate: `own` = only these goals / `countdown` = the goals of the countdown / `both` = both (3.0.7) |
| `party_view` | `all` | The total that counts: `all` = Everything / `paid` = Paid games only / `known` = Steam counts (3.0.7) |
| `party_late_days` | 7 | Make up for a party up to … days later. For goals that were passed before the app could celebrate them. 0 = never. (3.0.7) |
| `party_show` | `note` | On the PC: `note` = a small note with a button / `open` = the picture at once, if the window is in front / `off` = nothing, only a line in the statistics (3.0.7) |
| `party_animate` | on | Let a little confetti fall (3.0.7) |
| `party_wait_play` | on | Wait while I am playing (3.0.7) |
| `party_quiet` | on | Wait during the quiet hours (3.0.7) |
| `party_quiet_from` | 22 | Quiet from (hour) (3.0.7) |
| `party_quiet_to` | 8 | Quiet until (hour) (3.0.7) |
| `party_phone` | on | Also tell the phone app (3.0.7) |
| `party_humor` | on | One dry sentence below the number (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = wide (1920 × 1080) / `square` = square (1080 × 1080) / `story` = upright (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Colours: `auto` = like the window / `dark` = dark / `light` = light (3.0.7) |
| `party_pic_name` | – | Name on the picture. Leave it empty for a picture without a name. (3.0.7) |
| `party_pic_date` | on | Date on the picture (3.0.7) |
| `party_pic_days` | on | Days without a break on the picture (3.0.7) |
| `party_pic_games` | on | Number of games on the picture (3.0.7) |

## Achievements
| Key | Default | Meaning |
|---|---|---|
| `achievements_max_parallel` | 1 | games at once |
| `achievements_max` | 0 | max per game, 0 = all |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pause between achievements |
| `achievements_natural` | off | common ones first |
| `ach_pace_mode` | `manual` | Order and pauses: `manual` = Manual (own pause in seconds) / `global` = From the worldwide unlock rates / `friend` = Like a friend's public profile |
| `ach_pace_basis` | `game` | Time is set as `game` = hours per game / `achievement` = average minutes per achievement |
| `ach_pace_hours` | 10 | Hours for all achievements of a game |
| `ach_pace_minutes` | 15 | Minutes per achievement (average) |
| `ach_pace_even_share` | 25 | Share of the time spread evenly (%) |
| `ach_pace_jitter` | 30 | Random variation of every pause (± %) |
| `ach_pace_min_gap_seconds` | 20 | Shortest pause (seconds) |
| `ach_pace_max_gap_minutes` | 180 | Longest pause (minutes, 0 = no limit) |
| `ach_pace_first_delay_minutes` | 5 | Wait before the first achievement (minutes) |
| `ach_pace_friend` | – | Friend (SteamID64, profile link or custom name) |
| `ach_pace_friend_speed` | 1 | Speed (2 = twice as fast as the friend) |
| `ach_pace_missing` | `global` | Achievements the friend does not have: `global` = unlock afterwards by worldwide rate / `blend` = unlock in between, where the worldwide rate fits / `skip` = leave them locked |
| `ach_pace_fallback` | `global` | When the profile shows nothing for a game: `global` = use the worldwide unlock rates / `skip` = leave the game alone |
| `ach_pace_more` | – | More profiles (separated by commas) (2.5.4) |
| `ach_pace_pick` | `first` | With several profiles: `first` = take the first one that fits / `most` = take the one with the most achievements (2.5.4) |
| `ach_pace_take` | `both` | Take from the profile: `both` = order and pauses / `order` = only the order (2.5.4) |
| `ach_pace_stretch` | `speed` | Length of a game: `speed` = as in the profile, changed by the speed / `total` = stretch or shrink to the time set below (2.5.4) |
| `ach_pace_min_cover` | 20 | Achievements with an unlock time the profile must have (%, 0 = any) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Pass over a profile if more came in one moment (%, 100 = never) (2.5.4) |
| `ach_pace_keep_days` | 30 | Keep templates (days, 0 = ask Steam every time) (2.5.4) |
| `ach_pace_night` | off | Unlock nothing at night (2.5.4) |
| `ach_pace_night_from` | 23 | Quiet from (hour) (2.5.4) |
| `ach_pace_night_to` | 7 | Quiet until (hour) (2.5.4) |
| `ach_pace_night_spread` | 45 | Go on at random up to … minutes after the night (2.5.4) |
| `ach_pace_games` | – | Own profile for this game (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Quickest 100 %: order (`effort`, `rarest`, `open`, `progress`, `hours`), most open achievements, lowest rate, lowest progress, which games are left out, weight of rare ones |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | How long worldwide rates stay fresh, games read at the same time, pause between two requests |
| `ach_guide_*` | `steam` | Guide search: site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), own address, extra words, exact phrase, order on Steam |
| `ach_chart_*` | 90, `day`, `auto` | Chart: period in days (0 = everything), bar per `day`/`week`/`month`/`year`, source, logarithmic scale, running total |
| `ach_count_library` | on | count every achievement of the library |
| `ach_count_steam` | on | count like the Steam profile (1.0.9) |
| `ach_table_on` | on | Show the table "library, free packages, all of Steam" in the Achievements tab (2.2.1) |
| `ach_table_games` | on | Column with the number of games (2.2.1) |
| `ach_table_have` | on | Column with what you already have (2.2.1) |
| `ach_table_gone` | off | Also count games that are no longer sold (2.2.1) |
| `ach_table_only_games` | off | "Every game on Steam": only real games, no demos or software (2.2.1) |
| `perfect_on` | `true` | Watch the games that are at 100 % (3.2.0) |
| `perfect_hours` | `12` | Look every (hours) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Tell me about: `new` New achievements were added / `gone` Achievements were reset / `back` A game is at 100 % again (3.2.0) |
| `perfect_min` | `1` | Report from this many new achievements on (1–100) (3.2.0) |
| `perfect_again` | `"run"` | When the achievements mode unlocks the new ones: `run` The next time it runs / `wait` Only after some days / `hand` Only when I say so (3.2.0) |
| `perfect_wait_days` | `7` | Wait this many days (1–90) (3.2.0) |
| `perfect_family` | `false` | Also games borrowed from the Steam family (3.2.0) |
| `perfect_keep_days` | `365` | Keep games that are at 100 % again in the list (days) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Message on this PC (3.2.0) |
| `perfect_phone` | `true` | Message on the phone (3.2.0) |
| `catalog_cache` | off | cache answers for every app on Steam, not only your library (1.1.9) |
| `cache_dir` | empty | own folder for all caches; empty = `<data folder>\cache` (1.1.9) |
| `log_dir` | empty | own folder for the log files; empty = data folder (1.8.3) |
| `move_compare` | `content` | how a moved copy is compared: `content` or `size` (1.8.3) |
| `move_originals` | `delete` | originals after a move: `delete` or `keep` (1.8.3) |
| `connect_settings` | `old` | whose settings count when an old folder is connected: `old` (of the folder) or `new` (of this PC) (2.1.5) |
| `achievements_order` | `progress` | order |

## Free Packages
| Key | Default | Meaning |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | on/off/on/on/off/off | types |
| `free_only_achievements` / `free_only_trading_cards` | on / off | features |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | on | checks before claiming |
| `free_only_wishlist` / `free_only_promos` | off | narrow down |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | on / on / on / off | 🔄 Reload dialog: what gets wiped (last choice is remembered) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam's activation limit |
| `free_random_checks` | 2 | random packages that decide after a refusal, 0 = until one works |
| `free_request_delay` | 1.5 | seconds between requests |
| `free_include_playtests` / `free_playtest_request` | off / off | playtests as a type; request access to closed ones |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / off / on | minimum rating in %, minimum number of reviews, keep titles without reviews, use the base game's rating |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | Steam tag IDs wanted / unwanted; `any` or `all` of them |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / off / on | Steam language numbers; `any` or `all`, only with full audio, keep titles without details |
| `free_pause_when_playing` / `free_pause_resume_minutes` | on / 0 | pause claiming while you play; extra minutes after the game was closed |
| `free_watch_hours` / `free_watch_claim` | 0 / on | watcher |
| `free_live` / `free_live_minutes` | on / 5 | read Steam's list of changes; minutes between two looks (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | what goes to the front / what is reported: `all`, `timed` (only with an end date), `off` |
| `free_live_claim` | off | add finds at once, even while Free Packages is not running |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | on / 6 / 30 | remember packages that are not out yet; look at them again every … hours; forget a find after … days |
| `free_live_catalog` | on | write changed games into the Steam catalog (needs `catalog_cache`) |
| `free_dlc` | on | Look for free DLCs of every game (2.4.6) |
| `free_dlc_own` | on | Also games you already have (2.4.6) |
| `free_dlc_first` | new | In front of the queue: `new` = DLCs of just added games, `all` = All free DLCs, `off` = None, keep the order of the list (2.4.6) |
| `free_dlc_claim` | new | Add without "Start": `new` = Right after their game was added, `all` = All of them, `off` = Never, only while Free Packages runs (2.4.6) |
| `free_dlc_always` | on | Even when DLCs are switched off above (2.4.6) |
| `free_dlc_steam` | off | Open DLCs in Steam that only Steam itself can add (2.4.6) |
| `free_dlc_tell` | on | Tell me when some were found (2.4.6) |
| `free_dlc_days` | 14 | Look at a game again after (days) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pause between two questions (ms) (2.4.6) |
| `pipeline_loop` | on | endless loop: next packages after the cooldown (the other pipeline steps were removed in 1.0.5) |

## Tools
| Key | Default | Meaning |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | trading cards |
| `cards_order` | fewest_drops | Order: `fewest_drops` fewest drops first, `most_drops` most drops first, `least_played` least played first, `most_played` most played first, `name` by name, `appid` by AppID, `random` random (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Warm-up: first run games below this many hours together (0 = off) / Games at the same time during the warm-up (1.6.1) |
| `cards_mode` | `sweep` | Trading cards – How: `sweep` = In one sweep (recommended) / `all` = All at the same time / `own` = My own numbers (3.0.4) |
| `cards_sweep_hours` | 3.0 | Trading cards – Hours a game needs first (3.0.4) |
| `cards_quick_minutes` | 5 | Trading cards – Look for new cards every (minutes) (3.0.4) |
| `cards_skip_hours` | 6.0 | Trading cards – Hours without a card until the others go first (3.0.4) |
| `cards_hold_others` | on | Trading cards – Pause Playtime and Achievements meanwhile (3.0.4) |
| `cards_tell` | `card` | Trading cards – Message to the phone: `card` = for every card / `game` = for every finished game / `end` = only when everything is done / `off` = never (3.0.4) |
| `cw_on` | off | Card watch – Look for open trading cards by itself (3.3.1) |
| `cw_hours` | 12 | Card watch – Look every (hours) [1–168] (3.3.1) |
| `cw_do` | `start` | Card watch – When cards are open: `start` = Collect them / `tell` = Only tell me (3.3.1) |
| `cw_which` | `all` | Card watch – Which cards count: `all` = All open cards / `new` = Only cards added since the last look (3.3.1) |
| `cw_only` | off | Card watch – Collect only from the games with new cards (3.3.1) |
| `cw_min` | 1 | Card watch – Start only from this many open cards [1–100] (3.3.1) |
| `cw_busy` | `now` | Card watch – If playtime or achievements are running: `now` = Start the cards anyway / `wait` = Wait until they have finished (3.3.1) |
| `cw_refund` | on | Card watch – Leave games alone that can still be refunded (3.3.1) |
| `cw_desktop` | on | Card watch – Message on this PC (3.3.1) |
| `cw_phone` | on | Card watch – Message on the phone (3.3.1) |
| `market_sell_enabled` | off | Allow selling (always with a preview and a question) (1.6.1) |
| `market_strategy` | lowest | Price rule: `lowest` same as the cheapest offer, `undercut` just below the cheapest offer, `median` median of the recent sales, `higher` the higher of offer and median (1.6.1) |
| `market_undercut` | 1 | Undercut by (cents) (1.6.1) |
| `market_adjust_percent` | 0 | Raise or lower the price (%) (1.6.1) |
| `market_min_price` | 0.05 | Lowest price the buyer pays (1.6.1) |
| `market_review_above` | 2 | Above this price only one at a time (0 = off) (1.6.1) |
| `market_keep_copies` | 1 | Copies of each item that stay (1.6.1) |
| `market_keep_foil` | on | Never sell foil cards (1.6.1) |
| `market_kinds` | card | “Suggest” picks: `card` Card, `foil` Foil card, `booster` Booster pack, `background` Background, `emoticon` Emoticon, `gems` Gems, `other` Other (1.6.1) |
| `market_exclude` | "" | Never sell items of these games (AppIDs) (1.6.1) |
| `market_daily_items` | 50 | Pieces per day at most (0 = no limit) (1.6.1) |
| `market_daily_value` | 0 | Amount per day at most (0 = no limit) (1.6.1) |
| `market_price_pause` | 4 | Pause between prices (seconds) (1.6.1) |
| `market_sell_pause` | 10 | Pause between sales (seconds) (1.6.1) |
| `market_sell_block` | 0 | Longer break after this many items (0 = never) (3.2.5) |
| `market_sell_rest` | 5 | Length of that break (minutes) (3.2.5) |
| `market_sell_waiting` | 0 | Wait while this many listings are unconfirmed (0 = do not check) (3.2.5) |
| `market_sell_order` | `list` | Order of the sale: `list` = as in the list, `dear` = most expensive first, `cheap` = cheapest first, `game` = game by game (3.2.5) |
| `market_backoff_minutes` | 5 | Wait after “too many requests” (minutes) (1.6.1) |
| `market_price_hours` | 12 | Use a price for (hours) (1.6.1) |
| `market_currency` | 3 | Currency while the wallet is unknown (1.6.1) |
| `market_destroy_enabled` | off | Allow gems, badges and booster packs (cannot be undone) (1.6.1) |
| `market_orders_with_prices` | off | “Get prices” also asks for the highest buy order (1.8.9) |
| `market_order_min_percent` | 70 | Sell to a buy order only from this share of the cheapest offer (%, 0 = always) (1.8.9) |
| `market_order_levels` | 1 | How many price steps of buy orders are used (1.8.9) |
| `market_reprice_raise` | on | New prices may also be higher (1.8.9) |
| `market_reprice_max_drop` | 50 | Never lower a price by more than (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Leave smaller price changes alone (cents) (1.8.9) |
| `market_reprice_min_days` | 0 | Only listings that are at least this many days old (1.8.9) |
| `market_booster_keep` | 0 | Booster packs of each game that stay closed (1.8.9) |
| `market_booster_gems_keep` | 0 | Gems that are kept (1.8.9) |
| `market_booster_untradable` | off | Also use gems that make an untradable pack (1.8.9) |
| `market_booster_max` | 10 | Booster packs made in one go at most (0 = no limit) (1.8.9) |
| `market_trade_bot` | on | Show missing cards at the trade bot (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | Badge list shows: `all` all badges, `some` only with cards at the trade bot, `complete` only if the trade bot has all missing cards (1.9.1) |
| `market_trade_max_missing` | 0 | With this filter: missing cards at most (0 = any) (1.9.1) |
| `market_trade_max_credits` | 0 | With this filter: credits per card at most (0 = any) (1.9.1) |
| `market_trade_auto` | off | Ask the trade bot whenever the badges are loaded (1.9.1) |
| `market_trade_details` | on | “Missing cards” also reads the trade bot's page of that game (1.9.1) |
| `market_trade_hours` | 6 | Use the trade bot's stock for (hours) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Protect / unprotect (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Sell everything” includes (1.9.3) |
| `inventory_keep_copies` | 0 | Copies of each item that stay (1.9.3) |
| `inventory_keep_foil` | off | Never sell foil cards (1.9.3) |
| `inventory_min_price` | 0.03 | Lowest price the buyer pays (1.9.3) |
| `inventory_review_above` | 2.0 | Above this price only one at a time (0 = off) (1.9.3) |
| `inventory_daily_items` | 0 | Pieces per day at most (0 = no limit) (1.9.3) |
| `inventory_daily_value` | 0.0 | Amount per day at most (0 = no limit) (1.9.3) |
| `inventory_fresh_hours` | 6 | Before a sale, ask again for prices older than (hours) (1.9.3) |
| `inventory_autoload` | on | Load the inventory when this page is opened (1.9.3) |
| `inventory_autoprice` | off | Get the prices right after loading (1.9.3) |
| `inventory_skip_games` | "" | Do not load the inventories of these games (AppIDs) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pause between two inventories (seconds) (1.9.3) |
| `inventory_double` | market | Double-click (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Columns (1.9.3) |
| `inventory_old_prices` | on | Go on showing old prices (grey) until there are new ones (2.3.8) |
| `inventory_worth` | on | Write down once a day what the inventory is worth (2.3.8) |
| `inventory_history_auto` | off | Load the price history together with the prices (one more question per item) (2.3.8) |
| `inventory_update_days` | 1 | My items (contents and prices) (2.4.4) |
| `inventory_history_hours` | 168 | Ask for a price history again after (hours) (2.3.8) |
| `inventory_history_days` | 0 | Days of history to keep per item (0 = everything) (2.3.8) |
| `inventory_log_keep` | off | How long to keep it (2.4.0) |
| `inventory_log_own_days` | 60 | Own number of days (older entries are deleted) (2.4.0) |
| `inventory_log_counts` | on | Write down when the number of pieces changes (2.4.0) |
| `inventory_log_prices` | on | Write down when the price changes (2.4.0) |
| `inventory_log_step` | change | How closely to follow prices (2.4.0) |
| `inventory_log_auto_hours` | 24 | Read the inventory by itself every … hours (0 = only when you press Load) (2.4.0) |
| `inventory_log_auto_prices` | off | Ask for the prices as well then (one question per item) (2.4.0) |
| `inventory_log_items` | {} | Keep this item (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | deal alarm |
| `wp_scope` | `all` | Wishlist and deal alarm – Tell me about: `all` = all games of the wishlist / `own` = only games with their own wish price (3.3.3) |
| `wp_low` | `off` | Wishlist and deal alarm – All games: also at the lowest price: `off` = no / `match` = when it is reached / `new` = only when it is beaten (3.3.3) |
| `wp_ends` | 0 | Wishlist and deal alarm – Remind me … hours before an offer ends (0 = no) [0–168] (3.3.3) |
| `wp_desktop` | on | Wishlist and deal alarm – Message on this PC (3.3.3) |
| `wp_phone` | on | Wishlist and deal alarm – Message on the phone (3.3.3) |
| `savegame_dir` / `savegame_keep` | data folder / 10 | savegames |
| `asv_on` | off | Back up savegames automatically – Back up after playing (3.3.4) |
| `asv_keep` | 5 | Back up savegames automatically – Automatic backups per game (0 = all) [0–999] (3.3.4) |
| `asv_scope` | `all` | Back up savegames automatically – Which games: `all` = All that I play / `only` = Only those in the list / `except` = All except those in the list (3.3.4) |
| `asv_games` | `[]` | Back up savegames automatically – List of games (AppIDs) (3.3.4) |
| `asv_wait` | 20 | Back up savegames automatically – Seconds to wait after the game has ended [5–600] (3.3.4) |
| `asv_start` | off | Back up savegames automatically – Also back up when a game starts (3.3.4) |
| `asv_every` | 0 | Back up savegames automatically – Also while playing, every … minutes (0 = no) [0–240] (3.3.4) |
| `asv_min` | 0 | Back up savegames automatically – Only after at least … minutes of playing [0–120] (3.3.4) |
| `asv_days` | 0 | Back up savegames automatically – Delete automatic backups after … days (0 = never) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Back up savegames automatically – Leave out games with savegames above … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Back up savegames automatically – Room for all automatic backups together in MB (0 = no limit) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Back up savegames automatically – Messages about automatic backups: `trouble` = Only when something went wrong / `all` = After every backup / `none` = Never (3.3.4) |
| `asv_desktop` | on | Back up savegames automatically – Message on this PC (3.3.4) |
| `asv_phone` | on | Back up savegames automatically – Message on the phone (3.3.4) |
| `lv_on` | off | Steam level – Look at my level regularly (3.3.5) |
| `lv_hours` | 12 | Steam level – Look every (hours) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam level – Goal: `next` = The next level / `ten` = The next full ten (new showcase) / `own` = A level of my own (3.3.5) |
| `lv_own` | 100 | Steam level – My goal: level [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam level – Make badges up to this level [1–5] (3.3.5) |
| `lv_foil` | off | Steam level – Foil badges, too (expensive) (3.3.5) |
| `lv_skip_drops` | on | Steam level – Leave out games that still drop cards for free (3.3.5) |
| `lv_step` | 0 | Steam level – Most for one badge level (0 = no limit) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam level – Most altogether (0 = no limit) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam level – Work out so many sets in one go [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam level – Tell me: `up` = At every new level / `goal` = Only when my own goal is reached / `none` = Never (3.3.5) |
| `lv_desktop` | on | Steam level – Message on this PC (3.3.5) |
| `lv_phone` | on | Steam level – Message on the phone (3.3.5) |
| `sc_on` | off | Steam check – Check Steam regularly (3.3.7) |
| `sc_tell` | `changed` | Steam check – Tell me about: `changed` = Only when Steam has changed something / `all` = Also for an expired login, a wrong key or a fault / `none` = Never (3.3.7) |
| `sc_hours` | 24 | Steam check – Look every (hours) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam check – Report only after so many looks in a row [1–5] (3.3.7) |
| `sc_well` | on | Steam check – Also say when it works again (3.3.7) |
| `sc_pause` | 1 | Steam check – Pause between two questions (seconds) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam check – An answer counts as slow from (seconds, 0 = never) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam check – What to ask Steam: `price` = Prices in the shop / `dlcs` = DLCs of a game (3.4.9) / `details` = Details of one game / `page` = Shop page of a game / `search` = Search for free games / `tags` = Names of the tags / `rare` = How rare achievements are / `sets` = Achievement list with its sets / `news` = News of a game / `players` = How many are playing a game (3.5.2) / `mods` = Versions of Workshop mods (3.5.9) / `servers` = List of Steam's servers / `market` = Prices on the market / `library` = Your games and their hours / `counts` = Your achievements per game / `trophies` = How rare your achievements are (3.4.3) / `level` = Your level and badges / `profile` = Your profile / `wishes` = Your wishlist / `friends` = Your friend list / `owned` = What your account owns / `licences` = Your licences / `history` = Your purchase history / `cloud` = Files in the Steam Cloud (3.5.3) / `badges` = Your badge page with card drops / `inventory` = Your inventory / `wallet` = Currency and fees of your wallet / `listings` = Your offers on the market / `boosters` = Page for making booster packs / `family` = Your Steam family / `devices` = Devices signed in to Steam (3.3.7) |
| `sc_desktop` | on | Steam check – Message on this PC (3.3.7) |
| `sc_phone` | on | Steam check – Message on the phone (3.3.7) |
| `ssg_on` | off | Copy screenshots automatically – Copy new screenshots by itself (3.3.8) |
| `ssg_dir` | `""` | Copy screenshots automatically – Folder for the copies. Empty = “Steam-Screenshots” in your pictures. If you choose a folder that your cloud keeps in step, for example Proton Drive or OneDrive, the pictures end up there by themselves. (3.3.8) |
| `ssg_layout` | `game` | Copy screenshots automatically – How the copies are sorted: `game` = One folder per game / `game_year` = Game, then year / `year_game` = Year, then game / `month` = One folder per month / `flat` = All in one folder (3.3.8) |
| `ssg_scope` | `all` | Copy screenshots automatically – Which games: `all` = All that I play / `only` = Only those in the list / `except` = All except those in the list (3.3.8) |
| `ssg_games` | `[]` | Copy screenshots automatically – List of games (AppIDs) (3.3.8) |
| `ssg_play` | on | Copy screenshots automatically – Look when I stop playing a game (3.3.8) |
| `ssg_wait` | 10 | Copy screenshots automatically – Seconds to wait after the game has ended [5–600] (3.3.8) |
| `ssg_every` | 60 | Copy screenshots automatically – Also look every … minutes (0 = no) [0–1440] (3.3.8) |
| `ssg_start` | on | Copy screenshots automatically – Also look after the program has started (3.3.8) |
| `ssg_past` | on | Copy screenshots automatically – Also copy the older pictures (3.3.8) |
| `ssg_readable` | on | Copy screenshots automatically – Name files after game and date (3.3.8) |
| `ssg_hidden` | off | Copy screenshots automatically – Also copy the pictures of hidden games (3.3.8) |
| `ssg_accounts` | off | Copy screenshots automatically – The pictures of all Steam accounts on this PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copy screenshots automatically – Leave at least … MB free on the drive (0 = do not check) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copy screenshots automatically – Messages about copied screenshots: `trouble` = Only when something went wrong / `all` = Whenever something was copied / `none` = Never (3.3.8) |
| `ssg_desktop` | on | Copy screenshots automatically – Message on this PC (3.3.8) |
| `ssg_phone` | on | Copy screenshots automatically – Message on the phone (3.3.8) |
| `room_on` | off | Make room on full drives – Watch the drives and tell me when one is nearly full (3.4.0) |
| `room_mode` | `gb` | Make room on full drives – A drive counts as nearly full: `gb` = below a number of GB / `percent` = below a share of the drive (3.4.0) |
| `room_gb` | 50 | Make room on full drives – Tell me below … GB free [1–100000] (3.4.0) |
| `room_percent` | 10 | Make room on full drives – Tell me below … percent free [1–90] (3.4.0) |
| `room_goal` | 100 | Make room on full drives – So many GB should be free in the end [1–100000]. The program marks only as many games as are needed for this. On small drives it asks for 90 percent at most. (3.4.0) |
| `room_order` | `mix` | Make room on full drives – Suggest first: `mix` = Large and long not played / `old` = Longest not played / `size` = The largest / `hours` = Those with the fewest own hours (3.4.0) |
| `room_real` | on | Make room on full drives – Take my idling off first. Only runs this program has noted can be taken off. Without this, a game idled yesterday counts as played yesterday. (3.4.0) |
| `room_rest` | 90 | Make room on full drives – Games really played in the last … days stay (0 = never mind) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Make room on full drives – Untried games stay for … days after installing or updating [0–365] (3.4.0) |
| `room_hours` | 0 | Make room on full drives – Games with … own hours or more stay (0 = never mind) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Make room on full drives – Do not suggest games below … MB [0–1000000] (3.4.0) |
| `room_leftovers` | on | Make room on full drives – Count what Steam forgot first. Shader cache, workshop files and downloads of games that are no longer installed. They go to the recycle bin under “Leftovers”, then fewer games have to go. (3.4.0) |
| `room_never` | `[]` | Make room on full drives – Never suggest these games. AppIDs, separated by commas. The list in the window and the phone app have a button for it. (3.4.0) |
| `room_skip` | `""` | Make room on full drives – Leave these drives alone. For example D: or /media/games, several separated by semicolons. (3.4.0) |
| `room_every` | 60 | Make room on full drives – Look every … minutes [5–1440] (3.4.0) |
| `room_again` | 7 | Make room on full drives – Remind me again after … days (0 = only once) [0–365] (3.4.0) |
| `room_desktop` | on | Make room on full drives – Message on this PC (3.4.0) |
| `room_phone` | on | Make room on full drives – Message on the phone (3.4.0) |
| `diary_on` | on | Play diary – Keep the diary (3.4.1) |
| `diary_min` | 3 | Play diary – Shorter sessions do not count (minutes) [0–120] (3.4.1) |
| `diary_gap` | 10 | Play diary – A break up to … minutes is still the same session [0–240]. For a restart or a crash. The break itself is not counted as playing. (3.4.1) |
| `diary_break` | 0 | Play diary – Remind me of a break after … minutes (0 = never) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Play diary – Tell me when I have played … minutes on one day (0 = never) [0–1440] (3.4.1) |
| `diary_report` | `none` | Play diary – Sum up: `none` = Never / `week` = Every week, on Monday / `month` = Every month, on the first (3.4.1) |
| `diary_max` | 24 | Play diary – Longer sessions do not count (hours) [0–168]. Somebody forgot to close the game. 0 = every session counts. (3.4.1) |
| `diary_day` | 0 | Play diary – A day begins at … o'clock [0–12]. With 5, a night of playing until four belongs to the evening before. (3.4.1) |
| `diary_never` | `[]` | Play diary – Not in the diary. AppIDs, separated by commas: programs from Steam that run all day, for example. (3.4.1) |
| `diary_keep` | 0 | Play diary – Forget sessions after … days [0–36500]. 0 = keep them for good. What is forgotten cannot be brought back. (3.4.1) |
| `diary_break_again` | 30 | Play diary – … and again every … minutes (0 = only once) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Play diary – Summary not before … o'clock [0–23] (3.4.1) |
| `diary_desktop` | on | Play diary – Message on this PC (3.4.1) |
| `diary_phone` | on | Play diary – Message on the phone (3.4.1) |
| `trophy_own` | off | Trophy cabinet – Only games without this program's help. Leaves out every game in which the achievements mode ever ran or that it has finished, as far as this program remembers. (3.4.3) |
| `trophy_on` | off | Trophy cabinet – Look for new ones by itself (3.4.3) |
| `trophy_hours` | 24 | Trophy cabinet – Look every … hours [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trophy cabinet – Say so when a rare one has come: `none` = Never / `own` = Only games without this program's help / `all` = All games (3.4.3) |
| `trophy_rare` | 5 | Trophy cabinet – Rare for a message: up to … % of the players [0.1–50] (3.4.3) |
| `trophy_secret` | on | Trophy cabinet – Show the text of hidden achievements (3.4.3) |
| `trophy_zero` | on | Trophy cabinet – Count achievements at 0.0 %. Steam also writes 0.0 % when an achievement is brand new or its numbers are broken. (3.4.3) |
| `trophy_per_game` | 0 | Trophy cabinet – At most … of each game in the list [0–50]. 0 = the 50 rarest of each game. The sums always count all of them. (3.4.3) |
| `trophy_most` | 0 | Trophy cabinet – Leave out games with more than … achievements [0–10000]. 0 = no limit. Some games hand out thousands for nothing. (3.4.3) |
| `trophy_skip` | `[]` | Trophy cabinet – Leave out these games. AppIDs with commas in between. They count neither in the list nor in the sums. (3.4.3) |
| `trophy_days` | 30 | Trophy cabinet – Read the percentages again after … days [1–365]. In between only games with new achievements are asked about. That spares Steam and you a lot of waiting in a big library. (3.4.3) |
| `trophy_batch` | 50 | Trophy cabinet – Games per question to Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trophy cabinet – Pause between two questions, seconds [0.5–30] (3.4.3) |
| `trophy_desktop` | on | Trophy cabinet – Message on this PC (3.4.3) |
| `trophy_phone` | on | Trophy cabinet – Message on the phone (3.4.3) |
| `pile_on` | on | Pile of shame – Keep an eye on the pile. Looks a few times a day and notes once a day how high the pile is, for the chart and the messages. Nothing is asked at Steam for it. (3.4.4) |
| `pile_touch` | 15 | Pile of shame – Really played for less than … minutes = never touched [0–600] (3.4.4) |
| `pile_rest` | 60 | Pile of shame – Left lying after … days without playing [1–3650] (3.4.4) |
| `pile_time` | `main` | Pile of shame – Which playthrough time counts: `main` = Story (recommended) / `extra` = Story with extras / `full` = Everything (100 %). If it is missing, the closest other one is used. Your own times always win. (3.4.4) |
| `pile_done` | 100 | Pile of shame – Finished from … % of the playthrough time [10–500]. Steam does not say whether you saw the credits, so the hours have to do. If a game is wrong, set it by hand in the list. (3.4.4) |
| `pile_full` | on | Pile of shame – All achievements = mastered. Only if you unlocked them yourself. Games in which this program unlocked achievements do not count, and neither do games you never played. (3.4.4) |
| `pile_guess` | 0 | Pile of shame – Games without a known time: assume … hours (0 = leave open) [0–1000]. Used for the time left and for "finished". Such times are marked with ~. (3.4.4) |
| `pile_igdb` | on | Pile of shame – Ask IGDB for missing times. Only with your own free IGDB key, the same one as for the playthrough times in the library. Without it only stored and own times count. (3.4.4) |
| `pile_going` | on | Pile of shame – Games I am playing right now are on the pile too (3.4.4) |
| `pile_free` | off | Pile of shame – Count free games (3.4.4) |
| `pile_family` | off | Pile of shame – Count games borrowed from the Steam family (3.4.4) |
| `pile_never` | `[]` | Pile of shame – Not on the pile. AppIDs, separated by commas: benchmarks and tools, for example. (3.4.4) |
| `pile_order` | `near` | Pile of shame – What to finish next: `near` = Furthest on first / `short` = Least time left first / `old` = Waiting the longest first / `long` = Most time left first (3.4.4) |
| `pile_next_max` | 0 | Pile of shame – Suggest only games with at most … hours left (0 = any) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Pile of shame – I play … hours a week (0 = work it out) [0–168]. Worked out from your play diary, or from the last two weeks at Steam while the diary is young. Idling is not playing. (3.4.4) |
| `pile_pace_days` | 30 | Pile of shame – Work it out from the last … days [7–365] (3.4.4) |
| `pile_cheer` | off | Pile of shame – Tell me when I have finished a game (3.4.4) |
| `pile_report` | `none` | Pile of shame – Sum up: `none` = Never / `week` = Every week, on Monday / `month` = Every month, on the first (3.4.4) |
| `pile_hour` | 9 | Pile of shame – Summary not before … o'clock [0–23] (3.4.4) |
| `pile_desktop` | on | Pile of shame – Message on this PC (3.4.4) |
| `pile_phone` | on | Pile of shame – Message on the phone (3.4.4) |
| `gone_on` | on | No longer for sale – Watch the shop by itself. Only then is the day known on which a game vanishes. It takes one question to Steam for every 200 games, without a key or a login. (3.4.7) |
| `gone_tell` | `none` | No longer for sale – Send a message: `none` = Never / `gone` = When a game vanishes / `both` = When one vanishes or comes back (3.4.7) |
| `gone_order` | `newest` | No longer for sale – Order of the list: `newest` = Vanished last comes first / `name` = By name / `hours` = Most played first (3.4.7) |
| `gone_wishes` | off | No longer for sale – Watch my wishlist, too. What vanishes there you can no longer buy from Steam at all. Such games are marked in the list with a heart. (3.4.7) |
| `gone_elsewhere` | on | No longer for sale – Check whether it is still sold in another country. Asks the shop of the USA about the missing games (in the USA the British one). What is sold there is listed as "not in your country". Your own country is the one set for the wishlist. (3.4.7) |
| `gone_apps` / `gone_tools` | off / off | No longer for sale – Programs too / Tools too (4.0.6) |
| `gone_demos` | off | No longer for sale – Demos and test versions too. They were never for sale by themselves. When the store page is gone, only the name tells what it was, for example "Playtest" or "Demo". (4.0.6) |
| `gone_family` | off | No longer for sale – Count games borrowed from the Steam family (3.4.7) |
| `gone_sure` | 12 | No longer for sale – Look a second time after … hours before it counts [0–72]. Steam's shop has a bad day now and then. 0 = the first look counts. (3.4.7) |
| `gone_hours` | 24 | No longer for sale – Look every … hours [6–336] (3.4.7) |
| `gone_batch` | 200 | No longer for sale – Games per question to Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | No longer for sale – Pause between two questions, seconds [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | No longer for sale – Leave out these games. AppIDs with commas in between. They count neither in the list nor in the sums. (3.4.7) |
| `gone_desktop` | on | No longer for sale – Message on this PC (3.4.7) |
| `gone_phone` | on | No longer for sale – Message on the phone (3.4.7) |
| `addon_on` | on | DLCs of your games – Keep prices up to date by itself. One question to Steam for every 200 games and every 200 DLCs, without a key or a login. (3.4.9) |
| `addon_tell` | `none` | DLCs of your games – Send a message: `none` = Never / `sale` = When a missing DLC is on sale / `new` = When there is a new DLC / `both` = Both (3.4.9) |
| `addon_cut` | 50 | DLCs of your games – From this discount in % [1–100] (3.4.9) |
| `addon_max` | 0 | DLCs of your games – Only up to this price (0 = any) [0–1000]. In the currency of your store. It only counts for messages, the list always shows everything. (3.4.9) |
| `addon_order` | `cut` | DLCs of your games – Order of the list: `cut` = Biggest discount first / `price` = Cheapest first / `name` = By name / `game` = By game / `newest` = Newest release first (3.4.9) |
| `addon_games_order` | `near` | DLCs of your games – Order of the games: `near` = Fewest missing first / `cost` = Cheapest to complete first / `name` = By name / `hours` = Most played first (3.4.9) |
| `addon_music` | on | DLCs of your games – Count soundtracks (3.4.9) |
| `addon_soon` | off | DLCs of your games – Show announced DLCs as well (3.4.9) |
| `addon_off` | off | DLCs of your games – Show DLCs that cannot be bought. They never count as missing, because nobody can complete a game that way. (3.4.9) |
| `addon_family` | off | DLCs of your games – Count games borrowed from the Steam family (3.4.9) |
| `addon_played` | 0 | DLCs of your games – Only games with at least … hours [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLCs of your games – Look every … hours [6–336] (3.4.9) |
| `addon_days` | 7 | DLCs of your games – Look for new DLCs every … days [1–90] (3.4.9) |
| `addon_batch` | 200 | DLCs of your games – Games per question to Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLCs of your games – Pause between two questions, seconds [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLCs of your games – Leave out these games. AppIDs of games or single DLCs, with commas in between. They count neither in the list nor in the sums. (3.4.9) |
| `addon_desktop` | on | DLCs of your games – Message on this PC (3.4.9) |
| `addon_phone` | on | DLCs of your games – Message on the phone (3.4.9) |
| `lo_on` | on | Launch options – Look by itself. Reads the one file on this PC. Nothing is asked at Steam. (3.5.0) |
| `lo_auto` | on | Launch options – Write changes as soon as Steam is closed. Off: they wait until you press “Write now”. Steam is never closed for this. (3.5.0) |
| `lo_notice` | on | Launch options – Note what is changed outside of this program. Without this, nothing can be brought back that Steam has forgotten. (3.5.0) |
| `lo_order` | `name` | Launch options – Order of the list: `name` = By name / `hours` = Most played first / `changed` = Changed last comes first (3.5.0) |
| `lo_minutes` | 60 | Launch options – Look every … minutes [5–1440] (3.5.0) |
| `lo_wait` | 10 | Launch options – Wait … seconds after Steam has closed [0–120] (3.5.0) |
| `lo_hints` | on | Launch options – Say what looks like a slip. An open quotation mark, a word twice, %command% missing. Only hints: what a game understands, it alone knows. (3.5.0) |
| `lo_tools` | off | Launch options – Also what is not in your library. Refunded games and tools often leave their launch options behind. Steam names only their number here. (3.5.0) |
| `lo_keep` | 365 | Launch options – Keep the changes for … days (0 = for ever) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Launch options – Copies of Steam's file [1–50]. One is made before every write. The oldest goes when there are more. (3.5.0) |
| `lo_desktop` | on | Launch options – Message on this PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Launch options – Save as a template (3.5.0) |
| `players_on` | on | Player numbers – Look by itself. Steam answers for one game per question. A big library is therefore asked in handfuls spread over the day, without a key or a login. (3.5.2) |
| `players_hours` | 24 | Player numbers – Look every … hours [3–336] (3.5.2) |
| `players_tell` | `none` | Player numbers – Send a message: `none` = Never / `wake` = When a game wakes up / `fall` = When a game falls asleep / `both` = Both (3.5.2) |
| `players_order` | `most` | Player numbers – Order of the list: `most` = Most players first / `least` = Fewest players first / `change` = Biggest difference first / `name` = By name / `hours` = Most played first (3.5.2) |
| `players_tiny` | 20 | Player numbers – Hardly anybody: fewer than … players [2–1000] (3.5.2) |
| `players_big` | 10000 | Player numbers – Crowded: from … players [100–1000000] (3.5.2) |
| `players_rise` | 200 | Player numbers – Wakes up: at least … % more than usual [20–5000] (3.5.2) |
| `players_fall` | 70 | Player numbers – Falls asleep: at least … % fewer than usual [20–95] (3.5.2) |
| `players_least` | 50 | Player numbers – … and by at least so many players [1–100000]. From one player to four would otherwise be a rush of 300 %. (3.5.2) |
| `players_days` | 14 | Player numbers – Usual is the middle of the last … days [3–60]. The program needs three days of its own before it can say what is usual for a game. (3.5.2) |
| `players_sure` | 3 | Player numbers – Counts only when it is still so after … hours [0–72]. At four in the morning every game is quiet. 0 = the first look counts. (3.5.2) |
| `players_played` | off | Player numbers – Only games I have played (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | off / off / off | Player numbers – Programs too / Tools too / Demos too (4.0.6) |
| `players_family` | on | Player numbers – Count games borrowed from the Steam family (3.5.2) |
| `players_skip` | `[]` | Player numbers – Leave out these games. AppIDs with commas in between. They count neither in the list nor in the sums. (3.5.2) |
| `players_batch` | 200 | Player numbers – Games per look [20–2000]. A look by itself asks about so many games, the next ones follow 15 minutes later. The button asks about all of them. (3.5.2) |
| `players_pause` | 1.5 | Player numbers – Pause between two questions, seconds [0.5–30] (3.5.2) |
| `players_keep` | 60 | Player numbers – Keep the numbers of each day for … days [7–365] (3.5.2) |
| `players_desktop` | on | Player numbers – Message on this PC (3.5.2) |
| `players_phone` | on | Player numbers – Message on the phone (3.5.2) |
| `cl_on` | on | Savegames in the Steam Cloud – Keep the list up to date. Needs the web login of the free packages and one question to Steam each time. (3.5.3) |
| `cl_days` | 3 | Savegames in the Steam Cloud – Look every … days [1–90] (3.5.3) |
| `cl_copy` | off | Savegames in the Steam Cloud – Copy new and changed files by itself. The first time this can take a while: every game costs one question, every file one download. (3.5.3) |
| `cl_dir` | `""` | Savegames in the Steam Cloud – Folder for the copies. Empty = “Steam-Cloud” in your documents. Every game gets a folder of its own. (3.5.3) |
| `cl_scope` | `all` | Savegames in the Steam Cloud – Which games: `all` = All with files in the cloud / `only` = Only those in the list / `except` = All except those in the list / `absent` = Only games not installed on this PC (3.5.3) |
| `cl_games` | `[]` | Savegames in the Steam Cloud – List of games (AppIDs). Numbers with commas, for example 620, 440. The AppID is in the address of the store page. (3.5.3) |
| `cl_hidden` | off | Savegames in the Steam Cloud – Also copy the files of hidden games. Their name would then stand on a folder for everyone to see. (3.5.3) |
| `cl_keep` | 3 | Savegames in the Steam Cloud – Older versions of each file to keep [0–50]. They lie in the folder “_old” of the game. 0 = the new version replaces the old one. (3.5.3) |
| `cl_recheck` | 14 | Savegames in the Steam Cloud – Look into every game again after … days [1–365]. Steam's list only shows the number and the rounded size. A file that changed without growing is found this way. (3.5.3) |
| `cl_file_mb` | 500 | Savegames in the Steam Cloud – Leave out files larger than … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Savegames in the Steam Cloud – Leave at least … MB free on the drive (0 = do not check) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Savegames in the Steam Cloud – Pause between two questions, seconds [0.5–30] (3.5.3) |
| `cl_order` | `size` | Savegames in the Steam Cloud – Order of the list: `size` = Largest first / `name` = By name / `files` = Most files first / `copied` = Copied last first (3.5.3) |
| `cl_tell` | `trouble` | Savegames in the Steam Cloud – Messages about copied files: `trouble` = Only when something went wrong / `all` = Whenever something was copied / `none` = Never (3.5.3) |
| `cl_desktop` | on | Savegames in the Steam Cloud – Message on this PC (3.5.3) |
| `cl_phone` | on | Savegames in the Steam Cloud – Message on the phone (3.5.3) |
| `jot_tell` | `none` | Game notes – Remind me: `none` = Never / `start` = When a game starts / `stop` = When a game ends / `both` = Both. At the start of a game its note appears, at the end you are asked where you stopped. Games this program idles do not count. (3.5.5) |
| `jot_scale` | `stars` | Game notes – Ratings as: `stars` = Five stars, with halves / `ten` = 1 to 10 / `hundred` = 1 to 100 (3.5.5) |
| `jot_order` | `changed` | Game notes – Order of the list: `changed` = Changed last first / `name` = By name / `rating` = Best rating first / `hours` = Most played first (3.5.5) |
| `jot_pinned` | off | Game notes – Remind only about pinned games (3.5.5) |
| `jot_known` | off | Game notes – At the end ask only when the game already has a note (3.5.5) |
| `jot_after` | 10 | Game notes – Ask only after so many minutes of play [0–600] (3.5.5) |
| `jot_again` | 60 | Game notes – Show the same note again after … minutes at the earliest [0–1440] (3.5.5) |
| `jot_show` | 300 | Game notes – Characters of the note in a message [20–1000] (3.5.5) |
| `jot_never` | `[]` | Game notes – Never remind about these games (AppIDs with commas in between) (3.5.5) |
| `jot_desktop` | on | Game notes – Message on this PC (3.5.5) |
| `jot_phone` | off | Game notes – Message on the phone. The message names the game and says that there is a note. What you wrote is not in it. (3.5.5) |
| `shops_on` | off | Games from other stores – Read the lists by itself. Only needed for messages. Without it, the files are read when you open the page. (3.5.6) |
| `shops_hours` | 24 | Games from other stores – Look every … hours [1–336] (3.5.6) |
| `shops_tell` | `none` | Games from other stores – Send a message: `none` = Never / `double` = When I own a game twice / `wish` = When I already own a wish elsewhere / `both` = Both (3.5.6) |
| `shops_order` | `name` | Games from other stores – Order of the list: `name` = By name / `shop` = By store / `hours` = Most played first (3.5.6) |
| `shops_epic` | on | Games from other stores – Epic Games Launcher. Knows your installed games, and usually the rest of your Epic library as well. (3.5.6) |
| `shops_galaxy` | on | Games from other stores – GOG Galaxy (3.5.6) |
| `shops_linked` | on | Games from other stores – Also what is linked to GOG Galaxy. If you have linked Epic, Xbox, Ubisoft or others in Galaxy, their games are listed too. Steam is left out. (3.5.6) |
| `shops_heroic` | on | Games from other stores – Heroic Games Launcher. Knows Epic, GOG and Amazon, also on Linux and Mac. (3.5.6) |
| `shops_amazon` | on | Games from other stores – Amazon Games (3.5.6) |
| `shops_loose` | on | Games from other stores – Ignore the edition when comparing. "Ultimate Edition" or "GOTY" behind a name does not count. Such matches are marked with "probably". Remasters stay games of their own. (3.5.6) |
| `shops_family` | off | Games from other stores – Count games borrowed from the Steam family (3.5.6) |
| `shops_wishes` | on | Games from other stores – Compare with my Steam wishlist. Uses the wishlist as this program read it last, so Steam is not asked for this. (3.5.6) |
| `shops_apart` | `[]` | Games from other stores – Never compare these games. Names with commas in between, for games that only happen to share a name. A right click in the list does the same. (3.5.6) |
| `shops_desktop` | on | Games from other stores – Message on this PC (3.5.6) |
| `shops_phone` | on | Games from other stores – Message on the phone (3.5.6) |
| `comp_on` | on | Programs for your games – Start and close the programs by themselves. Off: nothing starts any more. What is open right now is still closed after the game. (3.5.8) |
| `comp_linger` | 15 | Programs for your games – Wait after the game (seconds) [0–600]. A game that crashes or starts again within this time does not close the programs. (3.5.8) |
| `comp_grace` | 10 | Programs for your games – Time to close (seconds) [1–120]. After that it counts as not closed. By force only where you chose it for the program. (3.5.8) |
| `comp_keep` | 100 | Programs for your games – Entries in the history (0 = none) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programs for your games – Send a message: `none` = Never / `trouble` = Only when something goes wrong / `all` = Every start and every end (3.5.8) |
| `comp_never` | `[]` | Programs for your games – Games that never start a program (AppIDs with commas in between) (3.5.8) |
| `comp_desktop` | on | Programs for your games – Message on this PC (3.5.8) |
| `comp_phone` | off | Programs for your games – Message on the phone (3.5.8) |
| `mods_on` | on | Workshop mods – Watch my mods. One question to Steam per 100 mods, without a key and without a login. (3.5.9) |
| `mods_hours` | 12 | Workshop mods – Look every … hours [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop mods – Counts as recently updated for … days [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop mods – Report a vanished mod only after … hours [0–72]. By then a second look has to say the same. Some authors only hide a mod for a moment while they are working on it. (3.5.9) |
| `mods_skip` | `[]` | Workshop mods – Leave out the mods of these games. Numbers with commas, for example 620, 440. The AppID is in the address of the store page. (3.5.9) |
| `mods_copy` | off | Workshop mods – Copy new and changed mods by itself. Needs as much room again as the mods themselves. The list shows how much that is. (3.5.9) |
| `mods_dir` | `` | Workshop mods – Folder for the copies. Empty = “Steam-Workshop” in your documents. In it a folder for every game, and in that one for every mod. (3.5.9) |
| `mods_scope` | `all` | Workshop mods – Copy the mods of which games: `all` = All games with mods / `only` = Only those in the list / `except` = All except those in the list (3.5.9) |
| `mods_games` | `[]` | Workshop mods – List of games (AppIDs). Numbers with commas, for example 620, 440. The AppID is in the address of the store page. (3.5.9) |
| `mods_gone_only` | off | Workshop mods – Only copy mods that have vanished. Saves a lot of room, but Steam can be faster and delete the files before the program notices. (3.5.9) |
| `mods_hidden` | off | Workshop mods – Also copy the mods of hidden games. Their name would then stand on a folder for everyone to see. (3.5.9) |
| `mods_keep` | 1 | Workshop mods – Older versions of each mod to keep [0–20]. They lie in the folder “_old” of the game: the way back when an update breaks your savegame. 0 = the new version replaces the old one. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop mods – Leave out mods larger than … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop mods – Leave at least … MB free on the drive (0 = do not check) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop mods – Order of the list: `state` = What needs attention first / `changed` = Last changed first / `name` = By name / `game` = By game / `size` = Largest first (3.5.9) |
| `mods_tell` | `none` | Workshop mods – Messages about mods: `none` = Never / `gone` = Only when one has vanished / `update` = Only about updates / `both` = About both (3.5.9) |
| `mods_desktop` | on | Workshop mods – Message on this PC (3.5.9) |
| `mods_phone` | on | Workshop mods – Message on the phone (3.5.9) |
| `dl_on` | on | Steam downloads – Keep an eye on Steam's downloads. Reads what Steam writes on this PC anyway, and keeps a list of what was finished. Nothing is asked at Steam online for it. (3.4.6) |
| `dl_yield` | off | Steam downloads – Idling makes way for downloads. Only when Steam holds a download back because something is idled. Playtime, achievements and trading cards pause until everything is loaded, then go on by themselves. If you allow downloads while playing in Steam, this is not needed. (3.4.6) |
| `dl_power` | `wait` | Steam downloads – Downloads and PC sleep: `off` = Have nothing to do with each other / `wait` = The PC stays awake until everything is loaded (recommended) / `alone` = … and downloads alone can switch it off afterwards. What happens at the end is up to you under “PC sleep”; as long as nothing is chosen there, the PC only stays awake. Downloads that you paused or that Steam has planned for later do not count. (3.4.6) |
| `dl_tell` | `none` | Steam downloads – Tell me when something is finished: `none` = Never / `each` = Every game / `all` = Once, when everything is there (3.4.6) |
| `dl_held` | off | Steam downloads – Tell me when Steam holds a download back (3.4.6) |
| `dl_unit` | `bytes` | Steam downloads – Show the speed in: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam downloads – Act when held back for … minutes [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam downloads – Make way for at most … minutes [5–1440]. After that idling goes on, and it makes way again only for another download. If nothing loads although it made way, it goes on after 15 minutes. (3.4.6) |
| `dl_yield_from` | 0 | Steam downloads – Make way only from … o'clock [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam downloads – … until … o'clock [0–23]. The same hour twice means all day. (3.4.6) |
| `dl_every` | 15 | Steam downloads – While something is open: look every … seconds [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam downloads – Otherwise: look every … seconds [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam downloads – Tell me only from … MB [0–1000000] (3.4.6) |
| `dl_tools` | off | Steam downloads – Count Steam's own tools (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Steam downloads – Ignore these games. AppIDs, separated by commas. Neither shown nor reported, and idling does not make way for them. (3.4.6) |
| `dl_keep` | 365 | Steam downloads – Keep the list for … days (0 = for ever) [0–3650] (3.4.6) |
| `dl_desktop` | on | Steam downloads – Message on this PC (3.4.6) |
| `dl_phone` | on | Steam downloads – Message on the phone (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | savegames (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Also look for their saves (recommended) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Games you added to Steam yourself (2.5.5) |
| `savegame_nonsteam_hidden` | true | Also those hidden in Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | List them even if no save place is known (2.5.5) |
| `savegame_nonsteam_match` | folder | Find in the database (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Also check places meant only for the Steam version (2.5.5) |
| `savegame_nonsteam_folders` | [] | Folders with other games (separated by ;) (2.5.5) |
| `savegame_own_games` | [] | Own games (2.5.5) |
| `savegame_registry_machine` | true | Also keys for all users of the PC (restoring them needs administrator rights) (2.5.5) |
| `savegame_registry_mode` | merge | When restoring (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Safety brake – at most KB per game (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | savegame editor (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Savegames (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Savegames in plain words, cheat menu and mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | tidy collections |
| `collections_auto_rules` | [] | own auto rules for collections (1.5.3) |
| `collections_min_size` | 2 | smallest collection of the built-in rules (1.5.3) |
| `store_search_facts_limit` | 200 | games asked for per click on “Load playthrough times and ProtonDB” in the store search (1.9.0) |
| `proton_cache_days` | 30 | days until ProtonDB is asked again for a game (1.9.0) |
| `proton_pause_ms` | 300 | pause between two questions to ProtonDB in milliseconds (1.9.0) |
| `bundles_auto` | on | Update automatically when the list is too old (2.1.1) |
| `bundles_cache_hours` | 24 | Too old after (hours) (2.1.1) |
| `bundles_full_days` | 14 | Look through all numbers again after (days) (2.1.1) |
| `bundles_pause_ms` | 500 | Pause between questions (ms) (2.1.1) |
| `bundles_limit` | 5000 | Rows shown at most (0 = all, recommended 5000) (2.1.1) |
| `bundles_double` | store | Double-click (2.1.1) |
| `cart_max_items` | 50 | At most per click (2.1.1) |
| `cart_batch` | 10 | Sent together (2.1.1) |
| `cart_pause_ms` | 1000 | Pause between two parcels (ms) (2.1.1) |
| `cart_confirm` | on | Show the list with today's prices first (2.1.1) |
| `cart_warn_total` | 50 | Ask once more above (€, 0 = never) (2.1.1) |
| `cart_unmark` | on | Remove the marks afterwards (2.1.1) |
| `cart_open` | browser | Afterwards (2.1.1) |
| `pkgs_on` | off | Cache the whole package catalog (2.1.9) |
| `pkgs_scope` | hidden | How much (2.1.9) |
| `pkgs_stream` | on | Refresh changed packages from Steam's list of changes (2.1.9) |
| `pkgs_minutes` | 5 | Look at the list of changes every (minutes) (2.1.9) |
| `pkgs_full_days` | 30 | Go through everything again after (days) (2.1.9) |
| `pkgs_recent` | 100000 | Newest package numbers in the short run (2.1.9) |
| `pkgs_pause_ms` | 500 | Pause between questions (ms) (2.1.9) |
| `pkgs_single` | off | Show packages with a single game in the pack search, too (2.1.9) |
| `mkt_on` | off | Keep the whole Steam market in the cache (2.3.8) |
| `mkt_scope` | all | What to load (2.3.8) |
| `mkt_auto` | on | Update automatically (2.3.8) |
| `mkt_days` | 7 | Update every (days) (2.3.8) |
| `mkt_pause` | 5 | Pause between two questions (seconds) (2.3.8) |
| `mkt_rest_minutes` | 5 | Break after "too many requests" (minutes, doubles each time) (2.3.8) |
| `mkt_only` | "" | Only these games (AppIDs) (2.3.8) |
| `mkt_skip` | "" | Leave out these games (AppIDs) (2.3.8) |
| `mkt_points` | 60 | Earlier prices to keep per item (2.3.8) |
| `mkt_results` | 1000 | Most hits a search shows (2.3.8) |
| `mkt_convert` | on | Convert prices into my currency (2.3.8) |
| `mh_on` | off | Load the price history of every item (2.4.4) |
| `mh_scope` | all | What to load (2.4.4) |
| `mh_own_first` | on | My own items before everything else (2.4.4) |
| `mh_order` | offers | What comes first (2.4.4) |
| `mh_days` | 0 | Ask Steam for a history again (2.4.4) |
| `mh_keep_days` | 0 | How much history to keep (2.4.4) |
| `mh_min_offers` | 0 | Only items with at least this many offers (2.4.4) |
| `mh_min_price` | 0.0 | Only items from this price (US dollars) (2.4.4) |
| `mh_only` | "" | Only these games (AppIDs) (2.4.4) |
| `mh_skip` | "" | Leave out these games (AppIDs) (2.4.4) |
| `mh_pause` | 8 | Pause between two questions (seconds) (2.4.4) |
| `mh_adapt` | on | Go slower by itself after "too many requests" (2.4.4) |
| `mh_rest_minutes` | 5 | Break after "too many requests" (minutes, doubles each time) (2.4.4) |
| `mh_cap_gb` | 10 | This file may grow to at most (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Always leave this much free on the drive (GB) (2.4.4) |
| `swap_need` | missing | Swap cards – You get (2.6.5) |
| `swap_fair` | missing | Swap cards – The other person gets (2.6.5) |
| `swap_keep` | 1 | Swap cards – How many of each card you keep (2.6.5) |
| `swap_max` | 20 | Swap cards – At most this many swaps per offer (0 = all) (2.6.5) |
| `swap_foil` | on | Swap cards – Swap foil cards too (foil only for foil) (2.6.5) |
| `swap_skip_full` | on | Swap cards – Leave out badges that are already at the highest level (2.6.5) |
| `swap_keep_theirs` | 1 | Swap cards – How many of each card the other person keeps (2.6.5) |
| `swap_max_loss` | 0.0 | Swap cards – Your card may be worth at most this much more (0 = any amount) (2.6.5) |
| `swap_skip_games` | – | Swap cards – Skip these games (AppIDs) (2.6.5) |
| `swap_remember_days` | 3 | Swap cards – Set the cards of an opened offer aside for so many days (0 = no) (2.6.5) |
| `swap_most` | 50 | Swap cards – At most this many people per search (0 = all) (2.6.5) |
| `swap_pause` | 8 | Swap cards – Pause between two questions (seconds) (2.6.5) |
| `swap_login` | off | Swap cards – Read with your own login (also shows inventories open to friends only) (2.6.5) |
| `swap_fill` | on | Swap cards – Name the cards in the link to the trade page (2.6.5) |
| `swap_only` | off | Swap cards – Only list people with matching swaps (2.6.5) |
| `swap_hours` | 12 | Swap cards – Cards of friends count as current for so many hours (2.6.5) |
| `swap_people` | [] | Swap cards – Add person (2.6.5) |
| `swap_hidden` | [] | Swap cards – Never ask this person (2.6.5) |
| `buy_goal` | `set` | Buy missing cards – Goal: `set` = finish each set once / `level` = up to the chosen badge level (4.0.1) |
| `buy_level` | 5 | Buy missing cards – Collect cards up to this badge level [1–5] (3.2.7) |
| `buy_foil` | off | Buy missing cards – Foil badges, too (expensive) (3.2.7) |
| `buy_min_have` | 1 | Buy missing cards – Only sets with at least this many different cards (0 = also sets never started) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Buy missing cards – Only sets that are complete to at least this percentage [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Buy missing cards – Only games with at least this many hours [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Buy missing cards – This many sets in one go (0 = all) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Buy missing cards – Which sets come first: `fewest` = fewest missing cards / `cheap` = cheapest / `played` = most played first / `name` = by name (3.2.7) |
| `buy_max_card` | 0 | Buy missing cards – Leave out sets with a card dearer than this (0 = no limit) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Buy missing cards – Leave out sets that cost more than this in total (0 = no limit) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Buy missing cards – Do not go above this amount in one go (0 = no limit) [0–100000] (3.2.7) |
| `buy_skip_drops` | off | Buy missing cards – Leave out games that still drop cards for free (3.2.7) |
| `buy_skip_games` | – | Buy missing cards – Skip these games (AppIDs) (3.2.7) |
| `buy_again_days` | 1 | Buy missing cards – Do not suggest a set again for this many days after opening it at Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Buy missing cards – Different cards on one Steam page [1–100] (3.2.7) |
| `buy_open` | on | Buy missing cards – Read what is too old when the page opens (3.2.7) |
| `buy_pause` | 3 | Buy missing cards – Pause between two questions (seconds) [1–60] (3.2.7) |
| `buy_hours` | 6 | Buy missing cards – Cards and prices count as current for this many hours [1–720] (3.2.7) |
| `buy_all` | on | Buy missing cards – Read the prices of all matching sets in the background, bit by bit (3.9.8) |
| `buy_all_pause` | 8 | Buy missing cards – Pause between two questions in the background (seconds) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Buy missing cards – Read prices in the background again after this many days [1–90] (3.9.8) |
| `fc_by` | `total` | Compare with friends – The places count: `total` = all hours / `recent` = the last two weeks (3.1.2) |
| `fc_view` | `friends` | Compare with friends – Show first: `friends` = Friends / `together` = One friend / `games` = Game by game (3.1.2) |
| `fc_open` | on | Compare with friends – Read what is too old when the page opens (3.1.2) |
| `fc_free` | on | Compare with friends – Count free games that were played (3.1.2) |
| `fc_private` | on | Compare with friends – Also list friends without visible hours (3.1.2) |
| `fc_played` | off | Compare with friends – Only games both have played (3.1.2) |
| `fc_min_hours` | 0 | Compare with friends – Games: only from so many hours (0 = all) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Compare with friends – Skip these games (AppIDs) (3.1.2) |
| `fc_most` | 0 | Compare with friends – At most this many friends in one go (0 = all) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Compare with friends – Pause between two questions (seconds) [0–60] (3.1.2) |
| `fc_hours` | 24 | Compare with friends – Hours of friends count as current for so many hours [1–720] (3.1.2) |
| `fc_hidden` | [] | Compare with friends – Never ask this person (3.1.2) |
| `ng_kind` | `any` | Game night – What it can do: `any` = All multiplayer games / `online` = Online / `coop` = Together (co-op) / `versus` = Against each other / `couch` = On one sofa / `lan` = In a local network (3.6.7) |
| `ng_show` | `any` | Game night – Who has it: `any` = Everything that works / `all` = Everyone has it / `share` = One copy is enough / `buy` = Someone lacks it (3.6.7) |
| `ng_sort` | `played` | Game night – Order: `played` = Most hours together / `fresh` = Hardly played first / `liked` = Best reviews first / `name` = By name / `price` = Cheapest first (3.6.7) |
| `ng_played` | `any` | Game night – Played so far: `any` = New and known / `new` = New for everyone / `known` = Everyone knows it (3.6.7) |
| `ng_missing` | 1 | Game night – Suggest buying when at most so many people lack the game (0 = never) [0–10] (3.6.7) |
| `ng_price` | 0 | Game night – Suggest buying up to this price per person (0 = any price) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Game night – Reviews: at least so many percent positive (0 = any) [0–100] (3.6.7) |
| `ng_share` | on | Game night – Count games with Remote Play Together, where one copy is enough (3.6.7) |
| `ng_free` | on | Game night – Show free games that somebody still has to add (3.6.7) |
| `ng_most` | 2000 | Game night – Ask the store about at most so many games [100–20000] (3.6.7) |
| `ng_open` | on | Game night – Read what is missing as soon as the group changes (3.6.7) |
| `ng_names` | on | Game night – Say in the copied text who lacks a game (3.6.7) |
| `ng_skip` | – | Game night – Skip these games (AppIDs) (3.6.7) |
| `ng_hours` | 24 | Game night – What the store said counts for so many hours [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Compare achievements – The places count: `unlocked` = unlocked achievements / `perfect` = games at 100 % / `average` = average completion (3.2.6) |
| `fa_view` | `friends` | Compare achievements – Show first: `friends` = Friends / `together` = One friend / `games` = Game by game (3.2.6) |
| `fa_show` | `all` | Compare achievements – Show from one friend: `all` = all games / `theirs` = your friend has more / `mine` = you have more (3.2.6) |
| `fa_open` | on | Compare achievements – Read what is too old when the page opens (3.2.6) |
| `fa_secret` | off | Compare achievements – Show the text of hidden achievements (3.2.6) |
| `fa_started` | off | Compare achievements – Only games both have started (3.2.6) |
| `fa_min_total` | 0 | Compare achievements – Games: only from so many achievements (0 = all) [0–5000] (3.2.6) |
| `fa_unplayed` | off | Compare achievements – Also ask about games without playtime (more questions to Steam) (3.2.6) |
| `fa_most` | 0 | Compare achievements – At most this many friends in one go (0 = all) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Compare achievements – Pause between two questions (seconds) [0–60] (3.2.6) |
| `fa_single` | 50 | Compare achievements – If Steam only answers game by game: ask about at most so many games per friend (0 = none) [0–500] (3.2.6) |
| `fa_hours` | 72 | Compare achievements – Achievements of friends count as current for so many hours [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Self-destruct mode – Safety timer (seconds, at least 120) (2.6.6) |
| `boom_what` | `idle` | Self-destruct mode – Kind of self-destruct. "For real" means: Steam starts the game as if you had clicked Play. Programs, tools and games that still need an update stay out, and so does everything the protections keep out. Games that run through another launcher you may have to close yourself. `idle` = The whole library idles / `real` = All installed games for real / `both` = Both: installed ones for real, the rest idles (3.0.2) |
| `boom_phone` | off | Self-destruct mode – Phones may start this mode. Off (recommended): no phone can start it, not even an admin phone. Stopping always works. This switch can only be changed here on the PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Self-destruct mode – Real games: pause between two (seconds) (3.0.2) |
| `boom_real_max` | 0 | Self-destruct mode – Real games: at most (0 = all) (3.0.2) |
| `boom_real_grace` | 10 | Self-destruct mode – Real games: time to close by themselves (seconds) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Self-destruct mode – What starts (2.6.6) |
| `boom_excluded` | off | Self-destruct mode – Also start excluded games (2.6.6) |
| `boom_wave` | 10 | Self-destruct mode – Games per wave (2.6.6) |
| `boom_wave_pause` | 1.0 | Self-destruct mode – Pause between two waves (seconds) (2.6.6) |
| `boom_minutes` | 0 | Self-destruct mode – End after (minutes, 0 = until I stop it) (2.6.6) |
| `boom_min_free_mb` | 0 | Self-destruct mode – Emergency brake: end below (MB of free memory, 0 = off) (2.6.6) |
| `boom_low_priority` | on | Self-destruct mode – Leave the processor to Windows and the log first (2.6.6) |
| `boom_resume` | on | Self-destruct mode – Afterwards carry on with what ran before (2.6.6) |
| `boom_backup` | on | Self-destruct mode – Back up settings and databases before the start (2.6.6) |
| `boom_beat_seconds` | 1.0 | Self-destruct mode – Crash log: note the state every (seconds) (2.6.6) |
| `boom_keep_logs` | 10 | Self-destruct mode – Crash logs to keep (2.6.6) |
| `mw_on` | on | Price alarm – Check the prices of the watch list (recommended) (2.6.1) |
| `mw_minutes` | 30 | Price alarm – Check every … minutes (2.6.1) |
| `mw_desktop` | on | Price alarm – Message on this PC (2.6.1) |
| `mw_phone` | on | Price alarm – Message on the phone (2.6.1) |
| `mw_quiet` | off | Price alarm – Quiet hours: no alarm during this time (2.6.1) |
| `mw_quiet_from` | 22 | Price alarm – Quiet from (hour) (2.6.1) |
| `mw_quiet_to` | 8 | Price alarm – Quiet until (hour) (2.6.1) |
| `mw_quiet_do` | later | Price alarm – Alarms from the quiet hours (2.6.1) |
| `mw_new_drop` | 10 | Price alarm – Tell me when it falls by … % (0 = no) (2.6.1) |
| `mw_new_rise` | 0 | Price alarm – Tell me when it rises by … % (0 = no) (2.6.1) |
| `mw_new_days` | 7 | Price alarm – The change counts within (2.6.1) |
| `mw_new_once` | off | Price alarm – Ring only once, then switch off (2.6.1) |
| `mw_source` | lowest | Price alarm – Which price counts (2.6.1) |
| `mw_confirm` | 1 | Price alarm – Only ring after this many checks in a row (2.6.1) |
| `mw_rearm` | 3 | Price alarm – Ready to ring again once the price has gone back by … % (2.6.1) |
| `mw_more` | 10 | Price alarm – Ring again if the price moves another … % (0 = no) (2.6.1) |
| `mw_repeat_hours` | 0 | Price alarm – Remind me every … hours while it lasts (0 = no) (2.6.1) |
| `mw_min_sold` | 0 | Price alarm – Only ring if at least this many were sold in 24 hours (2.6.1) |
| `mw_pause` | 8 | Price alarm – Pause between two questions (seconds) (2.6.1) |
| `mw_adapt` | on | Price alarm – Go slower by itself after "too many requests" (2.6.1) |
| `mw_rest_minutes` | 5 | Price alarm – Break after "too many requests" (minutes, doubles each time) (2.6.1) |
| `mw_log_most` | 200 | Price alarm – How many past alarms to keep (2.6.1) |
| `cleanup_steam_leftovers` | on | Steam leftovers |

## Phone remote
| Key | Default | Meaning |
|---|---|---|
| `remote_enabled` | off | on/off |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Address in the QR code; empty = the first one (home network) |
| `remote_tls` | on | encryption |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | certificate renewal |
| `remote_relay` (2.1.6) | off | At home and on the road |
| `remote_relay_url` | – | Address of the mailbox |
| `remote_relay_access` / `remote_relay_key` | – | The two keys of the mailbox, stored encrypted |
| `remote_relay_actions` | on | Control on the road too (off: only look) |
| `remote_relay_login` | on | Steam sign-in on the road too |
| `remote_relay_log` | on | Show the log on the road too |
| `remote_phones` (2.5.7) | – | The paired phones with their keys and rights, stored encrypted |
| `remote_new_role` | `control` | Rights of newly paired phones (`read`, `control`) |
| `remote_relay_admin` | on | Admin phones may manage phones on the road too |
| `remote_control_login` | on | Phones with “Control” may sign in to Steam too |
| `remote_control_settings` (2.9.8) | on | Phones with “Control” may change the program's settings. Pages about access, sign-ins and other services always need an admin phone. |
| `remote_sync_phones` (3.1.5) | on | Paired phones that may change settings share the settings of this PC |
| `remote_friends` (3.2.1) | `all` | Phones may see the comparison with friends: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Names and hours of your friends then go from this PC to the phone, always over the encrypted line. The phone stores none of it. |
| `remote_friend_achievements` (3.2.6) | `same` | Phones may see the comparison of achievements: `same` = Same as for the hours / `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Names of your friends and their achievements then go from this PC to the phone, always over the encrypted line. Steam shows both to everybody anyway, and the phone stores none of it. |
| `remote_night` (3.6.7) | `same` | Phones may see the game night: `same` = Same as for the hours / `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The names of your friends and which games they have then go from this PC to the phone, always over the encrypted line. Steam shows both to everybody anyway, and the phone stores none of it. |
| `remote_paid` (3.3.0) | `admin` | Which phones may see the paid prices: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. What you bought and what it cost then goes from this PC to those phones, only over the encrypted line. No payment data is read or sent. |
| `remote_wishes` (3.3.3) | `all` | Which phones may see the wishlist: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The list, its prices and your wishes then go from this PC to those phones, only over the encrypted line. Changing a wish needs a phone that may control. |
| `remote_saves` (3.3.4) | `all` | Which phones may see the savegame backups: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Only the names of the games and the date and size of the backups go to those phones, never a file. A phone that may control can also start a backup. |
| `remote_level` (3.3.5) | `all` | Which phones may see the Steam level: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Your level, your XP and the badges of the cheapest way go to those phones. A phone that may control can also have the PC ask Steam again. |
| `remote_steam_check` (3.3.7) | `all` | Phones may see the Steam check: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The page only shows which answers are as expected, never what stands in them. |
| `remote_shots` (3.3.8) | `all` | Which phones may see how many screenshots there are: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Only the names of the games, numbers, dates and sizes go to those phones. A phone that may control can also have new pictures copied. |
| `remote_shot_pics` (3.3.8) | `off` | Which phones may see small pictures of the screenshots: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Off until you turn it on, because screenshots can show chats or names. Only Steam's small preview is sent, about 200 pixels wide, over the encrypted line, and only when you open a game in the app. The phone does not store it. |
| `remote_room` (3.4.0) | `all` | Who sees the drives and the installed games: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the short name of each drive, its free space, and the name, size, own hours, last play and age of the savegame backup of each game. No folders. Nothing can be uninstalled from the phone. |
| `remote_diary` (3.4.1) | `all` | Who sees the play diary: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets when you played which game and for how long, and the real hours of your library. Nothing can be changed or deleted from the phone. |
| `remote_trophies` (3.4.3) | `all` | Trophy cabinet on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names of your rarest achievements with their games, the points and the sums. Hidden games stay out. |
| `remote_pile` (3.4.4) | `all` | Who sees the pile of shame: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names of your games with their state, your own hours, the playthrough time and when you last really played. It can also set the state of a game. |
| `remote_gone` (3.4.7) | `all` | Games no longer for sale on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names of these games, since when they are gone and your hours in them, on request also those of your wishlist. Hidden games stay out. |
| `remote_addons` (3.4.9) | `all` | DLCs of your games on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names and prices of the missing DLCs, and how many DLCs you have of each game. Hidden games stay out. |
| `remote_launch` (3.5.0) | `control` | Launch options on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Only to read: launch options can start any program, so they are changed on the PC alone. Passwords and keys in them are blacked out, hidden games stay out. |
| `remote_players` (3.5.2) | `all` | Player numbers on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names of your games, how many people are playing them and your own hours. Hidden games stay out. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Phones see the games with the number and size of their files, never file names or contents. The copies always go to the PC. Hidden games stay out. |
| `remote_jotter` (3.5.5) | `control` | Game notes on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets everything you wrote, your ratings, the states and your hours, always encrypted. It keeps none of it. Phones that may control can also write. Hidden games stay out. |
| `remote_shops` (3.5.6) | `all` | Games from other stores on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names, the stores, whether a game is installed, your hours and the match with Steam. It never gets a folder. Hidden games stay out. |
| `remote_companions` (3.5.8) | `control` | Programs for games on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone sees the names of the programs, whether they are open and what happened last, never a file or folder. Phones that may control can switch a program on or off. They can neither add nor start one. |
| `remote_mods` (3.5.9) | `all` | Workshop mods on phones: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. Phones see the mods with their state and size, never a folder of this PC. Copies always end up on the PC. Hidden games stay hidden. |
| `remote_downloads` (3.4.6) | `all` | Who sees Steam's downloads: `all` = All paired phones / `control` = Only phones with “Control” or “Admin” / `admin` = Only admin phones / `off` = No phone, only this PC. The phone gets the names and sizes of what Steam loads and has loaded, the speed, and whether idling makes way. No folders. A phone that may control can let idling make way or go on. |
| `remote_read_log` | on | Phones with “Look only” may see the log |
| `remote_phone_note` | on | Message on this PC when a phone is paired |
| `remote_away_days` | 0 | Sign off phones not seen for this many days (0 = never) |
| `remote_patch_show` (2.9.4) | on | Show the date of the security update for Android phones |
| `remote_patch_days` | 90 | Mark security updates older than this many days (0 = never) |
| `remote_relay_pair` (2.7.2) | on | Pair new phones through the mailbox |
| `remote_invite_minutes` | 10 | Pairing from anywhere: minutes until the QR code expires |
| `remote_invite_phones` | 1 | Pairing from anywhere: phones one QR code lets in |
| `chat_on` (2.5.8) | on | Messenger between this PC and the phones |
| `chat_between` | on | Phones may write to each other |
| `chat_read_only` | on | Phones that may only look may write |
| `chat_road` | on | Also on the road, over your Cloudflare mailbox |
| `chat_receipts` | on | Tell the others what I have read |
| `chat_sound` | on | Sound for new messages |
| `chat_secret` | off | Cover new messages (top secret) |
| `chat_enter` | on | Enter sends, Shift + Enter makes a new line |
| `chat_note` | `name` | Notification for new messages (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | New messages destroy themselves after reading (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Delete messages on this device after (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Undelivered messages wait for (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | New letter key after (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Same settings on all devices: Shared from the messenger (`note` = Notification for new messages, `receipts` = Tell the others what I have read, `secret` = Cover new messages (top secret), `burn` = New messages destroy themselves after reading, `keep` = Delete messages on this device after, `keys` = New letter key after, `groups` = Change groups from every device) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Same settings on all devices: Shared from the other settings (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Keep a history of the pings |
| `ping_keep_days` | 365 | Keep pings for (days). 0 = for good. The newest 4,000 measurements are kept at most. |
| `nb_way` (2.9.6) | `calm` | When should the message come? `calm` = Combined, as soon as nothing new comes in (recommended), `every` = Combined, at a fixed interval, `daily` = Combined, once a day, `each` = At once, every single one (many messages) |
| `nb_kinds` | `free, game` | What is combined: `free` = New free packages added, `game` = A game reached its goal, `other` = Everything else (Steam events, prices, internet outage …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nothing new for (minutes) / But wait no longer than (minutes) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Interval (minutes) / At this hour (0–23) |
| `nb_names` | 5 | Name so many packages or games (0 = only the number) |
| `nb_ver_way` (4.0.2) | `pace` | New versions of this program: `pace` = The first one at once, the next ones together (recommended), `daily` = Combined, once a day, `each` = At once, every single one (many messages) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Next message at the earliest after (hours) / At this hour (0–23) |
| `push_enabled` (1.8.8) | off | Send messages to the phone |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | What to report: `game` = A game reached its goal, `finished` = Everything finished, `stopped` = Stopped with work left, `standby` = Waiting for new games, `free` = New free packages added, `notice` = Steam events (sales, stickers, dates), `offline` = Alarm: the PC is no longer reachable, `started` = Something was started |
| `push_topic` | – | Private channel (keep it secret like a password) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy server / Access token (optional) |
| `push_offline_minutes` / `push_offline_running` | 30 / on | Offline alarm after (minutes) / Offline alarm only while something is running |
| `push_names` / `push_pc_name` | on / off | Mention the names of games / Mention the name of this PC |
| `push_collect_minutes` | 5 | Collect finished games for (minutes, 0 = tell at once) |
| `push_priority` | 3 | Importance (1 = without a sound, 5 = urgent) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | off / 22 / 8 | Quiet hours: arrive without a sound / Quiet from (hour) / Quiet until (hour) |
| `push_alarm_loud` | off | The offline alarm may ring even then |
| `push_day_max` | 100 | Messages per day at most |
| `push_click` | on | Tapping a message opens our phone app |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | off | News to Discord, Telegram and more – Send news here (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | What to report: `game` = A game reached its goal, `finished` = Everything finished, `stopped` = Stopped with work left, `standby` = Waiting for new games, `free` = New free packages added, `event` = Steam events (sales, stickers, dates), `check` = Tripwire: watch the playtime, `limit` = All Steam places are taken, `net` = Internet outage, `morning` = Good-morning report, `price` = Price alarm, `giveaway` = Free games at other stores, `release` = Release calendar, `news` = News of your games, `power` = PC sleep, `started` = Something was started, `paid` = Paid prices (3.3.0), `cards` = Card watch (3.3.1), `wish` = Wishlist and deal alarm (3.3.3), `saves` = Back up savegames automatically (3.3.4), `level` = Steam level (3.3.5), `steam` = Steam check (3.3.7), `shots` = Copy screenshots automatically (3.3.8), `room` = Make room on full drives (3.4.0), `diary` = Play diary (3.4.1), `trophy` = Trophy cabinet (3.4.3), `pile` = Pile of shame (3.4.4), `download` = Steam downloads (3.4.6), `gone` = No longer for sale (3.4.7), `addon` = DLCs of your games (3.4.9), `players` = Player numbers (3.5.2), `cloud` = Savegames in the Steam Cloud (3.5.3), `mods` = Workshop mods (3.5.9), `shops` = Games from other stores (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | on | Mention the names of games |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | off | Always arrive without a sound |
| `out_discord_url` / `out_discord_card` | – / on | Discord: Webhook URL (keep it secret) / As a coloured card instead of plain text |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token of your bot / Number of the chat or @channel / Topic of a group (number, 0 = none) |
| `out_home_way` | `panel` | Home Assistant: Arrives as: `panel` = Note in Home Assistant, `notify` = Message to a device (notify), `event` = Event for automations, `webhook` = Webhook (without a token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Address of Home Assistant / Long-lived access token / Service, such as mobile_app_my_phone / ID of the webhook (keep it secret) |
| `out_web_url` / `out_web_token` | – | Your own address (webhook): Address (https://…) / Access token (optional, sent as Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON with every detail, `slack` = Slack (also Mattermost, Rocket.Chat), `text` = Plain text |
| `out_home_alive` / `out_web_alive` | 0 | Sign of life every (minutes, 0 = none) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | off / 22 / 8 | Quiet hours: arrive without a sound / Quiet from (hour) / Quiet until (hour) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / off / 200 | Collect finished games for (minutes, 0 = tell at once) / Mention the name of this PC / Messages per day at most |
| `phone_login` (2.0.3) | on | Steam sign-in with the phone: Allow signing in with the phone |
| `phone_login_keep` | on | Keep this sign-in encrypted and renew it by itself |
| `phone_login_notify` | on | Tell the phone when a sign-in is needed |
| `phone_login_screen` | on | Show the QR code on the PC's screen |
| `phone_login_warn` | on | Warn early when the sign-in can no longer renew itself |
| `phone_login_minutes` | 5 | Wait for the approval (minutes) (1–30) |
| `phone_login_name` | – | Name Steam shows for this PC (empty = automatic) |
| `morning_enabled` (1.9.6) | on | Good-morning report: Send the report |
| `morning_hour` / `morning_minute` | 8 / 0 | Hour (0–23) / Minute (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | On these days |
| `morning_late_hours` | 6 | PC was off: still send it up to this many hours later (0 = only on time) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | What is in it: `hours` = Hours played, `games` = Games with the most hours, `free` = New free games, `ach` = New achievements, `errors` = Errors, `now` = What is running right now, `total` = Total playtime, `joke` = A closing remark |
| `morning_top` | 3 | Names per line at most |
| `morning_skip_empty` | off | Send nothing when nothing has happened |
| `morning_phone` / `morning_desktop` | on / off | Message on the phone / Message on this PC |
| `morning_push_names` | off | Also send game names through the foreign push server (ntfy) |

## AI assistants (MCP)
| Key | Default | Meaning |
|---|---|---|
| `ai_enabled` | off | AI assistants on/off |
| `ai_control` | off | allow control (off = read-only) |
| `ai_port` | 8766 | port (127.0.0.1 only) |
| `ai_key` | – | key of the endpoint |
| `ai_blocked_tools` | `[]` | What an AI may use: Untick something and no AI app sees it any more. All ticked = recommended. |
| `ai_max_page` | 200 | Most entries per answer (10–1000) |
| `ai_lock_tries` | 10 | Wrong keys until it locks (3–100) |
| `ai_lock_seconds` | 60 | Lock time in seconds (10–3600) |
| `ai_plugin_link` | off | Let the Claude extension/plugin find address and key by itself (a file only for your user account) |

## Browser extension (2.7.8)

Shows on Steam's pages in your browser how far a game is here: hours, target, achievements, running or not. One click starts or stops it.

| Key | Default | Meaning |
|---|---|---|
| `browser_enabled` | off | Let the browser extension in |
| `browser_control` | on | The extension may start and stop games. Off: it only looks. It can never unlock achievements, and games you have left out stay left out. |
| `browser_port` | 8767 | port (127.0.0.1 only) |
| `browser_key` | – | key of the endpoint |
| `browser_lock_tries` | 10 | Wrong keys until it locks (3–100) |
| `browser_lock_seconds` | 60 | Lock time in seconds (10–3600) |

## Command line & server mode (1.5.5)
| Key | Default | Meaning |
|---|---|---|
| `cli_enabled` | on | This window answers the command line (recommended) |
| `cli_achievements` | on | Commands may start unlocking achievements (each time only with --yes) |
| `server_start` | `playtime` | Server mode starts `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutes to wait for Steam and its login at the start (0 = forever) |
| `server_check_seconds` | 60 | Seconds between two looks whether Steam is still there (0 = never) |
| `server_status_minutes` | 30 | Minutes between two status lines in the log (0 = never) |
| `server_exit_when_done` | off | End the server mode when nothing is left to do |
| `server_remote` | on | Server mode also serves the phone remote (when it is switched on) |
| `server_ai` | on | Server mode also serves AI assistants (when they are switched on) |

## Caches
**Everything under Settings → “Cache & Steam catalog”:** The options for inventory, history, market prices, game bundles, ProtonDB, time to beat, achievement rates, family, leaderboards, pings and pictures were spread over other pages and windows. They have moved here, sorted by topic; all your values stay as they were. (2.4.3)

| Key | Default | Meaning |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = memory only, rebuilt after each start (1.3.1) |
| `catalog_memory` | `auto` | how much of the Steam catalog lies in RAM: `full` = everything, `part` = only the active part, `auto` = depends on the built-in RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: everything in RAM from this many GB on (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apps whose full data stays in RAM (500–400000) |
| `cache_refresh` | `{}` | refresh rule per cache: `auto`, `never` or every N `minutes`/`hours`/`days` once complete; floor 60 min (catalog, profile check, Free Packages) or 15 min (1.3.1) |
| `catalog_prices` | `false` | keep the current and historical lowest price of every paid app in the catalog, at most once a day (1.3.1) |
| `profile_scan_scope` | `catalog` | which games the Steam-profile check covers: `library` = only your library, `catalog` = your library, then the rest of the Steam catalog (recommended); its answers stay fresh at least 7 days whatever `cache_refresh` says (1.4.6) |
| `profile_page_delay` | `2.0` | seconds between two store pages of the Steam-profile check, 1–60 (1.4.6) |

## Idle schedules
| Key | Default | Meaning |
|---|---|---|
| `schedule_enabled` | `false` | schedules on/off (1.3.8) |
| `schedule_rules` | `[]` | up to 50 rules: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = Monday), `start`/`end` (`HH:MM`, end before start = over midnight, equal = whole day), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = unchanged) |
| `schedule_modes` | `{}` | per function: `outside` (`pause`, `stop`, `ignore`) and `auto_start` |
| `schedule_log` | `true` | write every switch into the log |
| `schedule_apply_parallel` | `true` | rules may lower the number of games at the same time |

## Log
| Key | Default | Meaning |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | split log at this size, 0 = never |
| `log_keep_files` | 3 | old parts kept, 0 = all |

## Stats & achievement editor (1.3.7)
| Key | Default | Meaning |
|---|---|---|
| `stats_editor_enabled` | `true` | offer the stats editor (right-click → *Edit stats*) |
| `stats_confirm` | `always` | ask before saving: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | keep the game's min./max. |
| `stats_respect_increment_only` | `true` | keep “may only increase” (`false` = only warn) |
| `stats_respect_max_change` | `true` | warn about bigger jumps than the game allows per save |
| `stats_edit_protected` | `false` | change protected stats anyway |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | show protected stats / average rates |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | warn from a change of this many percent / this amount, 0 = never |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | back up before saving / backups kept per game, 0 = all |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | show *Reset everything* / reset achievements too |
| `stats_save_wait_seconds` | 5 | seconds to wait until Steam has saved |
| `stats_float_decimals` | 2 | decimal places shown |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | ask before unlocking/locking / load global percentages |
| `achv_default_filter` | `all` | filter when opening: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | change protected achievements anyway |
| `achv_allow_closed` | `false` | Also try achievements of missing DLCs and archived ones (2.5.9) |
