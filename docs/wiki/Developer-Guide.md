# Developer guide

## Repository layout

| Path | Content |
|---|---|
| `src/steam_idle/` | Python/Tkinter program (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = one game, `library.py`, `freepackages.py`, tools …) |
| `flutter_preview/` | Flutter/Dart program (`lib/main.dart`, `lib/core/*`, Dart worker `bin/steam_worker.dart`) |
| `mobile/` | phone app (Flutter, Android + iOS) |
| `tests/` | Python tests (`unittest`), fake Steam libraries in C |
| `packaging/` | PyInstaller/Inno Setup scripts, build helpers |
| `docs/` | `REMOTE_API.md`, translations in `docs/i18n/<lang>/`, **this wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Run and test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: the GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI uses unittest – write tests as unittest.TestCase
cd flutter_preview && flutter test
```

The worker prints `STATUS starting|achievements|running|finished|stopped|error`; exit codes `0` finished/stopped, `2` library problem, `3` Steam init failed.

## Rules of the project

- Everything in **English**, plus 16 translations: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Both programs** get every feature (feature parity).
- One shared version number in `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` in `flutter_preview/lib/main.dart` and `mobile/lib/version.dart`. Never two-digit parts (no 2.10.0); small things = patch step.
- Every version: entries in `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (and `CHANGELOG-Mobile.md` if the phone app changed) plus their 16 translations.
- The repository uses **SHA-256 object IDs**: `actions/checkout` doesn't work, the workflows use `git init --object-format=sha256`.
- Save data files only through **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): unique temporary file, check, `.bak`, lock and merge when both programs save. Shared test data for both apps: `tests/fixtures/shared/`.

## Release

Every push to `main` builds one release `v<VERSION>`: Windows Setup/Portable for both programs + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, unsigned iOS `.ipa`, source ZIP and a GHCR Docker package. Mac and iPhone files follow after the release (`mac-files.yml`).

A release is built only after the job `verify` (all Python and Flutter tests plus `flutter analyze`) has passed.

## SQLite (3.7.6)

Both programs use the SQLite pinned in `third_party/sqlite` (`VERSION.json` holds the version and the SHA3-256 of every file from sqlite.org). The Flutter app compiles `sqlite3.c` through the `hooks` section of `flutter_preview/pubspec.yaml`; the Windows build of the Python app takes the official `sqlite3.dll` of that version. The CI job *SQLite is the newest release* turns red when sqlite.org has a newer one: run `python packaging/sqlite_latest.py --update` and commit `third_party/sqlite`. `sqlite3.c` and `sqlite3.h` are not stored in git (code scanners would report upstream SQLite code as ours): `python packaging/sqlite_latest.py --fetch` downloads them, checked against the pinned SHA3-256, before every Flutter build – run it once locally too.

## Free Packages cache per kind (3.7.7)

The Store search runs once per content kind (`stream_all_kinds` / `FreeScanOptions.onlyKind`), shown kinds first; the filter is applied when showing (`cached_kinds_view` / `filterAndSort`). `cache_store` runs a passive `wal_checkpoint` after each save and `TRUNCATE` on close; `info()` counts the `items` part as entries and every row as size.

## Preview Setup per pull request (3.7.8)

`.github/workflows/preview-setup.yml` builds the Python and Flutter x64 Setups in parallel, then the combined `…-Windows-Setup.exe` with `installer_combo.iss` (the ARM64 programs are left out, the script only adds them when present), runs the Setup window self-test and uploads it as the artifact `preview-windows-setup` (kept 7 days). A newer push to the same pull request cancels the older build.

## Keeping this wiki current

The wiki lives in **`docs/wiki/`** in the repository. The workflow `wiki.yml` copies it to the GitHub wiki on every push to `main` that touches `docs/wiki/`. **Don't edit pages on the wiki website** – they are overwritten.

- English pages: `docs/wiki/<Page>.md`
- Translations: `docs/wiki/<lang>-<Page>.md` (wiki page names must be unique)
- Every change to a feature or setting → update the English page **and** the 16 translations in the same pull request.
- `tests/test_wiki.py` checks that every page exists in all 17 languages and that wiki links point to existing pages.
