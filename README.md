<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner.webp">
  <source type="video/quicktime" srcset="assets/banner.mov">
  <img src="assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 **English** · [Deutsch](docs/i18n/de/README.md) · [Français](docs/i18n/fr/README.md) · [Español](docs/i18n/es/README.md) · [Italiano](docs/i18n/it/README.md) · [Português (BR)](docs/i18n/pt-BR/README.md) · [Nederlands](docs/i18n/nl/README.md) · [Polski](docs/i18n/pl/README.md) · [Русский](docs/i18n/ru/README.md) · [Українська](docs/i18n/uk/README.md) · [Türkçe](docs/i18n/tr/README.md) · [日本語](docs/i18n/ja/README.md) · [简体中文](docs/i18n/zh-CN/README.md) · [繁體中文](docs/i18n/zh-TW/README.md) · [한국어](docs/i18n/ko/README.md) · [العربية](docs/i18n/ar/README.md) · [हिन्दी](docs/i18n/hi/README.md) · [Bahasa Indonesia](docs/i18n/id/README.md) · [Tiếng Việt](docs/i18n/vi/README.md) · [ไทย](docs/i18n/th/README.md) · [বাংলা](docs/i18n/bn/README.md) · [اردو](docs/i18n/ur/README.md) · [Español (Latinoamérica)](docs/i18n/es-419/README.md) · [Português (Portugal)](docs/i18n/pt-PT/README.md) · [Bahasa Melayu](docs/i18n/ms/README.md) · [Čeština](docs/i18n/cs/README.md) · [Magyar](docs/i18n/hu/README.md) · [Română](docs/i18n/ro/README.md) · [Svenska](docs/i18n/sv/README.md) · [Ελληνικά](docs/i18n/el/README.md) · [Български](docs/i18n/bg/README.md) · [Dansk](docs/i18n/da/README.md) · [Suomi](docs/i18n/fi/README.md) · [Norsk bokmål](docs/i18n/nb/README.md) · [Hrvatski](docs/i18n/hr/README.md) · [Slovenčina](docs/i18n/sk/README.md) · [Lietuvių](docs/i18n/lt/README.md) · [Slovenščina](docs/i18n/sl/README.md) · [Latviešu](docs/i18n/lv/README.md) · [Eesti](docs/i18n/et/README.md) · [Gaeilge](docs/i18n/ga/README.md)

</div>

## Collect playtime without playing

This program collects playtime for your Steam games, **up to 32 at once and without starting a single one of them**. You click Start, fetch a coffee, and your library works through itself.

On top of that come achievements, free games, trading cards, statistics and an app for your phone. All of it lives in a proper window: no terminal, no configuration files, no computer science degree.

**[⬇️ Download](#download)** · **[🚀 Getting started](https://github.com/Rheinwolf/steam-idle-automation/wiki/Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Please read this once before you start**
>
> **Who built this.** An AI (Claude) writes all of the code, not a single line is mine. The ideas, the features, the design and the testing come from me. I cannot program, and I enjoy it enormously anyway. I say so openly, so that you can decide for yourself whether you trust the program. All of the source code is here and anyone may check it.
>
> **Why it exists.** Many similar tools are mostly text, a terminal and configuration files. I wanted an interface that everyone understands at once, with a remote control on the phone and everything that goes with it.
>
> **What Steam thinks of it.** Nothing good. Section 4 of the [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/) forbids automated programs and names faked playtime as an example. Valve may therefore restrict or close an account, even without a warning. Single games can have rules of their own, too. So use the program only with **your own** account and **never with games that have anti-cheat protection**: there it can lead to a ban. Unlocking achievements is switched off by default.
>
> **Liability and license.** You use the program at your own risk, there is no warranty. The source code is under the [MIT license](LICENSE): you may use, change and share it as long as the license text stays with it. The finished PC program is under the GPLv3 because of the window library inside. This project is not affiliated with Valve Corporation. Steam and the Steam logo are trademarks of Valve Corporation.
>
> **Help is very welcome.** Because I cannot program, every hint counts twice: a bug, an idea or a clumsy sentence, for the AI writes the translations as well. All the ways are under [Community](#community).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Download

| Your device | This file from the [release page](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Then start Steam, open the program and click **Test (2 min)**. If Steam shows a running game, everything works, and **▶ Start** does the rest. The program never asks for your Steam password.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/Installation)

# What it can do

<sub>The games, names and numbers in all pictures are made up.</sub>

## ⏱ Playtime

You set the target, the program works through the list: fixed hours, the usual time to finish a game, or until it was worth its price. If you start a game yourself, it makes room.

<img src="docs/screenshots/en/playtime.webp" alt="Playtime" width="100%">

📖 [Playtime](https://github.com/Rheinwolf/steam-idle-automation/wiki/Playtime)

## 🏆 Achievements

See what each game still lacks, and unlock it if you want to. You decide on pace and order, if you like as leisurely as real players instead of everything within one second.

<img src="docs/screenshots/en/achievements.webp" alt="Achievements" width="100%">

📖 [Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/Achievements)

## 🎁 Free games and trading cards

Finds free Steam packages and claims them in the background, within Steam's limit. It tells you about free games at Epic, GOG and Prime, and collects trading cards along the way if you like.

<img src="docs/screenshots/en/free-packages.webp" alt="Free games and trading cards" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/Free-Packages)

## 📚 Pile of shame

Everything you bought and never touched, with the time you would need to finish it. Only real hours count, idling is taken off. Cheating yourself would be silly anyway.

<img src="docs/screenshots/en/library.webp" alt="Pile of shame" width="100%">

## 🎲 Game night

Tick who is playing tonight and you see which games you all own, who lacks what and what it costs. If you cannot agree, the program draws lots.

<img src="docs/screenshots/en/friends.webp" alt="Game night" width="100%">

## 📊 Statistics

Your total playtime, your rank and the day on which you reach the next milestone. From here you also open the year in review, the play diary, missing DLCs and over a dozen more tools.

<img src="docs/screenshots/en/statistics.webp" alt="Statistics" width="100%">

📖 [Extra tools](https://github.com/Rheinwolf/steam-idle-automation/wiki/Extra-Tools)

## 📱 Android app

See and control everything from the sofa, at home and on the road, encrypted and without an account. With a widget, notifications and the year in review; it can update itself.

<img src="docs/screenshots/en/android.webp" alt="Android app" width="100%">

📖 [Phone remote](https://github.com/Rheinwolf/steam-idle-automation/wiki/Phone-Remote)

## 🍏 iPhone, iPad and Mac

**iPhone and iPad:** an app of its own in Apple's glass look with everything the Android app shows, plus Siri and Live Activities. It is not in the App Store. You install it with [Sideloadly](https://sideloadly.io/) and your free Apple ID; Apple then lets it run for 7 days at a time, and Sideloadly renews it from the PC. Widgets and real push notifications mostly stay off with a free Apple ID.

<img src="docs/screenshots/en/iphone.webp" alt="iPhone, iPad and Mac" width="100%">

**Mac:** the same program as on Windows, for Macs with Apple Silicon. For the first start, right-click it once and choose **Open**, because Apple does not know the app. On a Mac Steam does not reveal which game you are playing yourself, so the features that wait for it are missing there.

## 🧭 Browser extension

Shows right on Steam's pages how far a game is, what it is worth and whether it is running. You can start and stop from there, too.

<img src="docs/screenshots/en/browser.webp" alt="Browser extension" width="100%">

## 🤖 AI assistants

Ask Claude, ChatGPT or others: “How far is my library?” They may read only once you switch it on, and control only after a second yes.

<img src="docs/screenshots/en/assistants.webp" alt="AI assistants" width="100%">

📖 [AI assistants (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/AI-Assistants) · [Command line & server mode](https://github.com/Rheinwolf/steam-idle-automation/wiki/Command-Line-and-Server)

## 🎨 Looks

Ten designs or your own colors, over 1,800 fonts, 41 languages and 3 dialects. Low German included, because we could.

<img src="docs/screenshots/en/designs.webp" alt="Looks" width="100%">

## 🔑 Do I need an API key?

No. Without a key the program reads your library straight from Steam. With the [free key](https://steamcommunity.com/dev/apikey) it also knows the hours from your other devices, if your game details are public.

📖 [With or without API key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/Getting-Started#with-or-without-api-key) · [Data and privacy](https://github.com/Rheinwolf/steam-idle-automation/wiki/Data-and-Privacy)

# How it all began

The first version was exactly one line of text. That was on December 13, 2026.

**0.0.6 · The first real window** · December 13, 2026

<img src="docs/history/v0.0.6.webp" alt="The first real window" width="100%">

**0.6.5 · The phone app** · December 19, 2026

<img src="docs/history/v0.6.5.webp" alt="The phone app" width="100%">

**1.5.8 · The new window** · December 22, 2026

<img src="docs/history/v1.5.8.webp" alt="The new window" width="100%">

**3.6.8 · The Discord server joins in** · December 31, 2026

<img src="docs/history/v3.6.8.webp" alt="The Discord server joins in" width="100%">

**📜 [The whole story with all big updates and pictures](docs/HISTORY.md)** · [Roadmap](docs/ROADMAP.md) · [Changelog](CHANGELOG.md)

# Community

**[💬 Join the Discord server](https://discord.gg/tMVYPW7TgJ)**: forums for questions, bugs and wishes, plus every update in your language.

| 🐞 [Report a bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Suggest an idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Fix a translation](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Start a discussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ and troubleshooting](https://github.com/Rheinwolf/steam-idle-automation/wiki/FAQ) | 🆘 [Help and contact](SUPPORT.md) |

The [code of conduct](.github/CODE_OF_CONDUCT.md) applies. Short version: be nice.

# For developers

| 🛠️ [Contributing](.github/CONTRIBUTING.md) | 📘 [Developer guide](https://github.com/Rheinwolf/steam-idle-automation/wiki/Developer-Guide) | 🔌 [Remote API](docs/REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](docs/BROWSER_API.md) | 🤖 [MCP](docs/MCP.md) | 🔒 [Security Policy](.github/SECURITY.md) |
| ✍️ [Code signing policy](docs/CODE_SIGNING.md) | ♿ [Accessibility](docs/ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/Home) |

# License

[MIT](LICENSE) – translations of this page are provided for convenience; the English version is authoritative.

The packaged Python program also contains PySide6 (LGPLv3) and PySide6-Fluent-Widgets (GPLv3) and is therefore passed on under the terms of the GPLv3. The source code in this repository stays MIT. QR: [qrcodegen](packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
