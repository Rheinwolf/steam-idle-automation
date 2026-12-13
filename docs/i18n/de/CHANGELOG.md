# Änderungsprotokoll

> 🌍 [English](../../../CHANGELOG.md) · Deutsch

Alle wichtigen Änderungen an diesem Projekt werden in dieser Datei dokumentiert. Das Format folgt [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), und das Projekt verwendet [Semantic Versioning](https://semver.org/lang/de/).

## [0.2.0] – 2026-12-13

### Hinzugefügt
- Hintergrund-Worker `steam_idle.worker`: meldet sich über `steam_api64.dll` (ctypes) mit der AppID eines Spiels bei Steam an, läuft eine festgelegte Zeit und beendet sich sauber.
- Unterstützung verschiedener SDK-Versionen (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 und der alte Zugriff; optionales `RequestCurrentStats`).
- Optionales Freischalten aller Achievements (`--achievements`, standardmäßig aus).
- Beenden per Stopp-Datei, Überwachung des Elternprozesses oder Strg+C.
- `test_worker.bat`: Doppelklick-Test mit AppID 480 (Spacewar) für 2 Minuten.
- Automatische Tests mit nachgebauten Steam-Bibliotheken und ein Test-Workflow.

## [0.1.1] – 2026-12-13

### Behoben
- Der Release-Workflow lädt den Code jetzt mit reinem git, weil `actions/checkout` keine SHA-256-Repositories unterstützt.

## [0.1.0] – 2026-12-13

### Hinzugefügt
- Projektgerüst: README, MIT-Lizenz, `.gitignore`, Änderungsprotokoll.
- Automatischer Release- und Paket-Workflow (GitHub Actions).
- Installationsanleitung und Fahrplan.
- Übersetzungen von README und Änderungsprotokoll in 16 Sprachen (`docs/i18n/`).
