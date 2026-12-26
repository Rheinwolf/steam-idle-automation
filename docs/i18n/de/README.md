# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-17-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · **Deutsch** · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

Ein Alles-in-einem-Werkzeugkasten mit grafischer Oberfläche für **deine eigene** Steam-Bibliothek: Er sammelt Spielzeit, schaltet Erfolge in deinem Tempo frei (optional, standardmäßig aus), holt kostenlose Steam-Pakete ab und bietet viele weitere Steam-Helfer – ohne dass ein Spiel wirklich startet, ohne Terminal und ohne Konfigurationsdateien von Hand zu bearbeiten. Es ist ein Programm für Windows, macOS (Apple Silicon) und Linux, dazu eine optionale Handy-Fernbedienung (Android/iOS).

> ✅ **Aktuelles Release ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** Fertige Pakete für alle 4 Plattformen (Windows `.exe` Installer & Portable, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), vollständiger lokaler & Web-API-Scan, Spielzeit-, Achievements- (7 Reihenfolgen + Live-Umsortierung) & Free-Packages-Automatik mit Mini-Browser-Login und gemeinsamem Datenordner `Dokumente/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Ein Blick hinein

<a href="../../../docs/screenshots/de/playtime.webp"><img src="../../../docs/screenshots/de/playtime.webp" alt="Spielzeit" width="100%"></a>

**Spielzeit:** Bis zu 30 Spiele laufen gleichzeitig. Grüne Zeilen laufen gerade, der Balken zeigt, wie weit es noch bis zum Ziel ist, und die Kacheln oben sagen dir, wann alles fertig ist.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/de/achievements.webp"><img src="../../../docs/screenshots/de/achievements.webp" alt="Achievements" width="100%"></a><br>
<b>Achievements</b><br>
Sieh, wie viele Achievements jedem Spiel noch fehlen. Das Freischalten ist ab Werk aus; Tempo und Reihenfolge bestimmst du.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/de/free-packages.webp"><img src="../../../docs/screenshots/de/free-packages.webp" alt="Free Packages" width="100%"></a><br>
<b>Free Packages</b><br>
Findet kostenlose Steam-Pakete und holt sie im Hintergrund, innerhalb von Steams Limit. Die Filter rechts bestimmen, was du bekommst.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/de/statistics.webp"><img src="../../../docs/screenshots/de/statistics.webp" alt="Statistik" width="100%"></a><br>
<b>Statistik</b><br>
Deine gesamte Spielzeit mit Countdown bis zur nächsten Etappe, dein Rang und das Datum, an dem du sie ungefähr erreichst.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/de/designs.webp"><img src="../../../docs/screenshots/de/designs.webp" alt="Designs" width="100%"></a><br>
<b>Designs</b><br>
Zehn fertige Designs oder deine eigenen Farben. Ein Klick genügt, das Fenster ändert sich sofort.
</td>
</tr>
</table>

<sub>Klick auf ein Bild, um es groß zu sehen. Die Spiele und Zahlen auf den Bildern sind erfunden.</sub>
<!-- tour:end -->

## Ein Programm für den PC

Steam Idle Automation ist **ein Programm** für Windows, macOS und Linux, überall mit demselben Fenster.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Änderungsprotokoll | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Nur die zwei Update-Dateien `…-Python-Tkinter-…-Update.zip` tragen intern noch den alten Namen, damit Versionen bis 5.0.8 ihr Update finden. Tkinter selbst ist seit 4.7.0 weg.

**🧩 Ein Setup pro System:** Windows `…-Windows-Setup.exe` (animiert, wählt x64 oder ARM64 selbst), Linux `…-Linux-Setup.run` (animiert, wählt x86_64 oder ARM64 selbst, Start mit `sh <Datei>`) und macOS `…-macOS-Setup.dmg`. Alle Einzeldateien aus der Tabelle oben (Setups, Portables, Pakete) liegen in `…-All-Files.zip` auf der Release-Seite.

**🎒 Portable für Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (oder `-arm64-`) ist EINE Datei – ausführbar machen (`chmod +x` oder *Eigenschaften → Ausführen erlauben*) und doppelklicken, keine Installation. Auf dem Mac `…-macos-arm64-Portable.zip` entpacken und `SteamIdleAutomation.app` starten (beim ersten Mal: Rechtsklick → **Öffnen**, weil sie nicht von Apple signiert ist).

Das Programm sucht selbst nach Updates. Seit 3.6.8 aktualisiert es sich in Sekunden ohne Setup: Es lädt `…-Update.zip` im Hintergrund, und **⟳ Jetzt aktualisieren** tauscht sie ein, während laufende Spiele weiterlaufen.

**Das Flutter-Programm für den PC ist eingestellt:** Seine letzte Version ist v4.7.0 und bleibt auf [einer eigenen Seite](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app) verfügbar. Eine installierte Kopie läuft weiter, bekommt aber keine Updates mehr. Einstellungen und Fortschritt sind gemeinsam: Installiere das Programm aus diesem Release und mach einfach weiter. Die Handy-Apps bleiben und kommen mit jedem Release.

## Was es kann

- Lädt deine komplette Steam-Bibliothek sowohl über die Steam Web API (`IPlayerService/GetOwnedGames`) als auch aus deinem lokalen Steam-Client-Cache (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – inklusive ungespielter/kaum gespielter kostenloser Lizenzen, Apps und Werkzeuge, die die Web API weglässt.
- Startet pro Spiel einen unsichtbaren Hintergrundprozess. Dieser meldet sich über `steam_api64.dll` (Steamworks Flat API per `ctypes`) mit der AppID des Spiels bei Steam an, sodass Steam das Spiel als „läuft“ anzeigt und Spielzeit zählt.
- **Optional:** schaltet Achievements eines Spiels frei (**standardmäßig aus**) – mit einstellbarer Höchstzahl pro Spiel und Sekunden-Abstand zwischen jedem Unlock.
- Lässt jedes Spiel eine einstellbare Zeit laufen (Standard: 12 Stunden) und beendet es dann sauber.
- Bis zu 30 Spiele gleichzeitig (Steam-Limit: 32), einstellbar.
- Überspringt bereits erledigte Spiele (der Fortschritt wird gespeichert, du kannst also abbrechen und später weitermachen), Spiele über einer Spielzeitgrenze und eine Ausschlussliste (standardmäßig Multiplayer-/Anti-Cheat-Spiele wie CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege und GTA V).
- **🎁 Free Packages:** Durchsucht kostenlose Steam-Pakete mit detaillierten Filtern (**ALLE Pakete**, **Alle ohne Demos**, **Ohne Demos + Achievements**, eigene Typ-/Feature-Filter oder eingefügte **SteamDB**-SubID-Listen), fügt Pakete im Hintergrund hinzu und zählt dabei Steams Aktivierungslimit mit (etwa 30 pro 90 Minuten, einstellbar) (ohne Browser-Tab-Pause) und reicht jedes neue Spiel sofort an die Listen von Spielzeit und Achievements weiter (die startest du selbst in ihren Tabs).
- Räumt bei nicht installierten Spielen automatisch leere `steamapps/shadercache/<AppID>`-Ordner und verwaiste Registry-Einträge auf (ohne echt installierte Spiele anzufassen), inkl. Ein-Klick-Buttons **Steam-Reste jetzt aufräumen** und **Steam neu starten**.
- Live-Log-Fenster, Statuszeile, Einstellungen in `config.json`, Start per Doppelklick auf `start.bat`.

## Voraussetzungen

- Windows 10 oder 11 (64-Bit)
- Der Steam-Client, gestartet und angemeldet *(zum Idlen und Achievements-Freischalten immer erforderlich; dein Steam-Passwort oder Steam Guard wird niemals benötigt)*
- *(Optional, empfohlen für höchste Genauigkeit)* Ein Steam-Web-API-Key und deine SteamID64 – siehe Vergleich unten
- *(Nur bei Start aus dem Quellcode statt per `.exe`)* [Python 3.10 oder neuer](https://www.python.org/downloads/) (bei der Installation **„Add python.exe to PATH“** anhaken)
- `steam_api64.dll` wird **automatisch** in deinen installierten Steam-Spielen gefunden (du kannst sie bei Bedarf weiterhin manuell neben das Programm kopieren; sie ist **nicht** in diesem Repository enthalten, weil sie Valve gehört)

## Lokal-Modus (ohne API-Key) vs. Steam Web API-Key

| Punkt | ⚡ Nur lokaler Steam-Client (ohne Key) | ✔ Steam Web API-Key + lokaler Cache *(empfohlen)* |
|---|---|---|
| **Einrichtung** | Keine – startet sofort, erkennt Account automatisch aus `loginusers.vdf` | Kostenloser Key unter <https://steamcommunity.com/dev/apikey> (kein eingeschränktes Konto) |
| **Privates Steam-Profil** | ✅ Funktioniert auch bei privaten Spieldetails | ❌ Erfordert *Spieldetails → Öffentlich* |
| **Bibliothek** | Alle lokal gecachten Spiele, kostenlose Lizenzen, Apps & Tools (`packageinfo.vdf` / `appinfo.vdf`) | Komplette Web API + lokaler Cache kombiniert (kein Titel fehlt) |
| **Spielzeit-Genauigkeit** | Lokale Spielzeiten auf **diesem PC** (`localconfig.vdf`) | ✅ Echte **Cloud-Spielzeiten** über alle PCs / Steam Deck |
| **Achievement-Stand vorab** | Nur für Spiele im lokalen `appcache/stats/*.bin`-Cache (andere zeigen `?`) | ✅ Exaktes `freigeschaltet / gesamt` für **alle** Spiele (~3 Sek.), überspringt 100-%-Spiele sofort |
| **Idlen & Freischalten** | ✅ 100 % identisch (über laufenden Steam-Client + `steam_api64.dll`) | ✅ 100 % identisch (über laufenden Steam-Client + `steam_api64.dll`) |

## Installation (Schritt für Schritt)

1. **Herunterladen:** Öffne [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) und wähle eine der beiden Varianten:
   - **Windows-Programm:** `SteamIdleAutomation-v…-Setup.exe` (Installer) oder `…-Portable.exe` (einzelne Datei), oder
   - **Quellcode-ZIP** – entpacken und `start.bat` mit Python starten.
   *(Standardmäßig teilen sich alle Varianten `Dokumente\Steam Idle Automation` für Einstellungen und Fortschritt – unter **Einstellungen** kannst du jederzeit auf Programmordner/Portable, `AppData` oder einen eigenen Ordner wechseln.)*
2. **Sofort starten (ohne API-Key):** Achte darauf, dass Steam läuft und angemeldet ist, und starte **Steam Idle Automation** – deine lokale Steam-Bibliothek lädt sofort automatisch.
3. *(Optional, für höchste Cloud-Genauigkeit)* **API-Key eintragen:** Öffne <https://steamcommunity.com/dev/apikey>, melde dich an, trage `localhost` als Domänenname ein und klicke auf **Registrieren**. Trag den Key unter **Einstellungen** ein (die 17-stellige SteamID64 wird automatisch erkannt oder steht bei Steam unter **Kontodetails**) und klicke auf **Speichern**.
4. **Loslegen:** Prüfe mit **Test (2 Min.)**, ob Steam das Spiel als laufend anzeigt, schalte oben zwischen **⏱ Spielzeit** und **🏆 Achievements** um und klicke auf **▶ Start**. Du kannst das Fenster jederzeit schließen – laufende Spiele werden sauber beendet, und beim nächsten Start geht es dort weiter, wo du aufgehört hast.

## 📱 Handy-Fernbedienung (neu in 3.0.0)

Steuere das Programm aus dem Browser deines Handys – ohne App Store, ohne Konto, ohne Cloud.

1. **Am PC:** *Einstellungen → Handy-Fernbedienung* → einschalten. Ein QR-Code und ein 8-stelliger Kopplungscode erscheinen.
2. **Am Handy (gleiches WLAN):** QR-Code mit der Kamera scannen. Beim ersten Start fragt Windows nach der Firewall – *Zugriff zulassen* klicken.
3. **Wie eine App:** iPhone: *Teilen → Zum Home-Bildschirm*; Android: *App installieren*.

Du bekommst die Übersicht mit Fortschritt und Restzeit, Start/Stopp für ⏱ Spielzeit, 🏆 Achievements und 🎁 Free Packages, die Listen mit Suche, einzelne Spiele per Tipp, die Zahl paralleler Spiele, das Protokoll und Meldungen (Spiel hat sein Ziel erreicht, Pakete hinzugefügt, Lauf fertig).

- **Unterwegs:** [Tailscale](https://tailscale.com/) auf PC und Handy installieren und die mit *Tailscale* markierte Adresse (100.x.x.x) nehmen.
- **Sicherheit:** standardmäßig aus. Jede Anfrage braucht den Kopplungscode, 10 falsche Codes sperren die Adresse für eine Minute, *Neuer Code* trennt alle Handys. Achievements starten erst nach einer Bestätigung am Handy.
- **Verschlüsselung (neu in 3.2.1):** Die Verbindung ist HTTPS mit einem Zertifikat, das der PC selbst erstellt; die Handy-App prüft dessen Fingerabdruck aus dem QR-Code, also kann niemand dazwischen mitlesen oder sich als PC ausgeben. *Neues Zertifikat*: *nie*, *bei jedem Programmstart* oder *alle X Tage/Wochen* – gekoppelte Handys übernehmen es selbst. Ein Browser warnt einmal pro Zertifikat (selbst erstellt); das ist normal.
- **Entwickler:** Die API für eine spätere native App steht in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Handy-App für Android und iPhone (neu in 3.0.8)

Eine echte App statt der Browserseite – dieselben Funktionen, dazu QR-Scanner, mehrere PCs und Benachrichtigungen im Hintergrund. Eine native App je Handy: Kotlin mit Googles Material 3 Expressive auf Android, SwiftUI mit Liquid Glass auf dem iPhone (`mobile/`); jedes Release liefert sie mit derselben Versionsnummer wie das PC-Programm.

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` aus dem Release laden, öffnen, einmal *Unbekannte Apps installieren* erlauben. Updates installieren sich über die alte Version.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` laden und mit [Sideloadly](https://sideloadly.io/) und deiner eigenen Apple-ID (kostenlos) installieren. Apple lässt solche Apps 7 Tage laufen; Sideloadly erneuert sie automatisch, solange es am PC läuft.
- **Koppeln:** am PC *Einstellungen → Handy-Fernbedienung* einschalten, in der App *PC hinzufügen → QR-Code scannen* tippen.
- **Benachrichtigungen – direkt aus der Handy-App (4.7.5):** Die Handy-App hält ihre eigene Leitung zum PC, zu Hause direkt und unterwegs über dein eigenes Postfach. Android zeigt dafür eine kleine stumme Meldung, die du ausblenden kannst. Du wählst, was gemeldet wird. Echter Push braucht ein bezahltes Apple-Entwicklerkonto und einen Schlüssel in deinem eigenen Cloudflare-Postfach. Bis dahin entscheidet iOS, wann die App nachsehen darf, eine Meldung kann also später kommen.
- **Push-Meldungen aufs Handy (4.3.1):** Ein Spiel hat sein Ziel erreicht, alles ist fertig, etwas wurde gestoppt, neue Gratis-Pakete sind da. Die Meldung erreicht dich jetzt auch unterwegs, ohne dass die Handy-App läuft. Apple erlaubt für Apps, die mit Sideloadly installiert wurden, keinen Push. Deshalb empfängt die kostenlose App *ntfy* (iPhone und Android) die Meldungen. Einschalten, den privaten Kanal einmal in ntfy eintragen, Test schicken.

## 🤖 KI-Assistenten (MCP) (neu in 3.5.3)

Frag eine KI nach deinem Idlen, statt dich durch Listen zu klicken: *„Wie weit ist meine Bibliothek?“*, *„Welche 10 Spiele sind fast fertig?“*, *„Warum pausiert Free Packages?“*, *„Wie funktioniert das Preis-Ziel?“* – und, wenn du es erlaubst, *„Stopp die Spielzeit“*.

Das Programm spricht **MCP** (Model Context Protocol), den offenen Standard, den Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio und viele mehr verstehen. Eine Schnittstelle für jede KI – keine braucht eine eigene.

1. *Einstellungen → KI-Assistenten (MCP) → KI-Assistenten erlauben.*
2. Auf **Claude verbinden** → **Erweiterung in Claude öffnen** klicken und in Claude *Installieren* bestätigen. Andere KI-App: **Andere KI-Apps…**, App wählen und den angezeigten Text kopieren.
3. Das Fenster zeigt drei Lampen; die dritte wird grün, sobald Claude da war. Frag Claude: *„Wie weit ist meine Steam-Bibliothek?“*

- **Immer (nur lesen):** Stand aller drei Modi mit Restzeit · die großen Listen (Tausende Spiele) nach Name, Status, Fortschritt, Stunden oder offenen Achievements durchsuchen · Statistik einer Liste · ein Spiel überall finden · das Protokoll (Geheimnisse gefiltert) · Ereignisse (Lauf fertig, Ziel erreicht, Pakete dazu) · dieses Handbuch in 17 Sprachen.
- **Nur mit *Steuern erlauben*:** Spielzeit, Achievements und Free Packages starten/stoppen · Bibliothek neu laden · Spiele gleichzeitig · ein Spiel starten/stoppen. Achievements brauchen zusätzlich dein *Ja* im Chat: Die KI muss vorher fragen.
- **Standardmäßig aus.** Steuern ist ein zweiter, eigener Schalter (fragt einmal nach).
- Lauscht **nur auf 127.0.0.1** – nichts in deinem Netzwerk oder im Internet kommt heran.
- Gibt nie den Steam-Web-API-Schlüssel, Login-Cookies, den Handy-Code oder dessen Geheimnis heraus. Protokollzeilen werden gefiltert.
- 📖 [Wiki: KI-Assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Kommandozeile & Server-Modus (neu in 3.9.8)

Starte, stoppe und beobachte alles per Textbefehl, oder lass das Programm ganz ohne Fenster laufen, zum Beispiel auf einem Heimserver. Steam muss dort laufen und angemeldet sein. Benutzen kann das nur dieser Computer mit deinem Benutzerkonto.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker-Image:** `ghcr.io/rheinwolf/steam-idle-automation:server` mit Steam und einem Browserfenster zum Anmelden. Anmelden musst du dich selbst. Anmeldung und Idlen im Container sind noch nicht mit einem echten Konto getestet.
- 📖 [Wiki: Kommandozeile & Server-Modus](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Command-Line-and-Server)

## Fahrplan

| Version | Inhalt | Status |
|---|---|---|
| 0.1.0 | Projektgerüst, Lizenz, Dokumentation, Übersetzungen | ✅ |
| 0.1.1 | Fix: Release-Workflow für das SHA-256-Repository | ✅ |
| 0.2.0 | Hintergrund-Worker (`steam_api64.dll` per `ctypes`, mehrere SDK-Versionen, optionale Achievements) | ✅ |
| 0.3.0 | Tkinter-Oberfläche, Bibliothek laden, Filter, Warteschlange, Fortschrittsdatei, `start.bat` | ✅ |
| 0.4.0 | Modernes dunkles Design mit Live-Übersicht: laufende Spiele, Restzeit, Fortschrittsbalken | ✅ |
| 0.5.0 | Ziel-Spielzeit: jedes Spiel läuft nur bis knapp über das Ziel, die kürzesten zuerst | ✅ |
| 0.6.0 | Modus „Nur Achievements“: Achievements freischalten ohne Spielzeit zu sammeln | ✅ |
| 0.7.0 | Ganze Bibliothek: kostenlose Lizenzen, installierte Apps/Werkzeuge, eigene AppIDs, Filter, Fortschritt über die ganze Bibliothek | ✅ |
| 0.8.0 | Vollständige lokale Steam-Bibliothek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatische `steam_api64.dll`-Suche, Portable- & Installer-`.exe` | ✅ |
| 0.8.1 | Fix: Windows-Release-Kurztest in GitHub Actions | ✅ |
| 0.8.2 | Fix: Achievements mit Steam-SDK-1.35–1.49-DLLs (über ISteamClient) | ✅ |
| 0.9.0 | Achievement-Tempo (Max. pro Spiel & Abstand in Sek.) und auswählbarer gemeinsamer Speicherort (`Dokumente\Steam Idle Automation`) | ✅ |
| 0.10.0 | Vollständige Achievements-Übersicht (`freigeschaltet / gesamt`, Fortschrittsbalken, offene & fertige Spiele, Live-Updates) | ✅ |
| 0.10.1 | Start-Knopf kennt den aktuellen Modus, Vorschau des Achievement-Tempos | ✅ |
| 0.11.0 | Eigenes `Spiele gleichzeitig` für Achievements (Standard 1), unabhängig von Spielzeit | ✅ |
| 0.12.0 | Optionaler API-Key (sofortiger Lokal-Modus + Vor-/Nachteile-Vergleich, Hybrid-Modus bleibt bei Key aktiv) | ✅ |
| 0.13.0 | Automatisches Aufräumen von Steam-Resten (leerer Shader-Cache & Registry bei nicht installierten Spielen), UI-Hinweis & Steam-Neustart per Klick | ✅ |
| 0.14.0 | **🎁 Free Packages & Automatik-Pipeline:** Detaillierte Suche & Filter (ALLE / ohne Demos / Achievements / SteamDB-Import) → Hinzufügen (50/Std.-Hintergrund-Loop) → Reload → Achievements → Spielzeit | ✅ |
| 0.15.0 | **🎁 Free-Packages-Live-Übersicht & Sortierung nach meisten Achievements:** 6-Spalten-Live-Tabelle mit Grund/Detail, `🏆 Meiste Achievements zuerst`, CookieJar-Fix, Session-Test & zuverlässige Cooldown-Erkennung | ✅ |
| 0.16.0 | **🎁 Free Packages unter Übersicht, aufgeräumte Einstellungen & Cooldown-Auto-Test:** Kompakte Übersicht & Filter als 3. Reiter unter Übersicht (`⏱` / `🏆` / `🎁`), Web-Session & Pipeline in den Einstellungen, einstellbarer 60-Sek.-Cooldown-Test & Neustart von vorne | ✅ |
| 0.17.0 | **Gemeinsamer 32-Slot-Pool, getrenntes Start/Stop, `0 = aus` / Endlos-Modus & Live-Stream für ALLE Free Packages + Cache:** Unabhängige Runner für Spielzeit, Achievements & Free Packages inkl. `32/32`-Warnung, Extras-Checkbox entfernt, Echtzeit-Stream & `free_cache.json` ohne `x/50`-Grenze | ✅ |
| 0.18.0 | **Lernende ETA in allen 3 Modi (`eta_stats.json`):** Restdauer & Fertig-Zeitpunkt für Spielzeit, Achievements & Free Packages (mit grober Startschätzung & mehrtägiger Rhythmus-Kalibrierung, die immer genauer wird) + Live-Scan-ETA | ✅ |
| 0.19.0 | **Virtualisierte Komplett-Listen (`VirtualTable`, 60 FPS für 66.000+ Einträge):** Altes 450-Zeilen-Limit entfernt – alle geladenen Free Packages inkl. `#`-Rangspalte & Live-Zeilenbereich scrollbar + virtualisierte Spielzeit-/Achievement-Tabelle & `packageinfo.vdf`-Cache | ✅ |
| 0.20.0 | **Auto-Aktualisierung (Start & im Lauf) + Standby-Modus:** Lädt beim Start immer frisch, aktualisiert im Lauf regelmäßig (Standard 3 Min.) sowie direkt nach Free-Packages-Claims und wartet nach Abschluss in **⏸ Standby** auf neue Spiele bis zum manuellen Stop | ✅ |
| 0.21.0 | **Ausfallsicherer 100-%-Free-Packages-Scanner:** Automatisches `HTTP 429`-Abwarten mit Live-Countdown & adaptivem Tempo sowie Auto-Retry bei `5xx` / Timeouts / `IncompleteRead` & leeren Zwischenseiten, damit Scans über 10.000–66.000+ Pakete ohne Abbruch bis 100 % durchlaufen | ✅ |
| 0.22.0 | **Zeilenmarkierung + Doppelklick auf Steam-Seite, Worker-UTF-8-Fix & 100-%-Scan:** Klick markiert ganze Zeile, Doppelklick (`Enter`) öffnet Steam-Store-Seite; `cp1252`-Crash im Worker behoben; deterministischer `Released_DESC`-Scan ohne ~30-%-Relevanz-Duplikate + nicht-blockierende Session-Warnung | ✅ |
| 0.23.0 | **Integrierter Steam-Mini-Browser-Login & automatische 24-Std.-Erneuerung (`steam_login.py`):** Ein-Klick-Button `🌐 Steam-Login` (Edge/Chrome/Brave) liest & prüft `sessionid` + `steamLoginSecure` automatisch ohne F12-DevTools + stille 24-Std.-Erneuerung im Hintergrund | ✅ |
| 0.23.1 | **Mini-Browser Windows-11-Edge-Fix:** Behebt vorzeitigen Abbruch durch Edges Compat-Layer-Relaunch (`--edge-skip-compat-layer-relaunch`), überwacht Fenster direkt per CDP, schließt sauber über `Browser.close` ohne Altprozesse und leitet auf Steam-Store-Startseite um | ✅ |
| 0.24.0 | **Einstellbares fortlaufendes Debug-Protokoll (`debug_log.py`):** 3 wählbare Stufen (**Aus** / **Nur Wichtiges** / **Komplett ALLES** inkl. `worker --debug`, HTTP/CDP/Pool/Crash-Hooks) in einer fortlaufenden `steam_idle.log` mit Leerzeilen-Trenner bei jedem Neustart, automatischer Geheimnis-Schwärzung & schneller **📜 Protokoll**-Toolbar | ✅ |
| 0.25.0 | **Cooldown-sicheres 3×-Auto-Überspringen & klickbare „Übersprungen“-Detail-Liste:** Überspringt einzelne nicht einlösbare / regional gesperrte Free Packages automatisch nach 3 bestätigten Einzel-Ablehnungen (mit rotierenden Cooldown-Probes), speichert alle Gründe in `claimed_free.json` und macht **`X übersprungen ↗`** unter **Hinzugefügt** anklickbar (Filter, Suche, Steam-Link & **↻ Erneut versuchen**) | ✅ |
| 0.25.1 | **Dauerhaft sichtbare, größere & kontrastreiche Scrollbalken:** 10-%-Mindesthöhe (`virtual_table.py`) auch bei 25.000–100.000+ Zeilen (nie wieder 1-px-Strich), breiter (~19 px) stahlblauer Steam-Stil mit Griff-Linien, vorrangige Rechts-Verankerung und dauerhafter Scrollbalken im **📜 Protokoll**-Tab | ✅ |
| 0.26.0 | **Rechtsklick-Kontextmenü zum manuellen Überspringen:** Rechtsklick auf jedes Paket in **🎁 Free Packages** bietet **⏭ Paket überspringen** (bzw. rückgängig), Steam-Link & ID-Kopie – wirkt sofort auch im laufenden Cooldown und steht als **👤 Manuell übersprungen** in **`X übersprungen ↗`** | ✅ |
| 0.26.1 | **Zufälliger Gesamtlisten-Kontrolltest gegen 3+ gesperrte Pakete in Folge:** Prüft vor einem Cooldown bei 3× `HTTP 500` bis zu 2 frische Zufallspakete aus dem gesamten Katalog (auch bei 10+ gesperrten Spielen ganz oben kein Hängenbleiben; Cooldown-Probes ebenfalls zufällig) | ✅ |
| 0.26.2 | Fehlgeschlagene Zufallstests springen an ihren alten Platz zurück (keine hängenden grünen Zeilen), klarere Tabellenfarben | ✅ |
| 0.27.0 | Wählbare Achievements-Reihenfolge (7 Modi + Live-Neumischen) | ✅ |
| 0.27.1 | Achievements-Tabelle entspricht 1:1 der Start-Warteschlange, Rechtsklick „erneut prüfen“ | ✅ |
| 1.0.0 | Plattformübergreifende stabile Version: Windows x64, macOS Apple Silicon, Linux x86_64 und ARM64 | ✅ |
| 1.1.0 | Dunkle Windows-Titelleiste, saubere Auswahllisten, Rechtsklick-Start/-Hinzufügen einzelner Einträge | ✅ |
| 1.2.0 | Free Packages schieben neue Spiele live in Spielzeit und Achievements | ✅ |
| 1.2.1 | Fix: Schließen eines maximierten Fensters klickt nicht mehr ins Fenster dahinter | ✅ |
| 2.0.0 | Neue Ausgabe: native Flutter/Dart-Desktop-App | ✅ |
| 2.1.0 | Flutter-Ausgabe: alle Funktionen der Python-App, dazu Regressionstests | ✅ |
| 2.2.0 | Flutter-Ausgabe: alle Einstellungen, Cover-Cache, vollständiges Debug-Protokoll und Windows-Installer | ✅ |
| 2.3.0 | Free Packages: Live-Statistik, Scan-Einstellungen direkt vor Ort, 8 Sortierungen | ✅ |
| 2.3.1 | Free-Packages-Liste repariert: Achievements, Sortierung, Pausengründe, Namen, AppID und Auswahl | ✅ |
| 2.4.0 | Flutter: Einstellungen, die nur gespeichert wurden, wirken jetzt wirklich, Sicherheitsfragen, „Liste zeigen“ und „Sitzung testen“ | ✅ |
| 2.5.0 | Flutter: Rechtsklick-Menüs, komplette Übersprungen-Liste, Erklärtexte, eigener Datenordner, Store-Scan-Reihenfolge | ✅ |
| 2.6.0 | Flutter-App auf Englisch und Deutsch mit Sprachumschalter | ✅ |
| 2.7.0 | Python-App: Reihenfolge der Free-Packages-Liste, Status-Reiter und klickbare Kacheln | ✅ |
| 2.7.1 | Spiele, die Steam ablehnt, werden im Achievements-Lauf übersprungen | ✅ |
| 2.7.2 | Getrennte Installer für Python und Flutter, richtige Versionsangaben | ✅ |
| 2.8.0 | Python/Tkinter und Flutter/Dart werden zwei eigenständige Programme | ✅ |
| 2.8.1 | Die ganze Bibliothek wird wieder gefunden (Steams neuer aufgeteilter appinfo-Cache) | ✅ |
| 2.9.0 | Spielzeit-Reihenfolge (wenigste Restzeit zuerst) und zuverlässiger Stopp am Ziel | ✅ |
| 2.9.1 | Eine Liste in Startreihenfolge, Achievements-Reiter, Flutter Portable als eine EXE | ✅ |
| 3.0.0 | 📱 Handy-Fernbedienung für beide Programme | ✅ |
| 3.0.1 | Kombi-Setup für beide Programme; jedes Setup ist auch der Updater | ✅ |
| 3.0.2 | Ein Suchfeld in jeder Tabellenspalte | ✅ |
| 3.0.3 | Steams echtes Limit für Gratis-Lizenzen, HTTP-403-Fix, alle 84 Ergebniscodes | ✅ |
| 3.0.4 | Portable-Versionen für Linux (AppImage) und macOS (ZIP) | ✅ |
| 3.0.5 | Eigene Spiele aus dem Steam-Konto, Vorabprüfung vor dem Hinzufügen, Ignorieren-/Wunschlisten-Filter | ✅ |
| 3.0.6 | Geschützte Achievements werden übersprungen, Rückerstattungsschutz | ✅ |
| 3.0.7 | Steam-Login-Cookies in der Windows-Anmeldeinformationsverwaltung | ✅ |
| 3.0.8 | 📱 Handy-App für Android und iPhone | ✅ |
| 3.0.9 | Free Packages: nur Gratis-Aktionen, Demos wirklich aus | ✅ |
| 3.1.0 | Achievement-Ansicht pro Spiel: einzelne Achievements freischalten oder sperren | ✅ |
| 3.1.1 | Natürliches Freischalten: häufigste zuerst, zufällige Pausen | ✅ |
| 3.1.2 | Wächter-Modus: holt zeitlich begrenzte Gratis-Aktionen automatisch | ✅ |
| 3.1.3 | Gratis-Lizenzen aufräumen | ✅ |
| 3.1.5 | Sammelkarten farmen | ✅ |
| 3.1.6 | Idlen pausiert, während du selbst spielst | ✅ |
| 3.1.7 | Nutzt Steams eigene steamclient64.dll | ✅ |
| 3.1.8 | Viele Steam-Keys auf einmal einlösen | ✅ |
| 3.1.9 | Wunschliste und Angebots-Alarm | ✅ |
| 3.2.0 | Speicherplatz und Installationen | ✅ |
| 3.2.1 | Verschlüsselte Handy-Fernbedienung (TLS mit Zertifikats-Pinning) | ✅ |
| 3.2.2 | Spielstand-Verwaltung | ✅ |
| 3.2.3 | Laufende Spiele zeigen den aktuellen Lauf nicht mehr doppelt | ✅ |
| 3.2.4 | Optionales Aufräumen der Bibliothek, klügeres Aufräumen der Gratis-Lizenzen | ✅ |
| 3.2.5 | Klügere mehrstufige Restzeit-Schätzung, die deinen Rhythmus lernt | ✅ |
| 3.2.6 | Zertifikate aus bewährten Bibliotheken (keine eigene Kryptografie) | ✅ |
| 3.2.7 | Idle-Ziel „Preis pro Stunde“ | ✅ |
| 3.2.8 | Geprüfte Updates, sicherere Handy-Fernbedienung, Code-Scan geprüft | ✅ |
| 3.2.9 | Statistik-Dashboard mit Kontowert | ✅ |
| 3.3.0 | Community-Standards, Vorlagen und ein Wiki in 17 Sprachen | ✅ |
| 3.3.1 | Free Packages laufen nach einem Internetausfall weiter | ✅ |
| 3.3.3 | Vollständiges Wiki: 12 Seiten in 17 Sprachen | ✅ |
| 3.3.4 | Autostart mit dem PC, Fortsetzen nach Neustart, Offline-Alarm am Handy | ✅ |
| 3.3.5 | DLC und Mods ohne ihr Basisspiel werden erkannt | ✅ |
| 3.3.6 | Kostenlose Basisspiele zuerst, kostenpflichtige übersprungen, „Übersprungene erneut versuchen“ repariert | ✅ |
| 3.3.7 | Geschützte Achievements erneut versuchen, Neu-laden-Dialog für Free Packages | ✅ |
| 3.3.8 | Free-Packages-Cache lesbar gespeichert (ein Eintrag pro Zeile) | ✅ |
| 3.3.9 | Geschützte Achievements erneut versuchen per Menü im eigenen Reiter | ✅ |
| 3.4.0 | Ehrliche Zähler beim Suchen, Dialoge öffnen sich über dem App-Fenster | ✅ |
| 3.4.1 | Ein klarer Grund für jede Store-Seite ohne Gratis-Lizenz | ✅ |
| 3.4.2 | Setup schließt das laufende Programm zuerst, behält die Desktop-Verknüpfung, Design-Alpha-Look | ✅ |
| 3.4.3 | Early Access wird erkannt, Steam entscheidet über das Aktivierungslimit | ✅ |
| 3.4.4 | Design-Alpha-Setup zeigt eine Live-Liste der kopierten Dateien | ✅ |
| 3.4.5 | Absturzsicheres Speichern in beiden Apps, Release-Sperre | ✅ |
| 3.4.6 | Pakete werden in der Reihenfolge der Liste hinzugefügt | ✅ |
| 3.4.7 | Jedes Release baut genau den Commit, der es gestartet hat | ✅ |
| 3.4.8 | Kein falsches „Sitzung abgelaufen“ an Steams Limit | ✅ |
| 3.4.9 | Einstellungsseite in bis zu drei Spalten auf breiten Bildschirmen | ✅ |
| 3.5.0 | Gesamt-Restzeit für alle drei Modi | ✅ |
| 3.5.1 | Kombiniertes Ziel, Ziel während des Laufs live ändern | ✅ |
| 3.5.2 | Achievement-Zählung wie im Steam-Profil (abschaltbar) | ✅ |
| 3.5.3 | 🤖 KI-Assistenten (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … können das Programm lesen und (optional) steuern | ✅ |
| 3.5.4 | „Claude Desktop verbinden“ findet den neuen Claude-Datenordner | ✅ |
| 3.5.5 | Läuft neben der Uhr weiter (Tray-Symbol mit Übersicht), merkt sich das Fenster | ✅ |
| 3.5.6 | Steam-Profil-Prüfung in den Einstellungen erklärt und neu startbar; Profil-Zahl korrigiert | ✅ |
| 3.5.7 | Fahrplan wieder vollständig, jedes Release wird ein GitHub-Deployment | ✅ |
| 3.5.8 | Windows-.exe mit eigenem Bootloader und Datei-Infos (Hersteller Rheinwolf), weniger Defender-Fehlalarme | ✅ |
| 3.5.9 | Jedes Release bekommt auch sein Package; alte Releases als Deployments nachgetragen | ✅ |
| 3.6.0 | Jede JSON-Datei lesbar und sortiert A–Z / 0–∞, neue Einträge an ihrem Platz | ✅ |
| 3.6.1 | Native Windows-ARM64-Downloads für beide Programme (Steam-Worker bleibt x64) | ✅ |
| 3.6.2 | Ganzen Steam-Katalog cachen (aktualisieren / neu erstellen) und eigener Cache-Ordner | ✅ |
| 3.6.3 | Katalog erfasst jede App (Demos, DLC, Mods …) mit Store-Angaben und Statistik-Fenster | ✅ |
| 3.6.4 | Ein gemeinsames Änderungsprotokoll: gemeinsame Änderungen nur einmal | ✅ |
| 3.6.5 | Handy-Kopplung mit Windows verschlüsselt, Einmal-Codes, PC wird wiedergefunden, eigenes TOTP-Passwort, App-Startbildschirm | ✅ |
| 3.6.6 | Flutter-Fix: Verschlüsseln alter Einstellungen blockiert config.json nicht mehr | ✅ |
| 3.6.7 | Ein animiertes Windows-Setup für beide Programme (x64/ARM64), Einzeldateien in einer ZIP | ✅ |
| 3.6.8 | Update in Sekunden ohne Installer: Download im Hintergrund, ein Klick, laufende Spiele laufen weiter | ✅ |
| 3.6.9 | Flutter-Programm auf Linux und macOS, je ein Setup für Linux (.run) und macOS (.dmg) | ✅ |
| 3.7.0 | Steam-Anmeldung übersteht Updates, Login-Fenster schließen klemmt den Knopf nicht mehr | ✅ |
| 3.7.1 | Steam-Profil-Prüfung umfasst wieder den ganzen Katalog (Zahlen zuerst, 429 bremst) | ✅ |
| 3.7.2 | Steams eigene steamclient64.dll ist überall Standard (Spiel-DLL = Debug-Option) | ✅ |
| 3.7.3 | Jedes Deployment nennt seine Version, keine Lücken mehr | ✅ |
| 3.7.4 | Alle Caches in einer SQLite-Datei (steam_cache.db), Cache-Verwaltung in den Einstellungen | ✅ |
| 3.7.5 | Vollständiges Windows-Release von 3.7.4 (Flutter-Tests auch unter Windows) | ✅ |
| 3.7.6 | Immer die neueste SQLite in beiden Programmen, Version in der Cache-Verwaltung | ✅ |
| 3.7.7 | Cache-Verwaltung live und korrekt, Free-Packages-Cache mit allen Arten | ✅ |
| 3.7.8 | Vorab-Windows-Setup für jeden Pull Request (vor dem Release testen) | ✅ |
| 3.7.9 | AES-256-Verschlüsselung aller Geheimnisse auf jedem System + Umzugspaket (Argon2id) | ✅ |
| 3.8.0 | Statistik- & Achievement-Editor (Werte ändern wie SAM/SGI, Sicherungen, 20 Optionen) | ✅ |
| 3.8.1 | Idle-Zeitpläne: wann jede Funktion laufen darf (Regeln, pro Funktion, Zeitraum) | ✅ |
| 3.8.2 | Spielstände außerhalb der Steam Cloud aus der Ludusavi-Datenbank | ✅ |
| 3.8.3 | Python-Oberfläche in 17 Sprachen, folgt der Systemsprache | ✅ |
| 3.8.4 | Savegame-Editor (JSON/INI/XML/plist/SQLite/Registry/Hex, Sicherung vor jeder Änderung, 22 Optionen) | ✅ |
| 3.8.5 | Native iPhone-App mit Liquid Glass (iOS 26), neue App-Symbole, 26 Design-Optionen | ✅ |
| 3.8.6 | Flutter-Oberfläche in 17 Sprachen, folgt der Systemsprache | ✅ |
| 3.8.7 | Fix: Python-Fenster fror bei „Update suchen“ ein | ✅ |
| 3.8.8 | Fix: Free Packages zeigt keine unveröffentlichten („Demnächst“) Spiele mehr | ✅ |
| 3.8.9 | Cache & Steam-Katalog an einem Platz, Profil-Prüfung fängt nicht mehr bei der Bibliothek neu an | ✅ |
| 3.9.0 | Eigener Reiter Spielstände: ganze Bibliothek durchsuchen, Spielstände mit einem Klick bearbeiten, sichern oder öffnen; Rechtsklick → Spielstand bearbeiten | ✅ |
| 3.9.1 | Fix: Mausrad scrollte das Fenster hinter einem Dialog mit | ✅ |
| 3.9.2 | Reiter Store-Suche: ganzer Steam-Katalog, Filter, Vorlagen, Bibliotheksspiele ausblenden | ✅ |
| 3.9.3 | Update-Fenster zeigt gemeinsame Änderungen; Ein-Klick-Update auch bei Installation für alle Benutzer | ✅ |
| 3.9.4 | Free Packages: Feinfilter nach Bewertung, Tags und Sprache, Playtests, Pause beim Spielen | ✅ |
| 3.9.5 | Idlen pausiert, während du auf einem anderen Gerät spielst (z. B. Steam Deck) | ✅ |
| 3.9.6 | Sammlungen füllen sich nach Regeln von selbst (Demos, 100 %, Genre, Tags, Bewertung …), mit Vorschau und Backup | ✅ |
| 3.9.7 | Freischalt-Tempo wie durchgespielt: Reihenfolge und Pausen aus weltweiten Quoten oder dem öffentlichen Profil eines Freundes | ✅ |
| 3.9.8 | Kommandozeile und Server-Modus ohne Fenster, dazu ein Docker-Image mit Steam | ✅ |
| 3.9.9 | KI-Assistenten auch im Flutter-Programm; echtes Claude-Plugin in jedem Release; Verbinden-Fenster mit Lampen | ✅ |
| 4.0.0 | Spielstände im Klartext, Cheat-Menü für 20 Spiele, Mods aus dem eigenen GitHub-Repository (nur Offline-Spiele) | ✅ |
| 4.0.1 | Neues Python-Fenster (Qt) mit Designs, Farbumlauf und flüssigem Scrollen; das klassische Fenster bleibt erreichbar | ✅ |
| 4.0.2 | Zwischen eigenen Steam-Konten ohne Passwort wechseln; jedes Konto mit eigenen Listen und Einstellungen | ✅ |
| 4.0.3 | Ein animiertes Setup für Linux: beide Programme, x86_64 und ARM64 in einer Datei | ✅ |
| 4.0.4 | Sammelkarten, Inventar und Community-Markt in einem Fenster: Preise, Edelstein-Werte, fehlende Karten, Verkaufen nur nach deinem Ja | ✅ |
| 4.0.5 | Helfer für Steam-Events: was der Sale gratis gibt, was noch offen ist, Termine und Erinnerungen; Entdeckungsliste auf Wunsch | ✅ |
| 4.0.6 | Screenshots verwalten (sichern, zurückholen, exportieren, hinzufügen) und Workshop-Dateien samt Resten deinstallierter Spiele | ✅ |
| 4.0.7 | Idle-Ziel „so lange, wie man zum Durchspielen braucht“ (IGDB oder eigene Zeiten) mit Spalte in der Bibliothek | ✅ |
| 4.0.8 | Schnellste 100 % in der Bibliothek, Anleitungssuche für jedes Achievement, Diagramm deiner Freischaltungen | ✅ |
| 4.0.9 | Freie Achievement-Plätze für Spielzeit nutzen | ✅ |
| 4.1.0 | Flutter-Programm: nach einem Update sofort bedienbar, laufende Spiele bleiben sichtbar, Fenster öffnet auf dem richtigen Monitor | ✅ |
| 4.1.1 | Fehlende Spielbilder von Steam und SteamGridDB, Bilder in der Python-Bibliotheksliste | ✅ |
| 4.1.2 | Steam-Familie: geliehene Spiele mit Besitzer und vorsichtige Regeln fürs Idlen | ✅ |
| 4.1.3 | Alle neuen Funktionen gemeinsam getestet: geteilte Plätze, kleine Fenster und deutsche Reste behoben | ✅ |
| 4.1.4 | Update-Fenster mit dem ganzen Änderungsprotokoll in deiner Sprache; unfertige Releases werden übersprungen | ✅ |
| 4.1.5 | Neues Fenster: flüssiges Scrollen, Filter ohne Wartezeit, Bilder vorab geladen; Spiele laufen beim Fensterwechsel weiter | ✅ |
| 4.1.6 | Das Setup aktualisiert, während Spiele laufen | ✅ |
| 4.1.7 | Auf Wunsch die Bilder des ganzen Steam-Stores im Voraus: Größe vorher gemessen, anhalten und weitermachen | ✅ |
| 4.1.8 | Spiele ohne Lizenz gelten als geprüft, statt ewig offen zu bleiben | ✅ |
| 4.1.9 | Zeilennummern ganz links in jeder Spieleliste, nur als Orientierung beim Scrollen | ✅ |
| 4.2.0 | Automatische Updates: aus, nur laden oder von selbst installieren, mit eigenen Suchzeiten und ohne Windows-Abfrage | ✅ |
| 4.2.1 | Store-Bilder laden wieder, nachdem Steam seinen Bild-Server umgezogen hat, und Fehler nennen den wahren Grund | ✅ |
| 4.2.2 | Das neue Fenster ist sortiert und kompakt: eigene Menüeinträge, zentrierte Einstellungen, Zoom für Listen und Fenster | ✅ |
| 4.2.3 | Automatische Updates warten nicht mehr auf Free Packages, das danach dort weitermacht, wo es war | ✅ |
| 4.2.4 | Free Packages läuft nach einem Update auch dann weiter, wenn die Steam-Anmeldung nicht gespeichert ist | ✅ |
| 4.2.5 | Spielzeit wird nur einmal gezählt: richtige Stunden nach Update, Stopp und Pause | ✅ |
| 4.2.6 | Alle Ordner in einer Übersicht: jeden an einen eigenen Ort verschieben, sicher kopiert und verglichen | ✅ |
| 4.2.7 | Neue Gratis-Pakete kommen live aus Steams Änderungsliste und stehen ganz vorn in der Schlange | ✅ |
| 4.2.8 | Updates können sich per Push melden, statt gesucht zu werden; die feste Such-Uhrzeit ist weg | ✅ |
| 4.2.9 | Nach einem Update kommt das Fenster maximiert und auf seinem Monitor zurück, auch wenn es minimiert war | ✅ |
| 4.3.0 | Das Symbol neben der Uhr ist da, solange das Programm läuft | ✅ |
| 4.3.1 | Push-Meldungen aufs Handy, auch bei geschlossener Handy-App, dazu ein Alarm, wenn der PC verstummt | ✅ |
| 4.3.2 | Karten-Markt: höchstes Kaufgebot, neue Preise für eigene Angebote, Booster-Packs herstellen und öffnen, Community-Anmeldung repariert | ✅ |
| 4.3.3 | Durchspielzeit, Steam Deck und ProtonDB in der Store-Suche und den Sammlungs-Regeln, Vorlagen „Gemeistert“ und „Abgebrochen“ | ✅ |
| 4.3.4 | Abzeichen zeigen, welche fehlenden Karten der Bot von SteamCardExchange auf Lager hat, mit Link (es werden keine Tauschangebote verschickt) | ✅ |
| 4.3.5 | Steam Deck: Ein Decky-Plugin zeigt den Idle-Status im Spielmodus und startet oder stoppt den PC | ✅ |
| 4.3.6 | Inventar als großer Reiter: filtern, schützen und alles verkaufen, was du nie nutzt | ✅ |
| 4.3.7 | Stolperdraht: Die App merkt selbst, wenn Steam keine Spielzeit zählt oder andere Stunden zeigt | ✅ |
| 4.3.8 | Ranglisten-Jäger auf der Statistikseite: Gesamtspielzeit, laufender Countdown zum nächsten Ziel, eigener Rang-Titel | ✅ |
| 4.3.9 | Jeden Morgen ein Bericht aufs Handy: Stunden, neue Gratis-Spiele, Achievements und Fehler seit gestern | ✅ |
| 4.4.0 | Ein Knopf stoppt alles, ein zweiter beendet zusätzlich das Programm richtig | ✅ |
| 4.4.1 | Jahresrückblick: die Personalakte deines PCs mit Stunden, Schichten und Arbeitszeugnis, nur aus aufgezeichneten Daten | ✅ |
| 4.4.2 | Meldung, wenn du selbst ein 33. Spiel startest; ein Idle-Spiel kann Platz machen | ✅ |
| 4.4.3 | Steam-Anmeldung erneuert sich rechtzeitig selbst; läuft sie doch ab, wartet nur Free Packages | ✅ |
| 4.4.4 | Ranglisten-Jäger auch im klassischen Fenster, überall dieselbe Gesamtspielzeit, das Steam-Limit in deiner Sprache erklärt | ✅ |
| 4.4.5 | Viel weniger Arbeitsspeicher: Der Steam-Katalog liegt nur noch einmal im RAM, auf Wunsch nur sein aktiver Teil | ✅ |
| 4.4.6 | Bei Steam übers Handy anmelden: Ein Tipp öffnet die Steam-App, Free Packages macht weiter | ✅ |
| 4.4.7 | Schnellerer Start des Python-Programms: erst Fenster, Übersicht und laufende Spiele, der Rest nacheinander | ✅ |
| 4.4.8 | iPhone-App: Jede Karte und jedes Spiel öffnet eine Seite, iOS-27-Design, Live-Aktivität, Widgets, Siri; dieselben Seiten auf Android | ✅ |
| 4.4.9 | iPhone-App heißt jetzt *Idle Remote*, Demo ohne PC, vorbereitet für TestFlight und AltStore PAL | ✅ |
| 4.5.0 | Flüssiges neues Fenster des Python-Programms: Designs, Seiten und Listen reagieren sofort, laufende Spiele sind grün | ✅ |
| 4.5.1 | Playlists mit bis zu 32 Lieblingsspielen, die laufen, bis du sie stoppst, und ein Modus nur für bezahlte Spiele | ✅ |
| 4.5.2 | PC-Beleuchtung (RGB): Tastatur, Maus und Lüfter zeigen den farbigen Umlauf des Fensters | ✅ |
| 4.5.3 | Spielzeit-Liste mit den Reitern Alle, Offen, Fertig und Übersprungen, immer live | ✅ |
| 4.5.4 | Store-Suche nach günstigen Spielepaketen mit Preis pro neuem Spiel, markierte Spiele kommen zusammen in den Steam-Warenkorb | ✅ |
| 4.5.5 | Steam Ladder im Ranglisten-Jäger: dein Platz in Welt, Region und Land und wen du als Nächstes überholst | ✅ |
| 4.5.6 | Ordner-Umzug: Balken läuft durchgehend; Pop-ups öffnen sich dort, wo das Programm ist; ganzes Änderungsprotokoll offline | ✅ |
| 4.5.7 | Ein Bilder-Bestand für alle Fenster; Spieleliste, Wunschliste, Inventar und Preise sind nach dem Start sofort da; alle Caches in einer Tabelle | ✅ |
| 4.5.8 | Alten Datenordner nach neuem Windows verbinden: wird erkannt und zusammengeführt, nichts wird überschrieben | ✅ |
| 4.5.9 | Handy-Fernbedienung unterwegs ohne VPN: über ein Postfach im eigenen kostenlosen Cloudflare-Konto; Tailscale bleibt als Option mit Schritt-für-Schritt-Hilfe | ✅ |
| 4.6.0 | Idle-Spiele machen von selbst Platz, wenn du ein Spiel startest, es bleibt bei 32; keine 33 Spiele nach einem Update | ✅ |
| 4.6.1 | Achievements werden während eines Laufs nur einmal gezählt; Spielzeit und Statuszeile passen zur offenen Ansicht; das klassische Fenster zeichnet ohne Ruckeln | ✅ |
| 4.6.2 | Paket-Katalog: jedes Paket auf Steam in der Cache-Datenbank, frisch gehalten durch Steams Änderungsliste | ✅ |
| 4.6.3 | Änderungsprotokoll: unfertige Versionen sind markiert, und jede ältere Version lässt sich zurückholen | ✅ |
| 4.6.4 | Tabelle im Achievements-Reiter: Bibliothek, Free Packages und alle Spiele auf Steam, jeweils mit dem, was das Steam-Profil zählt | ✅ |
| 4.6.5 | Handy-Fernbedienung: Die Adressliste sagt, was mit Cloudflare ist und ob es eingerichtet ist | ✅ |
| 4.6.6 | Handy-Fernbedienung: eine Karte für zu Hause und unterwegs, feste Adresse und Anzeige des aktuellen Wegs | ✅ |
| 4.6.7 | Handy-App: startet direkt beim Haupt-PC, die Übersicht ist abschaltbar, der Verbindungsweg wird angezeigt | ✅ |
| 4.6.8 | Handy-App: Ping-Knopf mit den Millisekunden zum PC und zurück, Änderungsliste per Tipp auf die App-Version | ✅ |
| 4.6.9 | Geteilte Plätze: Das am weitesten vom Ziel entfernte Spiel pausiert, ein fast fertiges wartet nach einem Neustart nicht mehr | ✅ |
| 4.7.0 | Ein Fenster für das PC-Programm, das mit Qt; klassisches Fenster und Flutter-Programm für den PC bekommen ein Abschieds-Release | ✅ |
| 4.7.1 | Ein Programm für den PC: Das Flutter-Programm ist nicht mehr dabei, die Handy-Apps bleiben | ✅ |
| 4.7.2 | Ping-Verlauf: Jede Messung wird auf dem PC gespeichert, in beiden Richtungen, und in der Handy-App angezeigt | ✅ |
| 4.7.3 | Updates gut sichtbar: Knöpfe in der Titelleiste, Windows-Benachrichtigung mit Countdown und eine Karte, solange das Fenster weg ist | ✅ |
| 4.7.4 | Fehler aus dem Alltag: Dateien in Benutzung, von Steam abgelehnte Spiele und die Anmeldung am Markt | ✅ |
| 4.7.5 | Benachrichtigungen direkt aus der Handy-App, ohne ntfy: auf Android sofort, fürs iPhone vorbereitet | ✅ |
| 4.7.6 | Inventar dauerhaft gemerkt: Inhalt, Preise, Preisverlauf und auf Wunsch der ganze Steam-Markt | ✅ |
| 4.7.7 | Das Fenster friert beim Öffnen des Changelogs nicht mehr ein | ✅ |
| 4.7.8 | Verlauf je Gegenstand im Inventar: wie viele du hattest, was er gekostet hat und wann | ✅ |
| 4.7.9 | Es gibt nur noch zwei Namen: Desktop-App und Handy-App | ✅ |
| 4.8.0 | Das Fenster friert beim Laden des Inventars nicht mehr ein; der Steam-Markt sagt, worauf er wartet | ✅ |
| 4.8.1 | Alle Cache-Einstellungen der ganzen App stehen sortiert an einer Stelle in den Einstellungen | ✅ |
| 4.8.2 | Auf Wunsch der Preisverlauf aller Gegenstände auf dem Steam-Markt, und getrennte Abstände zum Aktualisieren für eigene Gegenstände und ganzen Markt | ✅ |
| 4.8.3 | Achievements eines fehlenden DLCs halten den Lauf nicht mehr auf, und das Programm zeigt, in welchem DLC der Rest steckt und was es kostet | ✅ |
| 4.8.4 | Free Packages sucht zu jedem Spiel die Gratis-DLCs und löst sie direkt danach ein | ✅ |
| 4.8.5 | Free Packages zählt wieder richtig: keine „noch nicht geladenen“ Pakete mehr, die längst in der Liste stehen | ✅ |
| 4.8.6 | Handy-App: das Protokoll als Mini-Terminal | ✅ |
| 4.8.7 | Ranglisten-Jäger: nur bezahlte Spiele vergleichen, Stunden live auf dem iPhone | ✅ |
| 4.8.8 | Android-App: von Grund auf neu im Pixel-Look | ✅ |
| 4.8.9 | Internet-Ausfall: Die Spiele laufen weiter, danach vergleicht die App mit Steam, und eine Info-Tafel auf dem Handy zeigt das Ergebnis | ✅ |
| 4.9.0 | Die Android-App aktualisiert sich selbst, direkt neben dem Changelog; die iPhone-App sagt, wenn es eine neue Version gibt | ✅ |
| 4.9.1 | Weniger Hänger: Free Packages, Inventar und Statistik halten das Fenster nicht mehr auf | ✅ |
| 4.9.2 | Freischalt-Tempo nach echten Profilen: mehrere Profile, Vorschau je Spiel, eigenes Profil je Spiel, ruhige Nächte | ✅ |
| 4.9.3 | Spielstände von Spielen, die nicht von Steam sind, und sicherere Sicherungen von Spielständen in der Windows-Registry | ✅ |
| 4.9.4 | Blitzstart: Das Fenster geht auf, sobald die Übersicht steht, die anderen Seiten folgen in einem ruhigen Moment | ✅ |
| 4.9.5 | Handys verwalten: Liste aller gekoppelten Handys, Rechte für jedes (nur lesen, steuern, Admin), einzeln abmelden | ✅ |
| 4.9.6 | Messenger zwischen PC und Handys: Einzel- und Gruppenchats, Ende-zu-Ende verschlüsselt | ✅ |
| 4.9.7 | Achievement-Sets mit Balken und eigenem Ziel; das Freischalten von Hand lässt Unerreichbares aus | ✅ |
| 4.9.8 | Meldungen an Discord, Telegram, Home Assistant oder eine eigene Adresse, je mit eigener Meldungsauswahl und Testknopf | ✅ |
| 4.9.9 | Eine Merkliste für Gegenstände auf dem Steam-Markt mit Preisalarm auf PC und Handy | ✅ |
| 5.0.0 | Kein seltener Absturz mehr, während das Fenster auf- oder zugeht | ✅ |
| 5.0.1 | iPhone-App: Der Messenger geht in der Demo und sagt Bescheid, wenn der Schlüsselbund zu ist | ✅ |
| 5.0.2 | Zeigt und meldet Gratis-Spiele bei Epic, GOG und Prime Gaming, mit Ablaufdatum und Link zur Laden-Seite | ✅ |
| 5.0.3 | Doppelte Sammelkarten eins zu eins mit Freunden tauschen | ✅ |
| 5.0.4 | Selbstzerstörungsmodus: die ganze Bibliothek gleichzeitig | ✅ |
| 5.0.5 | Behoben: Falsche Überschriften in den Einstellungen | ✅ |
| 5.0.6 | Jahresrückblick mit Seite „Steam Replay“: Steams eigene Zahlen neben denen der App | ✅ |
| 5.0.7 | Behoben: Selbstzerstörungsmodus auf dem Mac | ✅ |
| 5.0.8 | Behoben: Ein Eintrag in Taskleiste und Startmenü von Windows | ✅ |
| 5.0.9 | Behoben: Das Setup gibt nicht mehr wegen eines Programms auf, das längst beendet ist | ✅ |
| 5.1.0 | Handy von überall koppeln, über mobile Daten und mit VPN | ✅ |
| 5.1.1 | Das iPhone zeigt seinen eigenen Namen, und die gewählten Nachkommastellen gelten überall | ✅ |
| 5.1.2 | Das Protokoll am Handy ist live und so lang, wie du willst | ✅ |
| 5.1.3 | Android-App: zurück zu einer älteren Version, und ein neuer Name | ✅ |
| 5.1.4 | Gesamtspielzeit mit bis zu 20 Nachkommastellen, aufgeteilt bis zur Attosekunde | ✅ |
| 5.1.5 | Den Jahresrückblick gibt es jetzt auch am Handy | ✅ |
| 5.1.6 | Eine Browser-Erweiterung zeigt auf den Steam-Seiten, wie weit ein Spiel hier ist | ✅ |
| 5.1.7 | Der PC bleibt beim Idlen wach und kann schlafen gehen, wenn alles fertig ist | ✅ |
| 5.1.8 | Ein Würfel sucht aus deiner eigenen Bibliothek aus, was du heute spielst | ✅ |
| 5.1.9 | Ein Erscheinungskalender zeigt, wann die Spiele deiner Wunschliste herauskommen | ✅ |
| 5.2.0 | Handy-App: Android 7.0 erreicht GitHub wieder | ✅ |
| 5.2.1 | Handy-App: Das Protokoll bricht beim Laden nicht mehr ab | ✅ |
| 5.2.2 | Ranglisten-Jäger: schlichte Countdowns, ein zweites Ziel und die Gesamtzeit in Tagen | ✅ |
| 5.2.3 | Internet-Ausfälle abhaken, später nachsehen und alle IP-Adressen sehen | ✅ |
| 5.2.4 | Stolperdraht: wie viel fehlt, warum, und was hilft | ✅ |
| 5.2.5 | Handy-App: Android-Handys zeigen ihr Modell | ✅ |
| 5.2.6 | Ein Handy kann ein weiteres Handy koppeln | ✅ |
| 5.2.7 | Handy-Fernbedienung: alles auf einer übersichtlichen Seite, mit einem QR-Code | ✅ |
| 5.2.8 | Android-App: Demo ohne PC, bereit für Google Play | ✅ |
| 5.2.9 | Einrichtungsassistent: Schritt für Schritt durch die wichtigsten Einstellungen | ✅ |

## Community

[Verhaltenskodex](CODE_OF_CONDUCT.md) · [Mitmachen](CONTRIBUTING.md) · [Sicherheitsrichtlinie](SECURITY.md) · [Code-Signatur](CODE_SIGNING.md) · [Barrierefreiheit](ACCESSIBILITY.md) · [Hilfe](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/de-Home)

## Haftungsausschluss

Dieses Projekt ist nur für die Nutzung mit **deinem eigenen** Steam-Konto gedacht. Spielzeit-Idling und das Freischalten von Achievements können dem Sinn der Steam-Nutzungsbedingungen und den Regeln einzelner Spiele widersprechen. Verwende es niemals mit Spielen, die einen Anti-Cheat-Schutz haben. Nutzung auf eigene Gefahr. Dieses Projekt steht in keiner Verbindung zur Valve Corporation. Steam und das Steam-Logo sind Marken der Valve Corporation.

## Lizenz

[MIT](../../../LICENSE) – der Lizenztext ist nur auf Englisch rechtsverbindlich.

Das fertige Python-Programm enthält außerdem PySide6 (LGPLv3) und PySide6-Fluent-Widgets (GPLv3) und wird deshalb zu den Bedingungen der GPLv3 weitergegeben. Der Quellcode in diesem Repository bleibt MIT. QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
