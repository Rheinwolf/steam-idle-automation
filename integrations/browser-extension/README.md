# Browser extension

Shows on Steam's pages what Steam Idle Automation on the same PC knows about a game (hours, target, achievements, running or not, on the free list or not) and starts or stops it. On store pages it also shows the price and the lowest price ever; the program asks Steam and IsThereAnyDeal for them, not the extension. On the market, in the inventory and on badge pages it shows market values: what things bring after fees and what missing cards cost. It never buys, sells or confirms anything. Chrome, Edge, Brave, Opera, Vivaldi and Firefox, 22 languages.

## Install

1. In the program: **Settings → Browser extension**, switch it on, then **Set up the extension**. The window shows the folder, the address to open and the connection code.
2. Without that window: unpack `SteamIdleAutomation-vX.Y.Z-Browser-Extension.zip` from the release page. The folder `chrome` is for Chrome and its relatives (`chrome://extensions`, developer mode, *Load unpacked*), the folder `firefox` for Firefox (`about:debugging#/runtime/this-firefox`, *Load Temporary Add-on…*, choose `manifest.json`).
3. Click the icon in the browser, paste the connection code, **Connect**.

It is not in any browser store yet. Firefox therefore forgets it when it closes; keeping it there needs Mozilla's signature.

## What it may do

| Permission | Why |
| --- | --- |
| `http://127.0.0.1/*` | to ask the program on this PC. The extension's own security rules (CSP) forbid every other address |
| `store.steampowered.com`, `steamcommunity.com` | to show the box and the signs. It reads only which game or market item a page or picture is about |
| `storage` | connection code and settings, in this browser only |
| `alarms` | the number on the icon, once a minute |

It cannot read cookies, passwords or the Steam sign-in and never asks for them. Scripts on Steam's pages never get the key; only `background.js` has it. Achievements cannot be unlocked from here.

## How it is built

* No build step, no libraries: what is in this folder is what runs.
* `background.js` is the only part that talks to the program, see [docs/BROWSER_API.md](../../docs/BROWSER_API.md).
* `content/` runs on Steam's pages, `popup/` is the window behind the icon, `options/` the settings, `lib/core.js` holds what can be tested without a browser.
* `_locales/` is written by `python packaging/browser_l10n.py`. Change the texts there.
* `manifest.json` is the one for both browsers. `src/steam_idle/browser_link.py` makes the Chrome and the Firefox version of it and fills in the version number; so loading this folder directly shows 0.0.0.
* `python packaging/browser_extension.py` packs the ZIP. `tests/test_browser_extension.py` and `tests/test_browser_link.py` check all of it.
