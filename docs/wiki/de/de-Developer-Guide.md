# Entwickler-Handbuch

## Aufbau des Repositorys

| Pfad | Inhalt |
|---|---|
| `src/steam_idle/` | Python/Tkinter-Programm (`app.py` Oberfläche, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ein Spiel, `library.py`, `freepackages.py`, Werkzeuge …) |
| `flutter_preview/` | Flutter/Dart-Programm (`lib/main.dart`, `lib/core/*`, Dart-Worker `bin/steam_worker.dart`) |
| `mobile/` | Handy-App (Flutter, Android + iOS) |
| `tests/` | Python-Tests (`unittest`), Fake-Steam-Bibliotheken in C |
| `packaging/` | PyInstaller-/Inno-Setup-Skripte, Bau-Helfer |
| `docs/` | `REMOTE_API.md`, Übersetzungen in `docs/i18n/<lang>/`, **dieses Wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `release.yml`, `wiki.yml` |

## Starten und testen

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: die Oberfläche
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI nutzt unittest – Tests als unittest.TestCase schreiben
cd flutter_preview && flutter test
```

Der Worker gibt `STATUS starting|achievements|running|finished|stopped|error` aus; Exit-Codes `0` fertig/gestoppt, `2` Bibliotheksproblem, `3` Steam-Init fehlgeschlagen.

## Regeln des Projekts

- Alles auf **Englisch**, plus 16 Übersetzungen: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Beide Programme** bekommen jede Funktion (gleicher Funktionsumfang).
- Eine gemeinsame Versionsnummer in `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` in `flutter_preview/lib/main.dart` und `mobile/lib/version.dart`. Nie zweistellige Teile (kein 2.10.0); Kleinigkeiten = Patch-Schritt.
- Jede Version: Einträge in `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (und `CHANGELOG-Mobile.md`, wenn sich die Handy-App geändert hat) plus ihre 16 Übersetzungen.
- Das Repository nutzt **SHA-256-Objekt-IDs**: `actions/checkout` funktioniert nicht, die Workflows nutzen `git init --object-format=sha256`.

## Release

Jeder Push auf `main` baut ein Release `v<VERSION>`: Windows-Setup/Portable für beide Programme + Kombi-Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android-`.apk`, unsignierte iOS-`.ipa`, Quellcode-ZIP und ein GHCR-Docker-Paket.

## Dieses Wiki aktuell halten

Das Wiki liegt in **`docs/wiki/`** im Repository. Der Workflow `wiki.yml` kopiert es bei jedem Push auf `main`, der `docs/wiki/` ändert, ins GitHub-Wiki. **Seiten nicht auf der Wiki-Website bearbeiten** – sie werden überschrieben.

- Englische Seiten: `docs/wiki/<Seite>.md`
- Übersetzungen: `docs/wiki/<lang>/<lang>-<Seite>.md` (Wiki-Seitennamen müssen eindeutig sein)
- Jede Änderung an einer Funktion oder Einstellung → englische Seite **und** die 16 Übersetzungen im selben Pull Request aktualisieren.
- `tests/test_wiki.py` prüft, dass jede Seite in allen 17 Sprachen existiert und Wiki-Links auf vorhandene Seiten zeigen.
