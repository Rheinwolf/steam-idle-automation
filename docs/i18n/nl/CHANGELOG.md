# Wijzigingslogboek

> 🌍 [English](../../../CHANGELOG.md) · Nederlands

Alle noemenswaardige wijzigingen in dit project worden in dit bestand vastgelegd. Het formaat volgt [Keep a Changelog](https://keepachangelog.com/nl/1.1.0/) en het project gebruikt [Semantic Versioning](https://semver.org/lang/nl/).

## [0.4.0] – 2026-12-13

### Toegevoegd
- Live-overzicht: tabel met lopende games met status, verstreken tijd, resterende tijd en voortgangsbalk; kaarten voor lopend, wachtend, klaar en totale resterende tijd; totale voortgangsbalk; lijsten ‘Hierna’ en ‘Klaar in deze ronde’.
- Modern donker ontwerp met tabbladen (Overzicht, Instellingen, Logboek).

### Gewijzigd
- Instellingen zijn gegroepeerd en uitgelegd; het test-AppID-veld is duidelijk alleen voor de Test-knop, en het overzicht vermeldt dat Start de hele bibliotheek automatisch laadt.

## [0.3.0] – 2026-12-13

### Toegevoegd
- Grafische interface (`start.bat`): velden voor API-sleutel (verborgen), SteamID64, uren per spel, spellen tegelijk, speeltijdgrens, uitsluitingslijst, prestaties en taal; knoppen Test, Lijst tonen, Start, Stop en Klaar-lijst wissen; live log en statusregel.
- Bibliotheek laden via `IPlayerService/GetOwnedGames` inclusief gespeelde free-to-play-spellen, met duidelijke meldingen bij een verkeerde sleutel of een privéprofiel.
- Wachtrij met tot 32 spellen tegelijk die klaar, uitgesloten en veel gespeelde spellen overslaat; voortgang in `done.json`, instellingen in `config.json`.
- Geschatte totale duur in de lijstweergave.
- Alle spellen netjes stoppen bij Stop en bij het sluiten van het venster.
- Logbestanden `steam_idle.log` (interface) en `test_worker.log` (testscript).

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
