# Changelog

> 🌍 **Translations:** [Deutsch](docs/i18n/de/CHANGELOG.md) · [Français](docs/i18n/fr/CHANGELOG.md) · [Español](docs/i18n/es/CHANGELOG.md) · [Italiano](docs/i18n/it/CHANGELOG.md) · [Português (BR)](docs/i18n/pt-BR/CHANGELOG.md) · [Nederlands](docs/i18n/nl/CHANGELOG.md) · [Polski](docs/i18n/pl/CHANGELOG.md) · [Русский](docs/i18n/ru/CHANGELOG.md) · [Українська](docs/i18n/uk/CHANGELOG.md) · [Türkçe](docs/i18n/tr/CHANGELOG.md) · [日本語](docs/i18n/ja/CHANGELOG.md) · [简体中文](docs/i18n/zh-CN/CHANGELOG.md) · [繁體中文](docs/i18n/zh-TW/CHANGELOG.md) · [한국어](docs/i18n/ko/CHANGELOG.md) · [العربية](docs/i18n/ar/CHANGELOG.md) · [हिन्दी](docs/i18n/hi/CHANGELOG.md)

Changes that concern both programs are listed here **once**, newest first. The two program change logs below only list what changed in that program alone.

Steam Idle Automation consists of two separate programs. Each one has its own change log:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.8] – 2026-12-20

### Added – Update in seconds without an installer, running games keep going
- **Downloads in the background:** when a new version is out, the app quietly loads the small `…-Update.zip` for its edition and processor (x64 or ARM64), checks its SHA-256 checksum and then shows **⟳ Update now** (Python: top bar, Flutter: sidebar). It looks at start and every 6 hours; *Settings → Download updates in the background* turns this off.
- **One click, a few seconds:** the program files are swapped in place – Windows lets a running EXE be renamed, so the old files are set aside as `.sia-old` and removed at the next start – and the new version starts by itself. If any file cannot be replaced, every file is put back and nothing changes.
- **Games keep running:** running Playtime and Achievement workers are not stopped. For the moment of the switch they write their messages to a small file, the new version takes them over with their time and counters and carries on with the modes that were running. Should the new version not start, the workers end on their own after 5 minutes.
- **Portable copies** move into a folder `Steam Idle Automation (Python)` or `(Flutter)` next to the old EXE at their first update; the old EXE is deleted once it no longer runs and the Windows autostart follows. A copy that keeps its data right next to the program, a copy installed for all users and a copy run from source keep the old way (Setup or download page).

## [3.6.5] – 2026-12-20

### Security – Pairing stored encrypted, one-time codes, the PC is found again
- **Encrypted secrets (Windows):** the Steam Web API key, the phone pairing code and secret, the AI key and the IsThereAnyDeal key are stored in `config.json` as `dpapi1:…`, encrypted with your Windows login (DPAPI, the vault Edge and Chrome use for passwords). Plain-text values of older versions are encrypted at the first start. A copy on another PC or Windows account cannot be opened – pair once again there. Linux and macOS keep plain text.
- **One-time codes:** the phone app now sends a code that changes every 30 seconds (TOTP as in RFC 6238, HMAC-SHA256, 8 digits) instead of the pairing code. The PC accepts the code of now ±30 seconds and tells the phone its time when the clocks differ. The browser page and older app versions keep using the pairing code.
- **Own password:** *Phone remote → Password for one-time codes …* generates a new 128-character password or takes your own (16 to 128 visible characters). Paired phones then scan the QR code again. A new pairing (*New code*) gets such a 128-character password automatically.
- **The PC is found again:** when the router gives the PC a new address, the phone app asks the home network (UDP broadcast on the remote port). The PC answers only with an ID made from the pairing secret, and the app stores the new address by itself.
- The pairing already survived restarts before (it was kept in `config.json`); now it is kept encrypted and also survives a new IP address.

## [3.6.4] – 2026-12-20

### Changed – One shared change log
- Changes that concern both programs are now written **once** in `CHANGELOG.md` and at the top of the release notes (*What's new in both programs*). The Python and Flutter change logs only list changes of their own and otherwise say *No individual changes*.

## [3.6.3] – 2026-12-20

### Added – The catalog indexes everything on Steam, with a statistics window
- **Every app, every kind:** the Steam catalog now lists games, demos, DLC, mods, software, soundtracks, videos and hardware and keeps the store details of each one – kind, free or not, price, discount, package, base game, demo, achievements and trading cards (`IStoreBrowseService/GetItems`, no key needed, 200 apps per request). Details older than a day are fetched again; demos found on a game page are added to the catalog.
- **Achievements:** counts and the Steam-profile check are only asked for apps that really have achievements, so the full run gets much shorter.
- **Free Packages** reads the base game and the paid/free check from the catalog first, and adds free candidates from the catalog that you do not own yet (0 € with a package, free to play) to its list.
- **Catalog statistics …:** a new window shows how many apps of each kind Steam has, how many are free right now, free to play, given away (100 % off) or discounted, how many have achievements and trading cards, how many of them you own and how far the profile check got.
- **Achievement potential:** the Achievements tab now also shows how many achievements you could have with every free package redeemed and every achievement in it unlocked (*Potential …*: your achievements, the free packages you do not own yet, their achievements, the total, what is still open and the free packages with the most achievements). Apps you already own are counted once.
