# Developer guide

## Repository layout

| Path | Content |
|---|---|
| `src/steam_idle/` | Python/Qt program (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = one game, `library.py`, `freepackages.py`, tools …) |
| `mobile/` | phone app (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python tests (`unittest`), fake Steam libraries in C |
| `packaging/` | PyInstaller/Inno Setup scripts, build helpers |
| `docs/` | `REMOTE_API.md`, translations in `docs/i18n/<lang>/`, **this wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Run and test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: the GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI uses unittest – write tests as unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

The worker prints `STATUS starting|achievements|running|finished|stopped|error`; exit codes `0` finished/stopped, `2` library problem, `3` Steam init failed.

## Rules of the project

- Everything in **English**, plus 40 translations: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- One shared version number in `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Never two-digit parts (no 2.10.0); small things = patch step.
- Every version: entries in `CHANGELOG.md`, `CHANGELOG-Python.md` (and `CHANGELOG-Mobile.md` if the phone app changed) plus their 40 translations.
- The repository uses **SHA-256 object IDs**: `actions/checkout` doesn't work, the workflows use `git init --object-format=sha256`.
- Save data files only through **safe_store** (`src/steam_idle/safe_store.py`): unique temporary file, check, `.bak`, lock and merge when several programs save (window, server mode). Shared test data: `tests/fixtures/shared/`.

## Release

Every push to `main` builds one release `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, unsigned iOS `.ipa`, source ZIP and a GHCR Docker package. Mac and iPhone files follow after the release (`mac-files.yml`).

A release is built only after the job `verify` (`python -m unittest`) has passed.

## SQLite (1.3.3)

The program uses the SQLite pinned in `third_party/sqlite` (`VERSION.json` holds the version and the SHA3-256 of every file from sqlite.org). The Windows build of the Python app takes the official `sqlite3.dll` of that version. The CI job *SQLite is the newest release* turns red when sqlite.org has a newer one: run `python packaging/sqlite_latest.py --update` and commit `third_party/sqlite`.

## Free Packages cache per kind (1.3.4)

The Store search runs once per content kind (`stream_all_kinds` / `FreeScanOptions.onlyKind`), shown kinds first; the filter is applied when showing (`cached_kinds_view` / `filterAndSort`). `cache_store` runs a passive `wal_checkpoint` after each save and `TRUNCATE` on close; `info()` counts the `items` part as entries and every row as size.

## Preview Setup per pull request (1.3.5)

`.github/workflows/preview-setup.yml` builds the x64 Setup, then the combined `…-Windows-Setup.exe` with `installer_combo.iss` (the ARM64 programs are left out, the script only adds them when present), runs the Setup window self-test and uploads it as the artifact `preview-windows-setup` (kept 7 days). A newer push to the same pull request cancels the older build.

## Add a language (3.6.0)

All texts of the desktop app are in `languages/<code>.json`, one file per language, sorted by topic. A new language needs no code:

1. `python packaging/languages.py new <code> <name> <English name>` makes the file with the English texts. Its first line says what the language is called and what the systems call it; there is no other list (3.6.5).
2. Translate it and leave everything in `{curly brackets}` as it is. `python packaging/languages.py open <code>` shows what is still missing.
3. `python packaging/languages.py write` and then `check`. This also adds the language to the Setups.
4. The phone apps, the browser extension, the plugins, this wiki, the README and the change logs belong to it as well. `python packaging/language_complete.py <code>` shows what is missing; a language comes out only when nothing is. Only a dialect (`dialect_of`) does without wiki, change logs and the question in the Setup. It has no README of its own either: the README of its language introduces it in a few lines, and the wiki page `<language>-Dialects` tells the rest.

## Keeping this wiki current

The wiki lives in **`docs/wiki/`** in the repository. The workflow `wiki.yml` copies it to the GitHub wiki on every push to `main` that touches `docs/wiki/`. **Don't edit pages on the wiki website** – they are overwritten.

- English pages: `docs/wiki/<Page>.md`
- Translations: `docs/wiki/<lang>-<Page>.md` (wiki page names must be unique)
- Every change to a feature or setting → update the English page **and** the 40 translations in the same pull request.
- `tests/test_wiki.py` checks that every page exists in all 41 languages and that wiki links point to existing pages.
