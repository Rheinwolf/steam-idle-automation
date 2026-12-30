"""User interface texts. English is the default; add a language by adding a dict."""

from __future__ import annotations

import locale

TEXTS = {
    "en": {
        "title": "Steam Idle Automation",
        "api_key": "Steam Web API key",
        "steam_id": "SteamID64",
        "hours_per_game": "Max. hours per pass (0 = off)",
        "max_parallel": "Playtime games at once (1–32)",
        "skip_above_hours": "Target playtime (hours, 0 = off)",
        "excluded": "Excluded AppIDs",
        "achievements": "Unlock achievements (cannot be undone easily)",
        "achievements_pacing": "Achievement pacing",
        "achievements_max_parallel": "Games at once",
        "achievements_max": "Max. per game (0 = all)",
        "achievements_delay_seconds": "Delay (sec.)",
        "achievements_delay_max_seconds": "to (random):",
        "achievements_natural": "Unlock naturally: most common achievements first (worldwide unlock rate), like a real player",
        "pacing_preview_random": "Each pause is random between {lo} and {hi} s.",
        "pacing_preview_natural": "Order: most common achievements first.",
        "pacing_every_random": "1 every {lo}–{hi} s (random)",
        "pacing_natural_short": "most common first",
        "achievements_order": "Order",
        "ach_order_progress": "📈 Progress (closest to 100 %)",
        "ach_order_most_achievements": "🏆 Most achievements first (high → low)",
        "ach_order_least_achievements": "🏆 Fewest achievements first (low → high)",
        "ach_order_most_open": "🎯 Most open achievements first",
        "ach_order_name_asc": "🔤 Name (A → Z)",
        "ach_order_name_desc": "🔤 Name (Z → A)",
        "ach_order_random": "🎲 Random",
        "ach_order_reshuffle": "🔀 Reshuffle",
        "hint_ach_order": "Applies to both overview and unlock order",
        "ach_order_changed": "Achievement order: {order}",
        "ach_order_reshuffled": "Achievement order reshuffled randomly.",
        "playtime_order": "Order",
        "pt_order_least_left": "⏳ Least time left first (closest to the target)",
        "pt_order_most_left": "⏳ Most time left first",
        "pt_order_name_asc": "🔤 Name (A → Z)",
        "pt_order_name_desc": "🔤 Name (Z → A)",
        "pt_order_random": "🎲 Random",
        "hint_pt_order": "Applies to both overview and start order",
        "pt_order_changed": "Playtime order: {order}",
        "pt_order_reshuffled": "Playtime order reshuffled randomly.",
        "hint_achievements_pacing": "0 = all / instant",
        "pacing_preview_all_instant": "Preview: {par} at once · all open achievements per game immediately.",
        "pacing_preview_all_delay": "Preview: {par} at once · all open achievements per game · 1 every {sec} s.",
        "pacing_preview_cap_instant": "Preview: {par} at once · stops after {max} per game immediately (0 = all).",
        "pacing_preview_cap_delay": "Preview: {par} at once · stops after {max} per game · 1 every {sec} s (0 = all).",
        "par_one": "1 game",
        "par_many": "{n} games",
        "storage_mode": "Data folder",
        "storage_documents": "Documents (shared across versions)",
        "storage_local": "Next to program (portable)",
        "storage_appdata": "AppData",
        "storage_custom": "Custom folder…",
        "storage_browse": "Browse…",
        "storage_open": "Open",
        "save_failed": "Could not save {file} ({error}). Your previous data is unchanged – check free disk space and write access to the data folder.",
        "store_recovered": "{file} was damaged and was restored from the last good backup ({file}.bak). The damaged file was kept as {file}.corrupt.",
        "store_corrupt": "{file} is damaged and there is no usable backup. Defaults are used; the damaged file was kept as {file}.corrupt.",
        "storage_migrated": "Imported existing data into {path}: {files}",
        "storage_changed": "Data folder set to: {path}",
        "test_appid": "AppID for the Test button",
        "tab_settings": "⚙  Settings",
        "tab_log": "📜  Log",
        "pill_pool_full": "⚠  32/32 FULL ({parts}) – real games won't track!",
        "auto_refresh_minutes": "Auto-refresh while running (min, 0 = off)",
        "hint_auto_refresh": "0 = off · Start always refreshes once automatically",
        "watch_for_new_games": "When finished, stay in Pause / Standby and wait for new games (until manual Stop)",
        "standby_card_value": "⏸ Standby",
        "standby_eta_value": "⏸ Waiting",
        "standby_next_check": "Checking for new games in {clock}",
        "standby_checking_now": "Checking library for new games …",
        "standby_manual_hint": "Waiting for new games (Stop to end)",
        "standby_started_playtime": "⏸ Playtime started in Standby: no open games right now – waiting automatically for new games (click Stop to end).",
        "standby_started_ach": "⏸ Achievements started in Standby: no open games right now – waiting automatically for new games (click Stop to end).",
        "auto_refresh_enqueued_playtime": "🔄 Auto-refresh: {count} new game(s) added to Playtime queue automatically!",
        "auto_refresh_enqueued_ach": "🔄 Auto-refresh: {count} new game(s) with achievements added automatically!",
        "free_realtime_pushed": "⚡ Live sync: {name} (App {appid}) pushed directly from Free Packages to Playtime & Achievements.",
        "slot_pool_ok": "✔ Shared Steam pool: {idle} playtime + {ach} achievements = {total} / 32 ({free} free for real games)",
        "slot_pool_full": "⚠ Steam pool full (32 / 32): Additional real games you play will NOT record playtime on Steam!",
        "slot_pool_over": "⛔ Over Steam limit ({total} / 32): Steam caps at 32 processes total – split across modes (e.g. 31 + 1).",
        "playtime_mode_target_only": "✔ Only target playtime active: each game runs straight until {target} h (+6 min).",
        "playtime_mode_both": "Runs up to {target} h (+6 min), max {hours} h per pass.",
        "playtime_mode_pass_only": "Each game runs {hours} h, then rotates to the next game.",
        "playtime_mode_endless": "⚠ Both 0 (off): Endless mode – games run indefinitely until Stop and will NOT rotate automatically!",
        "endless_label": "∞ (endless)",
        "started_endless": "Started (endless): {todo} games, {parallel} at once – runs indefinitely until Stop.",
        "started_target_unlimited": "Started: {todo} games, {parallel} at once, each straight to {target} h (+6 min).",
        "busy_playtime": "Playtime idling is already running.",
        "busy_free": "Free Packages is already running.",
        "stopping_playtime": "Stopping playtime games …",
        "stopping_ach": "Stopping achievements …",
        "stopped_playtime": "Playtime stopped.",
        "stopped_ach": "Achievements stopped.",
        "finished_playtime": "All playtime games are finished. 🎉",
        "finished_ach": "All achievement games are finished. 🎉",
        "start": "▶ Start (Playtime)",
        "start_ach": "▶ Start (Achievements)",
        "card_running": "Running now",
        "card_queue": "Waiting",
        "card_done": "Done (library)",
        "card_done_ach": "Done (achievements)",
        "card_remaining": "ETA (all)",
        "eta_under_min": "< 1 min",
        "eta_minutes": "{minutes} min",
        "eta_years": "{years} y {days} d",
        "eta_today": "Today {time}",
        "eta_tomorrow": "Tomorrow {time}",
        "eta_finish_at": "≈ {when}",
        "eta_finish_rate": "≈ {when} · {rate}/h ({conf})",
        "eta_conf_rough": "rough",
        "eta_conf_learning": "learning",
        "eta_conf_precise": "precise",
        "eta_conf_exact": "exact",
        "eta_done": "✔ Done",
        "eta_endless_sub": "Runs until Stop",
        "eta_sub_inflow": "incl. games still coming from Free Packages: ≈ {dur}",
        "eta_tip_title": "How this estimate is built (it learns while running):",
        "eta_tip_title_pt": "How the Playtime estimate is built:",
        "eta_tip_title_ach": "How the Achievements estimate is built:",
        "eta_tip_open": "① Open packages: {open}",
        "eta_tip_mix": "② Expected outcome: {claims} claims, {skips} quick skips ({pct} % skips, learned)",
        "eta_tip_rate": "③ Speed: Steam allows ~{steam}/h; measured {rate}/h over {hours} h of running",
        "eta_tip_skip": "④ A skip only costs ~{sec} s (request delay)",
        "eta_tip_work": "⑤ Pure running time if the app ran non-stop: {dur}",
        "eta_tip_rhythm": "⑥ Your daily rhythm: running ~{pct} % of the time → finished in about {dur}",
        "eta_tip_no_rhythm": "⑥ Daily rhythm: not enough history yet (needs one day), assuming non-stop",
        "eta_tip_range": "⑦ Realistic range: {low} to {high}",
        "eta_tip_inflow": "⑧ Including games Free Packages is still adding: ≈ {dur}",
        "eta_tip_ach_model": "① Learned per game: {per_game} s start-up + {per_ach} s per achievement",
        "eta_tip_slots": "② {games} games spread over {slots} parallel slots (exact simulation)",
        "total_eta_title": "Total ETA (all modes)",
        "total_eta_sub": "≈ {when} · bottleneck: {mode}",
        "total_eta_none_sub": "Start a mode or tick Free Packages steps",
        "total_eta_endless_sub": "Playtime is endless · everything else ≈ {dur}",
        "total_mode_free": "Free Packages",
        "total_mode_achievements": "Achievements",
        "total_mode_playtime": "Playtime",
        "total_tip_title": "How the total ETA works (all modes side by side, not added up):",
        "total_tip_running": "Counted: {modes} (running now or next step of the running pipeline)",
        "total_tip_preview": "Counted: {modes} (nothing runs yet – preview of the ticked Free Packages steps)",
        "total_tip_free": "① Free Packages: {claims} claims left at ~{rate}/h → all claimed after {dur}",
        "total_tip_ach": "② Achievements: {now} games + {new} from Free Packages on {slots} places → done after {dur}",
        "total_tip_pt": "③ Playtime: {now} games + {new} from Free Packages ({hours} h each) on {slots} places → done after {dur}",
        "total_tip_pt_endless": "③ Playtime: endless mode (both limits off) – it never finishes by itself",
        "total_tip_pool": "④ Steam runs max. {pool} games at once: Achievements and Playtime share these places; a claimed game is unlocked first, then idled",
        "total_tip_bottleneck": "⑤ Bottleneck: {mode} finishes last – that alone decides the total",
        "total_tip_work": "⑥ Pure running time if the PC ran non-stop: {dur}",
        "total_tip_rhythm": "⑦ Your daily rhythm: something runs ~{pct} % of the time → finished in about {dur}",
        "total_tip_no_rhythm": "⑦ Daily rhythm: not enough history yet (needs one day), assuming non-stop",
        "total_tip_range": "⑧ Realistic range (Free Packages speed): {low} to {high}",
        "free_card_eta": "ETA (all open)",
        "free_sub_open": "{open} open",
        "free_sub_open_unloaded": "{open} open · ~{unloaded} not loaded yet",
        "free_sub_skipped": "{skipped} skipped ↗",
        "free_scan_eta_suffix": "  ·  Scan ETA ~{dur}",
        "free_scan_rate_limit": "⏳ Steam Store rate limit (429) at {loaded} / {total} – auto-resuming in {clock} (cache saved)",
        "free_scan_retry": "⏳ Steam Store temporarily unavailable (#{attempt}) at {loaded} / {total} – retrying automatically in {clock} …",
        "overall": "Overall progress (whole library)",
        "view_playtime": "⏱ Playtime",
        "view_achievements": "🏆 Achievements",
        "view_free": "🎁 Free Packages",
        "col_achievements": "Achievements",
        "col_open": "Open",
        "row_no_achievements": "– none",
        "overall_ach_base": "{percent} %  ·  {done} of {total} games done",
        "overall_ach_library": "Library: {unlocked} / {ach_total} achievements",
        "overall_ach_steam": "Steam profile: {unlocked} / {total} achievements, {perfect} perfect",
        "overall_ach_steam_scan": "(checking {done} / {total} games …)",
        "overall_ach_steam_approx": "(≈)",
        "overall_ach_all": "{all} in library",
        "ach_count_label": "Achievement count:",
        "ach_count_library": "Whole library",
        "ach_count_steam": "Like the Steam profile",
        "ach_count_explain_btn": "Why two numbers?",
        "ach_count_hint": "Both can be switched on or off. \"Whole library\" adds up every achievement of every game you own. \"Like the Steam profile\" leaves out the games Steam does not count (\"Steam is learning about this game\") – that is the number your profile shows. Checking which games those are takes a while the first time (one store page every 2 seconds) and is then remembered.",
        "ach_count_explain_title": "Why does Steam show fewer achievements?",
        "ach_count_explain": (
            "Neither number is wrong – they count different things.\n\n"
            "WHOLE LIBRARY\n"
            "The app asks Steam for every game you own: how many achievements it has and how many you unlocked, "
            "and adds it all up. Every achievement counts, from every game.\n\n"
            "LIKE THE STEAM PROFILE\n"
            "Your profile (Achievement Showcase, Achievement Collector, Completed Games) is stricter. Games whose store "
            "page shows \"Steam is learning about this game\" (formerly \"Profile Features Limited\") are left out. "
            "Steam's own tooltip says: \"does not contribute to global Achievement or game collector counts\". "
            "Steam lifts that limit automatically once a game has enough sales and real players, so cheap games with "
            "many achievements are often left out.\n\n"
            "HOW THE APP FINDS OUT\n"
            "The app reads every game's store page, one page every 2 seconds, so Steam never blocks it. "
            "There is no shortcut: older games keep their thousands of achievements and their trading cards and can "
            "still be limited (\"18+\" has 5,000 achievements, \"Deuterium Wars\" has cards – neither counts).\n"
            "The answers are kept in profile_features_cache.json: \"counts\" for 60 days, \"not counted\" for 7 days, \"no store page\" for 14 days. Settings → Extras shows how far the check is and can start it over.\n\n"
            "WHY IT CAN STILL DIFFER A LITTLE\n"
            "• Games without a store page any more (removed, region-locked) cannot be checked. The app counts them.\n"
            "• Steam stores the profile number and updates it with a delay. Unlocking one new achievement often makes "
            "Steam recount.\n"
            "• Steam counts every game on your account, also the ones the app skips (exclusion list, filter). "
            "So does this number.\n\n"
            "Fun fact: Valve introduced the limit in 2019 because of games built only to hand out thousands of "
            "achievements."
        ),
        "ach_count_scan_start": "Steam profile count: checking {n} games on the Steam store (once, then remembered) …",
        "ach_count_scan_done": "Steam profile count: done – {limited} of {total} games with achievements are not counted by Steam (\"Steam is learning about this game\").",
        "ach_scan_status_off": "Steam-profile check: off (switch on \"Like the Steam profile\" above).",
        "ach_scan_status_wait": "Steam-profile check: waits for the library and its achievement numbers.",
        "ach_scan_status_running": "Steam-profile check: {done} of {total} games checked – running, at most about {minutes} min left.",
        "ach_scan_status_partial": "Steam-profile check: {done} of {total} games checked – the rest is checked on the next library load.",
        "ach_scan_status_done": "Steam-profile check: all {total} games with achievements checked – {full} count, {limited} not counted by Steam, {unknown} without store page (counted).",
        "ach_scan_restart_btn": "Start check over …",
        "ach_scan_hint": "What this check does: Steam has no list of the games it leaves out of the profile count, so the app asks the Steam store game by game – politely slowly, one store page every 2 seconds, so Steam never blocks it. That is why the profile number starts as an estimate and gets more exact with every checked game, like an election projection that turns into the final result. The answers are remembered in profile_features_cache.json (\"counts\" 60 days, \"not counted\" 7 days, \"no store page\" 14 days), so the next start is exact at once and only new or expired games are checked. \"Start check over\" deletes that file completely and checks every game again – useful if the number looks wrong, the check stopped with errors or Steam changed many games.",
        "catalog_cache": "Cache the whole Steam catalog (every app on Steam, not only my library)",
        "catalog_update_btn": "Update catalog",
        "catalog_rebuild_btn": "Rebuild catalog …",
        "catalog_title": "Steam catalog",
        "catalog_need_key": "The Steam catalog needs your Steam Web API key and SteamID64 (Settings → Account).",
        "catalog_rebuild_title": "Rebuild the Steam catalog?",
        "catalog_rebuild_confirm": "This deletes steam_catalog.json and profile_features_cache.json completely and loads everything from Steam again.\n\nThe app list and achievement counts take about half an hour, the profile check of every game with achievements runs for about two days in the background (your own games first).\n\n\"Update catalog\" is usually enough: it only asks for new and changed apps.\n\nRebuild now?",
        "catalog_rebuild_log": "Steam catalog and profile cache deleted – rebuilding everything.",
        "catalog_start": "Steam catalog: loading new and changed apps …",
        "catalog_done": "Steam catalog ready: {apps} apps, {ach} with achievements ({new} new or changed).",
        "catalog_failed": "Steam catalog: Steam could not be reached – it goes on where it stopped next time.",
        "catalog_status_off": "Off – only the games of your library are checked and cached.",
        "catalog_status_empty": "Not loaded yet – press \"Update catalog\".",
        "catalog_status_list": "Loading the app list from Steam: {n} apps so far …",
        "catalog_status_counts": "Counting achievements: {done} of {total} apps (about {minutes} min left) …",
        "catalog_status_details": "Reading store details: {done} of {total} apps (about {minutes} min left) …",
        "ach_pot_btn": "Potential …",
        "ach_pot_title": "Achievement potential with every free package",
        "ach_pot_owned": "Your achievements (unlocked / total)",
        "ach_pot_owned_games": "Your games with achievements",
        "ach_pot_free_apps": "Free packages you do not own yet",
        "ach_pot_free_with_ach": "Of these with achievements",
        "ach_pot_free_ach": "Their achievements",
        "ach_pot_free_unknown": "Of these, achievement count not known yet",
        "ach_pot_total": "Possible in total (everything redeemed)",
        "ach_pot_open": "Still to unlock",
        "ach_pot_share": "Already unlocked of the possible",
        "ach_pot_top": "Free packages with the most achievements:",
        "ach_pot_col_game": "Game",
        "ach_pot_col_ach": "Achievements",
        "ach_pot_hint": "Assumes every free package from the Free Packages list (and, with the whole Steam catalog on, every free app in the catalog) is redeemed and every achievement in it can be unlocked. Apps you already own are counted only once.",
        "overall_ach_potential": "Possible with all free packages: {total} (+{free})",
        "catalog_stats_col_what": "What",
        "catalog_stats_col_count": "Number",
        "catalog_stats_apps": "Apps in the catalog",
        "catalog_stats_details": "… with store details",
        "catalog_stats_free_now": "Free right now (free to play + 0 € offers)",
        "catalog_stats_f2p": "Free to play / always free",
        "catalog_stats_giveaways": "-100 % giveaways right now",
        "catalog_stats_discounted": "On sale right now",
        "catalog_stats_with_ach": "With achievements",
        "catalog_stats_ach_total": "Achievements on all of Steam",
        "catalog_stats_cards": "With trading cards",
        "catalog_stats_owned": "Of these in your library",
        "catalog_stats_owned_ach": "Of these your games with achievements",
        "catalog_stats_profile_checked": "Steam-profile check done",
        "catalog_stats_profile_limited": "\"Steam is learning about this game\"",
        "catalog_stats_synced": "Last app-list update",
        "catalog_stats_refresh": "Refresh",
        "catalog_stats_hint": "Everything comes from steam_catalog.json in the cache folder. Prices and discounts are those of the German store and are read again once a day.",
        "catalog_kind_game": "Games",
        "catalog_kind_demo": "Demos",
        "catalog_kind_mod": "Mods",
        "catalog_kind_movie": "Movies",
        "catalog_kind_dlc": "DLC",
        "catalog_kind_guide": "Guides",
        "catalog_kind_software": "Software",
        "catalog_kind_video": "Videos",
        "catalog_kind_series": "Series",
        "catalog_kind_episode": "Episodes",
        "catalog_kind_hardware": "Hardware",
        "catalog_kind_music": "Soundtracks",
        "catalog_kind_beta": "Betas / playtests",
        "catalog_kind_tool": "Tools",
        "catalog_kind_advertising": "Advertising",
        "catalog_kind_other": "Other",
        "catalog_kind_no_store": "No store page (hidden, removed, region locked)",
        "catalog_kind_unknown": "Store details not read yet",
        "free_catalog_added": "Catalog: {n} more free item(s) added that the store search did not show.",
        "free_catalog_instant": "⚡ {n} free items straight from the catalog – the Store search adds the rest …",
        "catalog_left_h": "{n} h",
        "catalog_left_min": "{n} min",
        "catalog_hint": "What this does: instead of looking up every new game when it arrives, the app learns the answers for ALL apps on Steam once – like taking stock of the whole supermarket instead of asking for the price of 30 new tins every day. Your own games always come first. The app list and the achievement counts (also used by Free Packages) take about half an hour; the profile check reads one store page every 2.5 seconds, so the very first full run takes about two days in the background – after that only new games are added. \"Update catalog\" asks only for new and changed apps (also automatically once a day), \"Rebuild catalog\" deletes the files and starts from zero. Everything is saved, sorted 0 to ∞, in your cache folder: {folder}. App updates never touch these files.",
        "cache_dir": "Cache folder",
        "cache_group": "Cache & Steam catalog (steam_cache.db)",
        "cache_storage": "Keep the caches:",
        "cache_storage_file": "in a file (steam_cache.db)",
        "cache_storage_memory": "only in memory (RAM)",
        "cache_storage_hint": "Every cache (catalog, profile check, Free Packages, App details, prices, tags, license kinds) lives in ONE SQLite file instead of seven JSON files – like one filing cabinet with labelled drawers instead of seven shoe boxes. A save only rewrites the drawer that changed, not the whole 50 MB box. \"Only in memory\" writes nothing to the disk at all: saves space, but everything starts from zero at every program start (the catalog loads again, the profile check begins anew).",
        "cache_col_name": "Cache",
        "cache_col_entries": "Entries",
        "cache_col_size": "Size",
        "cache_col_changed": "Changed",
        "cache_col_rule": "Refresh",
        "cache_name_steam_catalog": "Steam catalog",
        "cache_name_profile_features_cache": "Steam profile check",
        "cache_name_free_cache": "Free Packages search",
        "cache_name_appdetails_cache": "App details",
        "cache_name_prices_cache": "Prices",
        "cache_name_store_tags_cache": "Store tags (collections)",
        "cache_name_license_kinds_cache": "License kinds",
        "cache_rule": "Refresh the selected cache:",
        "cache_unit_auto": "automatically (its own timer)",
        "cache_unit_never": "never (only by hand)",
        "cache_unit_minutes": "minutes",
        "cache_unit_hours": "hours",
        "cache_unit_days": "days",
        "cache_rule_every_text": "every {n} {unit}",
        "cache_rule_floor_suffix": " (at least {dur})",
        "cache_refresh_btn": "Refresh",
        "cache_delete_btn": "Delete",
        "cache_export_btn": "Export as JSON …",
        "cache_refresh_all_btn": "Refresh all",
        "cache_delete_all_btn": "Delete all",
        "cache_rule_hint": "Refresh rules only start once a cache is complete, and never while it is still loading. \"Automatically\" keeps the timers of before (catalog once a day, profile answers 7–60 days, prices one day …). Every N minutes/hours/days: the catalog runs an update, the profile check asks answers older than that again, the Free Packages search runs again, and the caches that fill themselves (App details, prices, tags, license kinds) keep their entries but count as old, so their next use asks Steam again. Refreshing never deletes anything – only \"Delete\" empties a cache. So that Steam never blocks the app, the catalog, the profile check and the Free Packages search wait at least one hour, the others at least 15 minutes.",
        "catalog_prices": "Keep prices (current + lowest ever) for the whole catalog",
        "catalog_prices_hint": "Off by default. Once the catalog is complete, the app fetches the price of every paid app on Steam in the background (200 apps every 2 seconds, about once a day) – with an IsThereAnyDeal key also the lowest price ever (key: Playtime tab → price target). Then \"price per hour\" and the statistics know every game, not only yours. Costs a few MB in steam_cache.db.",
        "cache_sqlite_hint": "Want to look inside? The free app \"DB Browser for SQLite\" (sqlitebrowser.org) opens {file} – table \"docs\", one row per entry, searchable and sortable. Close this app first or open the file read-only. \"Export as JSON\" writes one cache as a readable file.",
        "cache_running": "running …",
        "cache_summary": "{n} caches stored · {where}",
        "cache_summary_file": "file {size}: {file}",
        "cache_summary_memory": "only in memory – nothing on the disk, gone when the app closes",
        "cache_summary_legacy": "· {n} old JSON file(s) are taken over at their next use",
        "cache_summary_versions": "· SQLite {sqlite} · database format {schema}",
        "cache_refreshed": "Cache \"{name}\" is being refreshed.",
        "cache_refresh_all_confirm": "Refresh every cache now?\n\nThe catalog runs an update, the profile check asks every game again (keeps the old answers until then), the Free Packages search goes over the Store again and adds what is new (the list stays), and the other caches keep their entries but count as old. Nothing is deleted. That can take a long time and asks Steam a lot.",
        "cache_refreshed_all": "{n} caches are being refreshed.",
        "cache_delete_confirm": "Delete the cache \"{name}\"?\n\nIt is loaded again from Steam the next time it is needed.",
        "cache_deleted": "Cache \"{name}\" deleted.",
        "cache_delete_all_confirm": "Delete EVERY cache?\n\nNothing personal is lost (settings, claimed packages, skips and logs are not caches), but everything is asked from Steam again.",
        "cache_deleted_all": "{n} caches deleted, steam_cache.db shrunk.",
        "cache_exported": "Exported: {file}",
        "cache_export_empty": "This cache is empty – nothing to export.",
        "cache_storage_to_memory_confirm": "Keep the caches only in memory from now on?\n\nYes = also delete steam_cache.db now (frees the space)\nNo = keep the file (unused while \"only in memory\" is on)\nCancel = change nothing\n\nWhat is loaded now stays until the app closes.",
        "cache_storage_changed_file": "Caches are written to steam_cache.db again.",
        "cache_storage_changed_memory": "Caches are only kept in memory from now on.",
        "cache_dir_default_btn": "Default",
        "cache_dir_hint": "All caches (Free Packages, profile check, Steam catalog, prices, tags …) live here, apart from your settings and progress. Default: the \"cache\" folder inside the data folder. When you pick another folder, the files move there – nothing is loaded again. Caches can always be rebuilt from Steam; updates never touch them.",
        "cache_dir_moved": "Caches moved to {path}: {files}",
        "cache_dir_changed": "Cache folder set to {path} ({n} cache file(s) moved).",
        "cache_dir_refused": "{path} cannot hold the caches (system folder or not a full path). The cache folder stays as it was. Pick a folder in your user folder, the program folder or on another drive.",
        "ach_scan_restart_title": "Start the Steam-profile check over?",
        "ach_scan_restart_confirm": "This deletes profile_features_cache.json completely – every remembered answer is gone.\n\nAfterwards the app checks all games with achievements again, one store page every 2 seconds. With a big library that can take an hour or more. Until then the \"Steam profile\" number is an estimate again.\n\nStart over?",
        "ach_scan_restart_log": "Steam-profile check: cache deleted, checking every game again …",
        "ach_progress_loading": "Loading achievement progress …",
        "ach_progress_loaded": "Achievement progress loaded: {done} done, {open} with open achievements ({total} games with achievements).",
        "ach_list_title": "Games with open achievements",
        "ach_list_summary": "{todo} games with open achievements\nSkipped: {done} already done, {excluded} excluded, {no_stats} without achievements",
        "running_games": "Games running right now",
        "col_name": "Game",
        "col_state": "Status",
        "col_elapsed": "Ran for",
        "col_remaining": "Time left",
        "col_progress": "Progress",
        "col_appid": "AppID",
        "col_hours": "Hours played",
        "col_runs": "Will run",
        "hint_target": "runs until just past it (+6 min)",
        "hint_hours_per_game": "0 = off (only target playtime applies)",
        "started_target": "Started: {todo} games, {parallel} at the same time, each until just past {target} h – closest to the target first.",
        "state_starting": "⏳ starting",
        "state_achievements": "🏆 achievements",
        "state_running": "▶ running",
        "state_finished": "✔ finished",
        "state_stopped": "■ stopped",
        "state_error": "✖ error",
        "duration_short": "{hours} h {minutes} min",
        "group_account": "Steam account (optional – works without API key too)",
        "hint_api_key": "optional · steamcommunity.com/dev/apikey",
        "hint_steam_id": "optional · 17 digits, auto-detected from Steam",
        "api_mode_label": "Active mode",
        "api_mode_hybrid": "✔ Steam Web API + local cache (most accurate – recommended)",
        "api_mode_local": "⚡ Local Steam client only (no API key needed)",
        "api_mode_invalid": "⚠ API key must be 32 characters (or leave empty for local mode)",
        "compare_modes_btn": "ℹ️ Pros & Cons",
        "compare_modes_title": "Local Steam mode vs. Steam Web API key",
        "compare_modes_body": (
            "1. With Steam Web API key + local cache (recommended when available)\n"
            "  + Highest accuracy: real cloud playtimes across all PCs / Steam Deck directly from Valve.\n"
            "  + Complete upfront achievement overview (unlocked / total) for every game in ~3 seconds.\n"
            "  + Already-100 % games are skipped automatically without launching workers.\n"
            "  + Still merged with your local Steam cache, so free/unplayed titles are never missed.\n"
            "  - Requires registering a free API key at steamcommunity.com/dev/apikey (non-limited account).\n"
            "  - Steam privacy setting 'Game details' must be set to Public.\n\n"
            "2. Without API key – local Steam client only (similar to SAM)\n"
            "  + Zero setup: works right away with no API key and no SteamID64.\n"
            "  + Works even if your Steam profile / Game details are Private.\n"
            "  + Reads your active account (loginusers.vdf), library (packageinfo/appinfo.vdf),\n"
            "    local playtimes (localconfig.vdf) and cached achievements (appcache/stats/*.bin) offline.\n"
            "  + Idling playtime and unlocking achievements work 100 % identically.\n"
            "  - Playtimes only include what Steam synced locally on this PC (games played only on\n"
            "    another device may show 0.0 h until synced).\n"
            "  - Upfront achievement counts are only shown for games already cached in appcache/stats;\n"
            "    other games show '?' until started once.\n\n"
            "Important for BOTH modes:\n"
            "  • The Steam client must be running and logged in to idle playtime or unlock achievements.\n"
            "  • Your Steam password and Steam Guard code are NEVER requested or needed."
        ),
        "hint_excluded": "games that are never started",
        "hint_test_appid": "only for the Test button (480 = Spacewar)",
        "hint_language": "applies after a restart",
        "save_button": "Save",
        "library": "Your library",
        "include_games": "Games",
        "include_free": "Free",
        "include_apps": "Apps & tools",
        "include_extra": "Own AppIDs",
        "reload": "🔄 Reload",
        "col_kind": "Type",
        "col_played": "Hours",
        "kind_game": "🎮 Game",
        "kind_free": "🆓 Free",
        "kind_app": "🛠 App/Tool",
        "kind_extra": "➕ Own",
        "row_running": "▶ running",
        "row_waiting": "⏳ waiting",
        "row_open": "○ open",
        "row_checked": "✔ checked (protected)",
        "row_done": "✔ done",
        "group_price": "Target per game: price per hour",
        "target_mode": "Target",
        "target_mode_hours": "Fixed target playtime (above)",
        "target_mode_price": "Until price per hour is reached",
        "target_mode_combo": "Combined: paid games by price, the rest by playtime",
        "retarget_confirm": "You changed the target while Playtime is running.\n\nBefore: {old}\nNew: {new}\n\nThe queue is rebuilt with the new target. Running games whose time left changes stop briefly and start again right away with the new time left (the time they already ran counts). Games that already reached the new target finish.\n\nApply the new target now?",
        "retarget_cancelled": "Target change discarded – the run keeps the old target.",
        "retarget_accepted": "New target for the running run: {new}",
        "retarget_done": "Target changed live: {restarted} running game(s) restart with the new time left, {waiting} waiting.",
        "retarget_sum_price": "until {goal} €/h (price per hour)",
        "retarget_sum_combo": "combined – paid games until {goal} €/h, free games, apps and tools until {rest}",
        "retarget_rest_none": "not at all (target playtime 0)",
        "retarget_sum_endless": "endless – until you press Stop",
        "retarget_sum_pass": "{hours} h per game",
        "retarget_sum_hours": "fixed target playtime {target} h (per pass: {limit})",
        "retarget_no_limit": "no limit",
        "hint_target_mode": "Price mode: each game gets its own target from its price. Free games and games without a price are left out. Combined: games with a price run until the price per hour, free games, apps and tools until the fixed target playtime above.",
        "price_source": "Price",
        "price_source_regular": "Normal Steam price (no discount)",
        "price_source_current": "Current Steam price (sale included)",
        "price_source_lowest": "Lowest Steam price ever (IsThereAnyDeal)",
        "price_source_own": "Only my own prices",
        "hint_price_source": "A price you entered yourself (right click on a game or CSV import) always wins.",
        "price_goal": "Goal (€ per hour)",
        "hint_price_goal": "0.00 = runs until the price per hour rounds to 0.00 € (below 0.005 €). Example: 0.49 € → 98 h, 1.79 € → 358 h.",
        "price_max_hours": "Upper limit (hours, 0 = none)",
        "hint_price_max_hours": "Caps expensive games: 59.99 € would need 12,000 h for 0.00 €/h.",
        "price_country": "Store country",
        "hint_price_country": "Two letters, decides the currency (DE = euro).",
        "itad_key": "IsThereAnyDeal key",
        "hint_itad_key": 'Only for "lowest price ever". Free at isthereanydeal.com (Apps → Register app). Without a key the normal price is used.',
        "itad_get_key": "Get key…",
        "price_import_csv": "Import own prices (CSV)…",
        "price_reload": "Reload prices now",
        "price_loading": "Loading prices for {count} games…",
        "price_loaded": "Price per hour: {priced} of {total} games have a price and a target ({own} own prices).",
        "price_no_itad_key": "No IsThereAnyDeal key: the normal price is used instead of the lowest price.",
        "price_ctx_own": "€ Set my own price…",
        "price_own_title": "Own price",
        "price_own_prompt": "What did you pay for {name}? (e.g. 1.79 – leave empty to remove)",
        "price_own_saved": "Own price for {name}: {price}",
        "price_imported": "{count} own prices imported, {bad} lines not understood. Format per line: AppID;price or name;price",
        "playtime_mode_price": "Each game runs until its own target from the price per hour (see box below).",
        "playtime_mode_combo": "Combined: games with a price run until the price per hour (box below), free games, apps and tools until {target} h.",
        "playtime_mode_combo_no_free": "Combined, but the target playtime is 0: only games with a price are idled. Enter hours for free games, apps and tools.",
        "tab_stats": "📈  Statistics",
        "stats_refresh": "Refresh",
        "stats_load_prices": "Load prices",
        "stats_empty": "Load your library first (Overview tab) – then all numbers appear here.",
        "stats_no_prices": "No prices loaded yet – click \"Load prices\" for the account value and price per hour (Steam store, free, no key needed).",
        "stats_status": "{total} titles, {priced} with a price. Account value and price per hour use: {source} (change it under Settings › Price per hour). Own prices always win.",
        "st_games": "Titles",
        "st_played": "Played",
        "st_played_sub": "{pct} played · {unplayed} never started",
        "st_hours": "Total playtime",
        "st_hours_sub": "that is {days} days non-stop",
        "st_avg": "Average per played game",
        "st_avg_sub": "median {median}",
        "st_value": "Account value",
        "st_value_sub": "regular {regular} · now {current}\nlowest ever {lowest}",
        "st_unplayed_value": "Value never played",
        "st_unplayed_value_sub": "the famous pile of shame",
        "st_per_hour": "Price per hour",
        "st_per_hour_sub": "over {priced} games with a price (played ones)",
        "st_at_goal": "At 0.00 € per hour",
        "st_at_goal_sub": "games that already round to 0.00 €/h",
        "st_ach": "Achievements",
        "st_ach_missing": "load the achievement numbers first",
        "st_perfect": "Perfect games",
        "st_perfect_sub": "of {games} games with achievements",
        "st_started": "Started",
        "st_started_sub": "games with at least one achievement",
        "st_ach_avg": "Average completion",
        "st_ach_avg_sub": "over all games with achievements",
        "st_buckets": "Playtime distribution",
        "st_top_played": "Most played",
        "st_worst": "Most expensive hours",
        "st_closest": "Almost at 0.00 €/h",
        "st_col_name": "Name",
        "st_col_hours": "Hours",
        "st_col_price": "Price",
        "st_col_per_hour": "€/h",
        "st_bucket_never": "never",
        "st_bucket_lt1": "< 1 h",
        "st_bucket_h1_5": "1–5 h",
        "st_bucket_h5_20": "5–20 h",
        "st_bucket_h20_100": "20–100 h",
        "st_bucket_h100": "100+ h",
        "st_kind_game": "games",
        "st_kind_free": "free",
        "st_kind_app": "tools",
        "st_kind_extra": "extra",
        "lib_ctx_start_playtime": "▶ Idle this game now",
        "lib_ctx_start_ach": "🏆 Unlock achievements for this game now",
        "lib_ctx_requeue_ach": "↻ Re-check for achievements",
        "lib_ctx_retry_protected": "🔁 Retry this protected title",
        "lib_ctx_requeued_ach": "Re-queued for achievements: {name}",
        "lib_ctx_copy_appid": "📋 Copy AppID ({appid})",
        "lib_ctx_ach_view": "🏆📊 Achievements & stats (unlock, lock, edit values) …",
        "achv_title": "Achievements – {name}",
        "achv_loading": "Reading the achievements of {name} from Steam … (Steam shows the game as running for a few seconds)",
        "achv_hint": "Select one or more rows (Ctrl / Shift + click) and unlock or lock them again. 🔒 = protected: only the game's server may change it, Steam ignores the app. Achievements stay off in the automatic runs – this window only changes what you select.",
        "achv_search": "Search:",
        "achv_show_all": "All",
        "achv_show_unlocked": "Unlocked",
        "achv_show_locked": "Locked",
        "achv_col_state": "",
        "achv_col_display": "Achievement",
        "achv_col_desc": "Description",
        "achv_col_when": "Unlocked on",
        "achv_col_percent": "Players",
        "achv_hidden": "(hidden achievement)",
        "achv_summary": "{name}: {got} of {total} unlocked · {protected} protected",
        "achv_none": "{name} has no achievements (or Steam did not send any).",
        "achv_error": "Steam did not answer: {error}",
        "achv_nothing_selected": "Nothing to change: select achievements that are not in that state yet (protected ones are left out).",
        "achv_confirm_unlock": "Unlock {n} achievement(s) of {name}? Steam saves this on your profile right away.",
        "achv_confirm_lock": "Lock {n} achievement(s) of {name} again? The unlock date is lost; Steam saves this right away.",
        "achv_saving": "Saving the change on Steam …",
        "achv_changed": "{name}: {ok} of {n} achievement(s) changed.",
        "achv_unlock": "✓ Unlock selected",
        "achv_lock": "✗ Lock selected again",
        "achv_reload": "↻ Reload",
        "achv_tab_ach": "🏆 Achievements",
        "achv_tab_stats": "📊 Stats",
        "achv_select_all": "Select all shown",
        "achv_select_invert": "Invert selection",
        "achv_select_none": "Select none",
        "stats_hint": "Double-click a value (or select a row and press Enter) to type a new one. Nothing goes to Steam until you press \"Save changes\". 🔒 = protected (server-only), ⤒ = may only grow, ⌀ = average rate (read-only). Every rule below can be switched off in Settings → Stats & achievement editor.",
        "stats_loading": "Reading the stats of {name} from Steam …",
        "stats_none": "{name} has no editable stats in Steam's local schema cache. Start the game once (or open its achievement page in Steam) so Steam downloads it, then reload.",
        "stats_disabled": "The stats editor is switched off (Settings → Stats & achievement editor).",
        "stats_summary": "{name}: {total} stats · {changed} changed, not saved yet",
        "stats_show_all": "All",
        "stats_show_changed": "Changed",
        "stats_show_nondefault": "Not default",
        "stats_col_flags": "",
        "stats_col_display": "Stat",
        "stats_col_name": "API name",
        "stats_col_value": "Value",
        "stats_col_new": "New value",
        "stats_col_default": "Default",
        "stats_col_range": "Allowed range",
        "stats_edit_title": "Change stat",
        "stats_edit_prompt": "{display} ({name})\nCurrent value: {value}\nType: {kind} · allowed: {range}\n\nNew value:",
        "stats_bad_value": "\"{text}\" is not a valid {kind} value.",
        "stats_readonly": "{display} cannot be changed here ({reason}).",
        "stats_save": "💾 Save changes",
        "stats_discard": "Discard changes",
        "stats_set_default": "Selected → default",
        "stats_add": "Add to selected …",
        "stats_add_prompt": "Add this amount to every selected stat (negative = subtract):",
        "stats_restore": "⟲ Restore backup …",
        "stats_open_backups": "Backup folder",
        "stats_reset_all": "⚠ Reset all stats …",
        "stats_nothing": "No changes to save.",
        "stats_blocked_only": "None of the changes can be sent:\n{lines}",
        "stats_confirm": "Send {n} change(s) of {name} to Steam?\n\n{lines}",
        "stats_confirm_blocked": "\n\nNot sent ({m}):\n{lines}",
        "stats_saving": "Saving the stats on Steam …",
        "stats_changed": "{name}: {ok} of {n} stat(s) changed.",
        "stats_backup_saved": "Backup of the old values: {path}",
        "stats_no_backups": "No backups for this game yet.",
        "stats_backup_pick": "Choose a backup (newest first). Its values become your pending changes – check them and press \"Save changes\".",
        "stats_backup_row": "{when} · {count} values · {reason}",
        "stats_backup_none_differ": "The stats already have exactly these values.",
        "stats_reset_confirm": "Reset EVERY stat of {name} to its default value?{ach}\n\nSteam saves this right away. A backup of the current values is written first (if switched on).",
        "stats_reset_confirm_ach": "\nAll achievements of the game are locked again as well!",
        "stats_reset_done": "{name}: all stats reset.",
        "stats_reset_failed": "{name}: Steam refused the reset.",
        "stats_reason_unknown": "unknown stat",
        "stats_reason_avgrate": "average rate, read-only",
        "stats_reason_protected": "protected (server-only)",
        "stats_reason_below_min": "below the minimum",
        "stats_reason_above_max": "above the maximum",
        "stats_reason_increment_only": "may only grow",
        "stats_reason_max_change": "bigger jump than the game allows at once",
        "stats_reason_big_percent": "very big change (in %)",
        "stats_reason_big_absolute": "very big change",
        "stats_reason_unchanged": "same as now",
        "stats_kind_int": "whole number",
        "stats_kind_float": "decimal number",
        "stats_kind_avgrate": "average rate",
        "stats_range_any": "any",
        "editor_group": "Stats & achievement editor",
        "editor_intro": "Settings for the window behind \"Achievements & stats …\" (right-click a game in the library). Nothing here is a rule you must follow: every safety net can be switched off. The preset values are the recommended ones.",
        "editor_section_stats": "Stats",
        "editor_section_safety": "Safety nets (recommended: all on)",
        "editor_section_warn": "Warnings and confirmation",
        "editor_section_backup": "Backups and reset",
        "editor_section_ach": "Achievements",
        "stats_editor_enabled": "Show the stats tab",
        "stats_show_protected": "List protected stats",
        "stats_show_avgrate": "List average-rate stats",
        "stats_float_decimals": "Decimal places:",
        "stats_respect_limits": "Keep values inside the game's minimum/maximum",
        "stats_respect_increment_only": "Never lower stats that may only grow",
        "stats_respect_max_change": "Warn when a jump is bigger than the game allows at once",
        "stats_edit_protected": "Also send protected (server-only) stats – Steam usually ignores them",
        "stats_confirm_label": "Ask before saving:",
        "stats_confirm_always": "always (recommended)",
        "stats_confirm_warnings": "only when there are warnings",
        "stats_confirm_never": "never",
        "stats_warn_percent": "Warn when a value changes by more than (%):",
        "stats_warn_absolute": "Warn when a value changes by more than:",
        "stats_warn_hint": "0 = this warning is off. Warnings never block – they only show up in the confirmation.",
        "stats_backup": "Write a backup of the old values before every change",
        "stats_backup_keep": "Backups kept per game (0 = all):",
        "stats_save_wait_seconds": "Stay connected after saving (seconds):",
        "stats_reset_enabled": "Show the \"Reset all stats\" button",
        "stats_reset_achievements_too": "The reset also locks every achievement again",
        "achv_confirm": "Ask before unlocking or locking achievements",
        "achv_fetch_percent": "Load the worldwide unlock rates (\"Players\" column)",
        "achv_allow_protected": "Also try protected achievements – Steam usually ignores them",
        "achv_default_filter": "Achievement list shows at start:",
        "single_playtime_started": "Started single playtime run: {name}",
        "single_playtime_queued_front": "Moved to front of playtime queue: {name}",
        "single_ach_started": "Started single achievements run: {name}",
        "single_ach_queued_front": "Moved to front of achievements queue: {name}",
        "single_already_running": "{name} is already running.",
        "free_ctx_claim_now": "➕ Claim this package now",
        "free_single_claiming": "Claiming {name} …",
        "free_single_ok": "✔ Added {name} to your Steam library!",
        "free_single_owned": "● {name} is already in your Steam library.",
        "free_single_cooldown": "⏸ Steam cooldown active while claiming {name}: {detail}",
        "free_single_failed": "✖ Could not claim {name}: {detail}",
        "free_single_already_busy": "{name} is already being claimed.",
        "row_excluded": "⛔ excluded",
        "row_filtered": "– filtered out",
        "overall_text": "{percent} %  ·  {done} of {total} titles done  ·  {all} in the library",
        "library_loading": "Loading your library …",
        "library_missing": "Library not loaded yet – make sure Steam is installed (or enter an API key under Settings) and click Reload.",
        "loaded_detail": "{count} titles loaded: {game} games, {free} free, {app} apps/tools, {extra} own AppIDs.",
        "group_library": "Library & data folder",
        "extra_appids": "Own AppIDs",
        "hint_extra_appids": "anything else you want to idle",
        "steam_path": "Steam folder",
        "hint_steam_path": "empty = find automatically",
        "ach_only": "🏆 Achievements only",
        "state_saving": "💾 saving",
        "confirm_ach_only": "Achievements-only mode unlocks achievements of every game in your library that has any (except the exclusion list). No playtime is idled.\n\n{pacing}\n\nThis shows up on your Steam profile and is hard to undo. Continue?",
        "pacing_summary_all_instant": "Mode: {par} at once, all achievements at once per game.",
        "pacing_summary_custom": "Mode: {par} at once, up to {max} per game, {delay} between unlocks.",
        "pacing_all": "all",
        "pacing_instant": "instant (0 s)",
        "pacing_every": "1 every {sec} s",
        "ach_started": "Achievements only: {todo} games, {parallel} at the same time. Skipped: {no_stats} without achievements, {done} already handled.",
        "ach_nothing": "Nothing to do – every game with achievements is already handled or excluded.",
        "ach_summary": "Achievements unlocked in this run: {count}",
        "language": "Language",
        "language_restart": "The new language is used after the program is restarted.",
        "show": "Show list",
        "test": "Test (2 min)",
        "stop": "Stop",
        "reset": "Reset done lists",
        "status": "Running: {running}   Done: {done}   Total: {total}",
        "idle": "Ready.",
        "loading": "Loading your library from Steam …",
        "loaded": "{count} games in your library.",
        "list_title": "Games to idle",
        "list_summary": "{todo} games to idle · estimated total time: {duration}\nSkipped: {done} already done, {excluded} excluded, {playtime} already at the target",
        "duration": "{days} d {hours} h",
        "invalid": "Please check these fields: {fields}",
        "dll_missing": "The Steamworks library (steam_api64.dll / libsteam_api.dylib / libsteam_api.so) was not found automatically. Install a Steam game matching your OS/architecture or copy the library into your data folder.",
        "confirm_reset": "Forget which games are already done (playtime and achievements)?",
        "reset_done": "Done list cleared.",
        "started": "Started: {todo} games, {parallel} at the same time, {hours} h each.",
        "stopping": "Stopping all games …",
        "stopped": "All games stopped.",
        "finished": "All games are finished. 🎉",
        "nothing": "Nothing to do – every game is done, excluded or already at the target.",
        "confirm_quit": "Games are still running. Stop them and quit?",
        "test_started": "Test started: AppID {appid} for 2 minutes.",
        "busy": "A run is already in progress.",
        "save": "Settings saved.",
        "autostart": "Start with the PC (at sign-in)",
        "autostart_resume": "then carry on idling",
        "autostart_minimized": "minimized",
        "autostart_delay": "s wait after Steam starts",
        "autostart_hint": "Like a hotel wake-up call: the system starts this app when you sign in. With \"carry on idling\" it waits until Steam runs (plus the wait time for the Steam sign-in) and restarts Playtime and/or Achievements if they were running before the restart. The Stop button clears that; closing the window does not. Only for your user account, no administrator rights needed.",
        "autostart_on": "Autostart switched on: the app starts when you sign in.",
        "autostart_off": "Autostart switched off.",
        "autostart_failed": "Autostart could not be changed: {error}",
        "autostart_waiting": "Started automatically – waiting for Steam (then {delay} s) to carry on idling …",
        "autostart_no_steam": "Started automatically, but Steam did not start within 15 minutes – nothing was resumed.",
        "autostart_resumed": "Carrying on after the restart: {modes}",
        "autostart_mode_playtime": "Playtime",
        "autostart_mode_achievements": "Achievements",
        "close_action_label": "Window X button:",
        "close_action_ask": "Ask every time",
        "close_action_tray": "Keep running next to the clock",
        "close_action_quit": "Quit the program",
        "minimize_to_tray": "Minimize button also hides next to the clock",
        "remember_window": "Remember window position (monitor, size, maximized/fullscreen)",
        "close_action_hint": "Like a shop that only pulls down the shutter: with \"Keep running next to the clock\" the X only hides the window – idling carries on and a small icon sits in the notification area at the bottom right of the taskbar (maybe behind the ^ arrow). Left click on it = small overview, double click = open window, right click = menu with Start/Stop and Quit. F11 switches fullscreen on/off. With \"Remember window position\" the app opens on the same monitor, at the same spot and size, maximized or fullscreen like last time; if that monitor is gone it appears on your main monitor instead.",
        "close_action_hint_notray": "On this system there is no notification-area icon: \"Keep running next to the clock\" minimizes the window to the taskbar instead, idling carries on. F11 switches fullscreen on/off. With \"Remember window position\" the app opens at the same spot and size, maximized or fullscreen like last time.",
        "close_ask_title": "Close or keep running?",
        "close_ask_text": "Should the program keep working in the background? It then sits as a small icon next to the clock (bottom right, maybe behind the ^ arrow) – click it for an overview, right-click for the menu with \"Quit\".",
        "close_ask_tray": "Keep running next to the clock",
        "close_ask_quit": "Quit",
        "close_ask_cancel": "Cancel",
        "close_ask_remember": "Remember my choice (can be changed in Settings → Extras)",
        "tray_mode_playtime": "⏱ Playtime",
        "tray_mode_achievements": "🏆 Achievements",
        "tray_mode_free": "🎁 Free Packages",
        "tray_state_running": "running",
        "tray_state_standby": "standby",
        "tray_state_off": "off",
        "tray_pt_detail": "{done} / {total} games done · {active}/{slots} slots",
        "tray_ach_detail": "{unlocked} / {total} achievements · {active}/{slots} slots",
        "tray_free_detail": "{claimed} / {total} claimed · {waiting} waiting",
        "tray_eta": "about {eta} left",
        "tray_all_off": "nothing running",
        "tray_open": "Open window",
        "tray_quit": "Quit",
        "tray_panel_hint": "Double click the icon: open window · right click: menu",
        "tray_pill_active": "ACTIVE",
        "tray_pill_idle": "IDLE",
        "tray_show_overview": "Show overview",
        "tray_start_playtime": "Start Playtime",
        "tray_stop_playtime": "Stop Playtime",
        "tray_start_achievements": "Start Achievements …",
        "tray_stop_achievements": "Stop Achievements",
        "tray_confirm_achievements": "Really start unlocking achievements? Unlocked achievements cannot be locked again by this program.",
        "tray_hint_bubble": "Still running here next to the clock. Click for an overview, right-click for \"Quit\".",
        "tray_hidden_log": "Window hidden – the program keeps running in the notification area (icon next to the clock).",
        "check_updates": "Check for a newer version of this app on start",
        "refund_guard": "Refund protection: do not idle games that are still refundable",
        "refund_guard_days": "days in the library",
        "refund_guard_hours": "hours played",
        "refund_guard_hint": ("Steam refunds a game bought less than 14 days ago with less than 2 hours played. "
                              "Idling would quietly use up that right, so such games wait until the time is over. "
                              "Steam does not tell apps the purchase date, so the app counts from the day it first "
                              "saw the game in your library (the first scan counts everything as old). Free licenses, "
                              "tools and extra AppIDs are never held back. Starting one game by hand still works."),
        "refund_held": ("Refund protection: {count} game(s) wait (less than {hours} h played, in the library for less "
                        "than {days} days): {names}"),
        "remote_group": "📱 Phone remote (iPhone & Android)",
        "remote_enable": "Turn on the phone remote",
        "remote_port": "Port",
        "remote_active": "● Active",
        "remote_off": "● Off",
        "remote_code": "Code",
        "remote_new_code": "New code",
        "remote_otp_password": "Password for one-time codes …",
        "remote_otp_intro": "Since 1.2.2 the phone app sends a one-time code with every request (like an authenticator app, new every 30 seconds) instead of the 8-character code. The codes are made from this password. A random one is made with every new code; here you can generate a new one (128 characters) or type your own (16 to 128 visible characters, no spaces). Afterwards every phone has to scan the QR code again.",
        "remote_otp_current": "Current password: {n} characters (kept encrypted in config.json on Windows).",
        "remote_otp_show": "Show password",
        "remote_otp_length": "{n} characters",
        "remote_otp_bad_short": "at least 16",
        "remote_otp_bad_long": "at most 128",
        "remote_otp_bad_chars": "only visible characters, no spaces or umlauts",
        "remote_otp_generate": "Generate (128 characters)",
        "remote_otp_use": "Use this password",
        "remote_otp_confirm": "Use the new password?\n\nEvery paired phone is disconnected and has to scan the QR code again.",
        "remote_new_code_confirm": "Create a new code?\n\nAll connected phones are disconnected and have to enter the new code or scan the QR code again.",
        "remote_kind_home": "home network (Wi-Fi)",
        "remote_kind_tailscale": "Tailscale (on the go)",
        "remote_kind_other": "other network",
        "remote_no_address": "No network address found – is the PC connected to Wi-Fi/LAN?",
        "remote_port_busy": "Port {port} is in use (is the other Steam Idle app running with its remote?).",
        "remote_log_started": "Phone remote active on port {port} ({ips}).",
        "remote_log_stopped": "Phone remote turned off.",
        "remote_tls": "Encrypt (HTTPS)",
        "remote_renew": "New certificate:",
        "remote_renew_never": "never",
        "remote_renew_start": "at every program start",
        "remote_renew_interval": "every",
        "remote_unit_days": "days",
        "remote_unit_weeks": "weeks",
        "remote_fp": "Fingerprint",
        "remote_tls_hint": "The phone app checks this fingerprint (it is part of the QR code), so nobody can pretend to be this PC. Paired phones take a new certificate over by themselves. A browser shows a warning once per certificate because the PC made it itself – that is expected. \"New code\" signs out every phone.",
        "remote_log_cert_new": "New certificate for the phone remote (fingerprint {fp}).",
        "remote_tls_failed": "Encryption could not start ({error}) – the remote runs without it.",
        "remote_source_api": "Steam Web API + Steam folder",
        "remote_source_local": "Steam folder (local mode)",
        "remote_msg_pt_started": "⏱ Playtime is starting.",
        "remote_msg_pt_stopped": "⏹ Playtime stopped.",
        "remote_msg_ach_started": "🏆 Achievements are starting.",
        "remote_msg_ach_stopped": "⏹ Achievements stopped.",
        "remote_msg_free_started": "🎁 Free Packages started.",
        "remote_msg_free_stopped": "⏹ Free Packages stopped.",
        "remote_msg_loading": "The library is already loading…",
        "remote_msg_reload": "↻ Reloading the library…",
        "remote_msg_slots": "Playtime games at once: {n}",
        "remote_msg_game_started": "▶ {name} started.",
        "remote_msg_game_stopped": "⏹ {name} stopped.",
        "check_updates_now_btn": "🔄 Check for updates now",
        "update_current": "Installed: v{version} ({edition})",
        "update_title": "Update",
        "update_available": "Steam Idle Automation v{version} ({edition}) is available – you have v{current}.",
        "update_available_log": "Update available: Steam Idle Automation v{version} ({edition}).",
        "update_none": "You have the newest version: v{version} ({edition}).",
        "update_failed": "Could not check or download the update: {error}",
        "update_no_notes": "No release notes for this edition.",
        "update_install_btn": "⬇ Update now",
        "update_open_page_btn": "Open download page",
        "update_later_btn": "Later",
        "update_downloading": "Downloading the setup…",
        "update_portable_hint": "This copy was not installed with the Setup (portable or source). Download the new version from the download page.",
        "update_auto_download": "Load a new version in the background and switch to it with one click – no Setup, running games keep going",
        "update_btn_ready": "⟳ Update to v{version} now",
        "update_downloading_zip": "Loading the update…",
        "update_ready_log": "Version {version} is downloaded – click “Update now” at the top whenever it suits you.",
        "update_now_btn": "⟳ Update now",
        "update_self_hint": "Updates in a few seconds without a Setup: the program swaps its own files and starts again.",
        "update_self_hint_games": "Updates in a few seconds without a Setup: the program swaps its own files and starts again. The {count} running game(s) keep running and are taken over by the new version.",
        "update_onefile_hint": "This Portable .exe becomes a program folder next to it: {folder}. Later updates then go even faster; the old .exe is deleted.",
        "update_applying": "Updating to v{version}…",
        "update_apply_failed": "The update could not be applied – the current version stays as it is.\n\n{error}",
        "update_admin_hint": "The program is installed for all users. Windows therefore asks once whether it may make changes – please answer “Yes”.",
        "update_admin_declined": "You answered the Windows question with “No”. Nothing was changed and running games keep running. You can try again at any time.",
        "update_restart_failed": "The new version is in place but could not be started. Please start it yourself:\n{path}\n\n{error}",
        "update_done_log": "Updated: v{old} → v{version}.",
        "update_games_kept": "{count} game(s) kept running through the update.",
        "update_adopted": "Taken over from the previous version: {count} running game(s) ({games}).",
        "takeover_row": "{count} game(s) keep running and are being taken over from the previous version …",
        "cleanup_steam_leftovers": "Automatically clean Steam leftovers for uninstalled games (empty shader cache & registry)",
        "cleanup_now_btn": "🧹 Clean Steam leftovers now",
        "restart_steam_btn": "🔄 Restart Steam",
        "col_filter_placeholder": "🔍 search",
        "col_filter_hint": "🔍 Each column has its own search box: type text, \"!demo\" hides matches, \">20\" / \"<5\" / \"5..10\" compare numbers, \"a | b\" finds either. Esc empties a box.",
        "steam_installed_hint": "ℹ️ Tip: After idling, Steam's running UI may temporarily show uninstalled games as 'installed' (0 bytes on disk, Uninstall does nothing). Restarting Steam resets the display immediately.",
        "steam_installed_log_hint": "Tip: If Steam still shows uninstalled games as 'installed', use Settings → Restart Steam to reset the display.",
        "cleanup_done": "Steam cleanup finished: removed {shader} empty shader cache folders and {reg} orphaned registry keys (installed games untouched).",
        "cleanup_nothing": "No Steam leftovers found – everything is already clean.",
        "cleanup_auto_log": "Auto-cleaned Steam leftovers for uninstalled apps ({shader} shader cache, {reg} registry).",
        "steam_not_found": "Steam installation folder was not found. Set the Steam folder under Settings.",
        "confirm_restart_steam": "Gracefully close and restart the Steam client now to reset its library display? (You will stay signed in.)",
        "restarting_steam": "Restarting Steam …",
        "restart_steam_ok": "Steam was restarted cleanly.",
        "restart_steam_timeout": "Steam did not finish closing in time – please restart Steam manually.",
        "restart_steam_unsupported": "Automatic Steam restart is only supported on Windows.",
        "restart_steam_error": "Could not restart Steam – please restart Steam manually.",
        # Free Packages & Auto-Pipeline
        "free_start": "▶ Start",
        "free_stop": "■ Stop",
        "free_preview_btn": "⚡ Load ALL",
        "free_scan_stop_btn": "⏸ Pause scan",
        "free_rescan_btn": "🔄 Rescan",
        "free_reload_title": "🔄 Reload Free Packages",
        "free_reload_intro": "Search the whole Steam Store again from zero. What should be wiped first?",
        "free_reload_opt_search": "Search cache (list, total and achievement counts)",
        "free_reload_opt_details": "App-details cache (prices, base games)",
        "free_reload_opt_auto_skips": "Automatic skips (costs money, base game missing, no free package …) – checked again",
        "free_reload_opt_manual_skips": "My own skips (right-click → skip)",
        "free_reload_keep_note": "Titles that were already added always stay. Your choice is remembered for next time.",
        "free_reload_ok": "🔄 Reload",
        "free_reload_cancel": "Cancel",
        "free_rescan_wiped": "🔄 Reload: Free Packages caches deleted ({files} files) – searching the whole Store again from zero. {skips} skips were reset and get checked again; added titles stay.",
        "free_import_btn": "📋 SteamDB…",
        "free_clear_history_btn": "🗑 Reset",
        "free_card_matches": "Loaded / Total",
        "free_card_claimed": "Added",
        "free_card_skipped": "Skipped",
        "free_card_phase": "Phase / Cooldown",
        "free_group_filter": "Detailed search & filter (Steam Store + SteamDB import)",
        "free_presets": "Quick presets:",
        "free_preset_all": "📦 ALL packages",
        "free_preset_no_demos": "🎮 All without Demos",
        "free_preset_no_demos_ach": "🏆 No Demos + Achievements",
        "free_preset_games_ach": "🎯 Games + Achievements",
        "free_types": "Types:",
        "free_type_games": "Games",
        "free_type_demos": "Demos",
        "free_type_dlc": "DLCs",
        "free_type_software": "Software / Tools",
        "free_type_soundtracks": "Soundtracks",
        "free_type_mods": "Mods",
        "free_features": "Options:",
        "free_only_achievements": "Only with Steam Achievements",
        "free_only_trading_cards": "Only with Trading Cards",
        "free_skip_owned": "Skip already owned",
        "free_checks": "Checks:",
        "free_owned_from_steam": "Owned games from Steam account",
        "free_precheck": "Pre-check (base game, region)",
        "free_skip_ignored": "Leave out ignored games",
        "free_only_wishlist": "Only wishlist",
        "free_only_promos": "Only giveaways (-100 %)",
        "pause_when_playing": "Pause while I play a game myself (idling stops, and goes on when the game is closed)",
        "pause_ignore": "Not counted as playing",
        "hint_pause_ignore": "AppIDs, e.g. tools that always run",
        "steam_library": "Steam library",
        "steam_library_steamclient": "Steam's own steamclient64.dll (recommended)",
        "steam_library_game": "Debug: a game's steam_api64.dll (else Steam's own)",
        "hint_steam_library": "Steam's own library needs no installed game – the game DLL is only for troubleshooting",
        "play_paused": "You are playing {games} – idling is paused and goes on when you close the game.",
        "play_paused_status": "Paused: you are playing {games}",
        "play_resumed": "Your game was closed – idling goes on.",
        "cards_open": "Trading cards",
        "cards_parallel": "Games at the same time:",
        "cards_check_minutes": "Check every (minutes):",
        "cards_col_name": "Game",
        "cards_col_appid": "AppID",
        "cards_col_drops": "Drops left",
        "cards_col_hours": "Hours",
        "cards_loading": "Reading your badges page …",
        "cards_start": "Start farming",
        "cards_stop": "Stop farming",
        "cards_on": "Card farming started ({n} game(s) at a time, check every {minutes} min).",
        "cards_stopping": "Card farming is stopping …",
        "cards_round": "Card farming: {games} game(s) with {drops} drop(s) left.",
        "cards_started_one": "Card farming: {name} started ({drops} drop(s) left).",
        "cards_finished_one": "Card farming: {name} has no drops left and was stopped.",
        "cards_start_failed": "Card farming: {name} could not be started: {error}",
        "cards_auth": "Steam Community does not see your login. Log in again in the Free Packages tab.",
        "cards_error": "Card farming: {error}",
        "cards_all_done": "Card farming finished: no card drops left.",
        "keys_open": "Redeem keys …",
        "wish_open": "Wishlist …",
        "storage_win_open": "💾 Disk space & installs …",
        "save_open": "🗂 Savegames …",
        "coll_open": "🏷 Tidy collections …",
        "coll_title": "Tidy up library (Steam collections)",
        "coll_hint": "Optional: builds extra Steam collections from rules you pick. Your own collections and sorting are never touched – the app only writes and removes collections it created itself (they start with the prefix below). Steam must be closed while writing; every write makes a backup first.",
        "coll_rules": "Rules:",
        "coll_rule_tag": "Main store genre (Action, Strategy …)",
        "coll_rule_playtime": "Playtime (never / < 1 h / 1–10 h / > 10 h)",
        "coll_rule_installed": "Installed on this PC",
        "coll_rule_kind": "Free licenses / apps & tools",
        "coll_rule_done": "All achievements unlocked",
        "coll_prefix": "Name prefix:",
        "coll_preview": "Preview",
        "coll_write": "Write to Steam",
        "coll_remove": "Remove app collections",
        "coll_restore": "Restore backup …",
        "coll_close": "Close",
        "coll_col_name": "Collection",
        "coll_col_count": "Games",
        "coll_col_state": "Action",
        "coll_state_new": "new",
        "coll_state_update": "update",
        "coll_state_delete": "remove",
        "coll_state_user": "yours (untouched)",
        "coll_loading": "Loading genres from the Steam store …",
        "coll_summary": "{w} app collections ({g} entries), {d} to remove · {u} of your own stay untouched",
        "coll_need_games": "Load the game list first (Overview › Load list).",
        "coll_no_steam": "Steam folder or Steam account not found.",
        "coll_no_folder": "No Steam collection file found for account {acc}. Open Steam once with this account.",
        "coll_steam_running": "Steam is running. Please close Steam completely first – otherwise it overwrites the collections.",
        "coll_confirm_write": "Write {w} app collections and remove {d} old ones?\nYour own collections stay untouched. A backup is made first.",
        "coll_done_write": "Done: {w} written, {d} removed. Backup: {path}\nStart Steam – the collections show up in the library.",
        "coll_confirm_remove": "Remove all {n} collections created by this app?\nGames stay in your library; your own collections stay untouched.",
        "coll_nothing": "Nothing to remove.",
        "coll_no_backup": "No backup yet.",
        "coll_confirm_restore": "Restore the backup from {when}?\nThis replaces the current collection file (including changes made since then).",
        "coll_done_restore": "Backup restored ({n} files).",
        "coll_err": "Could not write: {err}",
        "coll_pt_never": "Never played",
        "coll_pt_under1": "Under 1 hour",
        "coll_pt_1to10": "1–10 hours",
        "coll_pt_over10": "Over 10 hours",
        "coll_installed": "Installed",
        "coll_kind_free": "Free licenses",
        "coll_kind_app": "Apps & tools",
        "coll_done": "100 % achievements",
        "save_title": "Savegames (Steam Cloud)",
        "save_col_source": "Source",
        "cache_name_ludusavi_manifest": "Ludusavi savegame paths",
        "cache_intro": "Everything the app remembers from Steam so that it does not have to ask again – all in one place. Think of it as the app's notepad: whatever is written here can always be loaded from Steam again, so deleting it never loses progress. Your settings and your progress are NOT in here.",
        "cache_sec_where": "Where the caches live",
        "cache_sec_catalog": "Steam catalog – every app on Steam",
        "cache_sec_profile": "Steam-profile check – which games the Steam profile counts",
        "cache_sec_stats": "Catalog statistics",
        "cache_sec_table": "All caches at a glance (click a row for an explanation)",
        "cache_advanced": "Advanced: refresh rules, single caches, speed",
        "catalog_status_ready_short": "Catalog: {apps} apps, {ach} of them with achievements – complete.",
        "profile_scope_label": "Check:",
        "profile_scope_library": "only my library",
        "profile_scope_catalog": "my library first, then the rest of the Steam catalog (recommended)",
        "profile_catalog_off_catalog": "Rest of Steam: not checked – the Steam catalog is off.",
        "profile_catalog_off_scope": "Rest of Steam: not checked – \"only my library\" is selected.",
        "profile_catalog_wait": "Rest of Steam: waits until the Steam catalog is loaded.",
        "profile_catalog_done": "Rest of Steam: all {total} games with achievements checked – {limited} are not counted by Steam.",
        "profile_catalog_running": "Rest of Steam: {done} of {total} games checked ({limited} not counted by Steam) · about {left} left.",
        "profile_catalog_waits_library": "Rest of Steam: {done} of {total} games checked ({limited} not counted by Steam) · continues as soon as your library is through · about {left} left.",
        "profile_scan_explain": "This is ONE check in two stages, not two checks at the same time: first your own games (first line), then every other game on Steam with achievements (second line) – like a census that counts your own street first and then the rest of the country. The second stage is only needed for the catalog statistics and the achievement potential of free packages; for the profile number in the Achievements tab \"only my library\" is enough. Answers stay fresh for at least 7 days, even if a shorter refresh rule is set – otherwise the check would start over at your library again before it ever reached the rest of Steam.",
        "profile_delay_label": "Pause between two store pages of the profile check (seconds, recommended: 2):",
        "profile_delay_hint": "Shorter = faster, but Steam answers \"too many requests\" sooner, and then the app has to wait 60 seconds anyway. Longer = gentler. 2 seconds (plus about half a second for loading) ≈ 1,400 games per hour, about two days for the whole catalog.",
        "cache_rule_profile_hint": "Exception: the Steam-profile check keeps its answers for at least 7 days, whatever the rule says – one full run through the catalog takes about two days.",
        "cache_desc_steam_catalog": "a list of every app on Steam with type, price and number of achievements. Fills itself in the background: about half an hour the first time, after that only new and changed apps. Free Packages and the statistics read from it.",
        "cache_desc_profile_features_cache": "one answer per game: does the Steam profile count its achievements or not (\"Steam is learning about this game\"). Filled by the profile check, one store page at a time; answers are kept for at least 7 days.",
        "cache_desc_free_cache": "the free packages the store search found, per type (games, DLC, software …). Filled by the search in the Free Packages tab; a refresh searches the store again and the list stays.",
        "cache_desc_appdetails_cache": "filled only ON DEMAND while claiming free packages, and only for apps the Steam catalog cannot answer (e.g. the base game of a mod). With the catalog on it therefore stays small – a few dozen entries are normal, not an error. A refresh rule only marks the entries as old; nothing is downloaded until a claim needs it.",
        "cache_desc_prices_cache": "current and lowest-ever prices. Fills on demand for the price target, and for the whole catalog when \"prices for the whole catalog\" is on.",
        "cache_desc_store_tags_cache": "the main store tag of your games, used to sort them into Steam collections. Fills on demand when collections are tidied up.",
        "cache_desc_license_kinds_cache": "what each of your licences is (game, demo, DLC, software …), used by the licence clean-up. Fills on demand.",
        "cache_desc_ludusavi_manifest": "where games keep their savegames (from the Ludusavi project). Downloaded once; a refresh only asks GitHub whether a newer version exists.",
        "lud_group": "Save places beyond Steam Cloud (Ludusavi database)",
        "lud_enable": "Use the Ludusavi database (save folders, settings, registry keys)",
        "lud_scope": "Check:",
        "lud_scope_library": "every game of the library (recommended)",
        "lud_scope_installed": "only installed games",
        "lud_scope_cloud": "only Steam Cloud folders",
        "lud_status_none": "Database not downloaded yet – it is loaded the first time the list is filled (about 18 MB).",
        "lud_status": "Database: {n} Steam games with known save places · as of {date}",
        "lud_advanced": "Advanced",
        "lud_opt_save": "Places tagged \"save\" (recommended)",
        "lud_opt_config": "Places tagged \"config\" – settings, key bindings (recommended)",
        "lud_opt_untagged": "Places without a tag (recommended)",
        "lud_opt_other_os": "Also check places listed for another operating system",
        "lud_opt_proton": "Linux: look inside Proton prefixes (recommended)",
        "lud_opt_registry": "Windows: back up and restore registry keys (recommended)",
        "lud_opt_cloud": "Also back up Steam's own cloud folder (recommended)",
        "lud_opt_max_files": "Safety brake – at most files per game:",
        "lud_opt_max_mb": "at most MB per game:",
        "lud_opt_roots": "More game folders (<root>, separated by ;):",
        "lud_opt_url": "Manifest address (https only):",
        "lud_license": "Save paths: {text}. The database is downloaded from GitHub and kept in the cache; it is not part of this app.",
        "lud_update_btn": "Update database",
        "lud_force_btn": "Download completely again",
        "lud_import_btn": "Load manifest file…",
        "lud_project_btn": "Ludusavi Manifest (GitHub)",
        "lud_source_btn": "PCGamingWiki",
        "lud_downloading": "Looking for a new Ludusavi database …",
        "lud_busy": "An update of the database is already running.",
        "lud_updated": "Ludusavi database updated: {n} Steam games with known save places.",
        "lud_unchanged": "Ludusavi database is up to date ({n} Steam games).",
        "lud_update_failed": "Ludusavi database could not be loaded: {detail}",
        "lud_imported": "Manifest file loaded: {n} Steam games.",
        "lud_searching": "Looking for save places … {done}/{total} games",
        "lud_source_cloud": "Steam Cloud",
        "lud_source_ludusavi": "Ludusavi",
        "lud_source_both": "Cloud + Ludusavi",
        "lud_places_btn": "Show places",
        "lud_places_title": "Save places – {name}",
        "lud_col_kind": "Kind",
        "lud_col_path": "Path on this PC",
        "lud_col_portable": "Portable form",
        "lud_col_files": "Files",
        "lud_col_size": "Size",
        "lud_kind_cloud": "Cloud folder",
        "lud_kind_file": "File",
        "lud_kind_dir": "Folder",
        "lud_kind_registry": "Registry",
        "lud_too_big": "Not backed up: {name} ({appid}) is larger than the safety brake allows ({detail}). Raise it under Advanced if this is right.",
        "lud_restore_skipped": "{n} files skipped (their place does not exist on this PC).",
        "save_dir": "Backup folder",
        "save_dir_pick": "Choose …",
        "save_keep": "Keep per game",
        "save_keep_hint": "(0 = keep all; safety backups before a restore are never deleted)",
        "save_tab_backups": "Backups",
        "save_col_name": "Game",
        "save_col_appid": "AppID",
        "save_col_files": "Files",
        "save_col_size": "Size",
        "save_col_modified": "Last change",
        "save_col_account": "Account",
        "save_col_created": "Created",
        "save_col_tag": "Kind",
        "save_tag_manual": "Backup",
        "save_tag_before-restore": "Before restore",
        "save_loading": "Reading saves …",
        "save_summary": "{n} games with cloud saves ({size}), {b} backups in the backup folder.",
        "save_backup_all": "Back up all",
        "save_restore_btn": "Restore selected backup",
        "save_import_btn": "Restore from file …",
        "save_open_dir": "Open backup folder",
        "save_reload": "Reload",
        "save_no_steam": "Steam folder not found.",
        "save_pick_first": "Select a game (or a backup) first.",
        "save_backed_up": "{n} backups written ({size}).",
        "save_backup_log": "Savegames: backup of {name} ({appid}) -> {path}",
        "save_backup_failed": "Savegames: backup of {name} ({appid}) failed: {detail}",
        "save_confirm_restore": "Restore the backup of {name} from {date}?\n\nThe current files are backed up first. Close the game (best also Steam) before you continue.",
        "save_steam_running": "Steam is running. Steam may overwrite the restored files with the cloud copy. Close Steam first for a clean restore.\n\nRestore anyway?",
        "save_restored": "{files} files of {name} restored. Safety backup: {safety}",
        "save_restore_failed": "Restore failed: {detail}",
        "save_bad_file": "This file is not a savegame backup of this app.",
        "save_no_target": "No Steam account folder found for this game. Start the game once on this PC, then try again.",
        "storage_title": "Installation and disk space",
        "storage_hint": "Every Steam library folder with its free space, every installed game by size, and leftovers Steam forgot: shader cache and workshop files of games that are no longer installed, and abandoned downloads. Only leftovers can be removed here, and only into the recycle bin. Games are uninstalled by Steam itself.",
        "storage_loading": "reading library folders …",
        "storage_no_steam": "Steam folder not found – set it in Settings.",
        "storage_tab_apps": "Installed games",
        "storage_tab_leftovers": "Leftovers",
        "storage_col_name": "Name",
        "storage_col_size": "Size",
        "storage_col_folder": "Library",
        "storage_col_played": "Last played",
        "storage_col_updated": "Updated",
        "storage_col_kind": "Kind",
        "storage_col_appid": "AppID",
        "storage_col_path": "Folder",
        "storage_kind_shadercache": "Shader cache",
        "storage_kind_workshop": "Workshop files",
        "storage_kind_downloading": "Abandoned download",
        "storage_kind_temp": "Temporary files",
        "storage_folder_line": "{path}: {apps} games, {size} · {free} free of {total}",
        "storage_summary": "{apps} installed games ({size}) · {left} leftovers ({left_size}) can be cleared.",
        "storage_pick_first": "Select leftovers in the second tab first.",
        "storage_confirm": "Move {n} leftover folder(s) ({size}) to the recycle bin?",
        "storage_trashing": "moving to the recycle bin …",
        "storage_trashed": "{ok} of {n} leftover folder(s) moved to the recycle bin ({size}).",
        "storage_trashed_log": "Disk space: {path} ({size}) moved to the recycle bin.",
        "storage_trash_failed": "Disk space: {path} could not be moved to the recycle bin – {detail}",
        "storage_reload": "↻ Reload",
        "storage_trash_btn": "Selected leftovers to recycle bin",
        "storage_uninstall_btn": "Uninstall in Steam …",
        "storage_open_btn": "Open folder",
        "wish_title": "Wishlist and deal alarm",
        "wish_every": "Check every",
        "wish_hours_off": "h (0 = off)",
        "wish_min_discount": "from discount %",
        "wish_max_price": "or price ≤",
        "wish_country": "Country",
        "wish_col_name": "Game",
        "wish_col_price": "Price",
        "wish_col_was": "Normal",
        "wish_col_discount": "Discount",
        "wish_col_ends": "Sale ends",
        "wish_press_check": "Press “Check now” to load your wishlist.",
        "wish_loading": "loading wishlist and prices …",
        "wish_checked": "Wishlist: {total} games, {sale} on sale, {new} new deal(s).",
        "wish_deal": "Deal on your wishlist: {name} −{pct} % for {price} (normally {was}).",
        "wish_error": "Wishlist could not be loaded (network?).",
        "wish_empty": "Wishlist is empty or private – make it public in Steam › Profile › Privacy, or enter a Web API key.",
        "wish_no_steamid": "No SteamID64 found – enter it in Settings.",
        "wish_check_now": "Check now",
        "wish_open_store": "Open in store",
        "keys_title": "Redeem Steam keys",
        "keys_hint": "Paste any text with Steam keys (bundle page, e-mail, list). Every key in it is sent to Steam one after another, a few seconds apart – the same as Steam › Activate a product. Steam only allows a few failed tries per hour: if it says stop, the rest stay in the list for later. Keys are saved only masked.",
        "keys_found": "{n} key(s) found",
        "keys_col_key": "Key",
        "keys_col_state": "Result",
        "keys_col_title": "Game / note",
        "keys_start": "Redeem",
        "keys_confirm": "Send {n} key(s) to Steam now?",
        "keys_running": "Redeeming …",
        "keys_done": "Done: {ok} redeemed, {owned} already owned, {waiting} not sent.",
        "keys_rate_limited": "Steam's limit is reached – try the rest in an hour.",
        "keys_state_redeemed": "✓ redeemed",
        "keys_state_owned": "already owned",
        "keys_state_invalid": "invalid key",
        "keys_state_used": "already used",
        "keys_state_base_game": "needs the base game",
        "keys_state_region": "region locked",
        "keys_state_rate_limit": "Steam limit reached",
        "keys_state_auth": "not logged in",
        "keys_state_failed": "failed",
        "keys_state_waiting": "waiting",
        "lic_open": "Clean up free licenses …",
        "lic_title": "Clean up free licenses",
        "lic_hint": "These are the free licenses on your Steam account that Steam lets you remove (the same list as Steam › Account › Licenses). Select rows and remove them – nothing is removed on its own. Removed packages are not claimed again by the Free Packages run or the watcher. Getting one back only works while it is still free.",
        "lic_only_claimed": "only those this app claimed",
        "lic_col_name": "License",
        "lic_col_packageid": "Package ID",
        "lic_col_acquired": "Added",
        "lic_col_app": "by this app",
        "lic_loading": "reading your licenses from Steam …",
        "lic_count": "{shown} of {total} free licenses shown",
        "lic_error": "Could not read the licenses: {error}",
        "lic_pick_first": "Select one or more licenses first.",
        "lic_confirm": "Really remove {n} license(s) from your Steam account?\n\n{names}\n\nYou can only get a package back while it is still free.",
        "lic_removing": "removing {i}/{n}: {name} …",
        "lic_removed_one": "Licenses: {name} (package {id}) removed from your account.",
        "lic_failed_one": "Licenses: {name} (package {id}) could not be removed – {detail}",
        "lic_done": "Licenses: {removed} of {n} removed.",
        "lic_remove": "Remove selected",
        "lic_reload": "↻ Reload",
        "lic_col_kind": "Type",
        "lic_col_ach": "Achievements",
        "lic_filter_kind": "Type:",
        "lic_kind_all": "all",
        "lic_kind_game": "Game",
        "lic_kind_demo": "Demo",
        "lic_kind_dlc": "DLC",
        "lic_kind_software": "Software / tool",
        "lic_kind_other": "Other",
        "lic_kind_": "?",
        "lic_protect": "protect games with achievements",
        "lic_protected_skipped": "{n} license(s) with achievements are protected and were left out.",
        "lic_all_protected": "All selected licenses have achievements and are protected. Untick \"protect games with achievements\" to remove them anyway.",
        "lic_kinds_loading": "checking with the Steam store what each package contains …",
        "free_watch": "Watcher:",
        "free_watch_every": "check for new giveaways every",
        "free_watch_hours_off": "hours (0 = off)",
        "free_watch_claim": "claim them automatically",
        "free_watch_now": "Check now",
        "free_watch_checking": "checking Steam for giveaways …",
        "free_watch_status_off": "Watcher is off",
        "free_watch_status_next": "next check at {when}",
        "free_watch_soon": "in a moment",
        "free_watch_last": "last check {when}",
        "free_watch_on": "Watcher: looking for new giveaways every {hours} h while the app is open.",
        "free_watch_off": "Watcher switched off.",
        "free_watch_found": "Watcher: Steam lists {total} giveaway(s) right now, {new} of them new for you.",
        "free_watch_report": "Watcher: new giveaways (not claimed, automatic claiming is off): {names}",
        "free_watch_report_only": "Watcher: new giveaways – not claimed because you are not logged in to Free Packages: {names}",
        "free_watch_claimed": "Watcher: {name} added to your library for free.",
        "free_watch_window_full": "Watcher: Steam's activation limit is reached – the rest follows at the next check.",
        "free_watch_pipeline_took_over": "Watcher: the Free Packages run started – it takes over the rest.",
        "free_watch_error": "Watcher: could not ask Steam ({error}) – trying again at the next check.",
        "free_userdata_loaded": "Free Packages: Steam account read – {apps} apps and {subs} packages owned, {wish} on the wishlist, {ignored} ignored.",
        "free_use_store_search": "Use Steam Store search",
        "free_search_term": "Keyword:",
        "free_sort_by": "Sort:",
        "free_store_sort_by": "Store order:",
        "free_view_sort_label": "List order:",
        "free_view_sort_achievements_desc": "🏆 Most achievements",
        "free_view_sort_achievements_asc": "🏆 Fewest achievements",
        "free_view_sort_name_asc": "🔤 Name (A–Z)",
        "free_view_sort_name_desc": "🔤 Name (Z–A)",
        "free_view_sort_appid_desc": "🆕 Newest (AppID ↓)",
        "free_view_sort_appid_asc": "🕰 Oldest (AppID ↑)",
        "free_view_sort_status": "⚡ Status (open first)",
        "free_view_sort_random": "🎲 Random",
        "free_tab_all": "All ({n})",
        "free_tab_waiting": "Open ({n})",
        "free_tab_claimed": "Added ({n})",
        "free_tab_skipped": "Skipped ({n})",
        "ach_tab_all": "All ({n})",
        "ach_tab_open": "Open ({n})",
        "ach_tab_done": "Done ({n})",
        "ach_tab_checked": "Checked ({n})",
        "ach_tab_skipped": "Skipped ({n})",
        "ach_retry_protected_btn": "🔁 Retry ▾",
        "ach_retry_menu_all": "All checked titles ({n})",
        "ach_retry_menu_hint": "Single title: right-click it in the list",
        "ach_retry_protected_none": "No title is in \"Checked\" right now.",
        "ach_retry_protected_confirm": "Send {n} titles from \"Checked\" back to \"Open\"?\n\nThe next Achievements run checks them again against Steam's current list. Achievements Steam marks as protected (server-only) still cannot be unlocked by any tool – a retry only helps if the game was updated or something failed before.",
        "ach_retry_protected_done": "🔁 {n} titles are back in \"Open\" and will be checked again.",
        "free_sort_achievements": "🏆 Most Achievements first",
        "free_sort_relevance": "Relevance",
        "free_sort_newest": "Newest first",
        "free_sort_reviews": "Best rated",
        "free_filter_summary": "Filter: {summary}  ·  SteamDB import: {imported} SubIDs",
        "free_group_session": "🎁 Free Packages – Steam web session",
        "free_sessionid": "sessionid",
        "free_steam_login_secure": "steamLoginSecure",
        "free_verify_btn": "✔ Test session",
        "free_verify_checking": "Checking Steam web session …",
        "free_verify_ok": "✔ Signed in as: {user}",
        "free_verify_fail": "✖ Session invalid / expired: {reason}",
        "free_open_settings_btn": "⚙ Session & Pipeline",
        "free_mini_login_btn": "🌐 Steam Login",
        "free_mini_login_long_btn": "🌐 Sign in via Mini-Browser",
        "free_mini_login_cancel_btn": "✖ Cancel login",
        "free_clear_profile_btn": "✖ Clear login profile",
        "free_mini_login_hint": "Signs you in directly on store.steampowered.com and grabs both cookies automatically (tick 'Remember me' for automatic 24h renewal!).",
        "free_mini_login_opening": "🌐 Opening Steam Mini-Browser – please sign in on store.steampowered.com …",
        "free_mini_login_waiting": "🌐 Mini-Browser open – waiting for Steam login (auto-closes once signed in) …",
        "free_mini_login_ok": "✔ Mini-Browser login complete: signed in as {user}",
        "free_mini_login_cancelled": "Steam Mini-Browser login cancelled.",
        "free_mini_login_fail": "✖ Mini-Browser login failed: {reason}",
        "free_clear_profile_confirm": "Delete the saved Mini-Browser Steam profile (signs out the saved browser login)?",
        "free_clear_profile_done": "Mini-Browser login profile deleted.",
        "free_clear_profile_none": "No Mini-Browser login profile saved yet.",
        "free_auto_renew_trying": "🔄 Steam session expired – renewing automatically via Mini-Browser profile …",
        "free_auto_renew_ok": "✔ Steam session renewed automatically ({user}) – continuing!",
        "free_need_cookies_prompt": "No Steam web session cookies are set yet.\n\nOpen the built-in Steam Mini-Browser now to sign in automatically?",
        "free_session_missing_badge": "⚠ Not signed in (click Steam Login)",
        "free_session_ready_badge": "✔ Session configured",
        "free_cookie_help_btn": "❓ How to get cookies",
        "free_save_cookies": "Remember the Steam login (encrypted with AES-256 like all secrets; key in the system vault)",
        "security_group": "Encryption & transfer",
        "security_intro": "All secrets (API keys, phone pairing, AI key, Steam login) are stored encrypted with AES-256-GCM. "
                          "Only the master key is kept by the vault of your system – day to day you never type a password.",
        "security_state_ok": "🔒 Active · master key in: {vault}.",
        "security_state_locked": "⚠ The master key cannot be opened right now ({vault}: {error}). Encrypted values stay untouched; "
                                 "on a new PC import a transfer package.",
        "vault_dpapi": "Windows login (DPAPI)",
        "vault_keychain": "macOS keychain",
        "vault_secret_service": "Secret Service (GNOME keyring / KWallet)",
        "vault_file": "key file",
        "vault_file_warning": "No system vault found: the key file {path} is readable only for your user account – "
                              "it is only as safe as that account.",
        "transfer_export": "Create transfer package…",
        "transfer_import": "Import transfer package…",
        "transfer_hint": "For a new PC or Windows account: the package holds all secrets (and the phone remote's certificate), "
                         "protected by a password you choose (Argon2id + AES-256-GCM). Copy the data folder as usual, then "
                         "import the package there.",
        "transfer_filetype": "Steam Idle Automation transfer package",
        "transfer_password_title": "Transfer package password",
        "transfer_password_export": "Choose a password for the package (at least {n} characters). Without it the package "
                                    "cannot be opened – nobody can recover it.",
        "transfer_password_import": "Password of the transfer package:",
        "transfer_password": "Password",
        "transfer_password_again": "Repeat",
        "transfer_password_short": "At least {n} characters, please.",
        "transfer_password_mismatch": "The two passwords differ.",
        "transfer_cancel": "Cancel",
        "transfer_nothing": "There are no secrets to export yet.",
        "transfer_exported": "Transfer package saved: {file} ({n} secrets).",
        "transfer_wrong_password": "Wrong password (or the file is damaged).",
        "transfer_bad_file": "This is not a readable transfer package.",
        "transfer_imported": "{n} secrets imported and encrypted with this PC's master key.",
        "transfer_imported_remote": "The phone remote's certificate was restored – restart the program so the paired phone connects again.",
        "free_login_restored": "🔑 Steam login restored from the Mini-Browser: {user}",
        "free_cookie_note": "Never written to logs and only sent directly to store.steampowered.com. A Mini-Browser login is restored automatically at the next start.",
        "free_cookie_help_title": "How to get sessionid & steamLoginSecure",
        "free_cookie_help_body": (
            "Steam requires an active web session to add new free licenses to your account "
            "(the local steam_api64.dll cannot add licenses).\n\n"
            "How to copy both values from your browser (Chrome / Edge / Firefox):\n"
            "  1. Open https://store.steampowered.com and make sure you are logged in.\n"
            "  2. Press F12 to open Developer Tools.\n"
            "  3. Open Application → Cookies → https://store.steampowered.com\n"
            "     (in Firefox: Storage → Cookies → https://store.steampowered.com).\n"
            "  4. Copy the Value of 'sessionid' and the Value of 'steamLoginSecure' and paste them here.\n\n"
            "Security notice:\n"
            "  • Treat 'steamLoginSecure' like your login – NEVER share it with anyone.\n"
            "  • By default this app keeps cookies only in RAM until you close it (tick 'Save cookies' only on your private PC).\n"
            "  • Steam limits free licenses (about 30 per 90 minutes); the app counts along and waits out the cooldown automatically in the background."
        ),
        "free_group_pipeline": "🎁 Free Packages – Claiming & Cooldown",
        "free_step_claim": "1. Add Free Packages",
        "free_batch_size": "Checkpoint every (0 = nonstop):",
        "free_cooldown_minutes": "Max cooldown (min):",
        "free_window_limit": "Steam limit: max. activations",
        "free_window_minutes": "per (min):",
        "free_window_hint": "The app counts its own activations and pauses on its own before Steam blocks (Steam's real limit is about 30 per 90 minutes). 0 = counter off.",
        "free_limit_short": "Steam limit",
        "free_renew_brake": "⛔ Emergency brake: already {count} session renewals in {minutes} min – Steam is refusing something other than the login. Free Packages pipeline stopped so Steam is not hammered.",
        "free_request_delay": "Delay (s):",
        "free_cooldown_probe_enabled": "Auto-test during cooldown if Steam is free again",
        "free_cooldown_probe_seconds": "Every (s):",
        "free_cooldown_probe_hint": "Tests the first rejected item every N seconds during cooldown (catches early unlocks from browser/SteamDB), then restarts from the front.",
        "free_step_reload": "2. Reload library",
        "free_step_achievements": "3. Unlock Achievements",
        "free_step_playtime": "4. Idle Playtime",
        "free_step_loop": "Continuous loop (next batch after cooldown)",
        "free_pipeline_hint": "Session cookies, cooldown & cooldown test are configured under Settings → Free Packages.",
        "free_col_id": "App / SubID",
        "free_col_name": "Game / Package",
        "free_col_ach": "Achievements",
        "free_col_source": "Source",
        "free_col_status": "Status",
        "free_col_detail": "Detail / Reason",
        "free_list_range": "Rows {start}–{end} of {total}  ·  Click = highlight · Double-click = Steam page",
        "free_overview_title": "Live Free Packages Overview",
        "free_progress_text": "Overall: {done} / {total} ({percent} %)  ·  Added: {claimed}  ·  Open: {open}  ·  Skipped: {skipped}",
        "free_progress_scan": "Loaded: {loaded} / ~{total} ({percent} %)  ·  Added: {claimed}  ·  Open: {open}  ·  Skipped: {skipped}",
        "free_stream_live": "⚡ Live stream: {loaded} / {total} ({percent} %)  ·  live sorted  ·  Top: {top}  ·  cached in Documents",
        "free_stream_done": "✔ Catalog complete: {loaded} / {total} cached & sorted ({open} open, {owned} owned)  ·  Top: {top}",
        "free_cache_loaded": "⚡ Loaded from cache: {loaded} / {total} ({state})  ·  Top: {top}",
        "free_cache_complete": "complete",
        "free_cache_partial": "partial – click Load ALL to continue",
        "free_phase_claim": "▶ Claiming (+{done})",
        "free_cooldown_banner": "⏸ Steam Cooldown active (Steam limit): {reason} – retrying automatically in {clock}",
        "free_cooldown_probe_banner": "⏸ Steam Cooldown ({reason}) – next check in {probe_clock} (test #{attempt}, max {clock})",
        "free_cooldown_probing": "🔎 Cooldown test #{attempt}: checking if Steam accepts free licenses again …",
        "free_cooldown_early_ok": "🎉 Cooldown ended early! Added {name} – restarting list from the front …",
        "free_restarting_from_front": "↻ Cooldown finished – restarting rejected packages from the front …",
        "free_row_waiting": "○ Waiting",
        "free_row_checking": "⏳ Checking…",
        "free_row_claiming": "▶ Adding…",
        "free_row_claimed": "✔ Added",
        "free_row_owned": "● Owned",
        "free_row_cooldown": "⏸ Cooldown",
        "free_row_skipped": "– Skipped",
        "free_row_error": "✖ Error",
        "free_searching_ach": "Searching Steam Store & loading achievement counts (sorting highest first) …",
        "free_import_title": "Import SteamDB / SubID list",
        "free_import_desc": "Paste SubIDs or the entire script from https://steamdb.info/freepackages/ below (already-owned packages from your Steam client are skipped automatically):",
        "free_import_apply": "Apply list",
        "free_import_clear": "Clear import",
        "free_import_open_steamdb": "🌐 Open SteamDB Free Packages",
        "free_import_status": "{total} SubIDs detected ({new} new, {owned} already owned locally).",
        "free_searching": "Searching Steam Store …",
        "free_search_done": "Steam Store search: {total} matching free packages found (loaded top {shown}, sorted by {sort}).",
        "free_phase_idle": "Ready",
        "free_phase_reload": "Reloading library …",
        "free_phase_achievements": "3/4 Achievements …",
        "free_phase_playtime": "4/4 Playtime …",
        "free_phase_cooldown": "Cooldown {clock}",
        "free_row_offline": "📡 No internet",
        "free_phase_offline": "No internet {clock}",
        "free_offline_banner": "No internet connection for {clock} – waiting and continuing automatically as soon as it is back (nothing is marked as failed).",
        "free_offline_log": "Free Packages: 📡 Internet connection lost – waiting. The current package is retried automatically as soon as the connection is back.",
        "free_offline_cooldown_log": "Free Packages: 📡 No internet during the cooldown – the timer keeps running, claiming resumes once the connection is back.",
        "free_online_again": "Free Packages: 📶 Internet is back (offline for {clock}) – continuing.",
        "free_offline_short": "no internet",
        "free_scan_offline": "Store scan paused: no internet for {clock} ({loaded}/{total} loaded) – resumes automatically.",
        "free_watch_offline": "Watcher: no internet – trying again at the next check.",
        "free_phase_done": "Finished",
        "free_phase_stopped": "Stopped",
        "free_need_cookies": "To add free packages, please enter your 'sessionid' and 'steamLoginSecure' cookies under Settings → Free Packages (or uncheck '1. Add Free Packages').",
        "free_need_step": "Please select at least one pipeline step.",
        "free_need_source": "Please select at least one package type or paste a SteamDB SubID list.",
        "free_confirm_clear_history": "Reset claimed history AND clear the local Free Packages disk cache (free_cache.json)?",
        "free_history_cleared": "Free Packages history cleared.",
        "free_pipeline_started": "Free Packages started – claiming only (Achievements and Playtime run on their own tabs).",
        "free_pipeline_finished": "Pipeline finished. Added: {claimed}, skipped/owned: {skipped}.",
        "free_pipeline_stopped": "Pipeline stopped. Added: {claimed}, skipped/owned: {skipped}.",
        "debug_log_level": "Debug log (file)",
        "debug_level_off": "Off (no log file)",
        "debug_level_important": "Important only (default)",
        "debug_level_all": "Everything (full debug trace)",
        "hint_debug_log": "Continuous file; each restart appends after blank lines (secrets always redacted)",
        "log_open_file": "📄 Open log file",
        "log_open_folder": "📂 Open folder",
        "log_clear_view": "🧹 Clear window",
        "log_clear_file": "🗑 Clear file",
        "log_split_on": "Split the log file at",
        "log_keep_files": "keep old parts",
        "log_keep_files_unit": "(0 = keep all, the oldest part is deleted first)",
        "log_limits_hint": "At {mb} MB the log becomes steam_idle.log.1 and a new file starts. At most {keep} old parts stay, the oldest is deleted automatically, so the log never takes more than about {total} MB.",
        "log_limits_hint_keep_all": "At {mb} MB the log becomes a new part, but no part is ever deleted: the log keeps growing. Delete old parts yourself or with \"Clear file\".",
        "log_limits_hint_never": "The log is never split, so nothing is deleted automatically and the file keeps growing. Space can only be freed by deleting the whole log with \"Clear file\".",
        "log_file_parts": "{count} old parts, {total} in total",
        "log_clear_file_confirm": "Clear the entire continuous log file, including all old parts?\n\n{path}",
        "log_show_debug": "Show debug details here",
        "log_file_info_off": "File log: Off · {path}",
        "log_file_info": "Continuous file: {path} ({size})",
        "log_file_missing": "No log file has been created yet ({path}).",
        "log_level_changed": "Debug log level changed to: {level}",
        "free_max_item_rejections": "Auto-skip after failures (0 = off):",
        "free_skipped_title": "Skipped Free Packages",
        "free_skipped_summary": "{shown} of {total} skipped  ·  👤 {manual} manual  ·  ✖ {rejected} rejected  ·  🔒 {base_game} base game  ·  – {no_sub} no free SubID  ·  ● {owned} owned",
        "free_skipped_filter_all": "All ({n})",
        "free_skipped_cat_manual": "👤 Manually skipped",
        "free_skipped_cat_rejected": "✖ Rejected (3×)",
        "free_skipped_cat_base_game": "🔒 Base game req.",
        "free_skipped_cat_no_free_sub": "– No free SubID",
        "free_skipped_cat_owned": "● Already owned",
        "free_skipped_cat_skipped": "– Skipped",
        "free_skipped_col_category": "Category",
        "free_skipped_col_reason": "Reason / Detail",
        "free_skipped_col_time": "When",
        "free_skipped_search": "Search:",
        "free_skipped_open_steam": "🌐 Open Steam page",
        "free_skipped_retry_one": "↻ Retry selected",
        "free_skipped_retry_rejected": "↻ Retry all rejected",
        "free_skipped_close": "Close",
        "free_skipped_empty": "No skipped packages recorded yet.",
        "free_skipped_hint": "Double-click a row to open its Steam Store page. Right-click any package in Free Packages to skip it manually; packages rejected individually outside cooldown are also skipped automatically.",
        "free_skipped_retried_one": "Re-enabled '{name}' – it will be retried on the next run.",
        "free_skipped_retried_many": "Re-enabled {count} skipped package(s) – the next run tries them again.",
        "free_skipped_retry_all": "↻ Retry skipped ▾",
        "free_retry_menu_all": "↻ All skipped ({count}) – except owned and manually skipped",
        "free_skipped_cat_paid": "💰 Costs money",
        "free_ctx_add_base_client": "➕ Add base game in Steam (client)",
        "free_ctx_add_in_client": "➕ Add in Steam (client)",
        "free_client_add_started": "Steam client opened for App {appid}: close the install window, the game stays in your library. Waiting DLCs come back on the next run.",
        "free_ctx_skip": "⏭ Skip package",
        "free_ctx_unskip": "↻ Undo skip (retry later)",
        "free_ctx_open_steam": "🌐 Open Steam Store page",
        "free_ctx_copy_id": "📋 Copy AppID / SubID",
        "free_manual_skip_reason": "Manually skipped",
        "free_manual_skipped_log": "Free Packages: ⏭ manually skipped '{name}' ({id_label}).",
        "free_copied_id": "Copied to clipboard: {id_label}",
        "ai_group": "AI assistants (MCP)",
        "ai_intro": "Let AI apps such as Claude, ChatGPT/Codex, Gemini CLI, Cursor or LM Studio read this program and, if you want, control it. You can then simply ask them: \"How far is my library?\", \"Which games are almost done?\", \"How does Free Packages work?\". It uses MCP, the open standard all of these apps understand. Only apps on this PC can connect.",
        "ai_enable": "Allow AI assistants (read status, lists, log and manual)",
        "ai_control": "Allow control (start and stop modes, games at once, single games)",
        "ai_control_hint": "Off = read-only. Even with control on, an AI must ask you before it unlocks achievements. Keys, cookies and the phone code are never handed out.",
        "ai_connect_claude": "Connect Claude Desktop",
        "ai_other_apps": "Other AI apps…",
        "ai_address": "Address",
        "ai_copy": "Copy",
        "ai_key": "Key",
        "ai_show": "Show",
        "ai_hide": "Hide",
        "ai_new_key": "New key",
        "ai_safety": "🔒 Works only on this PC (127.0.0.1), needs this key, 10 wrong keys lock it for a minute. 'New key' disconnects every AI app that uses the address directly.",
        "ai_mode_control": "may control",
        "ai_mode_read": "read-only",
        "ai_active": "active",
        "ai_last_client": "Last connected: {client} ({time})",
        "ai_no_client": "No AI app has connected yet.",
        "ai_log_started": "AI assistants: MCP endpoint active on {url} (this PC only).",
        "ai_log_stopped": "AI assistants: turned off.",
        "ai_control_confirm": "Allow AI assistants to start and stop Playtime, Achievements and Free Packages?\n\nThey must still ask you before unlocking achievements. You can turn this off at any time.",
        "ai_log_control_on": "AI assistants: control allowed.",
        "ai_log_control_off": "AI assistants: read-only.",
        "ai_copied": "Copied to the clipboard.",
        "ai_new_key_confirm": "Make a new key? AI apps that use the address with the old key stop working until you give them the new one. (Apps connected with 'Connect Claude Desktop' or the --mcp settings pick it up by themselves.)",
        "ai_connect_failed": "Claude Desktop's settings could not be changed:\n{error}\n\nNothing was overwritten. Use 'Other AI apps…' → Claude Desktop and paste the text by hand.",
        "ai_log_connected": "AI assistants: Claude Desktop connected ({file}).",
        "ai_connect_done": "Done! Claude Desktop now knows Steam Idle Automation.\n\n1. Quit Claude Desktop completely (tray icon → Quit).\n2. Start it again.\n3. Ask: \"How far is Steam Idle Automation?\"\n\nFile: {file}\n(The old file was kept as .bak.)",
        "ai_setup_intro": "Pick your AI app, copy the text and paste it where it says. Keep this program running – the AI talks to it while it is open.",
        "ai_setup_hint_file": "Paste into the file shown above (if it already has an \"mcpServers\" section, add only the \"steam-idle\" part to it), save, restart the AI app. No key needed: the program gives it to the bridge itself.",
        "ai_setup_hint_cli": "Run this line once in PowerShell or a terminal. Then start Claude Code and type /mcp to check.",
        "ai_setup_hint_http": "For apps that only take a URL: address + header with the key. Only apps on this PC can reach it. Websites in the cloud (chatgpt.com, gemini.google.com) cannot reach your PC directly – use their desktop/CLI apps or one of the entries above.",
        "schedule_group": "Idle schedules",
        "schedule_intro": "Decide yourself when each function may run – e.g. Playtime only at night, cards only on weekends, nothing while you are at home in the evening. Nothing is fixed: add as many rules as you like. The templates are only suggestions.",
        "schedule_enable": "Use idle schedules",
        'schedule_rules': "Rules (top to bottom; a 'block' rule always wins over an 'allow' rule):",
        "schedule_col_on": "On",
        "schedule_col_name": "Name",
        "schedule_col_action": "Type",
        "schedule_col_when": "When · for what",
        "schedule_add": "➕ New rule",
        "schedule_presets": "📋 Template",
        "schedule_edit": "✏ Edit",
        "schedule_duplicate": "⧉ Duplicate",
        "schedule_toggle": "On/Off",
        "schedule_up": "▲",
        "schedule_down": "▼",
        "schedule_delete": "🗑 Delete",
        "schedule_preset_nights": "Nights 22:00–08:00 (recommended)",
        "schedule_preset_workdays_daytime": "Workdays 08:00–17:00 (while you are at work)",
        "schedule_preset_weekend": "Weekend all day",
        "schedule_preset_evening_block": "Block evenings 18:00–23:00 (you play yourself)",
        "schedule_per_mode": "Per function",
        "schedule_outside": "Outside the allowed time …",
        "schedule_auto_start": "Start by itself when the time begins",
        "schedule_outside_pause": "pause, continue later (recommended)",
        "schedule_outside_stop": "stop completely",
        "schedule_outside_ignore": "keep running (only show the plan)",
        "schedule_per_mode_hint": "A function without its own rules may always run. Free Packages cannot be paused in the middle of a claim, so it is stopped instead.",
        "schedule_advanced": "Advanced",
        "schedule_log": "Write every switch into the log (recommended)",
        'schedule_apply_parallel': "Rules may lower 'games at the same time' (recommended)",
        'schedule_rules_hint': "How it is decided: only rules that are on, name the function and are inside their dates count. Inside a 'block' rule the function never runs. If there is at least one 'allow' rule, it only runs inside one of them. A window over midnight (22:00–06:00) belongs to the day it starts on. Changes are checked every 15 seconds.",
        "schedule_mode_playtime": "Playtime",
        "schedule_mode_achievements": "Achievements",
        "schedule_mode_cards": "Card farming",
        "schedule_mode_free": "Free Packages",
        "schedule_action_allow": "allow",
        "schedule_action_block": "block",
        "schedule_action_long_allow": "Allow – may run only in this time",
        "schedule_action_long_block": "Block – must not run in this time",
        "schedule_days_short": "Mon,Tue,Wed,Thu,Fri,Sat,Sun",
        "schedule_every_day": "every day",
        "schedule_no_days": "no day",
        "schedule_whole_day": "whole day",
        "schedule_no_modes": "no function",
        "schedule_rule_parallel": "max {n} at once",
        "schedule_unnamed": "Rule {n}",
        "schedule_copy": "(copy)",
        'schedule_delete_ask': 'Delete the rule "{name}"?',
        "schedule_too_many": "At most {n} rules.",
        "schedule_dialog_title": "Schedule rule",
        "schedule_f_name": "Name",
        "schedule_f_enabled": "Rule is on",
        "schedule_f_action": "Type",
        "schedule_f_days": "Weekdays",
        "schedule_f_time": "Time",
        'schedule_f_time_hint': "From – to, any minute (e.g. 21:45). End earlier than start = over midnight. Same time or 'whole day' = all 24 hours.",
        "schedule_f_modes": "For",
        "schedule_f_dates": "Valid from → until",
        "schedule_f_dates_hint": "Optional: YYYY-MM-DD or YYYY-MM-DD HH:MM, e.g. 2026-12-22 20:00. Empty = always. After the end the rule simply no longer counts.",
        "schedule_f_parallel": "Games at the same time",
        'schedule_f_parallel_hint': "0 = as in the settings (only Playtime/Achievements, only for 'allow')",
        "schedule_days_all": "All",
        "schedule_days_work": "Mon–Fri",
        "schedule_days_weekend": "Sat+Sun",
        "schedule_days_none": "None",
        "schedule_preview_now_in": "Right now this rule is active.",
        "schedule_preview_now_out": "Right now this rule is not active.",
        "schedule_bad_date": "⚠ A date is not understood and is ignored.",
        "schedule_warn_empty": "⚠ No weekday or no function chosen – the rule does nothing.",
        "schedule_ok": "Save",
        "schedule_cancel": "Cancel",
        "schedule_state_off": "Schedules are off – everything runs whenever you start it.",
        "schedule_state_norules": "No rules yet – add one or pick a template.",
        "schedule_state_free": "{mode}: no rules, always allowed",
        "schedule_state_allowed": "✅ {mode}: allowed now · changes {when}",
        "schedule_state_blocked": "⏸ {mode}: not allowed now · allowed again {when}",
        "schedule_no_change": "never (no change in the next 8 days)",
        "schedule_today": "today {time}",
        "schedule_tomorrow": "tomorrow {time}",
        "schedule_log_allowed": "🕒 Schedule: {mode} may run now (until {until}).",
        "schedule_log_blocked": "🕒 Schedule: {mode} is outside its time now (allowed again {until}).",
        "schedule_log_autostart": "🕒 Schedule: starting {mode}.",
        "schedule_log_stopped": "🕒 Schedule: stopping {mode}.",
        "schedule_status_paused": "Schedule: {mode} paused until {until}",
        "schedule_off_resumed": "🕒 Schedules switched off – paused functions continue.",
        "schedule_problem": "🕒 Schedule: {text}",
    },
    "de": {
        "title": "Steam Idle Automation",
        "api_key": "Steam-Web-API-Key",
        "steam_id": "SteamID64",
        "hours_per_game": "Max. Stunden pro Spiel (0 = aus)",
        "max_parallel": "Spielzeit-Spiele gleichzeitig (1–32)",
        "skip_above_hours": "Ziel-Spielzeit (Stunden, 0 = aus)",
        "excluded": "Ausgeschlossene AppIDs",
        "achievements": "Achievements freischalten (kaum rückgängig zu machen)",
        "achievements_pacing": "Achievement-Tempo",
        "achievements_max_parallel": "Spiele gleichzeitig",
        "achievements_max": "Max. pro Spiel (0 = alle)",
        "achievements_delay_seconds": "Abstand (Sek.)",
        "achievements_delay_max_seconds": "bis (zufällig):",
        "achievements_natural": "Natürlich freischalten: häufigste Achievements zuerst (weltweite Freischalt-Quote), wie ein echter Spieler",
        "pacing_preview_random": "Jede Pause ist zufällig zwischen {lo} und {hi} s lang.",
        "pacing_preview_natural": "Reihenfolge: häufigste Achievements zuerst.",
        "pacing_every_random": "1 alle {lo}–{hi} Sekunden (zufällig)",
        "pacing_natural_short": "häufigste zuerst",
        "achievements_order": "Reihenfolge",
        "ach_order_progress": "📈 Fortschritt (fast fertig zuerst)",
        "ach_order_most_achievements": "🏆 Meiste Erfolge zuerst (meiste → wenigste)",
        "ach_order_least_achievements": "🏆 Wenigste Erfolge zuerst (wenigste → meiste)",
        "ach_order_most_open": "🎯 Meiste offene Erfolge zuerst",
        "ach_order_name_asc": "🔤 Name (A → Z)",
        "ach_order_name_desc": "🔤 Name (Z → A)",
        "ach_order_random": "🎲 Zufällig",
        "ach_order_reshuffle": "🔀 Neu mischen",
        "hint_ach_order": "Gilt für Übersicht & Freischalt-Reihenfolge",
        "ach_order_changed": "Achievement-Reihenfolge: {order}",
        "ach_order_reshuffled": "Achievement-Reihenfolge zufällig neu gemischt.",
        "playtime_order": "Reihenfolge",
        "pt_order_least_left": "⏳ Wenigste Restzeit zuerst (am nächsten am Ziel)",
        "pt_order_most_left": "⏳ Meiste Restzeit zuerst",
        "pt_order_name_asc": "🔤 Name (A → Z)",
        "pt_order_name_desc": "🔤 Name (Z → A)",
        "pt_order_random": "🎲 Zufällig",
        "hint_pt_order": "Gilt für Übersicht & Start-Reihenfolge",
        "pt_order_changed": "Spielzeit-Reihenfolge: {order}",
        "pt_order_reshuffled": "Spielzeit-Reihenfolge zufällig neu gemischt.",
        "hint_achievements_pacing": "0 = alle / sofort",
        "pacing_preview_all_instant": "Vorschau: {par} gleichzeitig · alle offenen Erfolge pro Spiel sofort.",
        "pacing_preview_all_delay": "Vorschau: {par} gleichzeitig · alle offenen Erfolge pro Spiel · 1 alle {sec} Sek.",
        "pacing_preview_cap_instant": "Vorschau: {par} gleichzeitig · stoppt nach {max} pro Spiel sofort (0 = alle).",
        "pacing_preview_cap_delay": "Vorschau: {par} gleichzeitig · stoppt nach {max} pro Spiel · 1 alle {sec} Sek. (0 = alle).",
        "par_one": "1 Spiel",
        "par_many": "{n} Spiele",
        "storage_mode": "Speicherort",
        "storage_documents": "Dokumente (für alle Versionen)",
        "storage_local": "Neben dem Programm (Portable)",
        "storage_appdata": "AppData",
        "storage_custom": "Eigener Ordner…",
        "storage_browse": "Wählen…",
        "storage_open": "Öffnen",
        "save_failed": "{file} konnte nicht gespeichert werden ({error}). Deine bisherigen Daten sind unverändert – bitte freien Speicherplatz und Schreibrechte im Datenordner prüfen.",
        "store_recovered": "{file} war beschädigt und wurde aus der letzten funktionierenden Sicherung ({file}.bak) wiederhergestellt. Die beschädigte Datei liegt als {file}.corrupt daneben.",
        "store_corrupt": "{file} ist beschädigt und es gibt keine brauchbare Sicherung. Es gelten die Standardwerte; die beschädigte Datei liegt als {file}.corrupt daneben.",
        "storage_migrated": "Vorhandene Daten nach {path} übernommen: {files}",
        "storage_changed": "Speicherort geändert auf: {path}",
        "test_appid": "AppID für den Test-Knopf",
        "tab_settings": "⚙  Einstellungen",
        "tab_log": "📜  Protokoll",
        "pill_pool_full": "⚠  32/32 VOLL ({parts}) – echte Spiele zählen nicht!",
        "auto_refresh_minutes": "Auto-Aktualisierung im Lauf (Min., 0 = aus)",
        "hint_auto_refresh": "0 = aus · beim Start wird immer einmal aktualisiert",
        "watch_for_new_games": "Wenn fertig, in Pause / Standby gehen und auf neue Spiele warten (bis manueller Stop)",
        "standby_card_value": "⏸ Standby",
        "standby_eta_value": "⏸ Wartet",
        "standby_next_check": "Prüft in {clock} auf neue Spiele",
        "standby_checking_now": "Prüfe Bibliothek auf neue Spiele …",
        "standby_manual_hint": "Wartet auf neue Spiele (Stop beendet)",
        "standby_started_playtime": "⏸ Spielzeit im Standby gestartet: aktuell keine offenen Spiele – warte automatisch auf neue Spiele (Stop beendet).",
        "standby_started_ach": "⏸ Achievements im Standby gestartet: aktuell keine offenen Spiele – warte automatisch auf neue Spiele (Stop beendet).",
        "auto_refresh_enqueued_playtime": "🔄 Auto-Aktualisierung: {count} neue(s) Spiel(e) automatisch für Spielzeit eingereiht!",
        "auto_refresh_enqueued_ach": "🔄 Auto-Aktualisierung: {count} neue(s) Spiel(e) mit Achievements automatisch eingereiht!",
        "free_realtime_pushed": "⚡ Echtzeit-Sync: {name} (App {appid}) direkt von Free Packages an Spielzeit & Achievements gesendet.",
        "slot_pool_ok": "✔ Gemeinsamer Steam-Pool: {idle} Spielzeit + {ach} Achievements = {total} / 32 ({free} frei für echte Spiele)",
        "slot_pool_full": "⚠ Steam-Pool voll (32 / 32): Weitere echte Spiele, die du startest, speichern bei Steam KEINE Spielzeit mehr!",
        "slot_pool_over": "⛔ Über Steam-Limit ({total} / 32): Steam erlaubt max. 32 Prozesse gesamt – bitte aufteilen (z. B. 31 + 1).",
        "playtime_mode_target_only": "✔ Nur Ziel-Spielzeit aktiv: jedes Spiel läuft am Stück bis {target} Std. (+6 Min.).",
        "playtime_mode_both": "Läuft bis {target} Std. (+6 Min.), max. {hours} Std. pro Durchgang.",
        "playtime_mode_pass_only": "Jedes Spiel läuft {hours} Std. und wechselt dann zum nächsten.",
        "playtime_mode_endless": "⚠ Beides auf 0 (aus): Endlos-Modus – laufende Spiele laufen unendlich bis Stop und wechseln nicht automatisch!",
        "endless_label": "∞ (endlos)",
        "started_endless": "Gestartet (Endlos): {todo} Spiele, {parallel} gleichzeitig – läuft unendlich bis Stop.",
        "started_target_unlimited": "Gestartet: {todo} Spiele, {parallel} gleichzeitig, jedes am Stück bis {target} Std. (+6 Min.).",
        "busy_playtime": "Spielzeit-Idlen läuft bereits.",
        "busy_free": "Free Packages läuft bereits.",
        "stopping_playtime": "Beende Spielzeit-Spiele …",
        "stopping_ach": "Beende Achievements …",
        "stopped_playtime": "Spielzeit gestoppt.",
        "stopped_ach": "Achievements gestoppt.",
        "finished_playtime": "Alle Spielzeit-Spiele sind fertig. 🎉",
        "finished_ach": "Alle Achievement-Spiele sind fertig. 🎉",
        "start_ach": "▶ Start (Achievements)",
        "card_running": "Läuft gerade",
        "card_queue": "Wartet",
        "card_done": "Fertig (Bibliothek)",
        "card_done_ach": "Fertig (Achievements)",
        "card_remaining": "ETA (gesamt)",
        "eta_under_min": "< 1 Min.",
        "eta_minutes": "{minutes} Min.",
        "eta_years": "{years} J {days} T",
        "eta_today": "Heute {time}",
        "eta_tomorrow": "Morgen {time}",
        "eta_finish_at": "ca. {when}",
        "eta_finish_rate": "ca. {when} · {rate}/Std. ({conf})",
        "eta_conf_rough": "grob",
        "eta_conf_learning": "lernend",
        "eta_conf_precise": "präzise",
        "eta_conf_exact": "exakt",
        "eta_done": "✔ Fertig",
        "eta_endless_sub": "Läuft bis Stop",
        "eta_sub_inflow": "inkl. Spiele, die Free Packages noch liefert: ≈ {dur}",
        "eta_tip_title": "So entsteht die Schätzung (sie lernt beim Laufen dazu):",
        "eta_tip_title_pt": "So entsteht die Spielzeit-Schätzung:",
        "eta_tip_title_ach": "So entsteht die Achievement-Schätzung:",
        "eta_tip_open": "① Offene Pakete: {open}",
        "eta_tip_mix": "② Erwartetes Ergebnis: {claims} Claims, {skips} schnelle Übersprünge ({pct} % Übersprünge, gelernt)",
        "eta_tip_rate": "③ Tempo: Steam erlaubt ~{steam}/Std.; gemessen {rate}/Std. in {hours} Std. Laufzeit",
        "eta_tip_skip": "④ Ein Übersprung kostet nur ~{sec} s (Pause zwischen Anfragen)",
        "eta_tip_work": "⑤ Reine Laufzeit, wenn die App durchgehend liefe: {dur}",
        "eta_tip_rhythm": "⑥ Dein Tagesrhythmus: läuft ~{pct} % der Zeit → fertig in etwa {dur}",
        "eta_tip_no_rhythm": "⑥ Tagesrhythmus: noch zu wenig Verlauf (braucht einen Tag), Annahme: durchgehend",
        "eta_tip_range": "⑦ Realistische Spanne: {low} bis {high}",
        "eta_tip_inflow": "⑧ Inklusive Spiele, die Free Packages noch hinzufügt: ≈ {dur}",
        "eta_tip_ach_model": "① Gelernt pro Spiel: {per_game} s Start + {per_ach} s pro Achievement",
        "eta_tip_slots": "② {games} Spiele verteilt auf {slots} parallele Plätze (exakte Simulation)",
        "total_eta_title": "Gesamt-Restzeit (alle Modi)",
        "total_eta_sub": "ca. {when} · Engpass: {mode}",
        "total_eta_none_sub": "Modus starten oder Free-Packages-Schritte anhaken",
        "total_eta_endless_sub": "Playtime ist endlos · alles andere ≈ {dur}",
        "total_mode_free": "Free Packages",
        "total_mode_achievements": "Achievements",
        "total_mode_playtime": "Playtime",
        "total_tip_title": "So entsteht die Gesamt-Restzeit (alle Modi gleichzeitig, nicht addiert):",
        "total_tip_running": "Gezählt: {modes} (läuft gerade oder ist nächster Schritt der laufenden Pipeline)",
        "total_tip_preview": "Gezählt: {modes} (noch läuft nichts – Vorschau der angehakten Free-Packages-Schritte)",
        "total_tip_free": "① Free Packages: noch {claims} Claims mit ~{rate}/Std. → alles geholt nach {dur}",
        "total_tip_ach": "② Achievements: {now} Spiele + {new} aus Free Packages auf {slots} Plätzen → fertig nach {dur}",
        "total_tip_pt": "③ Playtime: {now} Spiele + {new} aus Free Packages (je {hours} Std.) auf {slots} Plätzen → fertig nach {dur}",
        "total_tip_pt_endless": "③ Playtime: Endlos-Modus (beide Grenzen aus) – wird von allein nie fertig",
        "total_tip_pool": "④ Steam lässt max. {pool} Spiele gleichzeitig laufen: Achievements und Playtime teilen sich diese Plätze; ein geholtes Spiel wird erst freigeschaltet, dann geidlet",
        "total_tip_bottleneck": "⑤ Engpass: {mode} wird zuletzt fertig – nur das bestimmt die Gesamtzeit",
        "total_tip_work": "⑥ Reine Laufzeit, wenn der PC durchgehend liefe: {dur}",
        "total_tip_rhythm": "⑦ Dein Tagesrhythmus: irgendein Modus läuft ~{pct} % der Zeit → fertig in etwa {dur}",
        "total_tip_no_rhythm": "⑦ Tagesrhythmus: noch zu wenig Verlauf (braucht einen Tag), Annahme: durchgehend",
        "total_tip_range": "⑧ Realistische Spanne (Tempo von Free Packages): {low} bis {high}",
        "free_card_eta": "ETA (alle offen)",
        "free_sub_open": "{open} offen",
        "free_sub_open_unloaded": "{open} offen · ~{unloaded} noch nicht geladen",
        "free_sub_skipped": "{skipped} übersprungen ↗",
        "free_scan_eta_suffix": "  ·  Scan-ETA ~{dur}",
        "free_scan_rate_limit": "⏳ Steam-Store Rate-Limit (429) bei {loaded} / {total} – setzt automatisch fort in {clock} (Cache gespeichert)",
        "free_scan_retry": "⏳ Steam-Store kurz nicht erreichbar (#{attempt}) bei {loaded} / {total} – neuer Versuch automatisch in {clock} …",
        "overall": "Gesamtfortschritt (ganze Bibliothek)",
        "view_playtime": "⏱ Spielzeit",
        "view_achievements": "🏆 Achievements",
        "view_free": "🎁 Free Packages",
        "col_achievements": "Achievements",
        "col_open": "Offen",
        "row_no_achievements": "– keine",
        "overall_ach_base": "{percent} %  ·  {done} von {total} Spielen fertig",
        "overall_ach_library": "Bibliothek: {unlocked} / {ach_total} Achievements",
        "overall_ach_steam": "Steam-Profil: {unlocked} / {total} Achievements, {perfect} perfekt",
        "overall_ach_steam_scan": "(prüfe {done} / {total} Spiele …)",
        "overall_ach_steam_approx": "(≈)",
        "overall_ach_all": "{all} in Bibliothek",
        "ach_count_label": "Achievement-Zählung:",
        "ach_count_library": "Ganze Bibliothek",
        "ach_count_steam": "Wie das Steam-Profil",
        "ach_count_explain_btn": "Warum zwei Zahlen?",
        "ach_count_hint": "Beide sind einzeln an- und abschaltbar. „Ganze Bibliothek“ zählt jedes Achievement jedes Spiels, das du besitzt. „Wie das Steam-Profil“ lässt die Spiele weg, die Steam nicht mitzählt („Steam lernt dieses Spiel noch kennen“) – das ist die Zahl auf deinem Profil. Welche Spiele das sind, prüft die App beim ersten Mal eine Weile (eine Store-Seite alle 2 Sekunden) und merkt es sich dann.",
        "ach_count_explain_title": "Warum zeigt Steam weniger Achievements?",
        "ach_count_explain": (
            "Keine der beiden Zahlen ist falsch – sie zählen verschiedene Dinge.\n\n"
            "GANZE BIBLIOTHEK\n"
            "Die App fragt Steam bei jedem Spiel, das du besitzt: Wie viele Achievements gibt es, wie viele hast du? "
            "Das wird alles addiert. Jedes Achievement zählt, aus jedem Spiel.\n\n"
            "WIE DAS STEAM-PROFIL\n"
            "Dein Profil (Achievement-Vitrine, Achievement-Sammler, abgeschlossene Spiele) ist strenger. Spiele, auf "
            "deren Store-Seite „Steam is learning about this game“ steht (früher „Profile Features Limited“), werden "
            "weggelassen. Steams eigener Hinweis dazu: „does not contribute to global Achievement or game collector "
            "counts“ – zählt nicht zu den Achievement- und Sammler-Zahlen. Steam hebt die Sperre automatisch auf, "
            "sobald ein Spiel genug Verkäufe und echte Spieler hat. Billigspiele mit vielen Achievements fallen "
            "deshalb oft raus.\n\n"
            "SO FINDET DIE APP ES HERAUS\n"
            "Die App liest die Store-Seite jedes Spiels, eine Seite alle 2 Sekunden, damit Steam nicht blockt. "
            "Abkürzungen gibt es nicht: Ältere Spiele behalten ihre tausenden Achievements und ihre Sammelkarten und "
            "können trotzdem gesperrt sein („18+“ hat 5.000 Achievements, „Deuterium Wars“ hat Karten – beide zählen nicht).\n"
            "Die Antworten stehen in profile_features_cache.json: „zählt“ 60 Tage, „zählt nicht“ 7 Tage, „keine Store-Seite“ 14 Tage. Unter Einstellungen → Extras siehst du, wie weit die Prüfung ist, und kannst sie neu starten.\n\n"
            "WARUM ES TROTZDEM LEICHT ABWEICHEN KANN\n"
            "• Spiele ohne Store-Seite (entfernt, in Deutschland gesperrt) lassen sich nicht prüfen. Die App zählt sie mit.\n"
            "• Steam speichert die Profil-Zahl und aktualisiert sie verzögert. Ein neues Achievement löst oft eine "
            "Neuzählung aus.\n"
            "• Steam zählt alle Spiele deines Kontos, auch die, die die App überspringt (Ausschlussliste, Filter). "
            "Diese Zahl tut das auch.\n\n"
            "Fun Fact: Valve hat die Sperre 2019 eingeführt – wegen Spielen, die nur gebaut wurden, um tausende "
            "Achievements zu verteilen."
        ),
        "ach_count_scan_start": "Steam-Profil-Zählung: prüfe {n} Spiele im Steam-Store (einmalig, danach gemerkt) …",
        "ach_count_scan_done": "Steam-Profil-Zählung: fertig – {limited} von {total} Spielen mit Achievements zählt Steam nicht („Steam is learning about this game“).",
        "ach_scan_status_off": "Steam-Profil-Prüfung: aus (oben „Wie das Steam-Profil“ einschalten).",
        "ach_scan_status_wait": "Steam-Profil-Prüfung: wartet auf die Bibliothek und ihre Achievement-Zahlen.",
        "ach_scan_status_running": "Steam-Profil-Prüfung: {done} von {total} Spielen geprüft – läuft, höchstens noch etwa {minutes} Min.",
        "ach_scan_status_partial": "Steam-Profil-Prüfung: {done} von {total} Spielen geprüft – der Rest folgt beim nächsten Laden der Bibliothek.",
        "ach_scan_status_done": "Steam-Profil-Prüfung: alle {total} Spiele mit Achievements geprüft – {full} zählen, {limited} zählt Steam nicht, {unknown} ohne Store-Seite (werden mitgezählt).",
        "ach_scan_restart_btn": "Prüfung neu starten …",
        "ach_scan_hint": "Was diese Prüfung macht: Steam hat keine Liste der Spiele, die es fürs Profil nicht mitzählt. Deshalb fragt die App den Steam-Store Spiel für Spiel – höflich langsam, eine Store-Seite alle 2 Sekunden, damit Steam sie nicht blockt. Darum ist die Profil-Zahl am Anfang eine Schätzung und wird mit jedem geprüften Spiel genauer, wie eine Hochrechnung am Wahlabend, aus der das Endergebnis wird. Die Antworten merkt sich die App in profile_features_cache.json („zählt“ 60 Tage, „zählt nicht“ 7 Tage, „keine Store-Seite“ 14 Tage). Beim nächsten Start ist die Zahl deshalb sofort genau, geprüft werden nur neue oder abgelaufene Spiele. „Prüfung neu starten“ löscht diese Datei komplett und prüft alle Spiele noch einmal – sinnvoll, wenn die Zahl komisch aussieht, die Prüfung mit Fehlern abgebrochen ist oder Steam viele Spiele geändert hat.",
        "catalog_cache": "Ganzen Steam-Katalog cachen (alle Apps auf Steam, nicht nur meine Bibliothek)",
        "catalog_update_btn": "Katalog aktualisieren",
        "catalog_rebuild_btn": "Katalog neu erstellen …",
        "catalog_title": "Steam-Katalog",
        "catalog_need_key": "Der Steam-Katalog braucht deinen Steam-Web-API-Key und deine SteamID64 (Einstellungen → Konto).",
        "catalog_rebuild_title": "Steam-Katalog neu erstellen?",
        "catalog_rebuild_confirm": "Das löscht steam_catalog.json und profile_features_cache.json komplett und lädt alles neu von Steam.\n\nApp-Liste und Achievement-Zahlen dauern etwa eine halbe Stunde, die Profil-Prüfung aller Spiele mit Achievements läuft etwa zwei Tage im Hintergrund (deine eigenen Spiele zuerst).\n\nMeist reicht „Katalog aktualisieren“: das fragt nur neue und geänderte Apps ab.\n\nJetzt neu erstellen?",
        "catalog_rebuild_log": "Steam-Katalog und Profil-Cache gelöscht – alles wird neu aufgebaut.",
        "catalog_start": "Steam-Katalog: lade neue und geänderte Apps …",
        "catalog_done": "Steam-Katalog fertig: {apps} Apps, {ach} mit Achievements ({new} neu oder geändert).",
        "catalog_failed": "Steam-Katalog: Steam nicht erreichbar – beim nächsten Mal geht es dort weiter, wo es aufgehört hat.",
        "catalog_status_off": "Aus – nur die Spiele deiner Bibliothek werden geprüft und gecacht.",
        "catalog_status_empty": "Noch nicht geladen – „Katalog aktualisieren“ drücken.",
        "catalog_status_list": "Lade die App-Liste von Steam: bisher {n} Apps …",
        "catalog_status_counts": "Zähle Achievements: {done} von {total} Apps (noch etwa {minutes} Min.) …",
        "catalog_status_details": "Lese Store-Details: {done} von {total} Apps (noch etwa {minutes} Min.) …",
        "ach_pot_btn": "Potenzial …",
        "ach_pot_title": "Achievement-Potenzial mit allen Free Packages",
        "ach_pot_owned": "Deine Achievements (freigeschaltet / gesamt)",
        "ach_pot_owned_games": "Deine Spiele mit Achievements",
        "ach_pot_free_apps": "Free Packages, die du noch nicht besitzt",
        "ach_pot_free_with_ach": "Davon mit Achievements",
        "ach_pot_free_ach": "Deren Achievements",
        "ach_pot_free_unknown": "Davon Achievement-Zahl noch unbekannt",
        "ach_pot_total": "Insgesamt möglich (alles eingelöst)",
        "ach_pot_open": "Noch freizuschalten",
        "ach_pot_share": "Schon freigeschaltet vom Möglichen",
        "ach_pot_top": "Free Packages mit den meisten Achievements:",
        "ach_pot_col_game": "Spiel",
        "ach_pot_col_ach": "Achievements",
        "ach_pot_hint": "Annahme: Jedes Free Package aus der Free-Packages-Liste (und mit ganzem Steam-Katalog jede kostenlose App im Katalog) wird eingelöst, und jedes Achievement darin lässt sich freischalten. Apps, die du schon besitzt, zählen nur einmal.",
        "overall_ach_potential": "Möglich mit allen Free Packages: {total} (+{free})",
        "catalog_stats_col_what": "Was",
        "catalog_stats_col_count": "Anzahl",
        "catalog_stats_apps": "Apps im Katalog",
        "catalog_stats_details": "… davon mit Store-Details",
        "catalog_stats_free_now": "Gerade kostenlos (Free-to-Play + 0-€-Angebote)",
        "catalog_stats_f2p": "Free-to-Play / immer kostenlos",
        "catalog_stats_giveaways": "Gerade -100 %-Aktionen",
        "catalog_stats_discounted": "Gerade im Angebot",
        "catalog_stats_with_ach": "Mit Achievements",
        "catalog_stats_ach_total": "Achievements auf ganz Steam",
        "catalog_stats_cards": "Mit Sammelkarten",
        "catalog_stats_owned": "Davon in deiner Bibliothek",
        "catalog_stats_owned_ach": "Davon deine Spiele mit Achievements",
        "catalog_stats_profile_checked": "Steam-Profil-Prüfung erledigt",
        "catalog_stats_profile_limited": "„Steam lernt dieses Spiel noch kennen“",
        "catalog_stats_synced": "Letzter Abgleich der App-Liste",
        "catalog_stats_refresh": "Aktualisieren",
        "catalog_stats_hint": "Alles stammt aus steam_catalog.json im Cache-Ordner. Preise und Rabatte sind die des deutschen Stores und werden einmal am Tag neu gelesen.",
        "catalog_kind_game": "Spiele",
        "catalog_kind_demo": "Demos",
        "catalog_kind_mod": "Mods",
        "catalog_kind_movie": "Filme",
        "catalog_kind_dlc": "DLCs",
        "catalog_kind_guide": "Anleitungen",
        "catalog_kind_software": "Software",
        "catalog_kind_video": "Videos",
        "catalog_kind_series": "Serien",
        "catalog_kind_episode": "Episoden",
        "catalog_kind_hardware": "Hardware",
        "catalog_kind_music": "Soundtracks",
        "catalog_kind_beta": "Betas / Playtests",
        "catalog_kind_tool": "Werkzeuge",
        "catalog_kind_advertising": "Werbung",
        "catalog_kind_other": "Sonstiges",
        "catalog_kind_no_store": "Ohne Store-Seite (versteckt, entfernt, regional gesperrt)",
        "catalog_kind_unknown": "Store-Details noch nicht gelesen",
        "free_catalog_added": "Katalog: {n} weitere kostenlose Einträge ergänzt, die die Store-Suche nicht gezeigt hat.",
        "free_catalog_instant": "⚡ {n} kostenlose Einträge sofort aus dem Katalog – die Store-Suche ergänzt den Rest …",
        "catalog_left_h": "{n} Std.",
        "catalog_left_min": "{n} Min.",
        "catalog_hint": "Was das macht: Statt jedes neue Spiel erst nachzuschlagen, wenn es ankommt, lernt die App die Antworten für ALLE Apps auf Steam einmal vorab – wie eine Inventur im ganzen Supermarkt, statt jeden Tag bei 30 neuen Dosen nach dem Preis zu fragen. Deine eigenen Spiele kommen immer zuerst dran. App-Liste und Achievement-Zahlen (nutzt auch Free Packages) dauern etwa eine halbe Stunde; die Profil-Prüfung liest eine Store-Seite alle 2,5 Sekunden, darum braucht der allererste komplette Durchlauf etwa zwei Tage im Hintergrund – danach kommen nur noch neue Spiele dazu. „Katalog aktualisieren“ fragt nur neue und geänderte Apps ab (auch automatisch einmal am Tag), „Katalog neu erstellen“ löscht die Dateien und fängt bei null an. Alles liegt sortiert (0 bis ∞) in deinem Cache-Ordner: {folder}. App-Updates fassen diese Dateien nie an.",
        "cache_dir": "Cache-Ordner",
        "cache_group": "Cache & Steam-Katalog (steam_cache.db)",
        "cache_storage": "Caches speichern:",
        "cache_storage_file": "in einer Datei (steam_cache.db)",
        "cache_storage_memory": "nur im Arbeitsspeicher (RAM)",
        "cache_storage_hint": "Alle Caches liegen (Katalog, Profil-Prüfung, Free Packages, App-Details, Preise, Tags, Lizenzarten) in EINER SQLite-Datei statt in sieben JSON-Dateien – wie ein Aktenschrank mit beschrifteten Schubladen statt sieben Schuhkartons. Beim Speichern wird nur die Schublade neu geschrieben, die sich geändert hat, nicht der ganze 50-MB-Karton. „Nur im Arbeitsspeicher“ schreibt gar nichts auf die Platte: spart Platz, aber bei jedem Programmstart fängt alles bei null an (der Katalog lädt neu, die Profil-Prüfung beginnt von vorn).",
        "cache_col_name": "Cache",
        "cache_col_entries": "Einträge",
        "cache_col_size": "Größe",
        "cache_col_changed": "Geändert",
        "cache_col_rule": "Aktualisieren",
        "cache_name_steam_catalog": "Steam-Katalog",
        "cache_name_profile_features_cache": "Steam-Profil-Prüfung",
        "cache_name_free_cache": "Free-Packages-Suche",
        "cache_name_appdetails_cache": "App-Details",
        "cache_name_prices_cache": "Preise",
        "cache_name_store_tags_cache": "Store-Tags (Sammlungen)",
        "cache_name_license_kinds_cache": "Lizenzarten",
        "cache_rule": "Gewählten Cache aktualisieren:",
        "cache_unit_auto": "automatisch (eigener Takt)",
        "cache_unit_never": "nie (nur von Hand)",
        "cache_unit_minutes": "Minuten",
        "cache_unit_hours": "Stunden",
        "cache_unit_days": "Tage",
        "cache_rule_every_text": "alle {n} {unit}",
        "cache_rule_floor_suffix": " (mindestens {dur})",
        "cache_refresh_btn": "Aktualisieren",
        "cache_delete_btn": "Löschen",
        "cache_export_btn": "Als JSON exportieren …",
        "cache_refresh_all_btn": "Alle aktualisieren",
        "cache_delete_all_btn": "Alle löschen",
        "cache_rule_hint": "Aktualisierungs-Regeln greifen erst, wenn ein Cache fertig ist, und nie, während er noch lädt. „Automatisch“ behält die bisherigen Takte (Katalog einmal am Tag, Profil-Antworten 7–60 Tage, Preise einen Tag …). Alle N Minuten/Stunden/Tage: Der Katalog macht ein Update, die Profil-Prüfung fragt Antworten, die älter sind, neu ab, die Free-Packages-Suche läuft neu, und die Caches, die sich selbst füllen (App-Details, Preise, Tags, Lizenzarten), behalten ihre Einträge, gelten aber als alt und fragen bei der nächsten Nutzung neu bei Steam. Aktualisieren löscht nie etwas – nur „Löschen“ leert einen Cache. Damit Steam die App nie sperrt, warten Katalog, Profil-Prüfung und Free-Packages-Suche mindestens eine Stunde, die anderen mindestens 15 Minuten.",
        "catalog_prices": "Preise (aktuell + historisch tiefster) für den ganzen Katalog speichern",
        "catalog_prices_hint": "Standard aus. Sobald der Katalog fertig ist, holt die App im Hintergrund den Preis jeder kostenpflichtigen App auf Steam (200 Apps alle 2 Sekunden, etwa einmal am Tag) – mit IsThereAnyDeal-Key auch den historisch tiefsten Preis (Key: Tab Spielzeit → Preis-Ziel). Dann kennen „Preis pro Stunde“ und die Statistik jedes Spiel, nicht nur deine. Kostet ein paar MB in steam_cache.db.",
        "cache_sqlite_hint": "Reinschauen? Das kostenlose Programm „DB Browser for SQLite“ (sqlitebrowser.org) öffnet {file} – Tabelle „docs“, eine Zeile pro Eintrag, durchsuchbar und sortierbar. Vorher diese App schließen oder die Datei schreibgeschützt öffnen. „Als JSON exportieren“ schreibt einen Cache als lesbare Datei.",
        "cache_running": "läuft …",
        "cache_summary": "{n} Caches gespeichert · {where}",
        "cache_summary_file": "Datei {size}: {file}",
        "cache_summary_memory": "nur im Arbeitsspeicher – nichts auf der Platte, weg beim Beenden",
        "cache_summary_legacy": "· {n} alte JSON-Datei(en) werden bei der nächsten Nutzung übernommen",
        "cache_summary_versions": "· SQLite {sqlite} · Datenbank-Format {schema}",
        "cache_refreshed": "Cache „{name}“ wird aktualisiert.",
        "cache_refresh_all_confirm": "Jetzt alle Caches aktualisieren?\n\nDer Katalog macht ein Update, die Profil-Prüfung fragt jedes Spiel neu ab (die alten Antworten bleiben bis dahin), die Free-Packages-Suche geht den Store erneut durch und ergänzt Neues (die Liste bleibt), und die anderen Caches behalten ihre Einträge, gelten aber als alt. Gelöscht wird nichts. Das kann lange dauern und fragt Steam viel.",
        "cache_refreshed_all": "{n} Caches werden aktualisiert.",
        "cache_delete_confirm": "Cache „{name}“ löschen?\n\nEr wird beim nächsten Bedarf neu von Steam geladen.",
        "cache_deleted": "Cache „{name}“ gelöscht.",
        "cache_delete_all_confirm": "ALLE Caches löschen?\n\nNichts Persönliches geht verloren (Einstellungen, eingelöste Pakete, Übersprungene und Logs sind keine Caches), aber alles wird neu bei Steam abgefragt.",
        "cache_deleted_all": "{n} Caches gelöscht, steam_cache.db verkleinert.",
        "cache_exported": "Exportiert: {file}",
        "cache_export_empty": "Dieser Cache ist leer – nichts zu exportieren.",
        "cache_storage_to_memory_confirm": "Caches ab jetzt nur im Arbeitsspeicher halten?\n\nJa = steam_cache.db jetzt auch löschen (gibt den Platz frei)\nNein = Datei behalten (bleibt ungenutzt, solange „nur im Arbeitsspeicher“ an ist)\nAbbrechen = nichts ändern\n\nWas jetzt geladen ist, bleibt bis zum Beenden erhalten.",
        "cache_storage_changed_file": "Caches werden wieder in steam_cache.db geschrieben.",
        "cache_storage_changed_memory": "Caches werden ab jetzt nur im Arbeitsspeicher gehalten.",
        "cache_dir_default_btn": "Standard",
        "cache_dir_hint": "Hier liegen alle Caches (Free Packages, Profil-Prüfung, Steam-Katalog, Preise, Tags …), getrennt von deinen Einstellungen und deinem Fortschritt. Standard: der Ordner „cache“ im Datenordner. Wählst du einen anderen Ordner, ziehen die Dateien dorthin um – nichts muss neu geladen werden. Caches lassen sich jederzeit neu von Steam laden; Updates fassen sie nie an.",
        "cache_dir_moved": "Caches verschoben nach {path}: {files}",
        "cache_dir_changed": "Cache-Ordner ist jetzt {path} ({n} Cache-Datei(en) verschoben).",
        "cache_dir_refused": "{path} geht nicht als Cache-Ordner (Systemordner oder kein vollständiger Pfad). Der Cache-Ordner bleibt, wie er war. Nimm einen Ordner in deinem Benutzerordner, im Programmordner oder auf einem anderen Laufwerk.",
        "ach_scan_restart_title": "Steam-Profil-Prüfung neu starten?",
        "ach_scan_restart_confirm": "Damit wird profile_features_cache.json komplett gelöscht – alle gemerkten Antworten sind weg.\n\nDanach prüft die App alle Spiele mit Achievements neu, eine Store-Seite alle 2 Sekunden. Bei einer großen Bibliothek kann das eine Stunde oder länger dauern. Bis dahin ist die Zahl „Steam-Profil“ wieder eine Schätzung.\n\nNeu starten?",
        "ach_scan_restart_log": "Steam-Profil-Prüfung: Cache gelöscht, alle Spiele werden neu geprüft …",
        "ach_progress_loading": "Lade Achievement-Stand …",
        "ach_progress_loaded": "Achievement-Stand geladen: {done} fertig, {open} mit offenen Achievements ({total} Spiele mit Achievements).",
        "ach_list_title": "Spiele mit offenen Achievements",
        "ach_list_summary": "{todo} Spiele mit offenen Achievements\nÜbersprungen: {done} bereits fertig, {excluded} ausgeschlossen, {no_stats} ohne Achievements",
        "running_games": "Diese Spiele laufen gerade",
        "col_name": "Spiel",
        "col_state": "Status",
        "col_elapsed": "Gelaufen",
        "col_remaining": "Restzeit",
        "col_progress": "Fortschritt",
        "col_appid": "AppID",
        "col_hours": "Gespielt (Std.)",
        "col_runs": "Läuft noch",
        "hint_target": "läuft bis knapp darüber (+6 Min.)",
        "hint_hours_per_game": "0 = aus (dann wirkt nur Ziel-Spielzeit)",
        "started_target": "Gestartet: {todo} Spiele, {parallel} gleichzeitig, jedes bis knapp über {target} Std. – die kürzesten zuerst.",
        "state_starting": "⏳ startet",
        "state_achievements": "🏆 Achievements",
        "state_running": "▶ läuft",
        "state_finished": "✔ fertig",
        "state_stopped": "■ gestoppt",
        "state_error": "✖ Fehler",
        "duration_short": "{hours} Std. {minutes} Min.",
        "group_account": "Steam-Konto (optional – funktioniert auch ohne API-Key)",
        "hint_api_key": "optional · steamcommunity.com/dev/apikey",
        "hint_steam_id": "optional · 17 Ziffern, sonst automatisch aus Steam",
        "api_mode_label": "Aktiver Modus",
        "api_mode_hybrid": "✔ Steam Web API + lokaler Cache (am genauesten – empfohlen)",
        "api_mode_local": "⚡ Nur lokaler Steam-Client (kein API-Key nötig)",
        "api_mode_invalid": "⚠ API-Key muss 32 Zeichen haben (oder leer lassen für Lokal-Modus)",
        "compare_modes_btn": "ℹ️ Vorteile & Nachteile",
        "compare_modes_title": "Lokal-Modus (ohne Key) vs. Steam Web API-Key",
        "compare_modes_body": (
            "1. Mit Steam Web API-Key + lokalem Cache (empfohlen, wenn vorhanden)\n"
            "  + Höchste Genauigkeit: echte Cloud-Spielzeiten über alle PCs / Steam Deck direkt von Valve.\n"
            "  + Vollständiger Achievement-Stand (freigeschaltet / gesamt) für ALLE Spiele vorab in ~3 Sek.\n"
            "  + Bereits zu 100 % fertige Spiele werden automatisch ohne Worker-Start übersprungen.\n"
            "  + Wird zusätzlich mit dem lokalen Steam-Cache kombiniert – kein Titel geht verloren.\n"
            "  - Kostenloser API-Key unter steamcommunity.com/dev/apikey nötig (kein eingeschränktes Konto).\n"
            "  - Steam-Datenschutz „Spieldetails“ muss auf Öffentlich stehen.\n\n"
            "2. Ohne API-Key – nur lokaler Steam-Client (ähnlich wie SAM)\n"
            "  + Keine Einrichtung: startet sofort ohne API-Key und ohne SteamID64.\n"
            "  + Funktioniert auch bei privatem Steam-Profil (Spieldetails privat).\n"
            "  + Liest aktiven Account (loginusers.vdf), Bibliothek (packageinfo/appinfo.vdf),\n"
            "    lokale Spielzeiten (localconfig.vdf) und gecachte Erfolge (appcache/stats/*.bin) rein lokal.\n"
            "  + Spielzeit-Idlen und Achievements-Freischalten funktionieren 100 % identisch.\n"
            "  - Spielzeiten zeigen nur den Stand, den Steam lokal auf diesem PC kennt (auf anderen\n"
            "    Geräten gespielte Titel stehen evtl. bei 0,0 Std.).\n"
            "  - Achievement-Zahlen vorab nur für Spiele, die Steam schon in appcache/stats zwischengespeichert\n"
            "    hat; andere zeigen „?“, bis sie einmal gestartet werden.\n\n"
            "Wichtig für BEIDE Modi:\n"
            "  • Zum Idlen und Achievements-Freischalten muss der Steam-Client immer laufen und angemeldet sein.\n"
            "  • Dein Steam-Passwort oder Steam-Guard-Code wird NIEMALS benötigt."
        ),
        "hint_excluded": "Spiele, die nie gestartet werden",
        "hint_test_appid": "nur für den Test-Knopf (480 = Spacewar)",
        "hint_language": "gilt nach einem Neustart",
        "save_button": "Speichern",
        "library": "Deine Bibliothek",
        "include_games": "Spiele",
        "include_free": "Kostenlos",
        "include_apps": "Apps & Werkzeuge",
        "include_extra": "Eigene AppIDs",
        "reload": "🔄 Neu laden",
        "col_kind": "Typ",
        "col_played": "Stunden",
        "kind_game": "🎮 Spiel",
        "kind_free": "🆓 Kostenlos",
        "kind_app": "🛠 App/Werkzeug",
        "kind_extra": "➕ Eigene",
        "row_running": "▶ läuft",
        "row_waiting": "⏳ wartet",
        "row_open": "○ offen",
        "row_checked": "✔ geprüft (geschützt)",
        "row_done": "✔ fertig",
        "group_price": "Ziel pro Spiel: Preis pro Stunde",
        "target_mode": "Ziel",
        "target_mode_hours": "Feste Ziel-Spielzeit (oben)",
        "target_mode_price": "Bis Preis pro Stunde erreicht",
        "target_mode_combo": "Kombiniert: Kaufspiele nach Preis, Rest nach Spielzeit",
        "retarget_confirm": "Du hast das Ziel geändert, während Playtime läuft.\n\nVorher: {old}\nNeu: {new}\n\nDie Warteschlange wird mit dem neuen Ziel neu aufgebaut. Laufende Spiele, deren Restzeit sich ändert, stoppen kurz und starten sofort mit der neuen Restzeit neu (die schon gelaufene Zeit zählt). Spiele, die das neue Ziel schon erreicht haben, sind fertig.\n\nNeues Ziel jetzt übernehmen?",
        "retarget_cancelled": "Zieländerung verworfen – der Lauf behält das alte Ziel.",
        "retarget_accepted": "Neues Ziel für den laufenden Lauf: {new}",
        "retarget_done": "Ziel live geändert: {restarted} laufende(s) Spiel(e) starten mit neuer Restzeit neu, {waiting} warten.",
        "retarget_sum_price": "bis {goal} €/h (Preis pro Stunde)",
        "retarget_sum_combo": "kombiniert – Kaufspiele bis {goal} €/h, Gratisspiele, Apps und Tools bis {rest}",
        "retarget_rest_none": "gar nicht (Ziel-Spielzeit 0)",
        "retarget_sum_endless": "endlos – bis du Stopp drückst",
        "retarget_sum_pass": "{hours} h pro Spiel",
        "retarget_sum_hours": "feste Ziel-Spielzeit {target} h (pro Durchgang: {limit})",
        "retarget_no_limit": "ohne Grenze",
        "hint_target_mode": "Preis-Modus: Jedes Spiel bekommt sein eigenes Ziel aus dem Preis. Gratisspiele und Spiele ohne Preis bleiben außen vor. Kombiniert: Spiele mit Preis laufen bis zum Preis pro Stunde, Gratisspiele, Apps und Tools bis zur festen Ziel-Spielzeit oben.",
        "price_source": "Preis",
        "price_source_regular": "Steam-Normalpreis (ohne Rabatt)",
        "price_source_current": "Aktueller Steam-Preis (mit Sale)",
        "price_source_lowest": "Steam-Tiefstpreis aller Zeiten (IsThereAnyDeal)",
        "price_source_own": "Nur meine eigenen Preise",
        "hint_price_source": "Ein selbst eingetragener Preis (Rechtsklick aufs Spiel oder CSV-Import) gewinnt immer.",
        "price_goal": "Ziel (€ pro Stunde)",
        "hint_price_goal": "0,00 = läuft, bis der Preis pro Stunde gerundet 0,00 € zeigt (unter 0,005 €). Beispiel: 0,49 € → 98 Std., 1,79 € → 358 Std.",
        "price_max_hours": "Obergrenze (Stunden, 0 = keine)",
        "hint_price_max_hours": "Bremst teure Spiele: 59,99 € bräuchten 12.000 Std. für 0,00 €/Std.",
        "price_country": "Store-Land",
        "hint_price_country": "Zwei Buchstaben, bestimmt die Währung (DE = Euro).",
        "itad_key": "IsThereAnyDeal-Schlüssel",
        "hint_itad_key": "Nur für „Tiefstpreis aller Zeiten“. Kostenlos auf isthereanydeal.com (Apps → App registrieren). Ohne Schlüssel gilt der Normalpreis.",
        "itad_get_key": "Schlüssel holen…",
        "price_import_csv": "Eigene Preise importieren (CSV)…",
        "price_reload": "Preise jetzt neu laden",
        "price_loading": "Lade Preise für {count} Spiele…",
        "price_loaded": "Preis pro Stunde: {priced} von {total} Spielen haben einen Preis und ein Ziel ({own} eigene Preise).",
        "price_no_itad_key": "Kein IsThereAnyDeal-Schlüssel: statt des Tiefstpreises gilt der Normalpreis.",
        "price_ctx_own": "€ Eigenen Preis eintragen…",
        "price_own_title": "Eigener Preis",
        "price_own_prompt": "Was hast du für {name} bezahlt? (z. B. 1,79 – leer lassen zum Entfernen)",
        "price_own_saved": "Eigener Preis für {name}: {price}",
        "price_imported": "{count} eigene Preise importiert, {bad} Zeilen nicht verstanden. Format pro Zeile: AppID;Preis oder Name;Preis",
        "playtime_mode_price": "Jedes Spiel läuft bis zu seinem eigenen Ziel aus dem Preis pro Stunde (siehe Kasten unten).",
        "playtime_mode_combo": "Kombiniert: Spiele mit Preis laufen bis zum Preis pro Stunde (Kasten unten), Gratisspiele, Apps und Tools bis {target} h.",
        "playtime_mode_combo_no_free": "Kombiniert, aber die Ziel-Spielzeit ist 0: Es laufen nur Spiele mit Preis. Trag Stunden für Gratisspiele, Apps und Tools ein.",
        "tab_stats": "📈  Statistik",
        "stats_refresh": "Aktualisieren",
        "stats_load_prices": "Preise laden",
        "stats_empty": "Lade zuerst deine Bibliothek (Reiter Übersicht) – dann erscheinen hier alle Zahlen.",
        "stats_no_prices": "Noch keine Preise geladen – klick auf „Preise laden“ für Kontowert und Preis pro Stunde (Steam-Store, kostenlos, ohne Schlüssel).",
        "stats_status": "{total} Titel, {priced} mit Preis. Kontowert und Preis pro Stunde nutzen: {source} (änderbar unter Einstellungen › Preis pro Stunde). Eigene Preise gewinnen immer.",
        "st_games": "Titel",
        "st_played": "Gespielt",
        "st_played_sub": "{pct} gespielt · {unplayed} nie gestartet",
        "st_hours": "Gesamtspielzeit",
        "st_hours_sub": "das sind {days} Tage am Stück",
        "st_avg": "Ø pro gespieltem Spiel",
        "st_avg_sub": "Median {median}",
        "st_value": "Kontowert",
        "st_value_sub": "normal {regular} · jetzt {current}\nTiefstpreis {lowest}",
        "st_unplayed_value": "Wert nie gespielt",
        "st_unplayed_value_sub": "der berühmte Pile of Shame",
        "st_per_hour": "Preis pro Stunde",
        "st_per_hour_sub": "über {priced} Spiele mit Preis (gespielte)",
        "st_at_goal": "Bei 0,00 € pro Stunde",
        "st_at_goal_sub": "Spiele, die schon auf 0,00 €/h runden",
        "st_ach": "Achievements",
        "st_ach_missing": "erst Achievement-Zahlen laden",
        "st_perfect": "Perfekte Spiele",
        "st_perfect_sub": "von {games} Spielen mit Achievements",
        "st_started": "Angefangen",
        "st_started_sub": "Spiele mit mindestens einem Achievement",
        "st_ach_avg": "Ø Fortschritt",
        "st_ach_avg_sub": "über alle Spiele mit Achievements",
        "st_buckets": "Verteilung der Spielzeit",
        "st_top_played": "Meistgespielt",
        "st_worst": "Teuerste Stunden",
        "st_closest": "Fast bei 0,00 €/h",
        "st_col_name": "Name",
        "st_col_hours": "Stunden",
        "st_col_price": "Preis",
        "st_col_per_hour": "€/h",
        "st_bucket_never": "nie",
        "st_bucket_lt1": "< 1 h",
        "st_bucket_h1_5": "1–5 h",
        "st_bucket_h5_20": "5–20 h",
        "st_bucket_h20_100": "20–100 h",
        "st_bucket_h100": "100+ h",
        "st_kind_game": "Spiele",
        "st_kind_free": "gratis",
        "st_kind_app": "Tools",
        "st_kind_extra": "extra",
        "lib_ctx_start_playtime": "▶ Dieses Spiel jetzt idlen",
        "lib_ctx_start_ach": "🏆 Achievements für dieses Spiel jetzt freischalten",
        "lib_ctx_requeue_ach": "↻ Erneut für Achievements prüfen",
        "lib_ctx_retry_protected": "🔁 Diesen geschützten Titel erneut versuchen",
        "lib_ctx_requeued_ach": "Wieder in Achievement-Warteschlange aufgenommen: {name}",
        "lib_ctx_copy_appid": "📋 AppID kopieren ({appid})",
        "lib_ctx_ach_view": "🏆📊 Achievements & Statistiken (freischalten, sperren, Werte ändern) …",
        "achv_title": "Achievements – {name}",
        "achv_loading": "Lese die Achievements von {name} aus Steam … (Steam zeigt das Spiel ein paar Sekunden als laufend)",
        "achv_hint": "Eine oder mehrere Zeilen markieren (Strg / Umschalt + Klick) und freischalten oder wieder sperren. 🔒 = geschützt: nur der Server des Spiels darf es ändern, Steam ignoriert die App. In den automatischen Läufen bleiben Achievements aus – dieses Fenster ändert nur, was du markierst.",
        "achv_search": "Suche:",
        "achv_show_all": "Alle",
        "achv_show_unlocked": "Freigeschaltet",
        "achv_show_locked": "Gesperrt",
        "achv_col_state": "",
        "achv_col_display": "Achievement",
        "achv_col_desc": "Beschreibung",
        "achv_col_when": "Freigeschaltet am",
        "achv_col_percent": "Spieler",
        "achv_hidden": "(verstecktes Achievement)",
        "achv_summary": "{name}: {got} von {total} freigeschaltet · {protected} geschützt",
        "achv_none": "{name} hat keine Achievements (oder Steam hat keine geschickt).",
        "achv_error": "Steam hat nicht geantwortet: {error}",
        "achv_nothing_selected": "Nichts zu ändern: markiere Achievements, die noch nicht in diesem Zustand sind (geschützte werden ausgelassen).",
        "achv_confirm_unlock": "{n} Achievement(s) von {name} freischalten? Steam speichert das sofort in deinem Profil.",
        "achv_confirm_lock": "{n} Achievement(s) von {name} wieder sperren? Das Freischalt-Datum geht verloren; Steam speichert das sofort.",
        "achv_saving": "Speichere die Änderung bei Steam …",
        "achv_changed": "{name}: {ok} von {n} Achievement(s) geändert.",
        "achv_unlock": "✓ Markierte freischalten",
        "achv_lock": "✗ Markierte wieder sperren",
        "achv_reload": "↻ Neu laden",
        "achv_tab_ach": "🏆 Achievements",
        "achv_tab_stats": "📊 Statistiken",
        "achv_select_all": "Alle angezeigten markieren",
        "achv_select_invert": "Markierung umkehren",
        "achv_select_none": "Nichts markieren",
        "stats_hint": "Doppelklick auf einen Wert (oder Zeile markieren und Enter) und neuen Wert eintippen. Zu Steam geht erst etwas, wenn du \"Änderungen speichern\" drückst. 🔒 = geschützt (nur Server), ⤒ = darf nur steigen, ⌀ = Durchschnittsrate (nur lesen). Jede dieser Regeln kannst du in Einstellungen → Statistik- & Achievement-Editor abschalten.",
        "stats_loading": "Lese die Statistiken von {name} aus Steam …",
        "stats_none": "{name} hat keine bearbeitbaren Statistiken in Steams lokalem Schema-Speicher. Starte das Spiel einmal (oder öffne seine Achievement-Seite in Steam), damit Steam es herunterlädt, und lade dann neu.",
        "stats_disabled": "Der Statistik-Editor ist ausgeschaltet (Einstellungen → Statistik- & Achievement-Editor).",
        "stats_summary": "{name}: {total} Statistiken · {changed} geändert, noch nicht gespeichert",
        "stats_show_all": "Alle",
        "stats_show_changed": "Geändert",
        "stats_show_nondefault": "Nicht Standard",
        "stats_col_flags": "",
        "stats_col_display": "Statistik",
        "stats_col_name": "API-Name",
        "stats_col_value": "Wert",
        "stats_col_new": "Neuer Wert",
        "stats_col_default": "Standard",
        "stats_col_range": "Erlaubter Bereich",
        "stats_edit_title": "Statistik ändern",
        "stats_edit_prompt": "{display} ({name})\nAktueller Wert: {value}\nArt: {kind} · erlaubt: {range}\n\nNeuer Wert:",
        "stats_bad_value": "\"{text}\" ist keine gültige {kind}.",
        "stats_readonly": "{display} kann hier nicht geändert werden ({reason}).",
        "stats_save": "💾 Änderungen speichern",
        "stats_discard": "Änderungen verwerfen",
        "stats_set_default": "Markierte → Standard",
        "stats_add": "Zu Markierten addieren …",
        "stats_add_prompt": "Diesen Betrag zu jeder markierten Statistik addieren (negativ = abziehen):",
        "stats_restore": "⟲ Sicherung zurückspielen …",
        "stats_open_backups": "Sicherungsordner",
        "stats_reset_all": "⚠ Alle Statistiken zurücksetzen …",
        "stats_nothing": "Keine Änderungen zum Speichern.",
        "stats_blocked_only": "Keine der Änderungen kann gesendet werden:\n{lines}",
        "stats_confirm": "{n} Änderung(en) von {name} an Steam senden?\n\n{lines}",
        "stats_confirm_blocked": "\n\nNicht gesendet ({m}):\n{lines}",
        "stats_saving": "Speichere die Statistiken bei Steam …",
        "stats_changed": "{name}: {ok} von {n} Statistik(en) geändert.",
        "stats_backup_saved": "Sicherung der alten Werte: {path}",
        "stats_no_backups": "Für dieses Spiel gibt es noch keine Sicherungen.",
        "stats_backup_pick": "Sicherung wählen (neueste zuerst). Ihre Werte werden zu deinen offenen Änderungen – prüfen und \"Änderungen speichern\" drücken.",
        "stats_backup_row": "{when} · {count} Werte · {reason}",
        "stats_backup_none_differ": "Die Statistiken haben schon genau diese Werte.",
        "stats_reset_confirm": "JEDE Statistik von {name} auf den Standardwert zurücksetzen?{ach}\n\nSteam speichert das sofort. Vorher wird (falls eingeschaltet) eine Sicherung der aktuellen Werte geschrieben.",
        "stats_reset_confirm_ach": "\nAlle Achievements des Spiels werden dabei auch wieder gesperrt!",
        "stats_reset_done": "{name}: alle Statistiken zurückgesetzt.",
        "stats_reset_failed": "{name}: Steam hat das Zurücksetzen abgelehnt.",
        "stats_reason_unknown": "unbekannte Statistik",
        "stats_reason_avgrate": "Durchschnittsrate, nur lesen",
        "stats_reason_protected": "geschützt (nur Server)",
        "stats_reason_below_min": "unter dem Minimum",
        "stats_reason_above_max": "über dem Maximum",
        "stats_reason_increment_only": "darf nur steigen",
        "stats_reason_max_change": "größerer Sprung als das Spiel auf einmal erlaubt",
        "stats_reason_big_percent": "sehr große Änderung (in %)",
        "stats_reason_big_absolute": "sehr große Änderung",
        "stats_reason_unchanged": "gleich wie jetzt",
        "stats_kind_int": "ganze Zahl",
        "stats_kind_float": "Kommazahl",
        "stats_kind_avgrate": "Durchschnittsrate",
        "stats_range_any": "beliebig",
        "editor_group": "Statistik- & Achievement-Editor",
        "editor_intro": "Einstellungen für das Fenster hinter \"Achievements & Statistiken …\" (Rechtsklick auf ein Spiel in der Bibliothek). Nichts davon ist eine Vorschrift: jedes Sicherheitsnetz lässt sich abschalten. Die vorgegebenen Werte sind die empfohlenen.",
        "editor_section_stats": "Statistiken",
        "editor_section_safety": "Sicherheitsnetze (empfohlen: alle an)",
        "editor_section_warn": "Warnungen und Rückfrage",
        "editor_section_backup": "Sicherungen und Zurücksetzen",
        "editor_section_ach": "Achievements",
        "stats_editor_enabled": "Reiter \"Statistiken\" anzeigen",
        "stats_show_protected": "Geschützte Statistiken auflisten",
        "stats_show_avgrate": "Durchschnittsraten auflisten",
        "stats_float_decimals": "Nachkommastellen:",
        "stats_respect_limits": "Werte innerhalb von Minimum/Maximum des Spiels halten",
        "stats_respect_increment_only": "Statistiken, die nur steigen dürfen, nie verringern",
        "stats_respect_max_change": "Warnen, wenn ein Sprung größer ist, als das Spiel auf einmal erlaubt",
        "stats_edit_protected": "Auch geschützte (nur Server) Statistiken senden – Steam ignoriert sie meist",
        "stats_confirm_label": "Vor dem Speichern fragen:",
        "stats_confirm_always": "immer (empfohlen)",
        "stats_confirm_warnings": "nur bei Warnungen",
        "stats_confirm_never": "nie",
        "stats_warn_percent": "Warnen, wenn sich ein Wert um mehr als (%) ändert:",
        "stats_warn_absolute": "Warnen, wenn sich ein Wert um mehr als ändert:",
        "stats_warn_hint": "0 = diese Warnung ist aus. Warnungen blockieren nie – sie stehen nur in der Rückfrage.",
        "stats_backup": "Vor jeder Änderung eine Sicherung der alten Werte schreiben",
        "stats_backup_keep": "Sicherungen pro Spiel behalten (0 = alle):",
        "stats_save_wait_seconds": "Nach dem Speichern verbunden bleiben (Sekunden):",
        "stats_reset_enabled": "Knopf \"Alle Statistiken zurücksetzen\" anzeigen",
        "stats_reset_achievements_too": "Zurücksetzen sperrt auch alle Achievements wieder",
        "achv_confirm": "Vor dem Freischalten oder Sperren von Achievements fragen",
        "achv_fetch_percent": "Weltweite Freischalt-Raten laden (Spalte \"Spieler\")",
        "achv_allow_protected": "Auch geschützte Achievements versuchen – Steam ignoriert sie meist",
        "achv_default_filter": "Achievement-Liste zeigt beim Öffnen:",
        "single_playtime_started": "Einzel-Spielzeit gestartet: {name}",
        "single_playtime_queued_front": "Ganz nach vorne in die Spielzeit-Warteschlange geschoben: {name}",
        "single_ach_started": "Einzel-Achievements gestartet: {name}",
        "single_ach_queued_front": "Ganz nach vorne in die Achievements-Warteschlange geschoben: {name}",
        "single_already_running": "{name} läuft bereits.",
        "free_ctx_claim_now": "➕ Paket jetzt einzeln hinzufügen",
        "free_single_claiming": "Füge {name} einzeln hinzu …",
        "free_single_ok": "✔ {name} zur Steam-Bibliothek hinzugefügt!",
        "free_single_owned": "● {name} ist bereits in deiner Steam-Bibliothek.",
        "free_single_cooldown": "⏸ Steam-Cooldown aktiv bei {name}: {detail}",
        "free_single_failed": "✖ Konnte {name} nicht hinzufügen: {detail}",
        "free_single_already_busy": "{name} wird bereits hinzugefügt.",
        "row_excluded": "⛔ ausgeschlossen",
        "row_filtered": "– ausgefiltert",
        "overall_text": "{percent} %  ·  {done} von {total} Titeln fertig  ·  {all} in der Bibliothek",
        "library_loading": "Lade deine Bibliothek …",
        "library_missing": "Bibliothek noch nicht geladen – stelle sicher, dass Steam installiert ist (oder trag einen API-Key ein) und klicke auf Neu laden.",
        "loaded_detail": "{count} Titel geladen: {game} Spiele, {free} kostenlose, {app} Apps/Werkzeuge, {extra} eigene AppIDs.",
        "group_library": "Bibliothek & Speicherort",
        "extra_appids": "Eigene AppIDs",
        "hint_extra_appids": "alles andere, was du idlen willst",
        "steam_path": "Steam-Ordner",
        "hint_steam_path": "leer = automatisch suchen",
        "ach_only": "🏆 Nur Achievements",
        "state_saving": "💾 speichert",
        "confirm_ach_only": "Der Achievement-Modus schaltet Achievements aller Spiele deiner Bibliothek frei, die welche haben (außer der Ausschlussliste). Es wird keine Spielzeit gesammelt.\n\n{pacing}\n\nDas sieht man auf deinem Steam-Profil und es ist kaum rückgängig zu machen. Fortfahren?",
        "pacing_summary_all_instant": "Modus: {par} gleichzeitig, alle Achievements pro Spiel sofort.",
        "pacing_summary_custom": "Modus: {par} gleichzeitig, bis zu {max} pro Spiel, {delay}.",
        "pacing_all": "alle",
        "pacing_instant": "sofort (0 Sekunden)",
        "pacing_every": "1 alle {sec} Sekunden",
        "ach_started": "Nur Achievements: {todo} Spiele, {parallel} gleichzeitig. Übersprungen: {no_stats} ohne Achievements, {done} schon erledigt.",
        "ach_nothing": "Nichts zu tun – jedes Spiel mit Achievements ist schon erledigt oder ausgeschlossen.",
        "ach_summary": "In diesem Durchgang freigeschaltete Achievements: {count}",
        "language": "Sprache",
        "language_restart": "Die neue Sprache gilt nach einem Neustart des Programms.",
        "show": "Liste anzeigen",
        "test": "Test (2 Min.)",
        "start": "▶ Start (Spielzeit)",
        "stop": "Stop",
        "reset": "Erledigt-Listen zurücksetzen",
        "status": "Laufend: {running}   Fertig: {done}   Gesamt: {total}",
        "idle": "Bereit.",
        "loading": "Lade deine Bibliothek von Steam …",
        "loaded": "{count} Spiele in deiner Bibliothek.",
        "list_title": "Spiele zum Abarbeiten",
        "list_summary": "{todo} Spiele zum Abarbeiten · geschätzte Gesamtdauer: {duration}\nÜbersprungen: {done} bereits erledigt, {excluded} ausgeschlossen, {playtime} haben das Ziel schon erreicht",
        "duration": "{days} T {hours} Std.",
        "invalid": "Bitte prüfe diese Felder: {fields}",
        "dll_missing": "Die Steamworks-Bibliothek (steam_api64.dll / libsteam_api.dylib / libsteam_api.so) wurde nicht automatisch gefunden. Installiere ein passendes Steam-Spiel für dein System oder kopiere die Datei in deinen Datenordner.",
        "confirm_reset": "Vergessen, welche Spiele schon erledigt sind (Spielzeit und Achievements)?",
        "reset_done": "Erledigt-Liste geleert.",
        "started": "Gestartet: {todo} Spiele, {parallel} gleichzeitig, je {hours} Std.",
        "stopping": "Beende alle Spiele …",
        "stopped": "Alle Spiele beendet.",
        "finished": "Alle Spiele sind fertig. 🎉",
        "nothing": "Nichts zu tun – jedes Spiel ist erledigt, ausgeschlossen oder hat das Ziel schon erreicht.",
        "confirm_quit": "Es laufen noch Spiele. Beenden und schließen?",
        "test_started": "Test gestartet: AppID {appid} für 2 Minuten.",
        "busy": "Es läuft bereits ein Durchgang.",
        "save": "Einstellungen gespeichert.",
        "autostart": "Mit dem PC starten (bei der Anmeldung)",
        "autostart_resume": "danach weiter idlen",
        "autostart_minimized": "minimiert",
        "autostart_delay": "s warten nach Steam-Start",
        "autostart_hint": "Wie ein Weckruf im Hotel: Das System startet diese App, wenn du dich anmeldest. Mit „weiter idlen“ wartet sie, bis Steam läuft (plus die Wartezeit für die Steam-Anmeldung), und startet Spielzeit und/oder Achievements neu, wenn sie vor dem Neustart liefen. Der Stopp-Knopf löscht das, Fenster schließen nicht. Nur für dein Benutzerkonto, keine Administratorrechte nötig.",
        "autostart_on": "Autostart eingeschaltet: Die App startet bei deiner Anmeldung.",
        "autostart_off": "Autostart ausgeschaltet.",
        "autostart_failed": "Autostart konnte nicht geändert werden: {error}",
        "autostart_waiting": "Automatisch gestartet – warte auf Steam (dann {delay} s), um weiter zu idlen …",
        "autostart_no_steam": "Automatisch gestartet, aber Steam lief nach 15 Minuten noch nicht – nichts fortgesetzt.",
        "autostart_resumed": "Weiter nach dem Neustart: {modes}",
        "autostart_mode_playtime": "Spielzeit",
        "autostart_mode_achievements": "Achievements",
        "close_action_label": "X-Knopf des Fensters:",
        "close_action_ask": "Jedes Mal fragen",
        "close_action_tray": "Neben der Uhr weiterlaufen",
        "close_action_quit": "Programm beenden",
        "minimize_to_tray": "Minimieren-Knopf versteckt auch neben der Uhr",
        "remember_window": "Fensterposition merken (Monitor, Größe, maximiert/Vollbild)",
        "close_action_hint": "Wie ein Laden, der nur das Rollgitter runterlässt: Mit „Neben der Uhr weiterlaufen“ versteckt das X nur das Fenster – das Idlen läuft weiter, und unten rechts im Infobereich der Taskleiste sitzt ein kleines Symbol (evtl. hinter dem ^-Pfeil). Linksklick darauf = kleine Übersicht, Doppelklick = Fenster öffnen, Rechtsklick = Menü mit Start/Stopp und Beenden. F11 schaltet Vollbild an/aus. Mit „Fensterposition merken“ öffnet sich die App auf demselben Monitor, an derselben Stelle und in derselben Größe, maximiert oder im Vollbild wie beim letzten Mal; fehlt der Monitor, erscheint sie stattdessen auf deinem Hauptmonitor.",
        "close_action_hint_notray": "Auf diesem System gibt es kein Symbol im Infobereich: „Neben der Uhr weiterlaufen“ minimiert das Fenster stattdessen in die Taskleiste, das Idlen läuft weiter. F11 schaltet Vollbild an/aus. Mit „Fensterposition merken“ öffnet sich die App an derselben Stelle und in derselben Größe, maximiert oder im Vollbild wie beim letzten Mal.",
        "close_ask_title": "Beenden oder weiterlaufen?",
        "close_ask_text": "Soll das Programm im Hintergrund weiterarbeiten? Es sitzt dann als kleines Symbol neben der Uhr (unten rechts, evtl. hinter dem ^-Pfeil) – Klick darauf zeigt eine Übersicht, Rechtsklick das Menü mit „Beenden“.",
        "close_ask_tray": "Neben der Uhr weiterlaufen",
        "close_ask_quit": "Beenden",
        "close_ask_cancel": "Abbrechen",
        "close_ask_remember": "Auswahl merken (änderbar unter Einstellungen → Extras)",
        "tray_mode_playtime": "⏱ Spielzeit",
        "tray_mode_achievements": "🏆 Achievements",
        "tray_mode_free": "🎁 Free Packages",
        "tray_state_running": "läuft",
        "tray_state_standby": "Standby",
        "tray_state_off": "aus",
        "tray_pt_detail": "{done} / {total} Spiele fertig · {active}/{slots} Plätze",
        "tray_ach_detail": "{unlocked} / {total} Achievements · {active}/{slots} Plätze",
        "tray_free_detail": "{claimed} / {total} geholt · {waiting} warten",
        "tray_eta": "noch ca. {eta}",
        "tray_all_off": "nichts läuft",
        "tray_open": "Fenster öffnen",
        "tray_quit": "Beenden",
        "tray_panel_hint": "Doppelklick aufs Symbol: Fenster öffnen · Rechtsklick: Menü",
        "tray_pill_active": "AKTIV",
        "tray_pill_idle": "BEREIT",
        "tray_show_overview": "Übersicht anzeigen",
        "tray_start_playtime": "Spielzeit starten",
        "tray_stop_playtime": "Spielzeit stoppen",
        "tray_start_achievements": "Achievements starten …",
        "tray_stop_achievements": "Achievements stoppen",
        "tray_confirm_achievements": "Wirklich Achievements freischalten? Freigeschaltete Achievements kann dieses Programm nicht wieder sperren.",
        "tray_hint_bubble": "Läuft hier neben der Uhr weiter. Klick zeigt eine Übersicht, Rechtsklick „Beenden“.",
        "tray_hidden_log": "Fenster versteckt – das Programm läuft im Infobereich weiter (Symbol neben der Uhr).",
        "check_updates": "Beim Start nach einer neuen Version dieser App suchen",
        "refund_guard": "Refund-Schutz: Spiele, die man noch zurückgeben kann, nicht idlen",
        "refund_guard_days": "Tage in der Bibliothek",
        "refund_guard_hours": "Stunden gespielt",
        "refund_guard_hint": ("Steam erstattet ein Spiel, das vor weniger als 14 Tagen gekauft und weniger als "
                              "2 Stunden gespielt wurde. Idlen würde dieses Recht still aufbrauchen, deshalb warten "
                              "solche Spiele, bis die Frist vorbei ist. Steam verrät Apps das Kaufdatum nicht, also "
                              "zählt die App ab dem Tag, an dem sie das Spiel zum ersten Mal in deiner Bibliothek "
                              "gesehen hat (beim allerersten Laden gilt alles als alt). Gratis-Lizenzen, Tools und "
                              "Extra-AppIDs werden nie zurückgehalten. Ein Spiel per Hand starten geht weiterhin."),
        "refund_held": ("Refund-Schutz: {count} Spiel(e) warten (unter {hours} h gespielt, seit weniger als {days} "
                        "Tagen in der Bibliothek): {names}"),
        "remote_group": "📱 Handy-Fernbedienung (iPhone & Android)",
        "remote_enable": "Handy-Fernbedienung einschalten",
        "remote_port": "Port",
        "remote_active": "● Aktiv",
        "remote_off": "● Aus",
        "remote_code": "Code",
        "remote_new_code": "Neuer Code",
        "remote_otp_password": "Passwort für Einmal-Codes …",
        "remote_otp_intro": "Seit 1.2.2 schickt die Handy-App bei jeder Anfrage einen Einmal-Code (wie eine Authenticator-App, alle 30 Sekunden neu) statt des 8-stelligen Codes. Die Codes werden aus diesem Passwort berechnet. Bei jedem neuen Code entsteht ein zufälliges; hier kannst du ein neues erzeugen (128 Zeichen) oder ein eigenes eintippen (16 bis 128 sichtbare Zeichen, keine Leerzeichen). Danach muss jedes Handy den QR-Code neu scannen.",
        "remote_otp_current": "Aktuelles Passwort: {n} Zeichen (unter Windows verschlüsselt in config.json).",
        "remote_otp_show": "Passwort anzeigen",
        "remote_otp_length": "{n} Zeichen",
        "remote_otp_bad_short": "mindestens 16",
        "remote_otp_bad_long": "höchstens 128",
        "remote_otp_bad_chars": "nur sichtbare Zeichen, keine Leerzeichen oder Umlaute",
        "remote_otp_generate": "Erzeugen (128 Zeichen)",
        "remote_otp_use": "Dieses Passwort verwenden",
        "remote_otp_confirm": "Neues Passwort verwenden?\n\nJedes gekoppelte Handy wird getrennt und muss den QR-Code neu scannen.",
        "remote_new_code_confirm": "Neuen Code erzeugen?\n\nAlle verbundenen Handys werden getrennt und müssen den neuen Code eingeben oder den QR-Code neu scannen.",
        "remote_kind_home": "Heimnetz (WLAN)",
        "remote_kind_tailscale": "Tailscale (unterwegs)",
        "remote_kind_other": "sonstiges Netz",
        "remote_no_address": "Keine Netzwerkadresse gefunden – ist der PC mit WLAN/LAN verbunden?",
        "remote_port_busy": "Port {port} ist belegt (läuft die andere Steam-Idle-App mit Fernbedienung?).",
        "remote_log_started": "Handy-Fernbedienung aktiv auf Port {port} ({ips}).",
        "remote_log_stopped": "Handy-Fernbedienung ausgeschaltet.",
        "remote_tls": "Verschlüsseln (HTTPS)",
        "remote_renew": "Neues Zertifikat:",
        "remote_renew_never": "nie",
        "remote_renew_start": "bei jedem Programmstart",
        "remote_renew_interval": "alle",
        "remote_unit_days": "Tage",
        "remote_unit_weeks": "Wochen",
        "remote_fp": "Fingerabdruck",
        "remote_tls_hint": "Die Handy-App prüft diesen Fingerabdruck (er steckt im QR-Code), so kann sich niemand als dieser PC ausgeben. Gekoppelte Handys übernehmen ein neues Zertifikat von selbst. Ein Browser warnt einmal pro Zertifikat, weil der PC es selbst gemacht hat – das ist normal. „Neuer Code“ meldet alle Handys ab.",
        "remote_log_cert_new": "Neues Zertifikat für die Handy-Fernbedienung (Fingerabdruck {fp}).",
        "remote_tls_failed": "Verschlüsselung ließ sich nicht starten ({error}) – die Fernbedienung läuft ohne.",
        "remote_source_api": "Steam Web API + Steam-Ordner",
        "remote_source_local": "Steam-Ordner (lokaler Modus)",
        "remote_msg_pt_started": "⏱ Spielzeit startet.",
        "remote_msg_pt_stopped": "⏹ Spielzeit gestoppt.",
        "remote_msg_ach_started": "🏆 Achievements starten.",
        "remote_msg_ach_stopped": "⏹ Achievements gestoppt.",
        "remote_msg_free_started": "🎁 Free Packages gestartet.",
        "remote_msg_free_stopped": "⏹ Free Packages gestoppt.",
        "remote_msg_loading": "Die Bibliothek wird schon geladen…",
        "remote_msg_reload": "↻ Bibliothek wird neu geladen…",
        "remote_msg_slots": "Spielzeit-Spiele gleichzeitig: {n}",
        "remote_msg_game_started": "▶ {name} gestartet.",
        "remote_msg_game_stopped": "⏹ {name} gestoppt.",
        "check_updates_now_btn": "🔄 Jetzt nach Updates suchen",
        "update_current": "Installiert: v{version} ({edition})",
        "update_title": "Update",
        "update_available": "Steam Idle Automation v{version} ({edition}) ist da – du hast v{current}.",
        "update_available_log": "Update verfügbar: Steam Idle Automation v{version} ({edition}).",
        "update_none": "Du hast die neueste Version: v{version} ({edition}).",
        "update_failed": "Update konnte nicht geprüft oder geladen werden: {error}",
        "update_no_notes": "Keine Änderungen für diese Version angegeben.",
        "update_install_btn": "⬇ Jetzt aktualisieren",
        "update_open_page_btn": "Download-Seite öffnen",
        "update_later_btn": "Später",
        "update_downloading": "Setup wird geladen…",
        "update_portable_hint": "Diese Kopie wurde nicht mit dem Setup installiert (Portable oder Quellcode). Lade die neue Version auf der Download-Seite herunter.",
        "update_auto_download": "Neue Version im Hintergrund laden und mit einem Klick wechseln – ohne Setup, laufende Spiele laufen weiter",
        "update_btn_ready": "⟳ Jetzt auf v{version} aktualisieren",
        "update_downloading_zip": "Update wird geladen…",
        "update_ready_log": "Version {version} ist geladen – klick oben auf „Jetzt aktualisieren“, wann es dir passt.",
        "update_now_btn": "⟳ Jetzt aktualisieren",
        "update_self_hint": "Aktualisiert in ein paar Sekunden ohne Setup: Das Programm tauscht seine eigenen Dateien und startet neu.",
        "update_self_hint_games": "Aktualisiert in ein paar Sekunden ohne Setup: Das Programm tauscht seine eigenen Dateien und startet neu. Die {count} laufenden Spiele laufen weiter und werden von der neuen Version übernommen.",
        "update_onefile_hint": "Aus dieser Portable-EXE wird ein Programmordner daneben: {folder}. Spätere Updates gehen dann noch schneller; die alte EXE wird gelöscht.",
        "update_applying": "Aktualisiere auf v{version}…",
        "update_apply_failed": "Das Update konnte nicht eingespielt werden – die aktuelle Version bleibt, wie sie ist.\n\n{error}",
        "update_admin_hint": "Das Programm ist für alle Benutzer installiert. Windows fragt deshalb einmal nach, ob es Änderungen vornehmen darf – bitte mit „Ja“ bestätigen.",
        "update_admin_declined": "Du hast die Windows-Abfrage mit „Nein“ beantwortet. Es wurde nichts verändert, laufende Spiele laufen weiter. Du kannst es jederzeit noch einmal versuchen.",
        "update_restart_failed": "Die neue Version ist da, ließ sich aber nicht starten. Bitte starte sie selbst:\n{path}\n\n{error}",
        "update_done_log": "Aktualisiert: v{old} → v{version}.",
        "update_games_kept": "{count} Spiel(e) sind während des Updates weitergelaufen.",
        "update_adopted": "Von der vorigen Version übernommen: {count} laufende(s) Spiel(e) ({games}).",
        "takeover_row": "{count} Spiel(e) laufen weiter und werden gerade von der vorigen Version übernommen …",
        "cleanup_steam_leftovers": "Steam-Reste bei nicht installierten Spielen automatisch aufräumen (leerer Shader-Cache & Registry)",
        "cleanup_now_btn": "🧹 Steam-Reste jetzt aufräumen",
        "restart_steam_btn": "🔄 Steam neu starten",
        "col_filter_placeholder": "🔍 suchen",
        "col_filter_hint": "🔍 Jede Spalte hat ein eigenes Suchfeld: Text eintippen, \"!demo\" blendet Treffer aus, \">20\" / \"<5\" / \"5..10\" vergleicht Zahlen, \"a | b\" findet beides. Esc leert ein Feld.",
        "steam_installed_hint": "ℹ️ Hinweis: Steam zeigt nicht installierte Spiele nach einem Durchlauf im laufenden Client manchmal kurz als „installiert“ an (0 Bytes belegt, Deinstallieren reagiert nicht). Ein kurzer Steam-Neustart setzt die Anzeige sofort zurück.",
        "steam_installed_log_hint": "Hinweis: Falls Steam nicht installierte Spiele noch als „installiert“ anzeigt, setzt „Einstellungen → Steam neu starten“ die Anzeige sofort zurück.",
        "cleanup_done": "Steam-Bereinigung fertig: {shader} leere Shader-Cache-Ordner und {reg} verwaiste Registry-Einträge entfernt (installierte Spiele unberührt).",
        "cleanup_nothing": "Keine Steam-Reste gefunden – alles ist bereits sauber.",
        "cleanup_auto_log": "Steam-Reste für nicht installierte Spiele automatisch bereinigt ({shader} Shader-Cache, {reg} Registry).",
        "steam_not_found": "Steam-Ordner wurde nicht gefunden. Trage den Steam-Ordner in den Einstellungen ein.",
        "confirm_restart_steam": "Steam jetzt sauber beenden und neu starten, um die Bibliotheksanzeige zurückzusetzen? (Du bleibst eingeloggt.)",
        "restarting_steam": "Starte Steam neu …",
        "restart_steam_ok": "Steam wurde sauber neu gestartet.",
        "restart_steam_timeout": "Steam konnte nicht rechtzeitig beendet werden – bitte starte Steam manuell neu.",
        "restart_steam_unsupported": "Automatischer Steam-Neustart wird nur unter Windows unterstützt.",
        "restart_steam_error": "Steam konnte nicht neu gestartet werden – bitte starte Steam manuell neu.",
        # Free Packages & Auto-Pipeline
        "free_start": "▶ Start",
        "free_stop": "■ Stop",
        "free_preview_btn": "⚡ ALLE laden",
        "free_scan_stop_btn": "⏸ Scan stoppen",
        "free_rescan_btn": "🔄 Neu laden",
        "free_reload_title": "🔄 Free Packages neu laden",
        "free_reload_intro": "Den ganzen Steam-Store von null an neu durchsuchen. Was soll vorher gelöscht werden?",
        "free_reload_opt_search": "Such-Cache (Liste, Gesamtzahl und Achievement-Zahlen)",
        "free_reload_opt_details": "App-Details-Cache (Preise, Basisspiele)",
        "free_reload_opt_auto_skips": "Automatisch Übersprungene (kostet Geld, Basisspiel fehlt, kein Gratis-Paket …) – werden neu geprüft",
        "free_reload_opt_manual_skips": "Von mir selbst Übersprungene (Rechtsklick → überspringen)",
        "free_reload_keep_note": "Schon hinzugefügte Titel bleiben immer. Deine Auswahl wird fürs nächste Mal gemerkt.",
        "free_reload_ok": "🔄 Neu laden",
        "free_reload_cancel": "Abbrechen",
        "free_rescan_wiped": "🔄 Neu laden: Free-Packages-Caches gelöscht ({files} Dateien) – der ganze Store wird von null an neu durchsucht. {skips} Übersprungene wurden zurückgesetzt und werden neu geprüft; Hinzugefügte bleiben.",
        "free_import_btn": "📋 SteamDB…",
        "free_clear_history_btn": "🗑 Verlauf",
        "free_card_matches": "Geladen / Gesamt",
        "free_card_claimed": "Hinzugefügt",
        "free_card_skipped": "Übersprungen",
        "free_card_phase": "Phase / Cooldown",
        "free_group_filter": "Detaillierte Suche & Filter (Steam-Store + SteamDB-Import)",
        "free_presets": "Schnell-Presets:",
        "free_preset_all": "📦 ALLE Pakete",
        "free_preset_no_demos": "🎮 Alle ohne Demos",
        "free_preset_no_demos_ach": "🏆 Ohne Demos + Achievements",
        "free_preset_games_ach": "🎯 Nur Spiele + Achievements",
        "free_types": "Typen:",
        "free_type_games": "Spiele",
        "free_type_demos": "Demos",
        "free_type_dlc": "DLCs",
        "free_type_software": "Software / Tools",
        "free_type_soundtracks": "Soundtracks",
        "free_type_mods": "Mods",
        "free_features": "Optionen:",
        "free_only_achievements": "Nur mit Steam-Achievements",
        "free_only_trading_cards": "Nur mit Sammelkarten",
        "free_skip_owned": "Bereits besessene überspringen",
        "free_checks": "Prüfungen:",
        "free_owned_from_steam": "Besitz vom Steam-Konto holen",
        "free_precheck": "Vorab-Prüfung (Basisspiel, Region)",
        "free_skip_ignored": "Ignorierte Spiele weglassen",
        "free_only_wishlist": "Nur Wunschliste",
        "free_only_promos": "Nur Gratis-Aktionen (−100 %)",
        "pause_when_playing": "Pausieren, während ich selbst spiele (Idlen stoppt und läuft nach dem Spiel weiter)",
        "pause_ignore": "Zählt nicht als Spielen",
        "hint_pause_ignore": "AppIDs, z. B. Tools, die immer laufen",
        "steam_library": "Steam-Bibliothek",
        "steam_library_steamclient": "Steams eigene steamclient64.dll (empfohlen)",
        "steam_library_game": "Debug: steam_api64.dll eines Spiels (sonst Steams eigene)",
        "hint_steam_library": "Steams eigene Bibliothek braucht kein installiertes Spiel – die Spiel-DLL ist nur zur Fehlersuche",
        "play_paused": "Du spielst {games} – Idlen ist pausiert und läuft weiter, sobald du das Spiel schließt.",
        "play_paused_status": "Pausiert: du spielst {games}",
        "play_resumed": "Dein Spiel ist zu – Idlen läuft weiter.",
        "cards_open": "Sammelkarten",
        "cards_parallel": "Spiele gleichzeitig:",
        "cards_check_minutes": "Prüfen alle (Minuten):",
        "cards_col_name": "Spiel",
        "cards_col_appid": "AppID",
        "cards_col_drops": "Drops übrig",
        "cards_col_hours": "Stunden",
        "cards_loading": "Lese deine Abzeichen-Seite …",
        "cards_start": "Farmen starten",
        "cards_stop": "Farmen stoppen",
        "cards_on": "Karten-Farmen gestartet ({n} Spiel(e) gleichzeitig, Prüfung alle {minutes} Min.).",
        "cards_stopping": "Karten-Farmen wird gestoppt …",
        "cards_round": "Karten-Farmen: {games} Spiel(e) mit {drops} Drop(s) übrig.",
        "cards_started_one": "Karten-Farmen: {name} gestartet ({drops} Drop(s) übrig).",
        "cards_finished_one": "Karten-Farmen: {name} hat keine Drops mehr und wurde gestoppt.",
        "cards_start_failed": "Karten-Farmen: {name} konnte nicht starten: {error}",
        "cards_auth": "Steam Community sieht deinen Login nicht. Melde dich im Gratis-Pakete-Tab neu an.",
        "cards_error": "Karten-Farmen: {error}",
        "cards_all_done": "Karten-Farmen fertig: keine Karten-Drops mehr übrig.",
        "keys_open": "Keys einlösen …",
        "wish_open": "Wunschliste …",
        "storage_win_open": "💾 Speicher & Installationen …",
        "save_open": "🗂 Spielstände …",
        "coll_open": "🏷 Sammlungen aufräumen …",
        "coll_title": "Bibliothek aufräumen (Steam-Sammlungen)",
        "coll_hint": "Optional: legt zusätzliche Steam-Sammlungen nach Regeln an, die du auswählst. Deine eigenen Sammlungen und Sortierungen werden nie angefasst – die App schreibt und entfernt nur Sammlungen, die sie selbst angelegt hat (sie beginnen mit dem Präfix unten). Steam muss beim Schreiben geschlossen sein; vor jedem Schreiben wird ein Backup angelegt.",
        "coll_rules": "Regeln:",
        "coll_rule_tag": "Haupt-Genre im Store (Action, Strategie …)",
        "coll_rule_playtime": "Spielzeit (nie / < 1 h / 1–10 h / > 10 h)",
        "coll_rule_installed": "Auf diesem PC installiert",
        "coll_rule_kind": "Gratis-Lizenzen / Apps & Tools",
        "coll_rule_done": "Alle Achievements freigeschaltet",
        "coll_prefix": "Namens-Präfix:",
        "coll_preview": "Vorschau",
        "coll_write": "In Steam schreiben",
        "coll_remove": "App-Sammlungen entfernen",
        "coll_restore": "Backup wiederherstellen …",
        "coll_close": "Schließen",
        "coll_col_name": "Sammlung",
        "coll_col_count": "Spiele",
        "coll_col_state": "Aktion",
        "coll_state_new": "neu",
        "coll_state_update": "aktualisieren",
        "coll_state_delete": "entfernen",
        "coll_state_user": "deine (unberührt)",
        "coll_loading": "Lade Genres aus dem Steam-Store …",
        "coll_summary": "{w} App-Sammlungen ({g} Einträge), {d} zu entfernen · {u} eigene bleiben unberührt",
        "coll_need_games": "Bitte zuerst die Spieleliste laden (Übersicht › Liste laden).",
        "coll_no_steam": "Steam-Ordner oder Steam-Konto nicht gefunden.",
        "coll_no_folder": "Keine Steam-Sammlungsdatei für Konto {acc} gefunden. Bitte Steam einmal mit diesem Konto öffnen.",
        "coll_steam_running": "Steam läuft noch. Bitte Steam erst ganz beenden – sonst überschreibt es die Sammlungen.",
        "coll_confirm_write": "{w} App-Sammlungen schreiben und {d} alte entfernen?\nDeine eigenen Sammlungen bleiben unberührt. Vorher wird ein Backup angelegt.",
        "coll_done_write": "Fertig: {w} geschrieben, {d} entfernt. Backup: {path}\nSteam starten – die Sammlungen erscheinen in der Bibliothek.",
        "coll_confirm_remove": "Alle {n} von der App angelegten Sammlungen entfernen?\nDie Spiele bleiben in der Bibliothek, deine eigenen Sammlungen bleiben unberührt.",
        "coll_nothing": "Nichts zu entfernen.",
        "coll_no_backup": "Noch kein Backup vorhanden.",
        "coll_confirm_restore": "Backup vom {when} wiederherstellen?\nDas ersetzt die aktuelle Sammlungsdatei (auch seitdem gemachte Änderungen).",
        "coll_done_restore": "Backup wiederhergestellt ({n} Dateien).",
        "coll_err": "Schreiben fehlgeschlagen: {err}",
        "coll_pt_never": "Nie gespielt",
        "coll_pt_under1": "Unter 1 Stunde",
        "coll_pt_1to10": "1–10 Stunden",
        "coll_pt_over10": "Über 10 Stunden",
        "coll_installed": "Installiert",
        "coll_kind_free": "Gratis-Lizenzen",
        "coll_kind_app": "Apps & Tools",
        "coll_done": "100 % Achievements",
        "save_title": "Spielstände (Steam Cloud)",
        "save_col_source": "Quelle",
        "cache_name_ludusavi_manifest": "Ludusavi-Spielstandpfade",
        "cache_intro": "Alles, was sich die App von Steam merkt, damit sie nicht noch einmal fragen muss – an einem Platz. Stell es dir als Notizblock der App vor: Was hier steht, lässt sich jederzeit neu von Steam laden; Löschen kostet also nie Fortschritt. Deine Einstellungen und dein Fortschritt liegen NICHT hier.",
        "cache_sec_where": "Wo die Caches liegen",
        "cache_sec_catalog": "Steam-Katalog – alle Apps auf Steam",
        "cache_sec_profile": "Steam-Profil-Prüfung – welche Spiele das Steam-Profil mitzählt",
        "cache_sec_stats": "Katalog-Statistik",
        "cache_sec_table": "Alle Caches im Überblick (Zeile anklicken für eine Erklärung)",
        "cache_advanced": "Erweitert: Aktualisierungsregeln, einzelne Caches, Tempo",
        "catalog_status_ready_short": "Katalog: {apps} Apps, davon {ach} mit Achievements – vollständig.",
        "profile_scope_label": "Prüfen:",
        "profile_scope_library": "nur meine Bibliothek",
        "profile_scope_catalog": "erst meine Bibliothek, dann den Rest des Steam-Katalogs (empfohlen)",
        "profile_catalog_off_catalog": "Rest von Steam: wird nicht geprüft – der Steam-Katalog ist aus.",
        "profile_catalog_off_scope": "Rest von Steam: wird nicht geprüft – „nur meine Bibliothek“ ist gewählt.",
        "profile_catalog_wait": "Rest von Steam: wartet, bis der Steam-Katalog geladen ist.",
        "profile_catalog_done": "Rest von Steam: alle {total} Spiele mit Achievements geprüft – {limited} zählt Steam nicht.",
        "profile_catalog_running": "Rest von Steam: {done} von {total} Spielen geprüft ({limited} zählt Steam nicht) · noch etwa {left}.",
        "profile_catalog_waits_library": "Rest von Steam: {done} von {total} Spielen geprüft ({limited} zählt Steam nicht) · geht weiter, sobald deine Bibliothek durch ist · noch etwa {left}.",
        "profile_scan_explain": "Das ist EINE Prüfung in zwei Etappen, nicht zwei Prüfungen gleichzeitig: erst deine eigenen Spiele (erste Zeile), dann alle anderen Spiele auf Steam mit Achievements (zweite Zeile) – wie eine Volkszählung, die zuerst deine Straße zählt und danach den Rest des Landes. Die zweite Etappe braucht nur die Katalog-Statistik und das Achievement-Potenzial der Free Packages; für die Profil-Zahl im Achievements-Reiter reicht „nur meine Bibliothek“. Antworten gelten mindestens 7 Tage als frisch, auch wenn eine kürzere Aktualisierungsregel eingestellt ist – sonst finge die Prüfung wieder bei deiner Bibliothek an, bevor sie je beim Rest von Steam ankommt.",
        "profile_delay_label": "Pause zwischen zwei Store-Seiten der Profil-Prüfung (Sekunden, empfohlen: 2):",
        "profile_delay_hint": "Kürzer = schneller, aber Steam antwortet früher mit „zu viele Anfragen“, und dann muss die App sowieso 60 Sekunden warten. Länger = schonender. 2 Sekunden (plus etwa eine halbe Sekunde Ladezeit) ≈ 1.400 Spiele pro Stunde, etwa zwei Tage für den ganzen Katalog.",
        "cache_rule_profile_hint": "Ausnahme: Die Steam-Profil-Prüfung behält ihre Antworten mindestens 7 Tage, egal was die Regel sagt – ein kompletter Durchlauf durch den Katalog dauert etwa zwei Tage.",
        "cache_desc_steam_catalog": "eine Liste aller Apps auf Steam mit Typ, Preis und Anzahl der Achievements. Füllt sich im Hintergrund: beim ersten Mal etwa eine halbe Stunde, danach nur neue und geänderte Apps. Free Packages und die Statistik lesen daraus.",
        "cache_desc_profile_features_cache": "eine Antwort pro Spiel: Zählt das Steam-Profil seine Achievements mit oder nicht („Steam lernt dieses Spiel noch kennen“). Füllt die Profil-Prüfung, eine Store-Seite nach der anderen; Antworten bleiben mindestens 7 Tage.",
        "cache_desc_free_cache": "die kostenlosen Pakete, die die Store-Suche gefunden hat, je Typ (Spiele, DLC, Software …). Füllt die Suche im Free-Packages-Reiter; Aktualisieren durchsucht den Store erneut, die Liste bleibt.",
        "cache_desc_appdetails_cache": "füllt sich nur BEI BEDARF beim Einlösen von Free Packages, und nur für Apps, die der Steam-Katalog nicht beantworten kann (z. B. das Basisspiel einer Mod). Mit eingeschaltetem Katalog bleibt er deshalb klein – ein paar Dutzend Einträge sind normal, kein Fehler. Eine Aktualisierungsregel markiert die Einträge nur als alt; geladen wird erst, wenn ein Einlösen sie braucht.",
        "cache_desc_prices_cache": "aktuelle und niedrigste Preise. Füllt sich bei Bedarf für das Preis-Ziel, und für den ganzen Katalog, wenn „Preise für den ganzen Katalog“ an ist.",
        "cache_desc_store_tags_cache": "das Haupt-Tag deiner Spiele im Store, damit sie in Steam-Sammlungen einsortiert werden können. Füllt sich bei Bedarf beim Aufräumen der Sammlungen.",
        "cache_desc_license_kinds_cache": "was jede deiner Lizenzen ist (Spiel, Demo, DLC, Software …), für das Lizenz-Aufräumen. Füllt sich bei Bedarf.",
        "cache_desc_ludusavi_manifest": "wo Spiele ihre Spielstände ablegen (aus dem Ludusavi-Projekt). Wird einmal geladen; Aktualisieren fragt nur bei GitHub, ob es eine neuere Version gibt.",
        "lud_group": "Spielstände außerhalb der Steam Cloud (Ludusavi-Datenbank)",
        "lud_enable": "Ludusavi-Datenbank nutzen (Spielstand-Ordner, Einstellungen, Registry-Schlüssel)",
        "lud_scope": "Prüfen:",
        "lud_scope_library": "alle Spiele der Bibliothek (empfohlen)",
        "lud_scope_installed": "nur installierte Spiele",
        "lud_scope_cloud": "nur Steam-Cloud-Ordner",
        "lud_status_none": "Datenbank noch nicht geladen – sie wird beim ersten Füllen der Liste geholt (etwa 18 MB).",
        "lud_status": "Datenbank: {n} Steam-Spiele mit bekannten Spielstand-Orten · Stand {date}",
        "lud_advanced": "Erweitert",
        "lud_opt_save": "Orte mit Kennzeichen „save“ (empfohlen)",
        "lud_opt_config": "Orte mit Kennzeichen „config“ – Einstellungen, Tastenbelegung (empfohlen)",
        "lud_opt_untagged": "Orte ohne Kennzeichen (empfohlen)",
        "lud_opt_other_os": "Auch Orte prüfen, die für ein anderes Betriebssystem eingetragen sind",
        "lud_opt_proton": "Linux: in Proton-Präfixen suchen (empfohlen)",
        "lud_opt_registry": "Windows: Registry-Schlüssel sichern und zurückspielen (empfohlen)",
        "lud_opt_cloud": "Steams eigenen Cloud-Ordner weiter mitsichern (empfohlen)",
        "lud_opt_max_files": "Sicherheitsbremse – höchstens Dateien pro Spiel:",
        "lud_opt_max_mb": "höchstens MB pro Spiel:",
        "lud_opt_roots": "Weitere Spieleordner (<root>, mit ; getrennt):",
        "lud_opt_url": "Manifest-Adresse (nur https):",
        "lud_license": "Spielstand-Pfade: {text}. Die Datenbank wird von GitHub geladen und im Cache abgelegt; sie gehört nicht zur App.",
        "lud_update_btn": "Datenbank aktualisieren",
        "lud_force_btn": "Komplett neu laden",
        "lud_import_btn": "Manifest-Datei laden …",
        "lud_project_btn": "Ludusavi Manifest (GitHub)",
        "lud_source_btn": "PCGamingWiki",
        "lud_downloading": "Suche nach einer neuen Ludusavi-Datenbank …",
        "lud_busy": "Die Datenbank wird gerade schon aktualisiert.",
        "lud_updated": "Ludusavi-Datenbank aktualisiert: {n} Steam-Spiele mit bekannten Spielstand-Orten.",
        "lud_unchanged": "Ludusavi-Datenbank ist aktuell ({n} Steam-Spiele).",
        "lud_update_failed": "Ludusavi-Datenbank konnte nicht geladen werden: {detail}",
        "lud_imported": "Manifest-Datei geladen: {n} Steam-Spiele.",
        "lud_searching": "Suche Spielstand-Orte … {done}/{total} Spiele",
        "lud_source_cloud": "Steam Cloud",
        "lud_source_ludusavi": "Ludusavi",
        "lud_source_both": "Cloud + Ludusavi",
        "lud_places_btn": "Orte anzeigen",
        "lud_places_title": "Spielstand-Orte – {name}",
        "lud_col_kind": "Art",
        "lud_col_path": "Pfad auf diesem PC",
        "lud_col_portable": "Übertragbare Form",
        "lud_col_files": "Dateien",
        "lud_col_size": "Größe",
        "lud_kind_cloud": "Cloud-Ordner",
        "lud_kind_file": "Datei",
        "lud_kind_dir": "Ordner",
        "lud_kind_registry": "Registry",
        "lud_too_big": "Nicht gesichert: {name} ({appid}) ist größer als die Sicherheitsbremse erlaubt ({detail}). Stimmt das, unter „Erweitert“ hochsetzen.",
        "lud_restore_skipped": "{n} Dateien übersprungen (ihr Ort existiert auf diesem PC nicht).",
        "save_dir": "Sicherungsordner",
        "save_dir_pick": "Auswählen …",
        "save_keep": "Pro Spiel behalten",
        "save_keep_hint": "(0 = alle behalten; Sicherheitskopien vor dem Zurückspielen werden nie gelöscht)",
        "save_tab_backups": "Sicherungen",
        "save_col_name": "Spiel",
        "save_col_appid": "AppID",
        "save_col_files": "Dateien",
        "save_col_size": "Größe",
        "save_col_modified": "Letzte Änderung",
        "save_col_account": "Konto",
        "save_col_created": "Erstellt",
        "save_col_tag": "Art",
        "save_tag_manual": "Sicherung",
        "save_tag_before-restore": "Vor Zurückspielen",
        "save_loading": "Lese Spielstände …",
        "save_summary": "{n} Spiele mit Cloud-Spielständen ({size}), {b} Sicherungen im Sicherungsordner.",
        "save_backup_all": "Alle sichern",
        "save_restore_btn": "Gewählte Sicherung zurückspielen",
        "save_import_btn": "Aus Datei zurückspielen …",
        "save_open_dir": "Sicherungsordner öffnen",
        "save_reload": "Neu laden",
        "save_no_steam": "Steam-Ordner nicht gefunden.",
        "save_pick_first": "Erst ein Spiel (oder eine Sicherung) auswählen.",
        "save_backed_up": "{n} Sicherungen geschrieben ({size}).",
        "save_backup_log": "Spielstände: Sicherung von {name} ({appid}) -> {path}",
        "save_backup_failed": "Spielstände: Sicherung von {name} ({appid}) fehlgeschlagen: {detail}",
        "save_confirm_restore": "Sicherung von {name} vom {date} zurückspielen?\n\nDer aktuelle Stand wird vorher gesichert. Schließe das Spiel (am besten auch Steam), bevor du weitermachst.",
        "save_steam_running": "Steam läuft. Steam kann die zurückgespielten Dateien mit der Cloud-Kopie überschreiben. Für ein sauberes Zurückspielen Steam vorher schließen.\n\nTrotzdem zurückspielen?",
        "save_restored": "{files} Dateien von {name} zurückgespielt. Sicherheitskopie: {safety}",
        "save_restore_failed": "Zurückspielen fehlgeschlagen: {detail}",
        "save_bad_file": "Diese Datei ist keine Spielstand-Sicherung dieser App.",
        "save_no_target": "Für dieses Spiel gibt es keinen Steam-Kontoordner. Starte das Spiel einmal auf diesem PC und versuche es dann erneut.",
        "storage_title": "Installation und Speicher",
        "storage_hint": "Jeder Steam-Bibliotheksordner mit freiem Platz, jedes installierte Spiel nach Größe und Reste, die Steam vergessen hat: Shader-Cache und Workshop-Dateien von Spielen, die nicht mehr installiert sind, und liegengebliebene Downloads. Entfernen lassen sich hier nur Reste, und zwar nur in den Papierkorb. Spiele deinstalliert Steam selbst.",
        "storage_loading": "lese Bibliotheksordner …",
        "storage_no_steam": "Steam-Ordner nicht gefunden – bitte in den Einstellungen angeben.",
        "storage_tab_apps": "Installierte Spiele",
        "storage_tab_leftovers": "Reste",
        "storage_col_name": "Name",
        "storage_col_size": "Größe",
        "storage_col_folder": "Bibliothek",
        "storage_col_played": "Zuletzt gespielt",
        "storage_col_updated": "Aktualisiert",
        "storage_col_kind": "Art",
        "storage_col_appid": "AppID",
        "storage_col_path": "Ordner",
        "storage_kind_shadercache": "Shader-Cache",
        "storage_kind_workshop": "Workshop-Dateien",
        "storage_kind_downloading": "Abgebrochener Download",
        "storage_kind_temp": "Temporäre Dateien",
        "storage_folder_line": "{path}: {apps} Spiele, {size} · {free} frei von {total}",
        "storage_summary": "{apps} installierte Spiele ({size}) · {left} Reste ({left_size}) können weg.",
        "storage_pick_first": "Erst im zweiten Reiter Reste markieren.",
        "storage_confirm": "{n} Rest-Ordner ({size}) in den Papierkorb verschieben?",
        "storage_trashing": "verschiebe in den Papierkorb …",
        "storage_trashed": "{ok} von {n} Rest-Ordner(n) in den Papierkorb verschoben ({size}).",
        "storage_trashed_log": "Speicher: {path} ({size}) in den Papierkorb verschoben.",
        "storage_trash_failed": "Speicher: {path} konnte nicht in den Papierkorb – {detail}",
        "storage_reload": "↻ Neu laden",
        "storage_trash_btn": "Markierte Reste in den Papierkorb",
        "storage_uninstall_btn": "In Steam deinstallieren …",
        "storage_open_btn": "Ordner öffnen",
        "wish_title": "Wunschliste und Angebots-Alarm",
        "wish_every": "Prüfen alle",
        "wish_hours_off": "Std. (0 = aus)",
        "wish_min_discount": "ab Rabatt %",
        "wish_max_price": "oder Preis ≤",
        "wish_country": "Land",
        "wish_col_name": "Spiel",
        "wish_col_price": "Preis",
        "wish_col_was": "Normal",
        "wish_col_discount": "Rabatt",
        "wish_col_ends": "Angebot endet",
        "wish_press_check": "„Jetzt prüfen“ drücken, um die Wunschliste zu laden.",
        "wish_loading": "lade Wunschliste und Preise …",
        "wish_checked": "Wunschliste: {total} Spiele, {sale} im Angebot, {new} neue(s) Angebot(e).",
        "wish_deal": "Angebot auf deiner Wunschliste: {name} −{pct} % für {price} (sonst {was}).",
        "wish_error": "Wunschliste konnte nicht geladen werden (Netzwerk?).",
        "wish_empty": "Wunschliste ist leer oder privat – in Steam › Profil › Privatsphäre öffentlich stellen oder einen Web-API-Key eintragen.",
        "wish_no_steamid": "Keine SteamID64 gefunden – bitte in den Einstellungen eintragen.",
        "wish_check_now": "Jetzt prüfen",
        "wish_open_store": "Im Store öffnen",
        "keys_title": "Steam-Keys einlösen",
        "keys_hint": "Füge beliebigen Text mit Steam-Keys ein (Bundle-Seite, E-Mail, Liste). Jeder Key darin geht nacheinander an Steam, mit ein paar Sekunden Abstand – genau wie Steam › Ein Produkt aktivieren. Steam erlaubt nur wenige Fehlversuche pro Stunde: sagt es Stopp, bleiben die übrigen für später in der Liste. Keys werden nur maskiert gespeichert.",
        "keys_found": "{n} Key(s) gefunden",
        "keys_col_key": "Key",
        "keys_col_state": "Ergebnis",
        "keys_col_title": "Spiel / Hinweis",
        "keys_start": "Einlösen",
        "keys_confirm": "{n} Key(s) jetzt an Steam senden?",
        "keys_running": "Löse ein …",
        "keys_done": "Fertig: {ok} eingelöst, {owned} schon im Besitz, {waiting} nicht gesendet.",
        "keys_rate_limited": "Steams Limit ist erreicht – den Rest in einer Stunde versuchen.",
        "keys_state_redeemed": "✓ eingelöst",
        "keys_state_owned": "schon im Besitz",
        "keys_state_invalid": "ungültiger Key",
        "keys_state_used": "schon benutzt",
        "keys_state_base_game": "braucht das Hauptspiel",
        "keys_state_region": "Regionssperre",
        "keys_state_rate_limit": "Steam-Limit erreicht",
        "keys_state_auth": "nicht angemeldet",
        "keys_state_failed": "fehlgeschlagen",
        "keys_state_waiting": "wartet",
        "lic_open": "Gratis-Lizenzen aufräumen …",
        "lic_title": "Gratis-Lizenzen aufräumen",
        "lic_hint": "Das sind die Gratis-Lizenzen in deinem Steam-Konto, die Steam entfernen lässt (dieselbe Liste wie Steam › Konto › Lizenzen). Zeilen markieren und entfernen – von selbst wird nichts entfernt. Entfernte Pakete sammelt weder der Free-Packages-Lauf noch der Wächter wieder ein. Zurückholen geht nur, solange ein Paket noch gratis ist.",
        "lic_only_claimed": "nur die von dieser App eingesammelten",
        "lic_col_name": "Lizenz",
        "lic_col_packageid": "Paket-ID",
        "lic_col_acquired": "Hinzugefügt",
        "lic_col_app": "von dieser App",
        "lic_loading": "lese deine Lizenzen von Steam …",
        "lic_count": "{shown} von {total} Gratis-Lizenzen angezeigt",
        "lic_error": "Lizenzen konnten nicht gelesen werden: {error}",
        "lic_pick_first": "Bitte zuerst eine oder mehrere Lizenzen markieren.",
        "lic_confirm": "Wirklich {n} Lizenz(en) aus deinem Steam-Konto entfernen?\n\n{names}\n\nZurückholen geht nur, solange ein Paket noch gratis ist.",
        "lic_removing": "entferne {i}/{n}: {name} …",
        "lic_removed_one": "Lizenzen: {name} (Paket {id}) aus deinem Konto entfernt.",
        "lic_failed_one": "Lizenzen: {name} (Paket {id}) konnte nicht entfernt werden – {detail}",
        "lic_done": "Lizenzen: {removed} von {n} entfernt.",
        "lic_remove": "Markierte entfernen",
        "lic_reload": "↻ Neu laden",
        "lic_col_kind": "Art",
        "lic_col_ach": "Achievements",
        "lic_filter_kind": "Art:",
        "lic_kind_all": "alle",
        "lic_kind_game": "Spiel",
        "lic_kind_demo": "Demo",
        "lic_kind_dlc": "DLC",
        "lic_kind_software": "Software / Tool",
        "lic_kind_other": "Sonstiges",
        "lic_kind_": "?",
        "lic_protect": "Spiele mit Achievements schützen",
        "lic_protected_skipped": "{n} Lizenz(en) mit Achievements sind geschützt und wurden ausgelassen.",
        "lic_all_protected": "Alle markierten Lizenzen haben Achievements und sind geschützt. Haken bei „Spiele mit Achievements schützen“ entfernen, um sie trotzdem zu entfernen.",
        "lic_kinds_loading": "prüfe im Steam-Store, was in jedem Paket steckt …",
        "free_watch": "Wächter:",
        "free_watch_every": "alle",
        "free_watch_hours_off": "Stunden nach neuen Gratis-Aktionen suchen (0 = aus)",
        "free_watch_claim": "automatisch einsammeln",
        "free_watch_now": "Jetzt prüfen",
        "free_watch_checking": "frage Steam nach Gratis-Aktionen …",
        "free_watch_status_off": "Wächter ist aus",
        "free_watch_status_next": "nächste Prüfung um {when}",
        "free_watch_soon": "gleich",
        "free_watch_last": "zuletzt {when}",
        "free_watch_on": "Wächter: sucht alle {hours} h nach neuen Gratis-Aktionen, solange die App offen ist.",
        "free_watch_off": "Wächter ausgeschaltet.",
        "free_watch_found": "Wächter: Steam listet gerade {total} Gratis-Aktion(en), davon {new} neu für dich.",
        "free_watch_report": "Wächter: neue Gratis-Aktionen (nicht eingesammelt, automatisches Einsammeln ist aus): {names}",
        "free_watch_report_only": "Wächter: neue Gratis-Aktionen – nicht eingesammelt, weil du bei Free Packages nicht angemeldet bist: {names}",
        "free_watch_claimed": "Wächter: {name} gratis zur Bibliothek hinzugefügt.",
        "free_watch_window_full": "Wächter: Steams Aktivierungs-Limit ist erreicht – der Rest folgt bei der nächsten Prüfung.",
        "free_watch_pipeline_took_over": "Wächter: der Free-Packages-Lauf wurde gestartet – er übernimmt den Rest.",
        "free_watch_error": "Wächter: Steam nicht erreichbar ({error}) – nächster Versuch bei der nächsten Prüfung.",
        "free_userdata_loaded": "Free Packages: Steam-Konto gelesen – {apps} Apps und {subs} Pakete im Besitz, {wish} auf der Wunschliste, {ignored} ignoriert.",
        "free_use_store_search": "Steam-Store-Suche nutzen",
        "free_search_term": "Suchbegriff:",
        "free_sort_by": "Sortierung:",
        "free_store_sort_by": "Store-Reihenfolge:",
        "free_view_sort_label": "Liste sortieren:",
        "free_view_sort_achievements_desc": "🏆 Meiste Achievements",
        "free_view_sort_achievements_asc": "🏆 Wenigste Achievements",
        "free_view_sort_name_asc": "🔤 Name (A–Z)",
        "free_view_sort_name_desc": "🔤 Name (Z–A)",
        "free_view_sort_appid_desc": "🆕 Neueste (AppID ↓)",
        "free_view_sort_appid_asc": "🕰 Älteste (AppID ↑)",
        "free_view_sort_status": "⚡ Status (Offen zuerst)",
        "free_view_sort_random": "🎲 Zufällig",
        "free_tab_all": "Alle ({n})",
        "free_tab_waiting": "Offen ({n})",
        "free_tab_claimed": "Hinzugefügt ({n})",
        "free_tab_skipped": "Übersprungen ({n})",
        "ach_tab_all": "Alle ({n})",
        "ach_tab_open": "Offen ({n})",
        "ach_tab_done": "Fertig ({n})",
        "ach_tab_checked": "Geprüft ({n})",
        "ach_tab_skipped": "Übersprungen ({n})",
        "ach_retry_protected_btn": "🔁 Erneut versuchen ▾",
        "ach_retry_menu_all": "Alle geprüften Titel ({n})",
        "ach_retry_menu_hint": "Einzelner Titel: in der Liste rechtsklicken",
        "ach_retry_protected_none": "Gerade steht kein Titel unter \"Geprüft\".",
        "ach_retry_protected_confirm": "{n} Titel aus \"Geprüft\" zurück nach \"Offen\" schicken?\n\nDer nächste Achievements-Lauf prüft sie noch einmal gegen Steams aktuelle Liste. Achievements, die Steam als geschützt markiert (nur der Server darf sie vergeben), kann trotzdem kein Tool freischalten – ein neuer Versuch hilft nur, wenn das Spiel aktualisiert wurde oder vorher etwas schiefging.",
        "ach_retry_protected_done": "🔁 {n} Titel stehen wieder unter \"Offen\" und werden erneut geprüft.",
        "free_sort_achievements": "🏆 Meiste Achievements zuerst",
        "free_sort_relevance": "Relevanz",
        "free_sort_newest": "Neueste zuerst",
        "free_sort_reviews": "Beste Bewertungen",
        "free_filter_summary": "Filter: {summary}  ·  SteamDB-Import: {imported} SubIDs",
        "free_group_session": "🎁 Free Packages – Steam-Web-Session",
        "free_sessionid": "sessionid",
        "free_steam_login_secure": "steamLoginSecure",
        "free_verify_btn": "✔ Session prüfen",
        "free_verify_checking": "Prüfe Steam-Web-Session …",
        "free_verify_ok": "✔ Eingeloggt als: {user}",
        "free_verify_fail": "✖ Session ungültig / abgelaufen: {reason}",
        "free_open_settings_btn": "⚙ Session & Pipeline",
        "free_mini_login_btn": "🌐 Steam-Login",
        "free_mini_login_long_btn": "🌐 Im Mini-Browser anmelden",
        "free_mini_login_cancel_btn": "✖ Login abbrechen",
        "free_clear_profile_btn": "✖ Login-Profil löschen",
        "free_mini_login_hint": "Meldet dich direkt auf store.steampowered.com an und übernimmt beide Cookies automatisch (mit „Angemeldet bleiben“ inkl. automatischer 24-Std.-Erneuerung!).",
        "free_mini_login_opening": "🌐 Öffne Steam-Mini-Browser – bitte bei store.steampowered.com anmelden …",
        "free_mini_login_waiting": "🌐 Mini-Browser offen – warte auf Steam-Anmeldung (schließt automatisch nach Login) …",
        "free_mini_login_ok": "✔ Mini-Browser-Login erfolgreich: angemeldet als {user}",
        "free_mini_login_cancelled": "Steam-Mini-Browser-Login abgebrochen.",
        "free_mini_login_fail": "✖ Mini-Browser-Login fehlgeschlagen: {reason}",
        "free_clear_profile_confirm": "Gespeichertes Mini-Browser-Steam-Profil löschen (meldet den gespeicherten Browser-Login ab)?",
        "free_clear_profile_done": "Mini-Browser-Login-Profil gelöscht.",
        "free_clear_profile_none": "Noch kein Mini-Browser-Login-Profil gespeichert.",
        "free_auto_renew_trying": "🔄 Steam-Session abgelaufen – erneuere automatisch über das Mini-Browser-Profil …",
        "free_auto_renew_ok": "✔ Steam-Session automatisch erneuert ({user}) – mache weiter!",
        "free_need_cookies_prompt": "Es sind noch keine Steam-Web-Cookies eingetragen.\n\nJetzt den integrierten Steam-Mini-Browser zum automatischen Anmelden öffnen?",
        "free_session_missing_badge": "⚠ Nicht angemeldet (Steam-Login klicken)",
        "free_session_ready_badge": "✔ Session hinterlegt",
        "free_cookie_help_btn": "❓ Anleitung (Cookies)",
        "free_save_cookies": "Steam-Anmeldung merken (wie alle Geheimnisse mit AES-256 verschlüsselt, Schlüssel im Tresor des Systems)",
        "security_group": "Verschlüsselung & Umzug",
        "security_intro": "Alle Geheimnisse (API-Keys, Handy-Kopplung, KI-Schlüssel, Steam-Anmeldung) liegen mit AES-256-GCM "
                          "verschlüsselt. Nur der Hauptschlüssel liegt im Tresor deines Systems – im Alltag tippst du nie ein Passwort.",
        "security_state_ok": "🔒 Aktiv · Hauptschlüssel liegt in: {vault}.",
        "security_state_locked": "⚠ Der Hauptschlüssel lässt sich gerade nicht öffnen ({vault}: {error}). Verschlüsselte Werte "
                                 "bleiben unangetastet; auf einem neuen PC ein Umzugspaket importieren.",
        "vault_dpapi": "Windows-Anmeldung (DPAPI)",
        "vault_keychain": "macOS-Schlüsselbund",
        "vault_secret_service": "Secret Service (GNOME-Schlüsselbund / KWallet)",
        "vault_file": "Schlüsseldatei",
        "vault_file_warning": "Kein System-Tresor gefunden: die Schlüsseldatei {path} ist nur für dein Benutzerkonto lesbar – "
                              "sie ist nur so sicher wie dieses Konto.",
        "transfer_export": "Umzugspaket erstellen…",
        "transfer_import": "Umzugspaket importieren…",
        "transfer_hint": "Für einen neuen PC oder ein anderes Windows-Konto: Das Paket enthält alle Geheimnisse (und das Zertifikat "
                         "der Handy-Fernbedienung), geschützt mit einem Passwort deiner Wahl (Argon2id + AES-256-GCM). Datenordner "
                         "wie gewohnt kopieren, dann dort das Paket importieren.",
        "transfer_filetype": "Steam-Idle-Automation-Umzugspaket",
        "transfer_password_title": "Passwort des Umzugspakets",
        "transfer_password_export": "Wähle ein Passwort für das Paket (mindestens {n} Zeichen). Ohne dieses Passwort lässt sich "
                                    "das Paket nicht öffnen – niemand kann es wiederherstellen.",
        "transfer_password_import": "Passwort des Umzugspakets:",
        "transfer_password": "Passwort",
        "transfer_password_again": "Wiederholen",
        "transfer_password_short": "Bitte mindestens {n} Zeichen.",
        "transfer_password_mismatch": "Die beiden Passwörter sind verschieden.",
        "transfer_cancel": "Abbrechen",
        "transfer_nothing": "Es gibt noch keine Geheimnisse zum Exportieren.",
        "transfer_exported": "Umzugspaket gespeichert: {file} ({n} Geheimnisse).",
        "transfer_wrong_password": "Falsches Passwort (oder die Datei ist beschädigt).",
        "transfer_bad_file": "Das ist kein lesbares Umzugspaket.",
        "transfer_imported": "{n} Geheimnisse importiert und mit dem Hauptschlüssel dieses PCs verschlüsselt.",
        "transfer_imported_remote": "Das Zertifikat der Handy-Fernbedienung wurde wiederhergestellt – Programm neu starten, damit sich das gekoppelte Handy wieder verbindet.",
        "free_login_restored": "🔑 Steam-Anmeldung aus dem Mini-Browser wiederhergestellt: {user}",
        "free_cookie_note": "Werden niemals ins Protokoll geschrieben und nur direkt an store.steampowered.com gesendet. Eine Mini-Browser-Anmeldung kommt beim nächsten Start von selbst zurück.",
        "free_cookie_help_title": "So findest du sessionid & steamLoginSecure",
        "free_cookie_help_body": (
            "Um neue kostenlose Lizenzen zum Konto hinzuzufügen, verlangt Steam eine aktive Web-Session "
            "(die lokale steam_api64.dll kann keine neuen Lizenzen hinzufügen).\n\n"
            "So kopierst du beide Werte aus deinem Browser (Chrome / Edge / Firefox):\n"
            "  1. Öffne https://store.steampowered.com und achte darauf, dass du eingeloggt bist.\n"
            "  2. Drücke F12 (Entwicklertools öffnen).\n"
            "  3. Gehe zu Application → Cookies → https://store.steampowered.com\n"
            "     (in Firefox: Speicher → Cookies → https://store.steampowered.com).\n"
            "  4. Kopiere den Wert von „sessionid“ und den Wert von „steamLoginSecure“ hier hinein.\n\n"
            "Sicherheitshinweis:\n"
            "  • Behandle „steamLoginSecure“ wie deinen Login – gib den Wert NIEMALS weiter.\n"
            "  • Standardmäßig bleiben Cookies nur im Arbeitsspeicher bis zum Schließen (Haken „Cookies speichern“ nur auf deinem privaten PC setzen).\n"
            "  • Steam begrenzt kostenlose Lizenzen (etwa 30 pro 90 Minuten); die App zählt mit und wartet die Sperre automatisch im Hintergrund ab."
        ),
        "free_group_pipeline": "🎁 Free Packages – Holen & Cooldown",
        "free_step_claim": "1. Free Packages hinzufügen",
        "free_batch_size": "Zwischenstopp nach (0 = durchlaufen):",
        "free_cooldown_minutes": "Max. Cooldown (Min.):",
        "free_window_limit": "Steam-Limit: max. Aktivierungen",
        "free_window_minutes": "pro (Min.):",
        "free_window_hint": "Die App zählt ihre Aktivierungen selbst mit und pausiert von sich aus, bevor Steam sperrt (Steams echtes Limit liegt bei etwa 30 pro 90 Minuten). 0 = Zähler aus.",
        "free_limit_short": "Steam-Limit",
        "free_renew_brake": "⛔ Notbremse: schon {count} Session-Erneuerungen in {minutes} Min. – Steam lehnt etwas anderes ab als den Login. Free-Packages-Pipeline gestoppt, damit Steam nicht überrannt wird.",
        "free_request_delay": "Abstand (Sek.):",
        "free_cooldown_probe_enabled": "Im Cooldown automatisch testen, ob Steam wieder frei ist",
        "free_cooldown_probe_seconds": "Alle (Sek.):",
        "free_cooldown_probe_hint": "Testet im Cooldown alle N Sek. mit dem ersten abgelehnten Spiel (erkennt frühes Freiwerden nach Browser/SteamDB) und startet dann wieder von vorne.",
        "free_step_reload": "2. Bibliothek aktualisieren",
        "free_step_achievements": "3. Achievements freischalten",
        "free_step_playtime": "4. Spielzeit idlen",
        "free_step_loop": "Dauerlauf-Schleife (nach Cooldown automatisch nächste Pakete holen)",
        "free_pipeline_hint": "Web-Session, Cooldown & Cooldown-Test findest du unter Einstellungen → Free Packages.",
        "free_col_id": "App / SubID",
        "free_col_name": "Spiel / Paket",
        "free_col_ach": "Achievements",
        "free_col_source": "Quelle",
        "free_col_status": "Status",
        "free_col_detail": "Grund / Detail",
        "free_list_range": "Zeilen {start}–{end} von {total}  ·  Klick = markieren · Doppelklick = Steam-Seite",
        "free_overview_title": "Live-Übersicht Free Packages",
        "free_progress_text": "Gesamt: {done} / {total} ({percent} %)  ·  Hinzugefügt: {claimed}  ·  Offen: {open}  ·  Übersprungen: {skipped}",
        "free_progress_scan": "Geladen: {loaded} / ~{total} ({percent} %)  ·  Hinzugefügt: {claimed}  ·  Offen: {open}  ·  Übersprungen: {skipped}",
        "free_stream_live": "⚡ Live-Stream: {loaded} / {total} ({percent} %)  ·  live sortiert  ·  Top: {top}  ·  Cache aktiv",
        "free_stream_done": "✔ Katalog komplett: {loaded} / {total} im Cache & sortiert ({open} offen, {owned} vorhanden)  ·  Top: {top}",
        "free_cache_loaded": "⚡ Aus Cache geladen: {loaded} / {total} ({state})  ·  Top: {top}",
        "free_cache_complete": "komplett",
        "free_cache_partial": "teilweise – „ALLE laden“ setzt fort",
        "free_phase_claim": "▶ Hinzufügen (+{done})",
        "free_cooldown_banner": "⏸ Steam-Cooldown aktiv (Steam-Limit): {reason} – nächster Versuch automatisch in {clock}",
        "free_cooldown_probe_banner": "⏸ Steam-Cooldown ({reason}) – nächster Test in {probe_clock} (Test #{attempt}, max. {clock})",
        "free_cooldown_probing": "🔎 Cooldown-Test #{attempt}: prüfe, ob Steam wieder Lizenzen annimmt …",
        "free_cooldown_early_ok": "🎉 Cooldown vorzeitig vorbei! {name} hinzugefügt – starte Liste wieder von vorne …",
        "free_restarting_from_front": "↻ Cooldown vorbei – starte abgelehnte Pakete wieder von vorne …",
        "free_row_waiting": "○ Wartet",
        "free_row_checking": "⏳ Prüfe…",
        "free_row_claiming": "▶ Füge hinzu…",
        "free_row_claimed": "✔ Hinzugefügt",
        "free_row_owned": "● Vorhanden",
        "free_row_cooldown": "⏸ Cooldown",
        "free_row_skipped": "– Übersprungen",
        "free_row_error": "✖ Fehler",
        "free_searching_ach": "Durchsuche Steam-Store & lade Achievement-Anzahlen (sortiere absteigend) …",
        "free_import_title": "SteamDB-Liste / SubIDs importieren",
        "free_import_desc": "Füge hier SubIDs oder direkt das Script von https://steamdb.info/freepackages/ ein (bereits besessene Pakete aus deinem lokalen Steam-Client werden automatisch übersprungen):",
        "free_import_apply": "Liste übernehmen",
        "free_import_clear": "Import leeren",
        "free_import_open_steamdb": "🌐 SteamDB Free Packages öffnen",
        "free_import_status": "{total} SubIDs erkannt ({new} neu, {owned} lokal bereits vorhanden).",
        "free_searching": "Durchsuche Steam-Store …",
        "free_search_done": "Steam-Store-Suche: {total} passende kostenlose Pakete gefunden (Top {shown} geladen, sortiert nach: {sort}).",
        "free_phase_idle": "Bereit",
        "free_phase_reload": "Bibliothek laden …",
        "free_phase_achievements": "3/4 Achievements …",
        "free_phase_playtime": "4/4 Spielzeit …",
        "free_phase_cooldown": "Cooldown {clock}",
        "free_row_offline": "📡 Kein Internet",
        "free_phase_offline": "Kein Internet {clock}",
        "free_offline_banner": "Seit {clock} keine Internetverbindung – warte und mache automatisch weiter, sobald sie zurück ist (nichts wird als Fehler abgehakt).",
        "free_offline_log": "Free Packages: 📡 Internetverbindung weg – warte. Das aktuelle Paket wird automatisch erneut versucht, sobald die Verbindung zurück ist.",
        "free_offline_cooldown_log": "Free Packages: 📡 Kein Internet während des Cooldowns – der Timer läuft weiter, eingesammelt wird wieder, sobald die Verbindung zurück ist.",
        "free_online_again": "Free Packages: 📶 Internet ist zurück (war {clock} weg) – mache weiter.",
        "free_offline_short": "kein Internet",
        "free_scan_offline": "Store-Scan pausiert: seit {clock} kein Internet ({loaded}/{total} geladen) – läuft automatisch weiter.",
        "free_watch_offline": "Wächter: kein Internet – nächster Versuch bei der nächsten Prüfung.",
        "free_phase_done": "Fertig",
        "free_phase_stopped": "Gestoppt",
        "free_need_cookies": "Zum Hinzufügen kostenloser Pakete bitte unter Einstellungen → Free Packages „sessionid“ und „steamLoginSecure“ eintragen (oder Schritt 1 abwählen).",
        "free_need_step": "Bitte mindestens einen Pipeline-Schritt auswählen.",
        "free_need_source": "Bitte mindestens einen Paket-Typ auswählen oder eine SteamDB-SubID-Liste einfügen.",
        "free_confirm_clear_history": "Verlauf der hinzugefügten Pakete UND den lokalen Free-Packages-Cache (free_cache.json) zurücksetzen?",
        "free_history_cleared": "Free-Packages-Verlauf zurückgesetzt.",
        "free_pipeline_started": "Free Packages gestartet – nur Pakete holen (Achievements und Spielzeit startest du in ihren eigenen Tabs).",
        "free_pipeline_finished": "Pipeline abgeschlossen. Hinzugefügt: {claimed}, übersprungen/vorhanden: {skipped}.",
        "free_pipeline_stopped": "Pipeline gestoppt. Hinzugefügt: {claimed}, übersprungen/vorhanden: {skipped}.",
        "debug_log_level": "Debug-Protokoll (Datei)",
        "debug_level_off": "Aus (keine Log-Datei)",
        "debug_level_important": "Nur Wichtiges (Standard)",
        "debug_level_all": "Komplett ALLES (vollständiges Debug-Log)",
        "hint_debug_log": "Fortlaufende Datei; jeder Neustart hängt nach Leerzeilen an (Geheimnisse stets geschwärzt)",
        "log_open_file": "📄 Log-Datei öffnen",
        "log_open_folder": "📂 Ordner öffnen",
        "log_clear_view": "🧹 Fenster leeren",
        "log_clear_file": "🗑 Datei leeren",
        "log_split_on": "Log-Datei teilen bei",
        "log_keep_files": "alte Teile behalten",
        "log_keep_files_unit": "(0 = alle behalten, der älteste Teil wird zuerst gelöscht)",
        "log_limits_hint": "Bei {mb} MB wird der Log zu steam_idle.log.1 und eine neue Datei beginnt. Höchstens {keep} alte Teile bleiben, der älteste wird automatisch gelöscht. So belegt der Log nie mehr als etwa {total} MB.",
        "log_limits_hint_keep_all": "Bei {mb} MB beginnt ein neuer Teil, aber es wird nie ein Teil gelöscht: Der Log wächst immer weiter. Alte Teile musst du selbst löschen oder mit \"Datei leeren\".",
        "log_limits_hint_never": "Der Log wird nie geteilt. Deshalb wird auch nichts automatisch gelöscht, und die Datei wächst immer weiter. Platz schaffst du nur, indem du den gesamten Log mit \"Datei leeren\" löschst.",
        "log_file_parts": "{count} alte Teile, zusammen {total}",
        "log_clear_file_confirm": "Die gesamte fortlaufende Log-Datei samt aller alten Teile wirklich leeren?\n\n{path}",
        "log_show_debug": "Debug-Details hier anzeigen",
        "log_file_info_off": "Datei-Log: Aus · {path}",
        "log_file_info": "Fortlaufende Datei: {path} ({size})",
        "log_file_missing": "Es wurde noch keine Log-Datei angelegt ({path}).",
        "log_level_changed": "Debug-Protokoll umgestellt auf: {level}",
        "free_max_item_rejections": "Auto-Überspringen ab Fehlern (0 = aus):",
        "free_skipped_title": "Übersprungene Free Packages",
        "free_skipped_summary": "{shown} von {total} übersprungen  ·  👤 {manual} manuell  ·  ✖ {rejected} abgelehnt  ·  🔒 {base_game} Basisspiel  ·  – {no_sub} keine freie SubID  ·  ● {owned} vorhanden",
        "free_skipped_filter_all": "Alle ({n})",
        "free_skipped_cat_manual": "👤 Manuell übersprungen",
        "free_skipped_cat_rejected": "✖ Abgelehnt (3×)",
        "free_skipped_cat_base_game": "🔒 Basisspiel fehlt",
        "free_skipped_cat_no_free_sub": "– Keine freie SubID",
        "free_skipped_cat_owned": "● Bereits vorhanden",
        "free_skipped_cat_skipped": "– Übersprungen",
        "free_skipped_col_category": "Kategorie",
        "free_skipped_col_reason": "Grund / Detail",
        "free_skipped_col_time": "Zeitpunkt",
        "free_skipped_search": "Suche:",
        "free_skipped_open_steam": "🌐 Steam-Seite öffnen",
        "free_skipped_retry_one": "↻ Ausgewähltes erneut versuchen",
        "free_skipped_retry_rejected": "↻ Alle abgelehnten erneut versuchen",
        "free_skipped_close": "Schließen",
        "free_skipped_empty": "Bisher wurden noch keine übersprungenen Pakete aufgezeichnet.",
        "free_skipped_hint": "Doppelklick auf eine Zeile öffnet die Steam-Store-Seite. Per Rechtsklick in der Free-Packages-Liste kannst du jedes Paket auch manuell überspringen; wiederholt einzeln abgelehnte Pakete werden zusätzlich automatisch übersprungen.",
        "free_skipped_retried_one": "„{name}“ wieder freigegeben – wird beim nächsten Lauf erneut versucht.",
        "free_skipped_retried_many": "{count} übersprungene Pakete wieder freigegeben – der nächste Lauf versucht sie erneut.",
        "free_skipped_retry_all": "↻ Übersprungene erneut versuchen ▾",
        "free_retry_menu_all": "↻ Alle übersprungenen ({count}) – außer „bereits vorhanden“ und manuell übersprungene",
        "free_skipped_cat_paid": "💰 Kostet Geld",
        "free_ctx_add_base_client": "➕ Basisspiel in Steam hinzufügen (Client)",
        "free_ctx_add_in_client": "➕ In Steam hinzufügen (Client)",
        "free_client_add_started": "Steam-Client für App {appid} geöffnet: Installationsfenster einfach schließen, das Spiel bleibt in deiner Bibliothek. Wartende DLCs kommen beim nächsten Lauf zurück.",
        "free_ctx_skip": "⏭ Paket überspringen",
        "free_ctx_unskip": "↻ Überspringen rückgängig machen",
        "free_ctx_open_steam": "🌐 Steam-Store-Seite öffnen",
        "free_ctx_copy_id": "📋 AppID / SubID kopieren",
        "free_manual_skip_reason": "Manuell übersprungen",
        "free_manual_skipped_log": "Free Packages: ⏭ „{name}“ manuell übersprungen ({id_label}).",
        "free_copied_id": "In Zwischenablage kopiert: {id_label}",
        "ai_group": "KI-Assistenten (MCP)",
        "ai_intro": "Lass KI-Apps wie Claude, ChatGPT/Codex, Gemini CLI, Cursor oder LM Studio dieses Programm lesen und – wenn du willst – steuern. Dann fragst du einfach: „Wie weit ist meine Bibliothek?“, „Welche Spiele sind fast fertig?“, „Wie funktioniert Free Packages?“. Das läuft über MCP, den offenen Standard, den all diese Apps verstehen. Verbinden können sich nur Apps auf diesem PC.",
        "ai_enable": "KI-Assistenten erlauben (Status, Listen, Protokoll und Handbuch lesen)",
        "ai_control": "Steuern erlauben (Modi starten/stoppen, Spiele gleichzeitig, einzelne Spiele)",
        "ai_control_hint": "Aus = nur lesen. Auch mit Steuern muss eine KI dich fragen, bevor sie Achievements freischaltet. Schlüssel, Cookies und der Handy-Code werden nie herausgegeben.",
        "ai_connect_claude": "Claude Desktop verbinden",
        "ai_other_apps": "Andere KI-Apps…",
        "ai_address": "Adresse",
        "ai_copy": "Kopieren",
        "ai_key": "Schlüssel",
        "ai_show": "Zeigen",
        "ai_hide": "Verbergen",
        "ai_new_key": "Neuer Schlüssel",
        "ai_safety": "🔒 Geht nur auf diesem PC (127.0.0.1), braucht diesen Schlüssel, 10 falsche Schlüssel sperren für eine Minute. „Neuer Schlüssel“ trennt jede KI-App, die die Adresse direkt nutzt.",
        "ai_mode_control": "darf steuern",
        "ai_mode_read": "nur lesen",
        "ai_active": "aktiv",
        "ai_last_client": "Zuletzt verbunden: {client} ({time})",
        "ai_no_client": "Noch keine KI-App verbunden.",
        "ai_log_started": "KI-Assistenten: MCP-Schnittstelle aktiv auf {url} (nur dieser PC).",
        "ai_log_stopped": "KI-Assistenten: ausgeschaltet.",
        "ai_control_confirm": "KI-Assistenten erlauben, Spielzeit, Achievements und Free Packages zu starten und zu stoppen?\n\nVor dem Freischalten von Achievements müssen sie dich trotzdem fragen. Du kannst das jederzeit wieder ausschalten.",
        "ai_log_control_on": "KI-Assistenten: Steuern erlaubt.",
        "ai_log_control_off": "KI-Assistenten: nur lesen.",
        "ai_copied": "In die Zwischenablage kopiert.",
        "ai_new_key_confirm": "Neuen Schlüssel erstellen? KI-Apps, die die Adresse mit dem alten Schlüssel nutzen, gehen erst wieder, wenn du ihnen den neuen gibst. (Apps, die mit „Claude Desktop verbinden“ oder den --mcp-Einstellungen verbunden sind, holen ihn sich selbst.)",
        "ai_connect_failed": "Die Einstellungen von Claude Desktop konnten nicht geändert werden:\n{error}\n\nEs wurde nichts überschrieben. Nimm „Andere KI-Apps…“ → Claude Desktop und füge den Text von Hand ein.",
        "ai_log_connected": "KI-Assistenten: Claude Desktop verbunden ({file}).",
        "ai_connect_done": "Fertig! Claude Desktop kennt jetzt Steam Idle Automation.\n\n1. Claude Desktop ganz beenden (Symbol unten rechts → Beenden).\n2. Neu starten.\n3. Fragen: „Wie weit ist Steam Idle Automation?“\n\nDatei: {file}\n(Die alte Datei liegt daneben als .bak.)",
        "ai_setup_intro": "Wähle deine KI-App, kopiere den Text und füge ihn dort ein, wo es steht. Lass dieses Programm laufen – die KI redet mit ihm, solange es offen ist.",
        "ai_setup_hint_file": "In die oben genannte Datei einfügen (gibt es dort schon einen Abschnitt \"mcpServers\", nur den Teil \"steam-idle\" ergänzen), speichern, KI-App neu starten. Kein Schlüssel nötig: Das Programm gibt ihn der Brücke selbst.",
        "ai_setup_hint_cli": "Diese Zeile einmal in PowerShell oder einem Terminal ausführen. Dann Claude Code starten und zur Kontrolle /mcp eingeben.",
        "ai_setup_hint_http": "Für Apps, die nur eine URL nehmen: Adresse + Header mit dem Schlüssel. Erreichbar nur für Apps auf diesem PC. Webseiten in der Cloud (chatgpt.com, gemini.google.com) erreichen deinen PC nicht direkt – nimm deren Desktop-/CLI-Apps oder einen der Einträge oben.",
        "schedule_group": "Idle-Zeitpläne",
        "schedule_intro": "Lege selbst fest, wann welche Funktion laufen darf – z. B. Spielzeit nur nachts, Karten nur am Wochenende, abends nichts, wenn du zu Hause bist. Nichts ist vorgegeben: beliebig viele Regeln. Die Vorlagen sind nur Vorschläge.",
        "schedule_enable": "Idle-Zeitpläne verwenden",
        "schedule_rules": "Regeln (von oben nach unten; eine „Sperren“-Regel gewinnt immer gegen „Erlauben“):",
        "schedule_col_on": "An",
        "schedule_col_name": "Name",
        "schedule_col_action": "Art",
        "schedule_col_when": "Wann · wofür",
        "schedule_add": "➕ Neue Regel",
        "schedule_presets": "📋 Vorlage",
        "schedule_edit": "✏ Bearbeiten",
        "schedule_duplicate": "⧉ Duplizieren",
        "schedule_toggle": "An/Aus",
        "schedule_up": "▲",
        "schedule_down": "▼",
        "schedule_delete": "🗑 Löschen",
        "schedule_preset_nights": "Nachts 22:00–08:00 (empfohlen)",
        "schedule_preset_workdays_daytime": "Werktags 08:00–17:00 (während der Arbeit)",
        "schedule_preset_weekend": "Wochenende ganztags",
        "schedule_preset_evening_block": "Abends 18:00–23:00 sperren (du spielst selbst)",
        "schedule_per_mode": "Pro Funktion",
        "schedule_outside": "Außerhalb der erlaubten Zeit …",
        "schedule_auto_start": "Zu Beginn der Zeit selbst starten",
        "schedule_outside_pause": "pausieren, später weiter (empfohlen)",
        "schedule_outside_stop": "ganz stoppen",
        "schedule_outside_ignore": "weiterlaufen (Plan nur anzeigen)",
        "schedule_per_mode_hint": "Eine Funktion ohne eigene Regeln darf immer laufen. Free Packages lässt sich mitten im Einlösen nicht pausieren, deshalb wird es dann gestoppt.",
        "schedule_advanced": "Erweitert",
        "schedule_log": "Jeden Wechsel ins Protokoll schreiben (empfohlen)",
        "schedule_apply_parallel": "Regeln dürfen „gleichzeitig“ verringern (empfohlen)",
        "schedule_rules_hint": "So wird entschieden: Es zählen nur Regeln, die an sind, die Funktion nennen und innerhalb ihrer Daten liegen. In einer „Sperren“-Regel läuft die Funktion nie. Gibt es mindestens eine „Erlauben“-Regel, läuft sie nur in einer davon. Ein Fenster über Mitternacht (22:00–06:00) gehört zu dem Tag, an dem es beginnt. Geprüft wird alle 15 Sekunden.",
        "schedule_mode_playtime": "Spielzeit",
        "schedule_mode_achievements": "Achievements",
        "schedule_mode_cards": "Sammelkarten",
        "schedule_mode_free": "Free Packages",
        "schedule_action_allow": "erlauben",
        "schedule_action_block": "sperren",
        "schedule_action_long_allow": "Erlauben – darf nur in dieser Zeit laufen",
        "schedule_action_long_block": "Sperren – darf in dieser Zeit nicht laufen",
        "schedule_days_short": "Mo,Di,Mi,Do,Fr,Sa,So",
        "schedule_every_day": "jeden Tag",
        "schedule_no_days": "kein Tag",
        "schedule_whole_day": "ganztags",
        "schedule_no_modes": "keine Funktion",
        "schedule_rule_parallel": "max. {n} gleichzeitig",
        "schedule_unnamed": "Regel {n}",
        "schedule_copy": "(Kopie)",
        "schedule_delete_ask": "Regel „{name}“ löschen?",
        "schedule_too_many": "Höchstens {n} Regeln.",
        "schedule_dialog_title": "Zeitplan-Regel",
        "schedule_f_name": "Name",
        "schedule_f_enabled": "Regel ist an",
        "schedule_f_action": "Art",
        "schedule_f_days": "Wochentage",
        "schedule_f_time": "Uhrzeit",
        "schedule_f_time_hint": "Von – bis, jede Minute möglich (z. B. 21:45). Ende früher als Beginn = über Mitternacht. Gleiche Zeit oder „ganztags“ = alle 24 Stunden.",
        "schedule_f_modes": "Für",
        "schedule_f_dates": "Gültig von → bis",
        "schedule_f_dates_hint": "Optional: JJJJ-MM-TT oder JJJJ-MM-TT HH:MM, z. B. 2026-12-22 20:00. Leer = immer. Nach dem Ende zählt die Regel einfach nicht mehr.",
        "schedule_f_parallel": "Spiele gleichzeitig",
        "schedule_f_parallel_hint": "0 = wie in den Einstellungen (nur Spielzeit/Achievements, nur bei „Erlauben“)",
        "schedule_days_all": "Alle",
        "schedule_days_work": "Mo–Fr",
        "schedule_days_weekend": "Sa+So",
        "schedule_days_none": "Keine",
        "schedule_preview_now_in": "Gerade ist diese Regel aktiv.",
        "schedule_preview_now_out": "Gerade ist diese Regel nicht aktiv.",
        "schedule_bad_date": "⚠ Ein Datum wird nicht verstanden und ignoriert.",
        "schedule_warn_empty": "⚠ Kein Wochentag oder keine Funktion gewählt – die Regel bewirkt nichts.",
        "schedule_ok": "Speichern",
        "schedule_cancel": "Abbrechen",
        "schedule_state_off": "Zeitpläne sind aus – alles läuft, wann immer du es startest.",
        "schedule_state_norules": "Noch keine Regeln – lege eine an oder nimm eine Vorlage.",
        "schedule_state_free": "{mode}: keine Regeln, immer erlaubt",
        "schedule_state_allowed": "✅ {mode}: jetzt erlaubt · wechselt {when}",
        "schedule_state_blocked": "⏸ {mode}: jetzt nicht erlaubt · wieder erlaubt {when}",
        "schedule_no_change": "nie (kein Wechsel in den nächsten 8 Tagen)",
        "schedule_today": "heute {time}",
        "schedule_tomorrow": "morgen {time}",
        "schedule_log_allowed": "🕒 Zeitplan: {mode} darf jetzt laufen (bis {until}).",
        "schedule_log_blocked": "🕒 Zeitplan: {mode} ist jetzt außerhalb seiner Zeit (wieder erlaubt {until}).",
        "schedule_log_autostart": "🕒 Zeitplan: starte {mode}.",
        "schedule_log_stopped": "🕒 Zeitplan: stoppe {mode}.",
        "schedule_status_paused": "Zeitplan: {mode} pausiert bis {until}",
        "schedule_off_resumed": "🕒 Zeitpläne ausgeschaltet – pausierte Funktionen laufen weiter.",
        "schedule_problem": "🕒 Zeitplan: {text}",
    },
}

# v1.4.0: 15 more languages, one module per language in steam_idle/locales/.
# Imported explicitly (not by name at runtime) so PyInstaller bundles them.
from .locales import (  # noqa: E402
    ar, es, fr, hi, it, ja, ko, nl, pl, pt_BR, ru, tr, uk, zh_CN, zh_TW,
)

for _code, _mod in (
    ("fr", fr), ("es", es), ("it", it), ("pt-BR", pt_BR), ("nl", nl), ("pl", pl),
    ("ru", ru), ("uk", uk), ("tr", tr), ("ja", ja), ("zh-CN", zh_CN), ("zh-TW", zh_TW),
    ("ko", ko), ("ar", ar), ("hi", hi),
):
    TEXTS[_code] = _mod.TEXTS

# v1.4.1: savegame editor texts live in their own file (all 17 languages)
from .i18n_save_editor import TEXTS as _SAVE_EDITOR_TEXTS  # noqa: E402

for _lang, _texts in _SAVE_EDITOR_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.8.7: the icon next to the clock (all 17 languages)
from .i18n_tray import TEXTS as _TRAY_TEXTS  # noqa: E402

for _lang, _texts in _TRAY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# Qt interface preview texts (all 17 languages)
from .i18n_qt import TEXTS as _QT_TEXTS  # noqa: E402

for _lang, _texts in _QT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.4.9: Store search texts, also in their own file (all 17 languages)
from .i18n_store_search import TEXTS as _STORE_SEARCH_TEXTS  # noqa: E402

for _lang, _texts in _STORE_SEARCH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.1: Free Packages fine filter, also in its own file (all 17 languages)
from .i18n_free_filter import TEXTS as _FREE_FILTER_TEXTS  # noqa: E402

for _lang, _texts in _FREE_FILTER_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.2: playing on another device, also in their own file (all 17 languages)
from .i18n_other_device import TEXTS as _OTHER_DEVICE_TEXTS  # noqa: E402

for _lang, _texts in _OTHER_DEVICE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.3: auto rules for Steam collections, also in their own file (all 17 languages)
from .i18n_collection_rules import TEXTS as _COLLECTION_RULES_TEXTS  # noqa: E402

for _lang, _texts in _COLLECTION_RULES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.4: unlock pace texts, also in their own file (all 17 languages)
from .i18n_unlock_pacing import TEXTS as _UNLOCK_PACING_TEXTS  # noqa: E402

for _lang, _texts in _UNLOCK_PACING_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.4: pace templates from public profiles, also in their own file (all 17 languages)
from .i18n_pace_templates import TEXTS as _PACE_TEMPLATE_TEXTS  # noqa: E402

for _lang, _texts in _PACE_TEMPLATE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.6: places shared by both modes, also in their own file (all 17 languages)
from .i18n_slot_share import TEXTS as _SLOT_SHARE_TEXTS  # noqa: E402

for _lang, _texts in _SLOT_SHARE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.9: your own game while Steam's places are full, also in its own file (all 17 languages)
from .i18n_limit_watch import TEXTS as _LIMIT_WATCH_TEXTS  # noqa: E402

for _lang, _texts in _LIMIT_WATCH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.9: the Steam family, also in its own file (all 17 languages)
from .i18n_family import TEXTS as _FAMILY_TEXTS  # noqa: E402

for _lang, _texts in _FAMILY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.7.5: games without a licence, also in their own file (all 17 languages)
from .i18n_licence import TEXTS as _LICENCE_TEXTS  # noqa: E402

for _lang, _texts in _LICENCE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.4.5: achievements of DLCs the account does not have, also in their own file (all 17 languages)
from .i18n_dlc_sets import TEXTS as _DLC_SETS_TEXTS  # noqa: E402

for _lang, _texts in _DLC_SETS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.9: achievement sets and their goals, also in their own file (all 17 languages)
from .i18n_ach_sets import TEXTS as _ACH_SETS_TEXTS  # noqa: E402

for _lang, _texts in _ACH_SETS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.8: game pictures and the QR package, also in their own file (all 17 languages)
from .i18n_pictures import TEXTS as _PICTURES_TEXTS  # noqa: E402

for _lang, _texts in _PICTURES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.7.4: pictures of the whole Steam store, also in their own file (all 17 languages)
from .i18n_store_pictures import TEXTS as _STORE_PICTURES_TEXTS  # noqa: E402

for _lang, _texts in _STORE_PICTURES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.1.4: everything Steam and GitHub said is kept for the next start, also in their own file (all 17 languages)
from .i18n_kept import TEXTS as _KEPT_TEXTS  # noqa: E402

for _lang, _texts in _KEPT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.3.3: history of the pings between phone and PC, also in their own file (all 17 languages)
from .i18n_pings import TEXTS as _PINGS_TEXTS  # noqa: E402

for _lang, _texts in _PINGS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.2.1: table "what is possible" in the Achievements tab, also in their own file (all 17 languages)
from .i18n_ach_reach import TEXTS as _ACH_REACH_TEXTS  # noqa: E402

for _lang, _texts in _ACH_REACH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.8.3: moving every folder of the program, also in their own file (all 17 languages)
from .i18n_folders import TEXTS as _FOLDERS_TEXTS  # noqa: E402

for _lang, _texts in _FOLDERS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.7.1: update window with the change log, also in their own file (all 17 languages)
from .i18n_updates import TEXTS as _UPDATES_TEXTS  # noqa: E402

for _lang, _texts in _UPDATES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.7.7: automatic updates, also in their own file (all 17 languages)
from .i18n_update_auto import TEXTS as _UPDATE_AUTO_TEXTS  # noqa: E402

for _lang, _texts in _UPDATE_AUTO_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.8.4: new free packages from Steam's list of changes, also in their own file (all 17 languages)
from .i18n_free_dlc import TEXTS as _FREE_DLC_TEXTS  # noqa: E402

for _lang, _texts in _FREE_DLC_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

from .i18n_free_live import TEXTS as _FREE_LIVE_TEXTS  # noqa: E402

for _lang, _texts in _FREE_LIVE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.7.3: a Setup that updates the running program, also in their own file (all 17 languages)
from .i18n_setup_live import TEXTS as _SETUP_LIVE_TEXTS  # noqa: E402

for _lang, _texts in _SETUP_LIVE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.5: quickest 100 %, guide search, unlocks per day, also in their own file (all 17 languages)
from .i18n_ach_extras import TEXTS as _ACH_EXTRAS_TEXTS  # noqa: E402

for _lang, _texts in _ACH_EXTRAS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.5: rank hunter, also in their own file (all 17 languages)
from .i18n_rank_hunter import TEXTS as _RANK_TEXTS  # noqa: E402

for _lang, _texts in _RANK_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.4.9: everything / paid games only in the rank hunter
from .i18n_rank_views import TEXTS as _RANK_VIEW_TEXTS  # noqa: E402
from .i18n_rank_places import TEXTS as _RANK_PLACE_TEXTS  # noqa: E402

for _lang, _texts in _RANK_PLACE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

for _lang, _texts in _RANK_VIEW_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.5: command line and server mode, also in their own file (all 17 languages)
from .i18n_server_mode import TEXTS as _SERVER_MODE_TEXTS  # noqa: E402

for _lang, _texts in _SERVER_MODE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.6: Claude assistant and advanced AI options, also in their own file (all 17 languages)
from .i18n_ai import TEXTS as _AI_TEXTS  # noqa: E402

for _lang, _texts in _AI_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.5.9: switching between Steam accounts, also in their own file (all 17 languages)
from .i18n_accounts import TEXTS as _ACCOUNT_TEXTS  # noqa: E402

for _lang, _texts in _ACCOUNT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.2: Steam events, also in their own file (all 17 languages)
from .i18n_events import TEXTS as _EVENT_TEXTS  # noqa: E402

for _lang, _texts in _EVENT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.6: the good-morning report, also in its own file (all 17 languages)
from .i18n_morning import TEXTS as _MORNING_TEXTS  # noqa: E402

for _lang, _texts in _MORNING_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)
    for _i, _day in enumerate(TEXTS[_lang]["schedule_days_short"].split(",")):
        TEXTS[_lang][f"mr_day_{_i}"] = _day.strip()

# v2.0.9: PC lighting in the colours of the window, also in its own file (all 17 languages)
from .i18n_rgb import TEXTS as _RGB_TEXTS  # noqa: E402

for _lang, _texts in _RGB_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.3: screenshots and Workshop, also in their own file (all 17 languages)
from .i18n_media import TEXTS as _MEDIA_TEXTS  # noqa: E402

for _lang, _texts in _MEDIA_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.4: playthrough times as the target
from .i18n_beat_times import TEXTS as _BEAT_TEXTS  # noqa: E402

for _lang, _texts in _BEAT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# Shown in Settings in this order, each in its own language.
LANGUAGE_NAMES = {
    "en": "English",
    "de": "Deutsch",
    "fr": "Français",
    "es": "Español",
    "it": "Italiano",
    "pt-BR": "Português (Brasil)",
    "nl": "Nederlands",
    "pl": "Polski",
    "ru": "Русский",
    "uk": "Українська",
    "tr": "Türkçe",
    "ja": "日本語",
    "zh-CN": "简体中文",
    "zh-TW": "繁體中文",
    "ko": "한국어",
    "ar": "العربية",
    "hi": "हिन्दी",
}

# Settings entry for "follow the system language" (config value "").
AUTO_LANGUAGE_LABEL = "Auto / System"

# Windows reports names such as "French_France" or "Chinese (Simplified)_China";
# POSIX reports "fr_FR". Both are matched here.
_LOCALE_PREFIXES = (
    (("zh_tw", "zh-tw", "zh_hk", "zh-hk", "zh_mo", "zh-hant", "chinese (traditional)",
      "chinese_taiwan", "chinese_hong kong", "chinese (simplified)_hong kong"), "zh-TW"),
    (("zh", "chinese"), "zh-CN"),
    (("pt", "portuguese"), "pt-BR"),
    (("de", "german"), "de"),
    (("fr", "french"), "fr"),
    (("es", "spanish"), "es"),
    (("it", "italian"), "it"),
    (("nl", "dutch"), "nl"),
    (("pl", "polish"), "pl"),
    (("ru", "russian"), "ru"),
    (("uk", "ukrainian"), "uk"),
    (("tr", "turkish"), "tr"),
    (("ja", "japanese"), "ja"),
    (("ko", "korean"), "ko"),
    (("ar", "arabic"), "ar"),
    (("hi", "hindi"), "hi"),
    (("en", "english"), "en"),
)


def language_from_locale(name: str) -> str:
    """Maps a locale name ("fr_FR", "French_France", "zh-Hant-TW" …) to a UI language; "" if none fits."""
    code = (name or "").strip().lower().replace("-", "_")
    if not code:
        return ""
    for prefixes, lang in _LOCALE_PREFIXES:
        for prefix in prefixes:
            p = prefix.replace("-", "_")
            if code.startswith(p) and (len(code) == len(p) or not code[len(p)].isalpha()):
                return lang
    return ""


def _windows_ui_locale() -> str:
    try:
        import ctypes  # noqa: PLC0415

        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()  # type: ignore[attr-defined]
        return locale.windows_locale.get(lang_id, "")
    except Exception:  # noqa: BLE001 - not Windows or no access
        return ""


def detect_language() -> str:
    """System language if the app has it, otherwise English."""
    candidates = [_windows_ui_locale()]
    try:
        candidates.append(locale.getlocale()[0] or "")
    except ValueError:
        pass
    import os  # noqa: PLC0415

    candidates += [os.environ.get(k, "") for k in ("LC_ALL", "LC_MESSAGES", "LANG")]
    for name in candidates:
        lang = language_from_locale(name)
        if lang:
            return lang
    return "en"


# Languages that write 1,5 instead of 1.5 (and 1.000 instead of 1,000).
_DECIMAL_COMMA = {"de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr"}


def decimal_comma(lang: str) -> bool:
    return lang in _DECIMAL_COMMA


# Steam's own language names for ?l= / store requests. Steam has no Hindi.
_STEAM_LANGUAGE = {
    "en": "english", "de": "german", "fr": "french", "es": "spanish", "it": "italian",
    "pt-BR": "brazilian", "nl": "dutch", "pl": "polish", "ru": "russian", "uk": "ukrainian",
    "tr": "turkish", "ja": "japanese", "zh-CN": "schinese", "zh-TW": "tchinese",
    "ko": "koreana", "ar": "arabic", "hi": "english",
}


def steam_language(lang: str) -> str:
    return _STEAM_LANGUAGE.get(lang, "english")


class Translator:
    def __init__(self, language: str = "") -> None:
        self.language = language if language in TEXTS else detect_language()

    def __call__(self, key: str, **values) -> str:
        text = TEXTS[self.language].get(key) or TEXTS["en"][key]
        return text.format(**values) if values else text

# v1.9.3: the inventory tab, also in its own file
from .i18n_inventory import TEXTS as _INVENTORY_TEXTS  # noqa: E402

for _lang, _texts in _INVENTORY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.6.1: inventory and market, also in their own file (all 17 languages)
from .i18n_market import TEXTS as _MARKET_TEXTS  # noqa: E402

for _lang, _texts in _MARKET_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.8.8: push messages to the phone, also in their own file (all 17 languages)
from .i18n_push import TEXTS as _PUSH_TEXTS  # noqa: E402

for _lang, _texts in _PUSH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.6.0: the news on Discord, Telegram, Home Assistant or an own address, also in its own file (all 17 languages)
from .i18n_outlets import TEXTS as _OUTLETS_TEXTS  # noqa: E402

for _lang, _texts in _OUTLETS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.6.4: free games at Epic, GOG and Prime Gaming, also in their own file (all 17 languages)
from .i18n_giveaways import TEXTS as _GIVEAWAY_TEXTS  # noqa: E402

for _lang, _texts in _GIVEAWAY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.1.2: playtime compared with friends, also in its own file (all 17 languages)
from .i18n_friend_hours import TEXTS as _FRIEND_HOURS_TEXTS  # noqa: E402

for _lang, _texts in _FRIEND_HOURS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.6: achievements compared with friends, also in its own file (all 17 languages)
from .i18n_friend_achievements import TEXTS as _FRIEND_ACH_TEXTS  # noqa: E402

for _lang, _texts in _FRIEND_ACH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.7: missing trading cards as one parcel, also in its own file (all 17 languages)
from .i18n_card_buy import TEXTS as _CARD_BUY_TEXTS  # noqa: E402

for _lang, _texts in _CARD_BUY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.8.1: the release calendar of the wishlist, also in its own file (all 17 languages)
from .i18n_release_calendar import TEXTS as _RELEASE_TEXTS  # noqa: E402

for _lang, _texts in _RELEASE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.0.7: a party when the total playtime reaches a goal, also in its own file (all 17 languages)
from .i18n_milestones import TEXTS as _MILESTONE_TEXTS  # noqa: E402

for _lang, _texts in _MILESTONE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.9: invisible to the friends while games idle, also in its own file (all 17 languages)
from .i18n_invisible import TEXTS as _INVISIBLE_TEXTS  # noqa: E402

for _lang, _texts in _INVISIBLE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.0: games that lose their 100 %, also in its own file (all 17 languages)
from .i18n_perfect import TEXTS as _PERFECT_TEXTS  # noqa: E402

for _lang, _texts in _PERFECT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.0: what was really paid, also in its own file (all 17 languages)
from .i18n_paid import TEXTS as _PAID_TEXTS  # noqa: E402

for _lang, _texts in _PAID_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.3: wish prices, also in its own file (all 17 languages)
from .i18n_wish import TEXTS as _WISH_TEXTS  # noqa: E402

for _lang, _texts in _WISH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.4: savegames backed up by themselves, also in its own file (all 17 languages)
from .i18n_save_guard import TEXTS as _SAVE_GUARD_TEXTS  # noqa: E402

for _lang, _texts in _SAVE_GUARD_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.5: the Steam level, also in its own file (all 17 languages)
from .i18n_steam_level import TEXTS as _STEAM_LEVEL_TEXTS  # noqa: E402

for _lang, _texts in _STEAM_LEVEL_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.7: the Steam check, also in its own file (all 17 languages)
from .i18n_steam_check import TEXTS as _STEAM_CHECK_TEXTS  # noqa: E402

for _lang, _texts in _STEAM_CHECK_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.8: screenshots copied by themselves, also in its own file (all 17 languages)
from .i18n_shot_guard import TEXTS as _SHOT_GUARD_TEXTS  # noqa: E402

for _lang, _texts in _SHOT_GUARD_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.0: room on full drives, also in its own file (all 17 languages)
from .i18n_room import TEXTS as _ROOM_TEXTS  # noqa: E402

for _lang, _texts in _ROOM_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.1: the diary of what was really played, also in its own file (all 17 languages)
from .i18n_diary import TEXTS as _DIARY_TEXTS  # noqa: E402

for _lang, _texts in _DIARY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.3: the trophy cabinet, also in its own file (all 17 languages)
from .i18n_trophies import TEXTS as _TROPHY_TEXTS  # noqa: E402

for _lang, _texts in _TROPHY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.4: the pile of shame, also in its own file (all 17 languages)
from .i18n_pile import TEXTS as _PILE_TEXTS  # noqa: E402

for _lang, _texts in _PILE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.6: Steam's downloads, also in its own file (all 17 languages)
from .i18n_downloads import TEXTS as _DOWNLOAD_TEXTS  # noqa: E402

for _lang, _texts in _DOWNLOAD_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.7: games that can no longer be bought, also in its own file (all 17 languages)
from .i18n_gone import TEXTS as _GONE_TEXTS  # noqa: E402

for _lang, _texts in _GONE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.4.9: the DLCs of the own games, also in its own file (all 17 languages)
from .i18n_addons import TEXTS as _ADDON_TEXTS  # noqa: E402

for _lang, _texts in _ADDON_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.0: Steam's launch options, also in its own file (all 17 languages)
from .i18n_launch import TEXTS as _LAUNCH_TEXTS  # noqa: E402

for _lang, _texts in _LAUNCH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.2: how many people are playing the own games, also in its own file (all 17 languages)
from .i18n_players import TEXTS as _PLAYERS_TEXTS  # noqa: E402

for _lang, _texts in _PLAYERS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.3: the files in the Steam Cloud, also in its own file (all 17 languages)
from .i18n_cloud import TEXTS as _CLOUD_TEXTS  # noqa: E402

for _lang, _texts in _CLOUD_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.9: mods from the Steam Workshop, also in its own file (all 17 languages)
from .i18n_mods import TEXTS as _MODS_TEXTS  # noqa: E402

for _lang, _texts in _MODS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.5: the own notes about the games, also in its own file (all 17 languages)
from .i18n_jotter import TEXTS as _JOTTER_TEXTS  # noqa: E402

for _lang, _texts in _JOTTER_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.6: games from other shops, also in its own file (all 17 languages)
from .i18n_shops import TEXTS as _SHOPS_TEXTS  # noqa: E402

for _lang, _texts in _SHOPS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.5.8: programs that start with the games, also in its own file (all 17 languages)
from .i18n_companions import TEXTS as _COMPANION_TEXTS  # noqa: E402

for _lang, _texts in _COMPANION_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.3.1: the card watch, also in its own file (all 17 languages)
from .i18n_card_watch import TEXTS as _CARD_WATCH_TEXTS  # noqa: E402

for _lang, _texts in _CARD_WATCH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.7.8: the browser extension, also in its own file (all 17 languages)
from .i18n_browser import TEXTS as _BROWSER_TEXTS  # noqa: E402

for _lang, _texts in _BROWSER_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.1.6: the phone remote on the road without a VPN, also in its own file (all 17 languages)
from .i18n_relay import TEXTS as _RELAY_TEXTS  # noqa: E402

for _lang, _texts in _RELAY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.9.6: one message in the phone app instead of many, also in its own file (all 17 languages)
from .i18n_note_bundle import TEXTS as _NOTE_BUNDLE_TEXTS  # noqa: E402

for _lang, _texts in _NOTE_BUNDLE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.7: the list of paired phones and their rights, also in its own file (all 17 languages)
from .i18n_phones import TEXTS as _PHONES_TEXTS  # noqa: E402

for _lang, _texts in _PHONES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.9.8: the settings of the program on the phone, also in its own file (all 17 languages)
from .i18n_remote_settings import TEXTS as _REMOTE_SETTINGS_TEXTS  # noqa: E402

for _lang, _texts in _REMOTE_SETTINGS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.8: the messenger between PC and phones, also in its own file (all 17 languages)
from .i18n_chat import TEXTS as _CHAT_TEXTS  # noqa: E402

for _lang, _texts in _CHAT_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.3: Steam sign-in through the phone, also in its own file (all 17 languages)
from .i18n_phone_login import TEXTS as _PHONE_LOGIN_TEXTS  # noqa: E402

for _lang, _texts in _PHONE_LOGIN_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.0: playthrough time and ProtonDB in the store search and the collections (needs the tables above)
from .i18n_game_facts import TEXTS as _GAME_FACTS_TEXTS  # noqa: E402

for _lang, _texts in _GAME_FACTS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.1.1: cheap game packs and the Steam cart, also in their own file (all 17 languages)
from .i18n_bundles import TEXTS as _BUNDLES_TEXTS  # noqa: E402

for _lang, _texts in _BUNDLES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.1.9: the package catalog, also in its own file (all 17 languages)
from .i18n_packages import TEXTS as _PACKAGES_TEXTS  # noqa: E402

for _lang, _texts in _PACKAGES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.3.8: price history and the catalog of the market, also in their own file (all 17 languages)
from .i18n_price_cache import TEXTS as _PRICE_CACHE_TEXTS  # noqa: E402

for _lang, _texts in _PRICE_CACHE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.4.0: the logbook of the inventory, also in its own file (all 17 languages)
from .i18n_inventory_log import TEXTS as _INVENTORY_LOG_TEXTS  # noqa: E402

for _lang, _texts in _INVENTORY_LOG_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.4.3: every cache option on one page, also in its own file (all 17 languages)
from .i18n_cache_settings import TEXTS as _CACHE_SETTINGS_TEXTS  # noqa: E402

for _lang, _texts in _CACHE_SETTINGS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.4.4: the price history of the whole market and how often things are updated (all 17 languages)
from .i18n_market_history import TEXTS as _MARKET_HISTORY_TEXTS  # noqa: E402

for _lang, _texts in _MARKET_HISTORY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.6.1: the watch list of the market with its price alarm (all 17 languages)
from .i18n_market_watch import TEXTS as _MARKET_WATCH_TEXTS  # noqa: E402

for _lang, _texts in _MARKET_WATCH_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.1: missing cards at the exchange bot, also in their own file (all 17 languages)
from .i18n_trade import TEXTS as _TRADE_TEXTS  # noqa: E402

for _lang, _texts in _TRADE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.5: savegames in the registry and of games that are not from Steam, in their own file (all 17 languages)
from .i18n_save_places import TEXTS as _SAVE_PLACES_TEXTS  # noqa: E402

for _lang, _texts in _SAVE_PLACES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.5.1: internet outage, in its own file (all 17 languages)
from .i18n_net import TEXTS as _NET_TEXTS  # noqa: E402

for _lang, _texts in _NET_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.4: tripwire for the playtime, also in its own file (all 17 languages)
from .i18n_tripwire import TEXTS as _TRIPWIRE_TEXTS  # noqa: E402

for _lang, _texts in _TRIPWIRE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.7: stop everything, also in their own file (all 17 languages)
from .i18n_stop_all import TEXTS as _STOP_ALL_TEXTS  # noqa: E402

for _lang, _texts in _STOP_ALL_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v1.9.8: the year in review, also in its own file (all 17 languages)
from .i18n_review import TEXTS as _REVIEW_TEXTS  # noqa: E402

for _lang, _texts in _REVIEW_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.0: an expired sign-in only pauses Free Packages, also in its own file (all 17 languages)
from .i18n_login_pause import TEXTS as _LOGIN_PAUSE_TEXTS  # noqa: E402

for _lang, _texts in _LOGIN_PAUSE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.1: why Steam takes no more free packages, also in its own file (all 17 languages)
from .i18n_claim_reason import TEXTS as _CLAIM_REASON_TEXTS  # noqa: E402

for _lang, _texts in _CLAIM_REASON_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.2: how much of the catalog lies in memory, also in its own file (all 17 languages)
from .i18n_memory import TEXTS as _MEMORY_TEXTS  # noqa: E402

for _lang, _texts in _MEMORY_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.4: the start in stages, also in its own file (all 17 languages)
from .i18n_start_order import TEXTS as _START_TEXTS  # noqa: E402

for _lang, _texts in _START_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.0.8: playlists and "paid games only", also in their own file (all 17 languages)
from .i18n_playlists import TEXTS as _PLAYLIST_TEXTS  # noqa: E402

for _lang, _texts in _PLAYLIST_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.1.6: the Save button of settings that build the list anew, also in its own file (all 17 languages)
from .i18n_run_save import TEXTS as _RUN_SAVE_TEXTS  # noqa: E402

for _lang, _texts in _RUN_SAVE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.1.7: the Playtime plan and its blocks, also in its own file (all 17 languages)
from .i18n_plans import TEXTS as _PLAN_TEXTS  # noqa: E402

for _lang, _texts in _PLAN_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.3.5: updates in plain sight, also in their own file (all 17 languages)
from .i18n_update_seen import TEXTS as _UPDATE_SEEN_TEXTS  # noqa: E402

for _lang, _texts in _UPDATE_SEEN_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.6.5: swapping cards with friends, also in its own file (all 17 languages)
from .i18n_swap import TEXTS as _SWAP_TEXTS  # noqa: E402

for _lang, _texts in _SWAP_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.6.6: the self-destruct mode, also in its own file (all 17 languages)
from .i18n_boom import TEXTS as _BOOM_TEXTS  # noqa: E402

for _lang, _texts in _BOOM_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.7.9: keep the PC awake and put it to sleep, also in its own file (all 17 languages)
from .i18n_power import TEXTS as _POWER_TEXTS  # noqa: E402

for _lang, _texts in _POWER_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.8.0: the dice "What do I play today?", also in its own file (all 17 languages)
from .i18n_dice import TEXTS as _DICE_TEXTS  # noqa: E402

for _lang, _texts in _DICE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.0.4: all open trading cards in one sweep, also in its own file (all 17 languages)
from .i18n_cards import TEXTS as _CARDS_TEXTS  # noqa: E402

for _lang, _texts in _CARDS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v2.9.1: the setup assistant, also in its own file (all 17 languages)
from .i18n_setup_guide import TEXTS as _SETUP_GUIDE_TEXTS  # noqa: E402

for _lang, _texts in _SETUP_GUIDE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.0.8: the catch-up calculator, also in its own file (all 17 languages)
from .i18n_chase import TEXTS as _CHASE_TEXTS  # noqa: E402

for _lang, _texts in _CHASE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.4: news and patch notes of the own games, also in its own file (all 17 languages)
from .i18n_game_news import TEXTS as _GAME_NEWS_TEXTS  # noqa: E402

for _lang, _texts in _GAME_NEWS_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.0.9: what idling costs in electricity, also in its own file (all 17 languages)
from .i18n_power_cost import TEXTS as _POWER_COST_TEXTS  # noqa: E402

for _lang, _texts in _POWER_COST_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.0.3: which list a view begins with
from .i18n_list_start import TEXTS as _LIST_START_TEXTS  # noqa: E402

for _lang, _texts in _LIST_START_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.2: games that nobody wants to see, also in its own file (all 17 languages)
from .i18n_hidden_games import TEXTS as _HIDDEN_GAMES_TEXTS  # noqa: E402

for _lang, _texts in _HIDDEN_GAMES_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)

# v3.2.5: the pace of a sale, also in its own file (all 17 languages)
from .i18n_sale_pace import TEXTS as _SALE_PACE_TEXTS  # noqa: E402

for _lang, _texts in _SALE_PACE_TEXTS.items():
    TEXTS.setdefault(_lang, {}).update(_texts)
