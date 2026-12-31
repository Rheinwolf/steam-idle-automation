<!-- The banner is the heading. Its alternative text keeps the name for search engines and screen readers. An animated WebP can take its place under the same name. -->
<h1 align="center"><img src="../../../assets/banner.webp" alt="Steam Idle Automation" width="100%"></h1>

<p align="center">🌍 <a href="../../../README.md">English</a> · <b>Deutsch</b> · <a href="../fr/README.md">Français</a> · <a href="../es/README.md">Español</a> · <a href="../it/README.md">Italiano</a> · <a href="../pt-BR/README.md">Português (BR)</a> · <a href="../nl/README.md">Nederlands</a> · <a href="../pl/README.md">Polski</a> · <a href="../ru/README.md">Русский</a> · <a href="../uk/README.md">Українська</a> · <a href="../tr/README.md">Türkçe</a> · <a href="../ja/README.md">日本語</a> · <a href="../zh-CN/README.md">简体中文</a> · <a href="../zh-TW/README.md">繁體中文</a> · <a href="../ko/README.md">한국어</a> · <a href="../ar/README.md">العربية</a> · <a href="../hi/README.md">हिन्दी</a> · <a href="../id/README.md">Bahasa Indonesia</a> · <a href="../vi/README.md">Tiếng Việt</a> · <a href="../th/README.md">ไทย</a> · <a href="../bn/README.md">বাংলা</a> · <a href="../ur/README.md">اردو</a></p>

<p align="center">🗣️ <b>Dialekte:</b> <a href="../bar/README.md">Boarisch</a> · <a href="../nds/README.md">Plattdüütsch</a> · <a href="../gsw/README.md">Schwyzerdütsch</a></p>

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
[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Herunterladen

| Dein Gerät | Diese Datei von der [Release-Seite](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 und 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** und Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone und iPad** | `…-iOS-unsigned.ipa` |

Dann Steam starten, das Programm öffnen und **Test (2 Min.)** klicken. Zeigt Steam ein laufendes Spiel, funktioniert alles, und **▶ Start** erledigt den Rest. Dein Steam-Passwort will das Programm nie wissen. [Alle Dateien und Wege](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Installation)

# Was es kann

<sub>Die Spiele, Namen und Zahlen auf allen Bildern sind erfunden.</sub>

## ⏱ Spielzeit

Du bestimmst das Ziel, das Programm arbeitet die Liste ab: feste Stunden, die übliche Durchspielzeit oder so lange, bis sich der Kaufpreis gelohnt hat. Startest du selbst ein Spiel, macht es Platz.

<img src="../../../docs/screenshots/de/playtime.webp" alt="Die Seite Spielzeit: laufende Spiele, Fortschritt und Restzeit" width="100%">

[Mehr zur Spielzeit](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Playtime)

## 🏆 Achievements

Sieh, was jedem Spiel noch fehlt, und schalte es frei, wenn du das willst. Tempo und Reihenfolge bestimmst du, auf Wunsch so gemächlich wie echte Spieler statt alles in einer Sekunde.

<img src="../../../docs/screenshots/de/achievements.webp" alt="Die Seite Achievements: Fortschritt je Spiel" width="100%">

[Mehr zu Achievements](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Achievements)

## 🎁 Gratis-Spiele und Sammelkarten

Findet kostenlose Steam-Pakete und holt sie im Hintergrund, innerhalb von Steams Limit. Gratis-Spiele bei Epic, GOG und Prime meldet es dir, Sammelkarten holt es auf Wunsch gleich mit.

<img src="../../../docs/screenshots/de/free-packages.webp" alt="Die Seite Free Packages: gefundene Gratis-Pakete" width="100%">

[Mehr zu Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Free-Packages) · [Karten, Inventar und Markt](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📚 Stapel der Schande

Alles, was du gekauft und nie angefasst hast, mit der Zeit, die du zum Durchspielen bräuchtest. Gezählt werden nur echte Stunden, das Idlen ist abgezogen. Schummeln gegen sich selbst wäre auch albern.

<img src="../../../docs/screenshots/de/library.webp" alt="Der Stapel der Schande: Spiele mit Stand, Durchspielzeit und Restzeit" width="100%">

## 🎲 Spieleabend

Hake an, wer heute mitspielt, und du siehst, welche Spiele ihr alle habt, wem was fehlt und was es kostet. Könnt ihr euch nicht einigen, lost das Programm.

<img src="../../../docs/screenshots/de/friends.webp" alt="Der Spieleabend: Freunde ankreuzen, gemeinsame Spiele sehen" width="100%">

## 📊 Statistik

Deine gesamte Spielzeit, dein Rang und der Tag, an dem du die nächste Etappe erreichst. Von hier öffnest du auch Jahresrückblick, Spieltagebuch, fehlende DLCs und über ein Dutzend weitere Werkzeuge.

<img src="../../../docs/screenshots/de/statistics.webp" alt="Die Statistikseite mit allen Werkzeugen" width="100%">

[Alle Werkzeuge](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Extra-Tools)

## 📱 Android-App

Vom Sofa aus alles sehen und steuern, zu Hause und unterwegs, verschlüsselt und ohne Konto. Mit Widget, Meldungen und Jahresrückblick; aktualisieren kann sie sich selbst.

<img src="../../../docs/screenshots/de/android.webp" alt="Die Android-App: Übersicht, Listen und Jahresrückblick" width="100%">

[Mehr zur Handy-App](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Phone-Remote)

## 🍏 iPhone, iPad und Mac

**iPhone und iPad:** eine eigene App in Apples Glas-Optik mit allem, was die Android-App auch zeigt, dazu Siri und Live-Aktivität. Sie steht nicht im App Store. Du installierst sie mit [Sideloadly](https://sideloadly.io/) und deiner kostenlosen Apple-ID; Apple lässt sie dann jeweils 7 Tage laufen, Sideloadly erneuert sie am PC. Widgets und echte Push-Meldungen bleiben mit einer kostenlosen Apple-ID meist aus.

<img src="../../../docs/screenshots/de/iphone.webp" alt="Die iPhone-App: Bibliothek, Gesamtstunden und Steam-Events" width="100%">

**Mac:** dasselbe Programm wie unter Windows, für Macs mit Apple Silicon. Beim ersten Start einmal Rechtsklick und **Öffnen**, weil Apple die App nicht kennt. Welches Spiel du gerade selbst spielst, verrät Steam am Mac nicht, deshalb fehlen dort die Funktionen, die darauf warten.

## 🧭 Browser-Erweiterung

Zeigt direkt auf den Steam-Seiten, wie weit ein Spiel ist, was es wert ist und ob es gerade läuft. Starten und stoppen geht von dort auch.

<img src="../../../docs/screenshots/de/browser.webp" alt="Die Browser-Erweiterung mit laufenden Spielen" width="100%">

## 🤖 KI-Assistenten

Frag Claude, ChatGPT oder andere: „Wie weit ist meine Bibliothek?“ Lesen dürfen sie erst, wenn du es einschaltest, steuern nur mit einem zweiten Ja.

<img src="../../../docs/screenshots/de/assistants.webp" alt="Eine Frage an einen KI-Assistenten und seine Antwort" width="100%">

[Mehr zu KI-Assistenten](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [Ohne Fenster auf einem Server](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## 🎨 Aussehen

Zehn Designs oder deine eigenen Farben, über 1.800 Schriften, 22 Sprachen und 3 Dialekte. Plattdüütsch inklusive, weil es ging.

<img src="../../../docs/screenshots/de/designs.webp" alt="Die Einstellungen für das Aussehen mit den Designs" width="100%">

## 🔑 Brauche ich einen API-Key?

Nein. Ohne Key liest das Programm deine Bibliothek direkt aus Steam. Mit dem [kostenlosen Key](https://steamcommunity.com/dev/apikey) kennt es auch die Stunden von deinen anderen Geräten, wenn deine Spieldetails öffentlich sind. [Der Vergleich im Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Getting-Started#mit-oder-ohne-api-key) · [Welche Daten wohin gehen](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Data-and-Privacy)

# Wie alles anfing

Die erste Version bestand aus genau einer Zeile Text. Das war am 13. Dezember 2026.

**0.0.6 · Das erste richtige Fenster** · noch am selben Tag

<img src="../../../docs/history/v0.0.6.webp" alt="Das Fenster von Version 0.0.6" width="100%">

**0.6.5 · Die Handy-App** · 19. Dezember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="PC und Handy, verschlüsselt verbunden" width="100%">

**1.5.8 · Das neue Fenster** · 22. Dezember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Eine frühe Vorschau des neuen Fensters" width="100%">

**3.6.8 · Der Discord-Server erzählt mit** · 31. Dezember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Der Discord-Server mit einem Kanal je Sprache" width="100%">

**[📜 Die ganze Geschichte mit allen großen Updates und Bildern](HISTORY.md)** · [Jede einzelne Version](ROADMAP.md) · [Änderungsprotokoll](CHANGELOG.md)

# Community

**[💬 Komm auf den Discord-Server](https://discord.gg/tMVYPW7TgJ)**: Foren für Fragen, Fehler und Wünsche, dazu jedes Update in deiner Sprache.

| Du möchtest … | Hier entlang |
|---|---|
| 🐞 einen Fehler melden | [Formular öffnen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) |
| 💡 eine Idee vorschlagen | [Formular öffnen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) |
| 🌍 eine Übersetzung verbessern | [Formular öffnen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
| 🗨️ einfach diskutieren | [Diskussion starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) |
| ❓ Hilfe bekommen | [Häufige Fragen](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-FAQ) · [Hilfe und Kontakt](SUPPORT.md) |

Es gilt der [Verhaltenskodex](CODE_OF_CONDUCT.md). Kurzfassung: Sei nett.

# Für Entwickler

| Thema | Seite |
|---|---|
| 🛠️ Mitmachen und Aufbau des Codes | [Anleitung](CONTRIBUTING.md) · [Entwickler-Handbuch](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Developer-Guide) |
| 🔌 Schnittstellen | [Handy](../../REMOTE_API.md) · [Browser](../../BROWSER_API.md) · [KI-Assistenten (MCP)](../../MCP.md) |
| 🔒 Sicherheit | [Lücke vertraulich melden](SECURITY.md) · [Code-Signatur](CODE_SIGNING.md) |
| ♿ Barrierefreiheit | [Stand und Ziele](ACCESSIBILITY.md) |

# Lizenz

[MIT](../../../LICENSE) – der Lizenztext ist nur auf Englisch rechtsverbindlich.

Das fertige Python-Programm enthält außerdem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) und wird deshalb zu den Bedingungen der GPLv3 weitergegeben. Der Quellcode in diesem Repository bleibt MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.</sub>
