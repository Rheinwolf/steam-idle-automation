<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 Spelen op eenmal. Null Möh." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

🗣️ [Boarisch](../bar/README.md) · **Plattdüütsch** · [Schwyzerdütsch](../gsw/README.md)

</div>

## Speeltied sammeln, ahn to spelen

Dit Programm sammelt Speeltied för dien Steam-Spelen, **bet to 32 op eenmal un ahn een enkelt dorvun to starten**. Du klickst op Start, haalst di en Kaffe, un dien Bibliothek arbeidt sik vun alleen af.

Dorto kaamt Achievements, Gratis-Spelen, Sammelkoorten, Statistiken un en App för't Handy. Allens sitt in en richtig Finster: keen Terminal, keen Konfiguratschoonsdateien, keen Informatikstudium.

**[⬇️ Dalladen](#dalladen)** · **[🚀 Erste Schritte](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Bitte eenmal lesen, ehrdat du loslegst**
>
> **Wokeen dat hier boot hett.** Den Kood schrifft kumplett en KI (Claude), vun mi is keen enkelte Reeg. Vun mi kaamt de Ideen, de Funkschonen, dat Design un dat Testen. Programmeren kann ik nich, bannig Spaß maakt mi dat liekers. Dat segg ik di apen, dormit du sülvst bestimmen kannst, of du dat Programm truust. De hele Bornkood liggt hier, jeedeen dröff em pröven.
>
> **Worüm dat dit gifft.** Vele Warktüüch vun disse Oort sünd vör allen Text, Terminal un Konfiguratschoonsdateien. Ik wull en Böversiet, de jeedeen foorts versteiht, mit Feernstüern per Handy un allens, wat dorto höört.
>
> **Wat Steam dorvun höllt.** Nix. De [Nüttverdrag vun Steam](https://store.steampowered.com/subscriber_agreement/) verbeedt in Afsnitt 4 automatiseerte Programmen un nöömt vörmaakte Speeltied utdrücklich as Bispeel. Valve dröff en Konto dorüm inschränken oder dichtmaken, ok ahn Vörwohrschuen. Ok enkelte Spelen köönt egen Regeln hebben. Bruuk dat Programm dorüm blots mit **dien egen** Konto un **nienich mit Spelen, de en Anti-Cheat-Schuul hebbt**: Dor kann dat to en Sparr kamen. Dat Freeschalten vun Achievements is af Wark ut.
>
> **Haften un Lizenz.** Du bruukst dat Programm op egen Gefohr, en Garantie gifft dat nich. De Bornkood steiht ünner de [MIT-Lizenz](../../../LICENSE): Du dröffst em bruken, ännern un wiedergeven, solang de Lizenztext dorbi blifft. För dat fardige PC-Programm gellt wegen de Finsterbibliothek dorin de GPLv3. Dit Projekt hett nix mit de Valve Corporation to doon. Steam un dat Steam-Logo sünd Marken vun de Valve Corporation.
>
> **Hölp is bannig willkamen.** Wiel ik nich programmeren kann, tellt jeede Hinwies dubbelt: en Fehler, en Idee oder en scheven Satz, denn ok de Översetten schrifft de KI. All Weeg staht ünner [Community](#community).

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

## Dalladen

| Dien Reedschop | Disse Datei vun de [Release-Siet](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Denn Steam starten, dat Programm opmaken un **Test (2 Min.)** klicken. Wiest Steam en lopen Speel, löppt allens, un **▶ Start** maakt den Rest. Dien Steam-Passwoort will dat Programm nienich weten.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Installation)

# Wat dat kann

<sub>De Spelen, Naams un Tallen op all Biller sünd utdacht.</sub>

## ⏱ Speeltied

Du bestimmst dat Teel, dat Programm arbeidt de List af: faste Stünnen, de begäng Dörspeeltied oder so lang, bet sik de Kooppries lohnt hett. Startst du sülvst en Speel, maakt dat Platz.

<img src="../../../docs/screenshots/nds/playtime.webp" alt="Speeltied" width="100%">

📖 [Spielzeit](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Playtime)

## 🏆 Achievements

Kiek, wat jeedeen Speel noch fehlt, un schalt dat free, wenn du dat wullt. Tempo un Reegfolg bestimmst du, op Wunsch so sinnig as echte Spelers un nich allens in een Sekunn.

<img src="../../../docs/screenshots/nds/achievements.webp" alt="Achievements" width="100%">

📖 [Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Achievements)

## 🎁 Gratis-Spelen un Sammelkoorten

Finnt Steam-Paketen, de nix kost, un haalt se in'n Achtergrund, binnen dat Limit vun Steam. Gratis-Spelen bi Epic, GOG un Prime mellt dat di, Sammelkoorten haalt dat op Wunsch glieks mit.

<img src="../../../docs/screenshots/nds/free-packages.webp" alt="Gratis-Spelen un Sammelkoorten" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Free-Packages)

## 📚 Stapel vun de Schann

Allens, wat du köfft un nienich anfaat hest, mit de Tied, de du to'n Dörspelen bruukst. Tellt warrt blots echte Stünnen, dat Idlen is aftrocken. Sik sülvst bedregen weer ok albern.

<img src="../../../docs/screenshots/nds/library.webp" alt="Stapel vun de Schann" width="100%">

## 🎲 Speelavend

Haak an, wokeen hüüt mitspeelt, un du süühst, welke Spelen ji all hebbt, wokeen wat fehlt un wat dat kost. Köönt ji ju nich enig warrn, loost dat Programm.

<img src="../../../docs/screenshots/nds/friends.webp" alt="Speelavend" width="100%">

## 📊 Statistik

Dien hele Speeltied, dien Rang un de Dag, an den du de nächste Etapp to faten kriggst. Vun hier maakst du ok Johrstrüchblick, Speeldagbook, fehlen DLCs un över en Dutz anner Warktüüch op.

<img src="../../../docs/screenshots/nds/statistics.webp" alt="Statistik" width="100%">

📖 [Zusatz-Werkzeuge](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📱 Android-App

Vun't Sofa ut allens sehn un stüern, tohuus un ünnerwegens, verslötelt un ahn Konto. Mit Widget, Mellen un Johrstrüchblick; opfrischen kann se sik sülvst.

<img src="../../../docs/screenshots/nds/android.webp" alt="Android-App" width="100%">

📖 [Handy-Fernbedienung](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Phone-Remote)

## 🍏 iPhone, iPad un Mac

**iPhone un iPad:** en egen App in Apples Glas-Optik mit allens, wat de Android-App ok wiest, dorto Siri un Live-Aktivität. Se steiht nich in'n App Store. Du installeerst se mit [Sideloadly](https://sideloadly.io/) un dien Apple-ID, de nix kost; Apple lett se denn jeedeen Mal 7 Daag lopen, Sideloadly maakt se an'n PC wedder nee. Widgets un echte Push-Mellen blievt mit en Apple-ID, de nix kost, tomeist ut.

<img src="../../../docs/screenshots/nds/iphone.webp" alt="iPhone, iPad un Mac" width="100%">

**Mac:** datsülve Programm as ünner Windows, för Macs mit Apple Silicon. Bi'n eersten Start eenmal Rechtsklick un **Öffnen**, wiel Apple de App nich kennt. Welk Speel du jüst sülvst speelst, verraadt Steam an'n Mac nich, dorüm fehlt dor de Funkschonen, de dorop töövt.

## 🧭 Browser-Verwiedern

Wiest direktemang op de Steam-Sieden, wo wiet en Speel is, wat dat weert is un of dat jüst löppt. Starten un stoppen geiht vun dor ok.

<img src="../../../docs/screenshots/nds/browser.webp" alt="Browser-Verwiedern" width="100%">

## 🤖 KI-Hölpers

Fraag Claude, ChatGPT oder annere: „Wo wiet is mien Bibliothek?“ Lesen dröfft se eerst, wenn du dat anmaakst, stüern blots mit en tweet Ja.

<img src="../../../docs/screenshots/nds/assistants.webp" alt="KI-Hölpers" width="100%">

📖 [KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [Kommandozeile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## 🎨 Utsehn

Teihn Designs oder dien egen Farven, över 1.800 Schriften, 22 Spraken un 3 Dialekten. Plattdüütsch höört dorto, wo du jüst sülvst sühst.

<img src="../../../docs/screenshots/nds/designs.webp" alt="Utsehn" width="100%">

## 🔑 Bruuk ik en API-Key?

Nee. Ahn Key leest dat Programm dien Bibliothek direktemang ut Steam. Mit den [Key, de nix kost,](https://steamcommunity.com/dev/apikey) kennt dat ok de Stünnen vun dien anner Reedschoppen, wenn dien Speeldetails apen sünd.

📖 [Mit oder ohne API-Key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started#mit-oder-ohne-api-key) · [Daten und Datenschutz](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Data-and-Privacy)

# Wo allens anfungen is

De eerste Version weer jüst een Reeg Text. Dat weer an'n 13. Dezember 2026.

**0.0.6 · Dat eerste echte Finster** · 13. Dezember 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Dat eerste echte Finster" width="100%">

**0.6.5 · De Handy-App** · 19. Dezember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="De Handy-App" width="100%">

**1.5.8 · Dat ne'e Finster** · 22. Dezember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Dat ne'e Finster" width="100%">

**3.6.8 · De Discord-Server vertellt mit** · 31. Dezember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="De Discord-Server vertellt mit" width="100%">

**📜 [De hele Geschicht mit all groten Updates un Biller](../de/HISTORY.md)** · [Fohrplaan](ROADMAP.md) · [Änderungsprotokoll](../de/CHANGELOG.md)

# Community

**[💬 Kumm op den Discord-Server](https://discord.gg/tMVYPW7TgJ)**: Foren för Fragen, Fehlers un Wünsch, dorto jeedeen Update op Hoochdüütsch.

| 🐞 [Fehler mellen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Idee vörslahn](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Översetten beter maken](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Snack anfangen](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ und Fehlerhilfe](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-FAQ) | 🆘 [Hilfe und Kontakt](../de/SUPPORT.md) |

Dat gellt de [Verhollenskodex](../de/CODE_OF_CONDUCT.md). Kort seggt: Wees nett.

# För Entwicklers

| 🛠️ [Mitmachen](../de/CONTRIBUTING.md) | 📘 [Entwickler-Handbuch](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sicherheitsrichtlinie](../de/SECURITY.md) |
| ✍️ [Code-Signatur-Richtlinie](../de/CODE_SIGNING.md) | ♿ [Barrierefreiheit](../de/ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home) |

# Lizenz

[MIT](../../../LICENSE) – de Lizenztext gellt vör’t Recht blots op Engelsch.

In dat fardige Python-Programm steekt ok noch PySide6 (LGPLv3) un PySide6-Fluent-Widgets (GPLv3), un dorüm warrt dat na de Bedingungen vun de GPLv3 wiedergeven. De Bornkood in dit Repository blifft MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Dit is en Översetten. Gellen deit de engelsche Faten.</sub>
