# Udviklerguide

## Opbygning af repositoryet

| Sti | Indhold |
|---|---|
| `src/steam_idle/` | Python/Qt-program (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ét spil, `library.py`, `freepackages.py`, værktøjer …) |
| `mobile/` | telefonapp (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-tests (`unittest`), falske Steam-biblioteker i C |
| `packaging/` | scripts til PyInstaller/Inno Setup, hjælpere til bygning |
| `docs/` | `REMOTE_API.md`, oversættelser i `docs/i18n/<lang>/`, **denne wiki i `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Kør og test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI'en
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI bruger unittest – skriv tests som unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Workeren udskriver `STATUS starting|achievements|running|finished|stopped|error`; afslutningskoder `0` færdig/stoppet, `2` problem med biblioteket, `3` Steam-init mislykkedes.

## Projektets regler

- Alt på **engelsk**, plus 40 oversættelser: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Ét fælles versionsnummer i `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Aldrig dele med to cifre (ingen 2.10.0); små ting = patch-trin.
- Hver version: poster i `CHANGELOG.md`, `CHANGELOG-Python.md` (og `CHANGELOG-Mobile.md`, hvis telefonappen er ændret) plus deres 40 oversættelser.
- Repositoryet bruger **SHA-256-objekt-id'er**: `actions/checkout` virker ikke, workflowene bruger `git init --object-format=sha256`.
- Gem kun datafiler gennem **safe_store** (`src/steam_idle/safe_store.py`): unik midlertidig fil, kontrol, `.bak`, lås og fletning, når flere programmer gemmer (vindue, servertilstand). Fælles testdata: `tests/fixtures/shared/`.

## Udgivelse

Hvert push til `main` bygger én udgivelse `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, usigneret iOS `.ipa`, kilde-ZIP og en Docker-pakke på GHCR. Filer til Mac og iPhone følger efter udgivelsen (`mac-files.yml`).

En udgivelse bygges først, når jobbet `verify` (`python -m unittest`) er bestået.

## SQLite (1.3.3)

Programmet bruger den SQLite, der er fastlåst i `third_party/sqlite` (`VERSION.json` indeholder versionen og SHA3-256 for hver fil fra sqlite.org). Windows-udgaven af Python-appen tager den officielle `sqlite3.dll` i den version. CI-jobbet *SQLite is the newest release* bliver rødt, når sqlite.org har en nyere: Kør `python packaging/sqlite_latest.py --update`, og commit `third_party/sqlite`.

## Gratispakkernes cache pr. slags (1.3.4)

Butikssøgningen kører én gang pr. slags indhold (`stream_all_kinds` / `FreeScanOptions.onlyKind`), viste slags først; filteret bruges ved visningen (`cached_kinds_view` / `filterAndSort`). `cache_store` kører et passivt `wal_checkpoint` efter hver lagring og `TRUNCATE` ved lukning; `info()` tæller delen `items` som poster og hver række som størrelse.

## Installationsprogram til afprøvning pr. pull request (1.3.5)

`.github/workflows/preview-setup.yml` bygger x64-installationsprogrammet og derefter det samlede `…-Windows-Setup.exe` med `installer_combo.iss` (ARM64-programmerne er udeladt, scriptet tilføjer dem kun, når de er der), kører selvtesten af installationsvinduet og uploader det som artefaktet `preview-windows-setup` (gemmes i 7 dage). Et nyere push til samme pull request afbryder den ældre bygning.

## Tilføj et sprog (3.6.0)

Alle pc-appens tekster ligger i `languages/<code>.json`, én fil pr. sprog, sorteret efter emne. Et nyt sprog kræver ingen kode:

1. `python packaging/languages.py new <code> <name> <English name>` opretter filen med de engelske tekster. Dens første linje siger, hvad sproget hedder, og hvad systemerne kalder det; der er ingen anden liste (3.6.5).
2. Oversæt den, og lad alt i `{curly brackets}` stå, som det er. `python packaging/languages.py open <code>` viser, hvad der stadig mangler.
3. `python packaging/languages.py write` og derefter `check`. Det tilføjer også sproget til installationsprogrammerne.
4. Telefonapps, browserudvidelsen, plugins, denne wiki, README og ændringsloggene hører også med. `python packaging/language_complete.py <code>` viser, hvad der mangler; et sprog udkommer først, når intet mangler. Kun en dialekt (`dialect_of`) klarer sig uden wiki, ændringslogge og spørgsmålet i installationsprogrammet. Den har heller ikke sin egen README: README'en på dens sprog præsenterer den med et par linjer, og wikisiden `<language>-Dialects` fortæller resten.

## Hold denne wiki opdateret

Wikien ligger i **`docs/wiki/`** i repositoryet. Workflowet `wiki.yml` kopierer den til GitHub-wikien ved hvert push til `main`, der rører `docs/wiki/`. **Redigér ikke sider på wikiens websted** – de bliver overskrevet.

- Engelske sider: `docs/wiki/<Page>.md`
- Oversættelser: `docs/wiki/<lang>-<Page>.md` (navne på wikisider skal være unikke)
- Hver ændring af en funktion eller indstilling → opdater den engelske side **og** de 40 oversættelser i samme pull request.
- `tests/test_wiki.py` kontrollerer, at hver side findes på alle 41 sprog, og at wikilinks peger på sider, der findes.
