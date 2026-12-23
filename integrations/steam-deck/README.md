# Steam Idle Automation for the Steam Deck

A plugin for [Decky Loader](https://decky.xyz/): shows in Game Mode what Steam Idle Automation is doing on your PC, starts and stops it and tells you when something is finished. The idling itself happens on the PC.

**Install and use:** see the [wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/Phone-Remote#steam-deck-435) (17 languages). The ZIP is attached to every [release](https://github.com/Rheinwolf/steam-idle-automation/releases/latest).

**Needs** version 3.6.5 or newer of the PC program with the phone remote switched on. The reason for a pause is shown from 4.3.5 on.

## For developers

| | |
|---|---|
| `main.py`, `py_modules/sia_deck/` | backend: encrypted connection ([remote API](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md)), pairing, settings, messages. Standard library only |
| `src/` | panel (TypeScript/React), texts in 17 languages in `texts.json` |
| `dist/` | the built panel, kept in the repository so that a release needs no npm |
| `preview/` | tries everything in a browser, without a Deck |

```sh
npm ci
npm run build                                         # after every change in src/
npm run preview && python3 preview/preview.py         # http://127.0.0.1:8900/?lang=english, code TESTTEST
python3 ../../packaging/steam_deck.py                 # the ZIP for Decky, in the project folder
cd ../.. && python3 -m unittest tests.test_steam_deck # against the real remote server
```

The preview only imitates Steam's controls. Only a real Deck shows controller focus, the on-screen keyboard, Steam's own messages, standby and the search in a real Wi-Fi.
