# Ontwikkelaarsgids

## Opbouw van de repository

| Pad | Inhoud |
|---|---|
| `src/steam_idle/` | Python/Qt-programma (`app.py` interface, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = één game, `library.py`, `freepackages.py`, hulpmiddelen …) |
| `mobile/` | telefoon-app (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-tests (`unittest`), nep-Steam-bibliotheken in C |
| `packaging/` | PyInstaller/Inno Setup-scripts, bouwhulpen |
| `docs/` | `REMOTE_API.md`, vertalingen in `docs/i18n/<lang>/`, **deze wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Starten en testen

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: de interface
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI gebruikt unittest – schrijf tests als unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

De worker geeft `STATUS starting|achievements|running|finished|stopped|error`; exitcodes `0` klaar/gestopt, `2` bibliotheekprobleem, `3` Steam-init mislukt.

## Regels van het project

- Alles in het **Engels**, plus 40 vertalingen: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Eén gedeeld versienummer in `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nooit tweecijferige delen (geen 2.10.0); kleine dingen = patchstap.
- Elke versie: items in `CHANGELOG.md`, `CHANGELOG-Python.md` (en `CHANGELOG-Mobile.md` als de telefoon-app verandert) plus hun 40 vertalingen.
- De repository gebruikt **SHA-256-object-ID's**: `actions/checkout` werkt niet, de workflows gebruiken `git init --object-format=sha256`.
- Sla gegevensbestanden alleen op via **safe_store** (`src/steam_idle/safe_store.py`): uniek tijdelijk bestand, controle, `.bak`, vergrendeling en samenvoegen als meerdere programma's opslaan (venster, servermodus). Gedeelde testgegevens: `tests/fixtures/shared/`.

## Release

Elke push naar `main` bouwt één release `v<VERSION>`: Windows-setup/portable, macOS `.dmg`/portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android-`.apk`, niet-ondertekende iOS-`.ipa`, broncode-ZIP en een GHCR-Docker-pakket. Bestanden voor Mac en iPhone volgen na de release (`mac-files.yml`).

Een release wordt pas gebouwd als de job `verify` (`python -m unittest`) geslaagd is.

## SQLite (1.3.3)

Het programma gebruikt de SQLite die in `third_party/sqlite` is vastgelegd (`VERSION.json` bevat de versie en de SHA3-256 van elk bestand van sqlite.org). De Windows-build van de Python-app neemt de officiële `sqlite3.dll` van die versie. De CI-job *SQLite is the newest release* wordt rood zodra sqlite.org een nieuwere heeft: voer `python packaging/sqlite_latest.py --update` uit en commit `third_party/sqlite`.

## Free Packages-cache per soort (1.3.4)

De Store-zoekopdracht draait één keer per inhoudssoort (`stream_all_kinds` / `FreeScanOptions.onlyKind`), getoonde soorten eerst; het filter werkt bij het tonen (`cached_kinds_view` / `filterAndSort`). `cache_store` doet na elke opslag een passieve `wal_checkpoint` en bij sluiten `TRUNCATE`; `info()` telt het deel `items` als items en elke rij als grootte.

## Voorbeeld-setup per pull request (1.3.5)

`.github/workflows/preview-setup.yml` bouwt de x64-setup, daarna met `installer_combo.iss` de gecombineerde `…-Windows-Setup.exe` (zonder de ARM64-programma's; het script neemt ze alleen op als ze er zijn), draait de zelftest van het setupvenster en uploadt hem als artefact `preview-windows-setup` (7 dagen bewaard). Een nieuwere push naar dezelfde pull request breekt de oudere build af.

## Een taal toevoegen (3.6.0)

Alle teksten van de desktop-app staan in `languages/<code>.json`, één bestand per taal, op onderwerp gesorteerd. Een nieuwe taal heeft geen code nodig:

1. `python packaging/languages.py new <code> <naam> <Engelse naam>` maakt het bestand met de Engelse teksten. De eerste regel zegt hoe de taal heet en hoe de systemen haar noemen; een andere lijst is er niet (3.6.5).
2. Vertaal en laat alles tussen `{accolades}` zoals het is. `python packaging/languages.py open <code>` toont wat nog ontbreekt.
3. `python packaging/languages.py write` en daarna `check`. Zo komt de taal ook in de Setups.
4. De telefoon-apps, de browserextensie, de plug-ins, deze wiki, de README en de wijzigingslogboeken horen er ook bij. `python packaging/language_complete.py <code>` laat zien wat ontbreekt; een taal komt pas uit als er niets meer ontbreekt. Alleen een dialect (`dialect_of`) doet het zonder wiki, wijzigingslogboeken en de vraag in de Setup. Ook een eigen README heeft het niet: de README van zijn taal stelt het in een paar regels voor, en de wikipagina `<taal>-Dialects` vertelt de rest.

## Deze wiki actueel houden

De wiki staat in **`docs/wiki/`** in de repository. De workflow `wiki.yml` kopieert hem naar de GitHub-wiki bij elke push naar `main` die `docs/wiki/` wijzigt. **Bewerk geen pagina's op de wikiwebsite** – ze worden overschreven.

- Engelse pagina's: `docs/wiki/<Pagina>.md`
- Vertalingen: `docs/wiki/<lang>-<Pagina>.md` (paginanamen moeten uniek zijn)
- Elke wijziging aan een functie of instelling → werk de Engelse pagina **en** de 40 vertalingen bij in dezelfde pull request.
- `tests/test_wiki.py` controleert dat elke pagina in alle 41 talen bestaat en dat wikilinks naar bestaande pagina's wijzen.
