# Changelog – SIA: Remote Control (phone app, Android + iPhone)

> 🌍 **Translations:** [Deutsch](i18n/de/CHANGELOG-Mobile.md) · [Français](i18n/fr/CHANGELOG-Mobile.md) · [Español](i18n/es/CHANGELOG-Mobile.md) · [Italiano](i18n/it/CHANGELOG-Mobile.md) · [Português (BR)](i18n/pt-BR/CHANGELOG-Mobile.md) · [Nederlands](i18n/nl/CHANGELOG-Mobile.md) · [Polski](i18n/pl/CHANGELOG-Mobile.md) · [Русский](i18n/ru/CHANGELOG-Mobile.md) · [Українська](i18n/uk/CHANGELOG-Mobile.md) · [Türkçe](i18n/tr/CHANGELOG-Mobile.md) · [日本語](i18n/ja/CHANGELOG-Mobile.md) · [简体中文](i18n/zh-CN/CHANGELOG-Mobile.md) · [繁體中文](i18n/zh-TW/CHANGELOG-Mobile.md) · [한국어](i18n/ko/CHANGELOG-Mobile.md) · [العربية](i18n/ar/CHANGELOG-Mobile.md) · [हिन्दी](i18n/hi/CHANGELOG-Mobile.md) · [Bahasa Indonesia](i18n/id/CHANGELOG-Mobile.md) · [Tiếng Việt](i18n/vi/CHANGELOG-Mobile.md) · [ไทย](i18n/th/CHANGELOG-Mobile.md) · [বাংলা](i18n/bn/CHANGELOG-Mobile.md) · [اردو](i18n/ur/CHANGELOG-Mobile.md) · [Español (Latinoamérica)](i18n/es-419/CHANGELOG-Mobile.md) · [Português (Portugal)](i18n/pt-PT/CHANGELOG-Mobile.md) · [Bahasa Melayu](i18n/ms/CHANGELOG-Mobile.md) · [Čeština](i18n/cs/CHANGELOG-Mobile.md) · [Magyar](i18n/hu/CHANGELOG-Mobile.md) · [Română](i18n/ro/CHANGELOG-Mobile.md) · [Svenska](i18n/sv/CHANGELOG-Mobile.md) · [Ελληνικά](i18n/el/CHANGELOG-Mobile.md) · [Български](i18n/bg/CHANGELOG-Mobile.md) · [Dansk](i18n/da/CHANGELOG-Mobile.md) · [Suomi](i18n/fi/CHANGELOG-Mobile.md) · [Norsk bokmål](i18n/nb/CHANGELOG-Mobile.md) · [Hrvatski](i18n/hr/CHANGELOG-Mobile.md) · [Slovenčina](i18n/sk/CHANGELOG-Mobile.md) · [Lietuvių](i18n/lt/CHANGELOG-Mobile.md) · [Slovenščina](i18n/sl/CHANGELOG-Mobile.md) · [Latviešu](i18n/lv/CHANGELOG-Mobile.md) · [Eesti](i18n/et/CHANGELOG-Mobile.md) · [Gaeilge](i18n/ga/CHANGELOG-Mobile.md)

The phone app shares the version number of the PC programs and is rebuilt for every release. A version that is missing here contains no changes to the app.

## [4.1.4] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.3] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.2] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.1] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.0] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.9] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.8] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.7] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.6] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.5] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.4] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.3] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +10 (`mobile/android-native/app/src/test`)

## [4.0.2] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (Android), +2 (iPhone)

## [4.0.1] – 2027-01-02

### Added – Buy missing cards: finish the sets you have started, and see what it does for your Steam level
- **What it brings:** the page says how many badges, and about how much money, the next Steam level takes, and how many XP all open sets give together. Complete sets and cards that still drop for free are counted separately.
- **Finish what you have started:** the list now shows only what the next badge of each set still lacks, so 22 cards per set become a handful. The count up to the chosen badge level is one tap away.
- **Sort it your way:** fewest missing cards, cheapest, most played or by name, now on the phone as well.
- **Tests:** +2 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [4.0.0] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.9] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.9.8] – 2027-01-02

### Fixed – Buy missing cards: the PC reads the prices of every set
- **You can see how far it is:** PC and phone show, for example, “120 of 507” and say why a price is still missing.
- **All of them, not just the first ten:** the PC now reads the prices of all matching sets bit by bit, whether or not the phone is open. It asks slowly enough for Steam, so a long list takes some hours, and after a restart it carries on where it stopped.
- **An old price stays visible, with its date:** it used to vanish after six hours and came back as “price unknown”. The basket is still never filled by old prices; the PC asks Steam again first.
- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.9.7] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.6] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.5] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.4] – 2027-01-01

No individual changes. This version only changes the desktop app.

## [3.9.3] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.2] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.1] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.0] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.9] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.8] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.7] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.6] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.5] – 2027-01-01

No individual changes. This version only changes the desktop app.

## [3.8.4] – 2027-01-01

No individual changes. This version only changes the desktop app.

## [3.8.3] – 2027-01-01

No individual changes. This version only changes the desktop app.

## [3.8.2] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.1] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.0] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.9] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.8] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.7] – 2026-12-31

No individual changes. This version only changes the desktop app.

## [3.7.6] – 2026-12-31

No individual changes. This version only changes the desktop app.

## [3.7.5] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.4] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.3] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`)

## [3.7.2] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.7.1] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +6 (`mobile/android-native/app/src/test`), +4 (`mobile/ios-native/SIARemoteTests`)

## [3.6.8] – 2026-12-31

### Fixed – Only the desktop app's Setup
- **The app is unchanged:** this version corrects the Setup for Windows and Linux, there is nothing to do on the phone (Android and iPhone).

## [3.6.7] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.6.6] – 2026-12-30

### Added – Roll the dice for the PC font from your phone
- **The font dice of the PC:** the settings of the PC on your phone now include “Change the font at random”, with interval and selection. The apps themselves keep the font of the phone (Android and iPhone).

## [3.6.5] – 2026-12-30

### Added – Fonts and languages follow the PC
- **The same choice as on the PC:** the settings on the phone list the languages and fonts that are in the folders of the PC. The app itself is unchanged (Android and iPhone).

## [3.6.4] – 2026-12-30

No individual changes. This version only changes the desktop app.

## [3.6.3] – 2026-12-30

### Added – Five more languages to read and to speak
- **Voice commands too:** the apps also understand Indonesian, Vietnamese, Thai, Bengali and Urdu, as long as the speech recognition of your phone knows the language (Android and iPhone).

## [3.6.2] – 2026-12-30

### Fixed – The lists from the PC are right
- **Programs and mods:** the phone shows what the PC knows, so the corrections for “Programs for your games” and “Workshop mods” arrive there too. The app itself is unchanged (Android and iPhone).

## [3.6.1] – 2026-12-30

### Added – Choose the font of the PC window on the phone
- **From the sofa:** in the settings of the PC, under “Look”, you pick one of the 60 included fonts for text, headings, lists and code. The window on the PC changes at once. The apps themselves keep the font of the phone.

## [3.5.9] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.8] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.7] – 2026-12-30

### Fixed – Long notes arrive on the phone
- **Notes in every script:** many long notes in Cyrillic, Japanese or with lots of emojis were too large for the way over Cloudflare, and the page stayed empty. The desktop app now sends them in smaller pieces. In the demo, the state of a finished game now matches its note (Android and iPhone).

## [3.5.6] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.5] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.4] – 2026-12-30

### Fixed – Steam Cloud and player numbers more reliable
- **Nothing to do on the phone:** the errors were on the PC. With the new desktop app, “Savegames in the Steam Cloud” and “Player numbers” show complete lists on the phone, too (Android and iPhone).

## [3.5.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.2] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.1] – 2026-12-30

### Fixed – Better hidden passwords in “Launch options”
- **Nothing to do on the phone:** the errors were on the PC. With the new desktop app, “Launch options” hides more kinds of passwords on the phone, and “DLCs of your games” is complete, even with a server without a window (Android and iPhone).

## [3.5.0] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.9] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.8] – 2026-12-30

### Fixed – Fixes for “Steam downloads” and “No longer for sale” from the PC
- **Nothing to do on the phone:** the errors were on the PC. With the new desktop app, “Steam downloads” and “No longer for sale” show the corrected lists on the phone, too, and idling no longer stays paused (Android and iPhone).

## [3.4.7] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.6] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.5] – 2026-12-30

### Fixed – “Pile of shame” shows the same numbers as the PC
- **Same percentages:** phone and PC sometimes differed by one percent, and a phone could show 100 % although something was left. Reading the list again while the PC is already at it is no longer an error. “Trophy cabinet” fills on the phone, too, without the achievements mode (Android and iPhone).

## [3.4.4] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.2] – 2026-12-30

### Fixed – The pages say what is missing
- **“Play diary” and “Make room”:** if the hours of the library are not there yet, or somebody stopped the reading, the page says so instead of waiting for ever. A PC that does not answer is only asked every 30 seconds after a while (Android and iPhone).

## [3.4.1] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.0] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.9] – 2026-12-30

### Fixed – The settings of the PC come by themselves
- **All PC settings:** if the connection was gone when you opened the page, it said “trying again” but never did. Now it really does, until the settings are there (Android and iPhone).

## [3.3.8] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.7] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.6] – 2026-12-30

### Fixed – The demo shows its titles
- **iPhone demo:** the sign “Demo · made-up data” has a line of its own and no longer covers the title of a page.
- **Savegames:** in the list, a number no longer stands alone in the next line (Android and iPhone).

## [3.3.5] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.4] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.2] – 2026-12-29

### Fixed – The basket for missing cards behaves
- **Ticks:** once Steam's page is open, its sets lose their tick, and so do sets that are complete by now. Before, a second tap could put the same cards into the basket again.
- **No endless waiting:** if the PC cannot be reached while it asks for prices, the app says so after a few tries.
- **iPhone:** a page that did not open no longer counts as opened.

- **Tests:** `mobile/android-native/…/BuyTest.kt`, `mobile/android-native/…/CoreTest.kt`, `mobile/ios-native/…/CoreTests.swift`

## [3.3.1] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** `mobile/android-native/app/src/test`, `mobile/ios-native/SIARemoteTests`

## [3.3.0] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.9] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.8] – 2026-12-29

### Fixed – Long lists no longer jump back
- **News on Android and iPhone:** if you scrolled far down while the PC was asking Steam, the list jumped back or stopped loading. Now it stays where you are.
- **Hiding a game from the phone:** if hidden games are to be left alone, its trading cards now stop at once, too.
- **Breaks of more than an hour** in a sale are shown as 2:00:00 instead of 120:00.

- **Tests:** `mobile/android-native/…/DemoTest.kt`, `mobile/ios-native/…/CoreTests.swift`

## [3.2.7] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.6] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.5] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.2.4] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.3] – 2026-12-29

No individual changes. This version only changes the desktop app.

## [3.2.2] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.1] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.2.0] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.1.9] – 2026-12-29

### Fixed – One tap no longer stops the wrong thing
- **“Ask before stopping” also holds for single games:** in the list and on the page of a game the question was missing.
- **Start stays start:** if the phone still showed an old state, a tap on Start could stop a game that was already running. Now the button only does what it says, also on the remote page in the browser.
- **iPhone:** if the microphone for the voice commands cannot start, the music of other apps comes back at once.

- **Tests:** +1 (`mobile/android-native/…/RowsTest.kt`), +1 (`tests/test_phone_parity.py`)

## [3.1.8] – 2026-12-28

No individual changes. This version only changes the desktop app.

## [3.1.7] – 2026-12-28

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.1.6] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`)

## [3.1.5] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.1.4] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`tests/test_phone_parity.py`)

## [3.1.3] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +8 (`mobile/ios-native/SIARemoteTests`)

## [3.1.2] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.1.1] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +6 (`mobile/android-native/…/VoiceTest.kt`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.1.0] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +15 (`mobile/android-native/app/src/test`)

## [3.0.9] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`CoreTest.kt`)

## [3.0.8] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native`, `mobile/ios-native`)

## [3.0.7] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.0.6] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.0.5] – 2026-12-27

No individual changes. This version only changes the desktop app.

## [3.0.4] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.0.3] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.0.2] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.0.1] – 2026-12-27

No individual changes. This version only changes the desktop app.

## [3.0.0] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.9] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.8] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.7] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/ChatTests.swift`)

## [2.9.6] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.5] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`mobile/android-native/app/src/test`), +4 (`mobile/ios-native/SIARemoteTests/ChatTests.swift`)

## [2.9.4] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.9.3] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.9.2] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.1] – 2026-12-26

No individual changes. This version only changes the desktop app.

## [2.9.0] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +9 (`mobile/android-native/app/src/test`)

## [2.8.9] – 2026-12-26

No individual changes. This version only changes the desktop app.

## [2.8.8] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.7] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.8.6] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.5] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.4] – 2026-12-26

No individual changes. This version only changes the desktop app.

## [2.8.3] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.2] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.8.1] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.8.0] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.7.9] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.7.8] – 2026-12-26

No individual changes. This version only changes the desktop app.

## [2.7.7] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.6] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`CoreTest.kt`, `CoreTests.swift`)

## [2.7.5] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +10 (`mobile/android-native/app/src/test`), +2 (`mobile/android-native/tour`)

## [2.7.4] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.3] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.2] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.6] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.4] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.6.3] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.0] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.5.8] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +15 (`mobile/android-native/app/src/test`), +13 (`mobile/ios-native/SIARemoteTests`)

## [2.5.7] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`mobile/android-native/app/src/test`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.4] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.5.2] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +7 (`mobile/android-native/app/src/test`), +1 (`mobile/android-native/tour`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.1] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.0] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +28 (`mobile/android-native/app/src/test`), +1 (`mobile/android-native/tour`)

## [2.4.9] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.4.8] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`mobile/test/log_terminal_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.4.1] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`mobile/test/remote_app_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.7] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +7 (`mobile/test/live_test.dart`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.5] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.3.3] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`mobile/test/ping_history_test.dart`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.2] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +7 (`mobile/test/shared_test.dart`)

## [2.2.7] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.2.6] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`mobile/test/ping_changelog_test.dart`), +6 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.2.4] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/test/overview_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.0.7] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.0.6] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.0.5] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`mobile/test/detail_page_test.dart`), +4 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.8.8] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +6 (`mobile/test/push_section_test.dart`, `mobile/test/live_pc_test.dart`, `mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.4.2] – 2026-12-21

### Added – Native iPhone app with Liquid Glass
- **Same functions, rebuilt natively:** overview, lists with search and filters, log, start/stop, games at the same time, pairing by QR code or typing, certificate pinning, one-time codes, background notifications and the offline alarm – the same remote API as before.
- **Liquid Glass (iOS 26):** cards, filter chips, buttons and messages are real glass that reacts to touch and melts together, over an animated aurora (or a running game's cover, a still gradient, plain). iOS 17–18: frosted glass.
- **26 new settings** in *Settings → Design* (look, regular/clear glass, status tint, accent colour, background, dark/light, vibration) and *Advanced* (corner radius, spacing, morphing, tab bar, status bar, covers, ring or bar, refresh interval, log lines and size, ask before stopping, reset), plus which events become a notification. Recommended values are marked, nothing is forced.
- **App icon** for light, dark, tinted and the iOS 26 clear/tinted glass looks.
- **Tests:** +12 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.2.2] – 2026-12-20

### Added – Start screen, hidden PCs, one-time codes
- **App settings** (gear icon): choose the start screen – automatic (the PC directly when only one is shown), always the overview, the PC used last, or one fixed PC – and hide PCs from the overview (they stay paired and keep notifying).
- **One-time codes** and **finding a PC at a new address** – see the [shared change log](../CHANGELOG.md). On the iPhone, finding a moved PC needs Apple's multicast permission, which sideloaded apps do not get; type the new address there.
- **Tests:** +3 (`app_prefs_test.dart`), +2 with the fake PC (`live_pc_test.dart`), 30 in total.

## [0.9.1] – 2026-12-19

### Added – Alarm when the PC goes offline
- **Offline alarm:** with notifications on, the app now also warns you when a PC that answered before stays unreachable for 15 to 240 minutes (power cut, crash, update restart), once per outage, and tells you when it is reachable again. Setting per PC on the *Remote* page (on, 30 minutes). Android checks about every 15 minutes, iOS when the system lets the app run.
- **Tests:** 4 new tests (`offline_alarm_test.dart`), 25 in total.

## [0.8.4] – 2026-12-19

### Security – iPhone network protection
- **iPhone:** the app no longer switches off Apple's network protection (App Transport Security) for every address. Only the home network stays allowed, which is all the app needs; the PC connection itself is still checked by its fingerprint.

## [0.7.7] – 2026-12-19

### Security – Encrypted connection
- **Checks the PC's fingerprint:** with a PC on 0.7.7 or newer the app talks HTTPS and accepts only the certificate from the QR code. Older PCs keep working without encryption.
- **New PC certificates without scanning:** when the PC makes a new certificate, the app checks a proof from the PC and takes it over by itself, also in the background. If the proof is wrong it stops and asks you to scan again.
- **Pairing by typing:** the app shows the PC's fingerprint to compare with the PC screen. The PC overview shows 🔒 when the connection is encrypted.
- **Tests:** 3 new tests (2 against a real encrypted Python server), 21 in total.

## [0.6.5] – 2026-12-19

### Added – The phone app for Android and iPhone
- **One app for both phones:** written in Flutter (`mobile/`), so Android and iPhone always have the same features and the same version. It reuses code of the Flutter desktop program (pairing-code rules, API version, search rules).
- **Pairing:** scan the QR code of *Settings → Phone remote* or type the link / address and code. Several PCs are fine; address, port and code are kept in the phone's safe (Android Keystore / iPhone Keychain).
- **Everything the web remote can do:** overview with progress and time left, start/stop for Playtime, Achievements (with a confirmation) and Free Packages, reload the library, the lists with filters and search (the same rules as the PC tables: `>20`, `!demo`, `a | b`, `5..10`), start/stop single games with a tap, games at the same time, the log. Buttons only appear for what the PC offers.
- **Notifications:** checks each PC about every 15 minutes in the background and reports finished or stopped runs, games that reached their target and new free packages.
- **17 languages**, the dark Steam look of the PC programs.
- **Downloads in every release:** `…-Android.apk` (signed with the project key, updates install over the old version) and `…-iOS-unsigned.ipa` (install with Sideloadly and your own Apple ID).
- **Tests:** 18 tests, 3 of them against the real Python remote server (`mobile/tool/fake_pc.py`); they found and fixed a missing `Content-Length` on commands.
