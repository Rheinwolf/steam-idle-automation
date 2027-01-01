<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 Spuin auf oamoi. Null Aufwand." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

🗣️ **Boarisch** · [Plattdüütsch](../nds/README.md) · [Schwyzerdütsch](../gsw/README.md)

</div>

## Spuizeit sammln, ohne dass d' spuist

Des Programm sammlt Spuizeit fia deine Steam-Spui, **bis zu 32 gleichzeitig und ohne dass a oanzigs davo start**. Du druckst auf Start, hoist da an Kaffee, und dei Bibliothek arbat se vo alloa ob.

Dazua kemman Achievements, Gratis-Spui, Sammlkartn, Statistikn und a App fia's Handy. Ois steckt in am gscheidn Fensta: koa Terminal, koane Konfigurationsdateien, koa Informatikstudium.

**[⬇️ Obalodn](#obalodn)** · **[🚀 Erste Schritte](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Bittschön oamoi lesn, bevor's d' loslegst**
>
> **Wer des baut hod.** An Code schreibt komplett a KI (Claude), vo mia is koa oanzige Zeiln. Vo mia kemman de Ideen, de Funktionen, des Design und des Testn. Programmiern ko i ned, an Mordsspaß hob i trotzdem dro. Des sog i da offn, damid du seiba entscheidn konnst, ob du am Programm traust. Da ganze Quellcode liegt do, a jeda derf nan prüfn.
>
> **Warum's des gibt.** Vui ähnliche Tools bestengan vor oim aus Text, Terminal und Konfigurationsdateien. I hob a Oberflächn woin, de jeda glei vasteht, mid Fernsteuerung üba's Handy und oim Drum und Dro.
>
> **Wos Steam davo hoit.** Nix. Da [Nutzungsvertrag vo Steam](https://store.steampowered.com/subscriber_agreement/) vabiet in Abschnitt 4 automatisierte Programme und nennt vorgetäuschte Spuizeit ausdrücklich ois Beispui. Valve derf a Konto desweng eischränkn oda zuamacha, aa ohne Vorwarnung. Aa oanzelne Spui kenna eigne Regln hom. Nimm des Programm drum bloß mid **deim eignen** Konto und **niamois mid Spui, de wo an Anti-Cheat-Schutz hom**: Do ko's zu ana Sperre kemma. Des Freischoitn vo Achievements is ob Werk aus.
>
> **Haftung und Lizenz.** Du nimmst des Programm auf eigne Gfahr, a Garantie gibt's ned. Da Quellcode steht unta da [MIT-Lizenz](../../../LICENSE): Du derfst nan benutzn, ändan und weidagem, solang da Lizenztext dabeibleibt. Fia des fertige PC-Programm guit weng da Fenstabibliothek drin de GPLv3. Des Projekt hod nix mid da Valve Corporation zum doa. Steam und des Steam-Logo san Markn vo da Valve Corporation.
>
> **Huif is ausdrücklich gern gseng.** Wei i ned programmiern ko, zählt a jeda Hinweis doppelt: a Fehla, a Idee oda a schiafa Satz, denn aa de Übasetzunga schreibt de KI. Olle Weg stengan unta [Community](#community).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Obalodn

| Dei Gerät | De Datei vo da [Release-Seitn](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Dann Steam startn, des Programm aufmacha und **Test (2 Min.)** druckn. Zoagt Steam a laffats Spui, geht ois, und **▶ Start** daledigt an Rest. Dei Steam-Passwort wui des Programm nia wissn.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Installation)

# Wos's ko

<sub>De Spui, Nama und Zoin auf olle Buidl san dafundn.</sub>

## ⏱ Spuizeit

Du sogst, wos des Zui is, des Programm arbat de Listn ob: feste Stundn, de übliche Duachspuizeit oda so lang, bis se da Kaufpreis rentiert hod. Startst seiba a Spui, macht's Plotz.

<img src="../../../docs/screenshots/bar/playtime.webp" alt="Spuizeit" width="100%">

📖 [Spielzeit](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Playtime)

## 🏆 Achievements

Schau, wos am jedn Spui no foit, und schoit's frei, wennst des wuist. Tempo und Reihnfoign bestimmst du, auf Wunsch so gmiatlich wia echte Spuia statt ois in ana Sekundn.

<img src="../../../docs/screenshots/bar/achievements.webp" alt="Achievements" width="100%">

📖 [Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Achievements)

## 🎁 Gratis-Spui und Sammlkartn

Findt kostnlose Steam-Pakete und hoit's im Hintagrund, innahoib vo Steams Limit. Gratis-Spui bei Epic, GOG und Prime meidt's da, Sammlkartn hoit's auf Wunsch glei mid.

<img src="../../../docs/screenshots/bar/free-packages.webp" alt="Gratis-Spui und Sammlkartn" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Free-Packages)

## 📚 Stapl vo da Schand

Ois, wos'd kafft und nia ogfasst host, mid da Zeit, de wo'st zum Duachspuin brauchadst. Zählt wern bloß echte Stundn, as Idln is obzogn. Se seiba bscheißn waar aa bläd.

<img src="../../../docs/screenshots/bar/library.webp" alt="Stapl vo da Schand" width="100%">

## 🎲 Spuieabend

Hakl o, wer heit midspuit, und du siagst, wäiche Spui ihr olle hobts, wem wos foit und wos's kost. Kennts eich ned einign, lost des Programm.

<img src="../../../docs/screenshots/bar/friends.webp" alt="Spuieabend" width="100%">

## 📊 Statistik

Dei gsamte Spuizeit, dei Rang und da Dog, an dem'st de nächste Etappn dawischst. Vo do machst aa an Johresrückblick, as Spuidogbuach, foiende DLCs und üba a Dutzend weidane Werkzeig auf.

<img src="../../../docs/screenshots/bar/statistics.webp" alt="Statistik" width="100%">

📖 [Zusatz-Werkzeuge](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📱 Android-App

Vom Kanapee aus ois seng und steuan, dahoam und unterwegs, vaschlüsslt und ohne Konto. Mid Widget, Meidunga und Johresrückblick; aktualisian ko se si seiba.

<img src="../../../docs/screenshots/bar/android.webp" alt="Android-App" width="100%">

📖 [Handy-Fernbedienung](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Phone-Remote)

## 🍏 iPhone, iPad und Mac

**iPhone und iPad:** a eigne App in Apples Glos-Optik mid oim, wos de Android-App aa zoagt, dazua Siri und Live-Aktivität. Se steht ned im App Store. Du installiast's mid [Sideloadly](https://sideloadly.io/) und deina kostnlosn Apple-ID; Apple losst's dann jeweis 7 Dog laffa, Sideloadly daneiat's am PC. Widgets und echte Push-Meidunga bleim mid ana kostnlosn Apple-ID meistns aus.

<img src="../../../docs/screenshots/bar/iphone.webp" alt="iPhone, iPad und Mac" width="100%">

**Mac:** desseibe Programm wia unta Windows, fia Macs mid Apple Silicon. Beim erstn Start oamoi Rechtsklick und **Öffnen**, wei Apple de App ned kennt. Wäichas Spui du grod seiba spuist, varrat Steam am Mac ned, drum foin do de Funktionen, de drauf wartn.

## 🧭 Browser-Erweiterung

Zoagt direkt auf de Steam-Seitn, wia weit a Spui is, wos's wert is und ob's grod lafft. Startn und stoppn geht vo do aa.

<img src="../../../docs/screenshots/bar/browser.webp" alt="Browser-Erweiterung" width="100%">

## 🤖 KI-Assistentn

Frog Claude, ChatGPT oda andane: „Wia weit is mei Bibliothek?“ Lesn derfan's erst, wennst as eischoitst, steuan bloß mid am zwoatn Ja.

<img src="../../../docs/screenshots/bar/assistants.webp" alt="KI-Assistentn" width="100%">

📖 [KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [Kommandozeile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## 🎨 Ausschaung

Zehn Designs oda deine eignen Farbn, üba 1.800 Schriftn, 22 Sprochn und 3 Dialekte. Boarisch natürlich dabei, sunst waar's ja nix.

<img src="../../../docs/screenshots/bar/designs.webp" alt="Ausschaung" width="100%">

## 🔑 Brauch i an API-Key?

Na. Ohne Key lest des Programm dei Bibliothek direkt aus Steam. Mid am [kostnlosn Key](https://steamcommunity.com/dev/apikey) kennt's aa de Stundn vo deine andan Geräte, wenn deine Spuidetails öffentlich san.

📖 [Mit oder ohne API-Key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started#mit-oder-ohne-api-key) · [Daten und Datenschutz](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Data-and-Privacy)

# Wia ois ogfanga hod

De erste Version hod aus genau oana Zeiln Text bstandn. Des war am 13. Dezember 2026.

**0.0.6 · As erste echte Fensta** · 13. Dezember 2026

<img src="../../../docs/history/v0.0.6.webp" alt="As erste echte Fensta" width="100%">

**0.6.5 · De Handy-App** · 19. Dezember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="De Handy-App" width="100%">

**1.5.8 · As neie Fensta** · 22. Dezember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="As neie Fensta" width="100%">

**3.6.8 · Da Discord-Server dazählt mid** · 31. Dezember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Da Discord-Server dazählt mid" width="100%">

**📜 [De ganze Gschicht mid olle großn Updates und Buidln](../de/HISTORY.md)** · [Fahrplan](ROADMAP.md) · [Änderungsprotokoll](../de/CHANGELOG.md)

# Community

**[💬 Kimm auf'n Discord-Server](https://discord.gg/tMVYPW7TgJ)**: Foren fia Frogn, Fehla und Wünsch, dazua a jeds Update auf Deitsch.

| 🐞 [Fehla meidn](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Idee vorschlong](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Übasetzung vabessan](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Diskussion ofanga](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ und Fehlerhilfe](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-FAQ) | 🆘 [Hilfe und Kontakt](../de/SUPPORT.md) |

Es guit da [Verhoitnskodex](../de/CODE_OF_CONDUCT.md). Kurzfassung: Sei nett.

# Fia Entwickla

| 🛠️ [Mitmachen](../de/CONTRIBUTING.md) | 📘 [Entwickler-Handbuch](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sicherheitsrichtlinie](../de/SECURITY.md) |
| ✍️ [Code-Signatur-Richtlinie](../de/CODE_SIGNING.md) | ♿ [Barrierefreiheit](../de/ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home) |

# Lizenz

[MIT](../../../LICENSE) – da Lizenztext is bloß auf Englisch rechtsvabindlich.

Des fertige Python-Programm hod außadem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) dabei und werd drum zu de Bedingunga vo da GPLv3 weidagebn. Da Quellcode in dem Repository bleibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Des is a Übasetzung. Maßgeblich is de englische Fassung.</sub>
