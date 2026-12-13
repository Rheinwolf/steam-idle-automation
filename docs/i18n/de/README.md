# Steam Idle Automation

> 🌍 [English](../../../README.md) · **Deutsch** · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

Ein kleines Windows-Tool mit grafischer Oberfläche (Python + Tkinter), das **deine eigene** Steam-Bibliothek abarbeitet und Steam für jedes Spiel Spielzeit zählen lässt – ohne dass das Spiel wirklich startet.

> ⚠️ **Status: Beta (v0.7.0).** Das komplette Tool mit grafischer Oberfläche ist fertig. Feinschliff, vollständige Anleitung und eine optionale `.exe` folgen in v1.0.0 – siehe [Fahrplan](#fahrplan).

## Was es können wird

- Lädt deine komplette Steam-Bibliothek über die Steam Web API (`IPlayerService/GetOwnedGames`, inklusive gespielter Free-to-play-Spiele).
- Startet pro Spiel einen unsichtbaren Hintergrundprozess. Dieser meldet sich über `steam_api64.dll` (Steamworks Flat API per `ctypes`) mit der AppID des Spiels bei Steam an, sodass Steam das Spiel als „läuft“ anzeigt und Spielzeit zählt.
- **Optional:** schaltet alle Achievements des Spiels frei (**standardmäßig aus**).
- Lässt jedes Spiel eine einstellbare Zeit laufen (Standard: 12 Stunden) und beendet es dann sauber.
- Bis zu 30 Spiele gleichzeitig (Steam-Limit: 32), einstellbar.
- Überspringt bereits erledigte Spiele (der Fortschritt wird gespeichert, du kannst also abbrechen und später weitermachen), Spiele über einer Spielzeitgrenze und eine Ausschlussliste (standardmäßig Multiplayer-/Anti-Cheat-Spiele wie CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege und GTA V).
- Live-Log-Fenster, Statuszeile, Einstellungen in `config.json`, Start per Doppelklick auf `start.bat`.

## Voraussetzungen

- Windows 10 oder 11
- [Python 3.10 oder neuer](https://www.python.org/downloads/) (bei der Installation **„Add python.exe to PATH“** anhaken)
- Der Steam-Client, gestartet und angemeldet
- Ein Steam-Web-API-Key und deine SteamID64 (siehe unten)
- Eine Kopie von `steam_api64.dll` (siehe unten – sie ist **nicht** in diesem Repository enthalten, weil sie Valve gehört)

## Installation (Schritt für Schritt)

1. **Herunterladen:** Klicke auf der Projektseite auf den grünen Knopf **Code** → **Download ZIP**, oder lade die neueste ZIP unter [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) herunter. Entpacke sie in einen Ordner deiner Wahl.
2. **`steam_api64.dll` besorgen:** Öffne deinen Steam-Bibliotheksordner (z. B. `C:\Program Files (x86)\Steam\steamapps\common`), suche in einem beliebigen installierten Spielordner nach `steam_api64.dll` und **kopiere** sie in den Ordner des Tools (neben `start.bat`).
3. **API-Key holen:** Öffne <https://steamcommunity.com/dev/apikey>, melde dich an, trage als Domänenname `localhost` ein, akzeptiere die Bedingungen und klicke auf **Registrieren**. Halte den Key geheim.
4. **SteamID64 finden:** Klicke im Steam-Client oben rechts auf deinen Namen → **Kontodetails**. Die 17-stellige Zahl, die mit `7656119…` beginnt, ist deine SteamID64.
5. **Starten:** Doppelklicke auf `start.bat`. Trage API-Key und SteamID64 ein, klicke auf **Test (2 Min.)**, um zu prüfen, ob Steam das Spiel als laufend anzeigt, dann auf **Liste anzeigen**, um zu sehen, welche Spiele abgearbeitet werden und wie lange das dauert, und zum Schluss auf **Start**. Du kannst das Fenster jederzeit schließen – laufende Spiele werden sauber beendet, und beim nächsten Start geht es dort weiter, wo du aufgehört hast. `test_worker.bat` bleibt für einen schnellen Test ohne Oberfläche erhalten.

## Fahrplan

| Version | Inhalt | Status |
|---|---|---|
| 0.1.0 | Projektgerüst, Lizenz, Dokumentation, Übersetzungen | ✅ |
| 0.2.0 | Hintergrund-Worker (`steam_api64.dll` per `ctypes`, mehrere SDK-Versionen, optionale Achievements) | ✅ |
| 0.3.0 | Tkinter-Oberfläche, Bibliothek laden, Filter, Warteschlange, Fortschrittsdatei, `start.bat` | ✅ |
| 0.4.0 | Modernes dunkles Design mit Live-Übersicht: laufende Spiele, Restzeit, Fortschrittsbalken | ✅ |
| 0.5.0 | Ziel-Spielzeit: jedes Spiel läuft nur bis knapp über das Ziel, die kürzesten zuerst | ✅ |
| 0.6.0 | Modus „Nur Achievements“: Achievements freischalten ohne Spielzeit zu sammeln | ✅ |
| 0.7.0 | Ganze Bibliothek: kostenlose Lizenzen, installierte Apps/Werkzeuge, eigene AppIDs, Filter, Fortschritt über die ganze Bibliothek | ✅ |
| 1.0.0 | Feinschliff, vollständige Anleitung, optionale `.exe` (PyInstaller) | ⏳ |

## Haftungsausschluss

Dieses Projekt ist nur für die Nutzung mit **deinem eigenen** Steam-Konto gedacht. Spielzeit-Idling und das Freischalten von Achievements können dem Sinn der Steam-Nutzungsbedingungen und den Regeln einzelner Spiele widersprechen. Verwende es niemals mit Spielen, die einen Anti-Cheat-Schutz haben. Nutzung auf eigene Gefahr. Dieses Projekt steht in keiner Verbindung zur Valve Corporation. Steam und das Steam-Logo sind Marken der Valve Corporation.

## Lizenz

[MIT](../../../LICENSE) – der Lizenztext ist nur auf Englisch rechtsverbindlich.
