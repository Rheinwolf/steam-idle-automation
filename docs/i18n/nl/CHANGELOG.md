# Wijzigingslogboek

> 🌍 [English](../../../CHANGELOG.md) · Nederlands

Alle noemenswaardige wijzigingen in dit project worden in dit bestand vastgelegd. Het formaat volgt [Keep a Changelog](https://keepachangelog.com/nl/1.1.0/) en het project gebruikt [Semantic Versioning](https://semver.org/lang/nl/).

## [0.2.0] – 2026-12-13

### Toegevoegd
- Achtergrondproces `steam_idle.worker`: meldt zich via `steam_api64.dll` (ctypes) met de AppID van een spel aan bij Steam, draait een ingestelde tijd en sluit netjes af.
- Ondersteuning voor verschillende SDK-versies (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 en de oude toegang; optioneel `RequestCurrentStats`).
- Optioneel ontgrendelen van alle prestaties (`--achievements`, standaard uit).
- Stoppen via een stopbestand, bewaking van het ouderproces of Ctrl+C.
- `test_worker.bat`: dubbelkliktest met AppID 480 (Spacewar) voor 2 minuten.
- Automatische tests met nagebootste Steam-bibliotheken en een testworkflow.

## [0.1.1] – 2026-12-13

### Opgelost
- De release-workflow haalt de code nu op met gewone git, omdat `actions/checkout` geen SHA-256-repositories ondersteunt.

## [0.1.0] – 2026-12-13

### Toegevoegd
- Projectgeraamte: README, MIT-licentie, `.gitignore`, wijzigingslogboek.
- Automatische release- en pakketworkflow (GitHub Actions).
- Installatiehandleiding en roadmap.
- Vertalingen van README en wijzigingslogboek in 16 talen (`docs/i18n/`).
