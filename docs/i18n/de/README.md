<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 Spiele gleichzeitig. Null Aufwand." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · **Deutsch** · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Spielzeit sammeln, ohne zu spielen

Dieses Programm sammelt Spielzeit für deine Steam-Spiele, **bis zu 32 gleichzeitig und ohne ein einziges davon zu starten**. Du klickst auf Start, holst dir einen Kaffee, und deine Bibliothek arbeitet sich von allein ab.

Dazu kommen Achievements, Gratis-Spiele, Sammelkarten, Statistiken und eine App fürs Handy. Alles steckt in einem richtigen Fenster: kein Terminal, keine Konfigurationsdateien, kein Informatikstudium.

**[⬇️ Herunterladen](#herunterladen)** · **[🚀 Erste Schritte](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Bitte einmal lesen, bevor du loslegst**
>
> **Wer das hier gebaut hat.** Den Code schreibt komplett eine KI (Claude), von mir stammt keine einzige Zeile. Von mir kommen die Ideen, die Funktionen, das Design und das Testen. Programmieren kann ich nicht, riesigen Spaß macht es mir trotzdem. Das sage ich dir offen, damit du selbst entscheiden kannst, ob du dem Programm vertraust. Der gesamte Quellcode liegt hier, jeder darf ihn prüfen.
>
> **Warum es das gibt.** Viele ähnliche Werkzeuge bestehen vor allem aus Text, Terminal und Konfigurationsdateien. Ich wollte eine Oberfläche, die jeder sofort versteht, mit Fernsteuerung per Handy und allem Drum und Dran.
>
> **Was Steam davon hält.** Nichts. Der [Nutzungsvertrag von Steam](https://store.steampowered.com/subscriber_agreement/) verbietet in Abschnitt 4 automatisierte Programme und nennt vorgetäuschte Spielzeit ausdrücklich als Beispiel. Valve darf ein Konto deshalb einschränken oder schließen, auch ohne Vorwarnung. Auch einzelne Spiele können eigene Regeln haben. Benutze das Programm darum nur mit **deinem eigenen** Konto und **niemals mit Spielen, die einen Anti-Cheat-Schutz haben**: Dort kann es zu einer Sperre kommen. Das Freischalten von Achievements ist ab Werk ausgeschaltet.
>
> **Haftung und Lizenz.** Du benutzt das Programm auf eigene Gefahr, eine Garantie gibt es nicht. Der Quellcode steht unter der [MIT-Lizenz](../../../LICENSE): Du darfst ihn benutzen, ändern und weitergeben, solange der Lizenztext dabeibleibt. Für das fertige PC-Programm gilt wegen der Fensterbibliothek darin die GPLv3. Dieses Projekt steht in keiner Verbindung zur Valve Corporation. Steam und das Steam-Logo sind Marken der Valve Corporation.
>
> **Hilfe ist ausdrücklich willkommen.** Weil ich nicht programmieren kann, zählt jeder Hinweis doppelt: ein Fehler, eine Idee oder ein schiefer Satz, denn auch die Übersetzungen schreibt die KI. Alle Wege stehen unter [Community](#community).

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

## Herunterladen

| Dein Gerät | Diese Datei von der [Release-Seite](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Dann Steam starten, das Programm öffnen und **Test (2 Min.)** klicken. Zeigt Steam ein laufendes Spiel, funktioniert alles, und **▶ Start** erledigt den Rest. Dein Steam-Passwort will das Programm nie wissen.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Installation)

# Was es kann

<sub>Die Spiele, Namen und Zahlen auf allen Bildern sind erfunden.</sub>

## ⏱ Spielzeit

Du bestimmst das Ziel, das Programm arbeitet die Liste ab: feste Stunden, die übliche Durchspielzeit oder so lange, bis sich der Kaufpreis gelohnt hat. Startest du selbst ein Spiel, macht es Platz.

<img src="../../../docs/screenshots/de/playtime.webp" alt="Spielzeit" width="100%">

📖 [Spielzeit](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Playtime)

## 🏆 Achievements

Sieh, was jedem Spiel noch fehlt, und schalte es frei, wenn du das willst. Tempo und Reihenfolge bestimmst du, auf Wunsch so gemächlich wie echte Spieler statt alles in einer Sekunde.

<img src="../../../docs/screenshots/de/achievements.webp" alt="Achievements" width="100%">

📖 [Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Achievements)

## 🎁 Gratis-Spiele und Sammelkarten

Findet kostenlose Steam-Pakete und holt sie im Hintergrund, innerhalb von Steams Limit. Gratis-Spiele bei Epic, GOG und Prime meldet es dir, Sammelkarten holt es auf Wunsch gleich mit.

<img src="../../../docs/screenshots/de/free-packages.webp" alt="Gratis-Spiele und Sammelkarten" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Free-Packages)

## 📚 Stapel der Schande

Alles, was du gekauft und nie angefasst hast, mit der Zeit, die du zum Durchspielen bräuchtest. Gezählt werden nur echte Stunden, das Idlen ist abgezogen. Schummeln gegen sich selbst wäre auch albern.

<img src="../../../docs/screenshots/de/library.webp" alt="Stapel der Schande" width="100%">

## 🎲 Spieleabend

Hake an, wer heute mitspielt, und du siehst, welche Spiele ihr alle habt, wem was fehlt und was es kostet. Könnt ihr euch nicht einigen, lost das Programm.

<img src="../../../docs/screenshots/de/friends.webp" alt="Spieleabend" width="100%">

## 📊 Statistik

Deine gesamte Spielzeit, dein Rang und der Tag, an dem du die nächste Etappe erreichst. Von hier öffnest du auch Jahresrückblick, Spieltagebuch, fehlende DLCs und über ein Dutzend weitere Werkzeuge.

<img src="../../../docs/screenshots/de/statistics.webp" alt="Statistik" width="100%">

📖 [Zusatz-Werkzeuge](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📱 Android-App

Vom Sofa aus alles sehen und steuern, zu Hause und unterwegs, verschlüsselt und ohne Konto. Mit Widget, Meldungen und Jahresrückblick; aktualisieren kann sie sich selbst.

<img src="../../../docs/screenshots/de/android.webp" alt="Android-App" width="100%">

📖 [Handy-Fernbedienung](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Phone-Remote)

## 🍏 iPhone, iPad und Mac

**iPhone und iPad:** eine eigene App in Apples Glas-Optik mit allem, was die Android-App auch zeigt, dazu Siri und Live-Aktivität. Sie steht nicht im App Store. Du installierst sie mit [Sideloadly](https://sideloadly.io/) und deiner kostenlosen Apple-ID; Apple lässt sie dann jeweils 7 Tage laufen, Sideloadly erneuert sie am PC. Widgets und echte Push-Meldungen bleiben mit einer kostenlosen Apple-ID meist aus.

<img src="../../../docs/screenshots/de/iphone.webp" alt="iPhone, iPad und Mac" width="100%">

**Mac:** dasselbe Programm wie unter Windows, für Macs mit Apple Silicon. Beim ersten Start einmal Rechtsklick und **Öffnen**, weil Apple die App nicht kennt. Welches Spiel du gerade selbst spielst, verrät Steam am Mac nicht, deshalb fehlen dort die Funktionen, die darauf warten.

## 🧭 Browser-Erweiterung

Zeigt direkt auf den Steam-Seiten, wie weit ein Spiel ist, was es wert ist und ob es gerade läuft. Starten und stoppen geht von dort auch.

<img src="../../../docs/screenshots/de/browser.webp" alt="Browser-Erweiterung" width="100%">

## 🤖 KI-Assistenten

Frag Claude, ChatGPT oder andere: „Wie weit ist meine Bibliothek?“ Lesen dürfen sie erst, wenn du es einschaltest, steuern nur mit einem zweiten Ja.

<img src="../../../docs/screenshots/de/assistants.webp" alt="KI-Assistenten" width="100%">

📖 [KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [Kommandozeile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## 🎨 Aussehen

Zehn Designs oder deine eigenen Farben, über 1.800 Schriften, 41 Sprachen und 3 Dialekte. Plattdüütsch inklusive, weil es ging.

<img src="../../../docs/screenshots/de/designs.webp" alt="Aussehen" width="100%">

## 🗣️ Dialekte

Hochdeutsch kann jeder. Das Programm spricht auch **Boarisch**, **Plattdüütsch** und **Schwyzerdütsch**, und zwar jeden einzelnen Text. Aus „Alles stoppen“ wird „Ois stoppn“, „Allens stoppen“ oder „Alles stoppe“.

Umstellen kannst du das in den Einstellungen unter „Sprachen“. Die Handy-Apps, die Browser-Erweiterung, das Steam Deck und das Claude-Plugin machen mit. Von selbst schlägt das Programm einen Dialekt nie vor. Niemand soll unvorbereitet auf einer Alm aufwachen.

📖 [Alles über die Dialekte: Herkunft, Kostproben, Bilder und Anleitung](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Dialects)

## 🔑 Brauche ich einen API-Key?

Nein. Ohne Key liest das Programm deine Bibliothek direkt aus Steam. Mit dem [kostenlosen Key](https://steamcommunity.com/dev/apikey) kennt es auch die Stunden von deinen anderen Geräten, wenn deine Spieldetails öffentlich sind.

📖 [Mit oder ohne API-Key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started#mit-oder-ohne-api-key) · [Daten und Datenschutz](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Data-and-Privacy)

# Wie alles anfing

Die erste Version bestand aus genau einer Zeile Text. Das war am 13. Dezember 2026.

**0.0.6 · Das erste richtige Fenster** · 13. Dezember 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Das erste richtige Fenster" width="100%">

**0.6.5 · Die Handy-App** · 19. Dezember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="Die Handy-App" width="100%">

**1.5.8 · Das neue Fenster** · 22. Dezember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Das neue Fenster" width="100%">

**3.6.8 · Der Discord-Server erzählt mit** · 31. Dezember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Der Discord-Server erzählt mit" width="100%">

**📜 [Die ganze Geschichte mit allen großen Updates und Bildern](HISTORY.md)** · [Fahrplan](ROADMAP.md) · [Änderungsprotokoll](CHANGELOG.md)

# Community

**[💬 Komm auf den Discord-Server](https://discord.gg/tMVYPW7TgJ)**: Foren für Fragen, Fehler und Wünsche, dazu jedes Update in deiner Sprache.

| 🐞 [Fehler melden](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Idee vorschlagen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Übersetzung verbessern](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Diskussion starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ und Fehlerhilfe](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-FAQ) | 🆘 [Hilfe und Kontakt](SUPPORT.md) |

Es gilt der [Verhaltenskodex](CODE_OF_CONDUCT.md). Kurzfassung: Sei nett.

# Für Entwickler

| 🛠️ [Mitmachen](CONTRIBUTING.md) | 📘 [Entwickler-Handbuch](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sicherheitsrichtlinie](SECURITY.md) |
| ✍️ [Code-Signatur-Richtlinie](CODE_SIGNING.md) | ♿ [Barrierefreiheit](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home) |

# Lizenz

[MIT](../../../LICENSE) – der Lizenztext ist nur auf Englisch rechtsverbindlich.

Das fertige Python-Programm enthält außerdem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) und wird deshalb zu den Bedingungen der GPLv3 weitergegeben. Der Quellcode in diesem Repository bleibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.</sub>
