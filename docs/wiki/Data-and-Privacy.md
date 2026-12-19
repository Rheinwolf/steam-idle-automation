# Data and privacy

## Where is my data?

By default in **`Documents/Steam Idle Automation`** – shared by both programs and all versions. *Settings → Data folder* can switch to: next to the program (portable), the system's app-data folder, or any folder you choose. Existing files are copied over, nothing is deleted.

## Files

| File | Content |
|---|---|
| `config.json` | all settings |
| `done.json` / `achievements_done.json` | finished games (so you can stop and continue) |
| `claimed_free.json` | claimed and skipped free packages, activation counter |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches of Steam store data; `free_cache.json` and `appdetails_cache.json` are saved readable, one entry per line (3.3.8) |
| `eta_stats.json` | what the time estimate has learned |
| `first_seen.json` | when a game first appeared (refund protection) |
| `own_prices.json` | your own prices (price-per-hour target) |
| `free_watch.json`, `wishlist_alerts.json` | watcher and deal alarm memory |
| `keys_redeemed.json` | redeemed keys, **masked** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | phone remote certificate |
| `steam_idle.log` (+ parts) | log file |
| `savegames/`, `collections_backup/` | backups |
| `location.json` (per user) | which data folder is active |

## What goes where

- The program talks **only** to Steam (store, community, Web API) and – if you use it – IsThereAnyDeal and GitHub (update check).
- No telemetry, no account with us, no cloud.
- Phone remote: phone ↔ PC directly, encrypted.

## Secrets

- **Steam password:** never needed, never stored.
- **Store cookies:** on Windows in the Credential Manager; elsewhere in `config.json` only if *Remember me* is on.
- **API key:** in `config.json`. The log hides keys, cookies and codes automatically.
- Don't share `config.json` or screenshots of the settings.

## Delete everything

Uninstall the program, then delete `Documents/Steam Idle Automation`. On Windows remove the entry `SteamIdleAutomation/FreePackagesCookies` in the Credential Manager.
