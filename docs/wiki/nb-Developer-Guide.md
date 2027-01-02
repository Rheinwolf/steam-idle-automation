# Utviklerveiledning

## Oppbyggingen av repositoriet

| Bane | Innhold |
|---|---|
| `src/steam_idle/` | Python/Qt-programmet (`app.py` grensesnitt, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ett spill, `library.py`, `freepackages.py`, verktøy …) |
| `mobile/` | telefonapp (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-tester (`unittest`), falske Steam-biblioteker i C |
| `packaging/` | skript for PyInstaller/Inno Setup, byggehjelpere |
| `docs/` | `REMOTE_API.md`, oversettelser i `docs/i18n/<lang>/`, **denne wikien i `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Kjør og test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: grensesnittet
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI bruker unittest – skriv tester som unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Arbeideren skriver `STATUS starting|achievements|running|finished|stopped|error`; avslutningskoder `0` ferdig/stoppet, `2` problem med biblioteket, `3` Steam-oppstarten mislyktes.

## Prosjektets regler

- Alt på **engelsk**, pluss 40 oversettelser: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Ett felles versjonsnummer i `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Aldri tosifrede deler (ingen 2.10.0); småting = et patch-trinn.
- Hver versjon: oppføringer i `CHANGELOG.md`, `CHANGELOG-Python.md` (og `CHANGELOG-Mobile.md` hvis telefonappen er endret) pluss de 40 oversettelsene deres.
- Repositoriet bruker **SHA-256-objekt-ID-er**: `actions/checkout` virker ikke, arbeidsflytene bruker `git init --object-format=sha256`.
- Lagre datafiler bare gjennom **safe_store** (`src/steam_idle/safe_store.py`): unik midlertidig fil, kontroll, `.bak`, lås og sammenslåing når flere programmer lagrer (vindu, servermodus). Felles testdata: `tests/fixtures/shared/`.

## Lansering

Hver push til `main` bygger én utgivelse `v<VERSION>`: Windows Setup/flyttbar, macOS `.dmg`/flyttbar, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, usignert iOS `.ipa`, kildekode-ZIP og en Docker-pakke på GHCR. Filene for Mac og iPhone følger etter utgivelsen (`mac-files.yml`).

En utgivelse bygges først når jobben `verify` (`python -m unittest`) er bestått.

## SQLite (1.3.3)

Programmet bruker den SQLite-en som er låst i `third_party/sqlite` (`VERSION.json` inneholder versjonen og SHA3-256 for hver fil fra sqlite.org). Windows-utgaven av Python-appen tar den offisielle `sqlite3.dll` i den versjonen. CI-jobben *SQLite is the newest release* blir rød når sqlite.org har en nyere: kjør `python packaging/sqlite_latest.py --update` og send inn `third_party/sqlite`.

## Hurtigbuffer for Gratispakker per type (1.3.4)

Butikksøket kjører én gang per innholdstype (`stream_all_kinds` / `FreeScanOptions.onlyKind`), viste typer først; filteret brukes ved visningen (`cached_kinds_view` / `filterAndSort`). `cache_store` kjører et passivt `wal_checkpoint` etter hver lagring og `TRUNCATE` ved lukking; `info()` teller delen `items` som oppføringer og hver rad som størrelse.

## Forhåndsvisning av installasjonsprogrammet per pull request (1.3.5)

`.github/workflows/preview-setup.yml` bygger x64-installasjonsprogrammet, så det samlede `…-Windows-Setup.exe` med `installer_combo.iss` (ARM64-programmene utelates, skriptet legger dem bare til når de er der), kjører selvtesten av installasjonsvinduet og laster det opp som artefakten `preview-windows-setup` (beholdes i 7 dager). En nyere push til samme pull request avbryter det eldre bygget.

## Legg til et språk (3.6.0)

Alle tekstene i dataprogrammet ligger i `languages/<code>.json`, én fil per språk, sortert etter emne. Et nytt språk trenger ingen kode:

1. `python packaging/languages.py new <code> <name> <English name>` lager filen med de engelske tekstene. Den første linjen sier hva språket heter, og hva systemene kaller det; det finnes ingen annen liste (3.6.5).
2. Oversett den og la alt i `{curly brackets}` stå som det er. `python packaging/languages.py open <code>` viser hva som fortsatt mangler.
3. `python packaging/languages.py write` og så `check`. Det legger også språket til i installasjonsprogrammene.
4. Telefonappene, nettleserutvidelsen, pluginene, denne wikien, README-en og endringsloggene hører også med. `python packaging/language_complete.py <code>` viser hva som mangler; et språk kommer først ut når ingenting gjør det. Bare en dialekt (`dialect_of`) klarer seg uten wiki, endringslogger og spørsmålet i installasjonsprogrammet. Den har heller ikke sin egen README: README-en til språket den hører til, presenterer den med noen få linjer, og wikisiden `<language>-Dialects` forteller resten.

## Å holde denne wikien oppdatert

Wikien ligger i **`docs/wiki/`** i repositoriet. Arbeidsflyten `wiki.yml` kopierer den til GitHub-wikien ved hver push til `main` som berører `docs/wiki/`. **Ikke rediger sider på wiki-nettstedet** – de overskrives.

- Engelske sider: `docs/wiki/<Page>.md`
- Oversettelser: `docs/wiki/<lang>-<Page>.md` (navn på wikisider må være unike)
- Hver endring av en funksjon eller innstilling → oppdater den engelske siden **og** de 40 oversettelsene i samme pull request.
- `tests/test_wiki.py` kontrollerer at hver side finnes på alle 41 språkene, og at wikilenkene peker på sider som finnes.
