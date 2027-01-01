<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 Spiel uf eimal. Null Ufwand." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

🗣️ [Boarisch](../bar/README.md) · [Plattdüütsch](../nds/README.md) · **Schwyzerdütsch**

</div>

## Spielziit sammle, ohni z spiele

Das Programm sammlet Spielziit für dini Steam-Spiel, **bis zu 32 gliichziitig und ohni es einzigs devo z starte**. Du klicksch uf Start, holsch dir en Kafi, und dini Bibliothek schaffet sich vo elei ab.

Dezue chömed Achievements, Gratis-Spiel, Sammelcharte, Statistike und en App fürs Handy. Alles steckt i eme richtige Fänschter: kes Terminal, kei Konfigurationsdateie, kes Informatikstudium.

**[⬇️ Abelade](#abelade)** · **[🚀 Erste Schritte](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Bitte eimal läse, bevor du loslegsch**
>
> **Wer das baut hät.** De Code schriibt komplett e KI (Claude), vo mir isch kei einzigi Ziile. Vo mir chömed d Idee, d Funktione, s Design und s Teschte. Programmiere chan ich nöd, en Riisespass macht s mir trotzdem. Das säg ich dir offe, damit du sälber entscheide chasch, ob du em Programm vertrausch. De ganz Quellcode liit da, jede dörf en prüefe.
>
> **Werum s das git.** Vil ähnlichi Tools bestönd vor allem us Text, Terminal und Konfigurationsdateie. Ich han en Oberflächi wele, wo jede sofort verstaat, mit Färnstüürig per Handy und allem Drum und Dra.
>
> **Was Steam devo haltet.** Nüt. De [Nutzigsvertrag vo Steam](https://store.steampowered.com/subscriber_agreement/) verbüütet i Abschnitt 4 automatisierti Programm und nännt vortüüschti Spielziit usdrücklich als Biispiel. Valve dörf es Konto drum iischränke oder schlüüsse, au ohni Vorwarnig. Au einzelni Spiel chönd eigeni Regle ha. Bruuch s Programm drum nur mit **dim eigene** Konto und **nie mit Spiel, wo en Anti-Cheat-Schutz händ**: Det chan s zu nere Sperri cho. S Freischalte vo Achievements isch ab Wärch usgschaltet.
>
> **Haftig und Lizänz.** Du bruuchsch s Programm uf eigeni Gfahr, e Garantie git s nöd. De Quellcode staat under de [MIT-Lizänz](../../../LICENSE): Du dörfsch en bruuche, ändere und wiitergää, solang de Lizänztext debii bliibt. Für s fertige PC-Programm gilt wäge de Fänschterbibliothek drin d GPLv3. Das Projekt hät nüt mit de Valve Corporation z tue. Steam und s Steam-Logo sind Marke vo de Valve Corporation.
>
> **Hilf isch usdrücklich willkomme.** Will ich nöd programmiere chan, zellt jede Hiwiis dopplet: en Fähler, en Idee oder en schiefe Satz, dänn au d Übersetzige schriibt d KI. Alli Wäg stönd under [Community](#community).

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

## Abelade

| Dis Grät | Die Datei vo de [Release-Siite](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Dänn Steam starte, s Programm uftue und **Tescht (2 Min.)** klicke. Zeigt Steam es laufends Spiel, funktioniert alles, und **▶ Start** erlediget de Räscht. Dis Steam-Passwort wott s Programm nie wüsse.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Installation)

# Was es chan

<sub>D Spiel, Näme und Zahle uf allne Bilder sind erfunde.</sub>

## ⏱ Spielziit

Du bestimmsch s Ziil, s Programm schaffet d Lischte ab: feschti Stunde, di üeblich Dureschpielziit oder so lang, bis sich de Chaufpriis glohnt hät. Startisch sälber es Spiel, macht s Platz.

<img src="../../../docs/screenshots/gsw/playtime.webp" alt="Spielziit" width="100%">

📖 [Spielzeit](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Playtime)

## 🏆 Achievements

Lueg, was jedem Spiel no fählt, und schalt s frei, wänn du das wotsch. Tämpo und Reihefolg bestimmsch du, uf Wunsch so gmüetlich wie ächti Spieler statt alles i nere Sekunde.

<img src="../../../docs/screenshots/gsw/achievements.webp" alt="Achievements" width="100%">

📖 [Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Achievements)

## 🎁 Gratis-Spiel und Sammelcharte

Findet gratis Steam-Pakete und holt si im Hindergrund, innerhalb vom Limit vo Steam. Gratis-Spiel bi Epic, GOG und Prime mäldet s dir, Sammelcharte holt s uf Wunsch grad mit.

<img src="../../../docs/screenshots/gsw/free-packages.webp" alt="Gratis-Spiel und Sammelcharte" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Free-Packages)

## 📚 Stapel vo de Schand

Alles, was du gchauft und nie aaglanget häsch, mit de Ziit, wo du zum Dureschpiele bruuchtisch. Zellt wärded nur ächti Stunde, s Idle isch abzoge. Sich sälber bschiisse wär au doof.

<img src="../../../docs/screenshots/gsw/library.webp" alt="Stapel vo de Schand" width="100%">

## 🎲 Spieläbig

Hägg aa, wer hüt mitspielt, und du gsehsch, weli Spiel ihr all händ, wem was fählt und was es choschtet. Chönd ihr eu nöd einige, loost s Programm.

<img src="../../../docs/screenshots/gsw/friends.webp" alt="Spieläbig" width="100%">

## 📊 Statistik

Dini gsamti Spielziit, din Rang und de Tag, wo du di nächscht Etappe erreichsch. Vo da us machsch au Jahresrückblick, Spieltagebuech, fählendi DLCs und über es Dotze wiiteri Wärchzüüg uf.

<img src="../../../docs/screenshots/gsw/statistics.webp" alt="Statistik" width="100%">

📖 [Zusatz-Werkzeuge](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📱 Android-App

Vom Sofa us alles gseh und stüüre, dihei und underwägs, verschlüsslet und ohni Konto. Mit Widget, Mäldige und Jahresrückblick; aktualisiere chan si sich sälber.

<img src="../../../docs/screenshots/gsw/android.webp" alt="Android-App" width="100%">

📖 [Handy-Fernbedienung](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Phone-Remote)

## 🍏 iPhone, iPad und Mac

**iPhone und iPad:** en eigeni App i de Glas-Optik vo Apple mit allem, was d Android-App au zeigt, dezue Siri und Live-Aktivität. Si staat nöd im App Store. Du installiersch si mit [Sideloadly](https://sideloadly.io/) und dinere gratis Apple-ID; Apple laat si dänn jewiils 7 Täg laufe, Sideloadly erneueret si am PC. Widgets und ächti Push-Mäldige bliibed mit ere gratis Apple-ID meischtens us.

<img src="../../../docs/screenshots/gsw/iphone.webp" alt="iPhone, iPad und Mac" width="100%">

**Mac:** s gliiche Programm wie under Windows, für Macs mit Apple Silicon. Bim erschte Start eimal Rächtsklick und **Öffnen**, will Apple d App nöd kännt. Weles Spiel du grad sälber spielsch, verratet Steam am Mac nöd, drum fähled det d Funktione, wo druf warted.

## 🧭 Browser-Erwiiterig

Zeigt direkt uf de Steam-Siite, wie wiit es Spiel isch, was es wärt isch und ob s grad lauft. Starte und stoppe gaat vo det us au.

<img src="../../../docs/screenshots/gsw/browser.webp" alt="Browser-Erwiiterig" width="100%">

## 🤖 KI-Assistänte

Frög Claude, ChatGPT oder anderi: „Wie wiit isch mini Bibliothek?“ Läse dörfed si erscht, wänn du s iischaltisch, stüüre nur mit eme zweite Ja.

<img src="../../../docs/screenshots/gsw/assistants.webp" alt="KI-Assistänte" width="100%">

📖 [KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [Kommandozeile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## 🎨 Usgseh

Zäh Designs oder dini eigene Farbe, über 1.800 Schrifte, 22 Spraache und 3 Dialäkt. Schwyzerdütsch isch debii, Schoggi leider nöd.

<img src="../../../docs/screenshots/gsw/designs.webp" alt="Usgseh" width="100%">

## 🔑 Bruuch ich en API-Key?

Nei. Ohni Key list s Programm dini Bibliothek direkt us Steam. Mit em [gratis Key](https://steamcommunity.com/dev/apikey) kännt s au d Stunde vo dine andere Grät, wänn dini Spieldetails öffentlich sind.

📖 [Mit oder ohne API-Key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started#mit-oder-ohne-api-key) · [Daten und Datenschutz](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Data-and-Privacy)

# Wie alles aagfange hät

Di erscht Version hät us gnau einere Ziile Text bestande. Das isch am 13. Dezember 2026 gsi.

**0.0.6 · S erscht ächte Fänschter** · 13. Dezember 2026

<img src="../../../docs/history/v0.0.6.webp" alt="S erscht ächte Fänschter" width="100%">

**0.6.5 · D Handy-App** · 19. Dezember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="D Handy-App" width="100%">

**1.5.8 · S neue Fänschter** · 22. Dezember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="S neue Fänschter" width="100%">

**3.6.8 · De Discord-Server verzellt mit** · 31. Dezember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="De Discord-Server verzellt mit" width="100%">

**📜 [Di ganz Gschicht mit allne grosse Updates und Bilder](../de/HISTORY.md)** · [Faarplan](ROADMAP.md) · [Änderungsprotokoll](../de/CHANGELOG.md)

# Community

**[💬 Chumm uf de Discord-Server](https://discord.gg/tMVYPW7TgJ)**: Fore für Fraage, Fähler und Wünsch, dezue jedes Update uf Hochdütsch.

| 🐞 [Fähler mälde](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Idee vorschlaa](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Übersetzig verbessere](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Diskussion aafange](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ und Fehlerhilfe](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-FAQ) | 🆘 [Hilfe und Kontakt](../de/SUPPORT.md) |

Es gilt de [Verhaltenskodex](../de/CODE_OF_CONDUCT.md). Churzfassig: Sig nett.

# Für Entwickler

| 🛠️ [Mitmachen](../de/CONTRIBUTING.md) | 📘 [Entwickler-Handbuch](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sicherheitsrichtlinie](../de/SECURITY.md) |
| ✍️ [Code-Signatur-Richtlinie](../de/CODE_SIGNING.md) | ♿ [Barrierefreiheit](../de/ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home) |

# Lizänz

[MIT](../../../LICENSE) – de Lizänztext isch nume uf Änglisch rächtsverbindlich.

S fertig Python-Programm enthaltet usserdem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) und wird drum zu de Bedingige vo de GPLv3 wiitergää. De Quellcode i dem Repository bliibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Das isch en Übersetzig. Massgäbend isch di änglisch Fassig.</sub>
