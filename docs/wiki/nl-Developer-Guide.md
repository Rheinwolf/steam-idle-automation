# Ontwikkelaarsgids

## Opbouw van de repository

| Pad | Inhoud |
|---|---|
| `src/steam_idle/` | Python/Tkinter-programma (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = één game, `library.py`, `freepackages.py`, hulpmiddelen …) |
| `flutter_preview/` | Flutter/Dart-programma (`lib/main.dart`, `lib/core/*`, Dart-worker `bin/steam_worker.dart`) |
| `mobile/` | telefoon-app (Flutter, Android + iOS) |
| `tests/` | Python-tests (`unittest`), nep-Steam-bibliotheken in C |
| `packaging/` | PyInstaller/Inno Setup-scripts, bouwhulpen |
| `docs/` | `REMOTE_API.md`, vertalingen in `docs/i18n/<lang>/`, **deze wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Starten en testen

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: de interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI gebruikt unittest – schrijf tests als unittest.TestCase
cd flutter_preview && flutter test
```

De worker geeft `STATUS starting|achievements|running|finished|stopped|error`; exitcodes `0` klaar/gestopt, `2` bibliotheekprobleem, `3` Steam-init mislukt.

## Regels van het project

- Alles in het **Engels**, plus 16 vertalingen: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Beide programma's** krijgen elke functie (gelijke functionaliteit).
- Eén gedeeld versienummer in `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` in `flutter_preview/lib/main.dart` en `mobile/lib/version.dart`. Nooit tweecijferige delen (geen 2.10.0); kleine dingen = patchstap.
- Elke versie: items in `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (en `CHANGELOG-Mobile.md` als de telefoon-app verandert) plus hun 16 vertalingen.
- De repository gebruikt **SHA-256-object-ID's**: `actions/checkout` werkt niet, de workflows gebruiken `git init --object-format=sha256`.
- Sla gegevensbestanden alleen op via **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): uniek tijdelijk bestand, controle, `.bak`, vergrendeling en samenvoegen als beide programma's opslaan. Gedeelde testgegevens voor beide apps: `tests/fixtures/shared/`.

## Release

Elke push naar `main` bouwt één release `v<VERSION>`: Windows-setup/portable voor beide programma's + Combo-setup, macOS `.dmg`/portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android-`.apk`, niet-ondertekende iOS-`.ipa`, broncode-ZIP en een GHCR-Docker-pakket. Bestanden voor Mac en iPhone volgen na de release (`mac-files.yml`).

Een release wordt pas gebouwd als de job `verify` (alle Python- en Flutter-tests plus `flutter analyze`) geslaagd is.

## SQLite (3.7.6)

Beide programma’s gebruiken de SQLite die in `third_party/sqlite` is vastgelegd (`VERSION.json` bevat de versie en de SHA3-256 van elk bestand van sqlite.org). De Flutter-app compileert `sqlite3.c` via de sectie `hooks` in `flutter_preview/pubspec.yaml`; de Windows-build van de Python-app neemt de officiële `sqlite3.dll` van die versie. De CI-job *SQLite is the newest release* wordt rood zodra sqlite.org een nieuwere heeft: voer `python packaging/sqlite_latest.py --update` uit en commit `third_party/sqlite`. `sqlite3.c` en `sqlite3.h` staan niet in git (codescanners zouden SQLite-code als de onze melden): `python packaging/sqlite_latest.py --fetch` downloadt ze, gecontroleerd met de vastgelegde SHA3-256, vóór elke Flutter-build – voer het lokaal ook één keer uit.

## Free Packages-cache per soort (3.7.7)

De Store-zoekopdracht draait één keer per inhoudssoort (`stream_all_kinds` / `FreeScanOptions.onlyKind`), getoonde soorten eerst; het filter werkt bij het tonen (`cached_kinds_view` / `filterAndSort`). `cache_store` doet na elke opslag een passieve `wal_checkpoint` en bij sluiten `TRUNCATE`; `info()` telt het deel `items` als items en elke rij als grootte.

## Voorbeeld-setup per pull request (3.7.8)

`.github/workflows/preview-setup.yml` bouwt de x64-setups van Python en Flutter parallel, daarna met `installer_combo.iss` de gecombineerde `…-Windows-Setup.exe` (zonder de ARM64-programma's; het script neemt ze alleen op als ze er zijn), draait de zelftest van het setupvenster en uploadt hem als artefact `preview-windows-setup` (7 dagen bewaard). Een nieuwere push naar dezelfde pull request breekt de oudere build af.

## Deze wiki actueel houden

De wiki staat in **`docs/wiki/`** in de repository. De workflow `wiki.yml` kopieert hem naar de GitHub-wiki bij elke push naar `main` die `docs/wiki/` wijzigt. **Bewerk geen pagina's op de wikiwebsite** – ze worden overschreven.

- Engelse pagina's: `docs/wiki/<Pagina>.md`
- Vertalingen: `docs/wiki/<lang>-<Pagina>.md` (paginanamen moeten uniek zijn)
- Elke wijziging aan een functie of instelling → werk de Engelse pagina **en** de 16 vertalingen bij in dezelfde pull request.
- `tests/test_wiki.py` controleert dat elke pagina in alle 17 talen bestaat en dat wikilinks naar bestaande pagina's wijzen.
