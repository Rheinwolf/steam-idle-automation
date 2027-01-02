# Entwickler-Handbuch

## Aufbau des Repositorys

| Pfad | Inhalt |
|---|---|
| `src/steam_idle/` | Python/Qt-Programm (`app.py` Oberfläche, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ein Spiel, `library.py`, `freepackages.py`, Werkzeuge …) |
| `mobile/` | Handy-App (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-Tests (`unittest`), Fake-Steam-Bibliotheken in C |
| `packaging/` | PyInstaller-/Inno-Setup-Skripte, Bau-Helfer |
| `docs/` | `REMOTE_API.md`, Übersetzungen in `docs/i18n/<lang>/`, **dieses Wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Starten und testen

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: die Oberfläche
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI nutzt unittest – Tests als unittest.TestCase schreiben
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Der Worker gibt `STATUS starting|achievements|running|finished|stopped|error` aus; Exit-Codes `0` fertig/gestoppt, `2` Bibliotheksproblem, `3` Steam-Init fehlgeschlagen.

## Regeln des Projekts

- Alles auf **Englisch**, plus 40 Übersetzungen: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Eine gemeinsame Versionsnummer in `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nie zweistellige Teile (kein 2.10.0); Kleinigkeiten = Patch-Schritt.
- Jede Version: Einträge in `CHANGELOG.md`, `CHANGELOG-Python.md` (und `CHANGELOG-Mobile.md`, wenn sich die Handy-App geändert hat) plus ihre 40 Übersetzungen.
- Das Repository nutzt **SHA-256-Objekt-IDs**: `actions/checkout` funktioniert nicht, die Workflows nutzen `git init --object-format=sha256`.
- Datendateien nur über **safe_store** speichern (`src/steam_idle/safe_store.py`): eindeutige temporäre Datei, Prüfung, `.bak`, Sperre und Zusammenführen, wenn mehrere Programme speichern (Fenster, Server-Modus). Gemeinsame Testdaten: `tests/fixtures/shared/`.

## Release

Jeder Push auf `main` baut ein Release `v<VERSION>`: Windows-Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android-`.apk`, unsignierte iOS-`.ipa`, Quellcode-ZIP und ein GHCR-Docker-Paket. Mac- und iPhone-Dateien folgen nach dem Release (`mac-files.yml`).

Ein Release wird erst gebaut, wenn der Job `verify` (`python -m unittest`) bestanden ist.

## SQLite (1.3.3)

Das Programm nutzt die in `third_party/sqlite` festgelegte SQLite (`VERSION.json` enthält die Version und die SHA3-256-Prüfsumme jeder Datei von sqlite.org). Der Windows-Build der Python-App nimmt die offizielle `sqlite3.dll` dieser Version. Der CI-Job *SQLite is the newest release* wird rot, sobald sqlite.org eine neuere hat: `python packaging/sqlite_latest.py --update` ausführen und `third_party/sqlite` committen.

## Free-Packages-Cache pro Art (1.3.4)

Die Store-Suche läuft einmal pro Inhaltsart (`stream_all_kinds` / `FreeScanOptions.onlyKind`), angezeigte Arten zuerst; gefiltert wird beim Anzeigen (`cached_kinds_view` / `filterAndSort`). `cache_store` macht nach jedem Speichern einen passiven `wal_checkpoint` und beim Schließen `TRUNCATE`; `info()` zählt den Teil `items` als Einträge und jede Zeile als Größe.

## Vorab-Setup pro Pull Request (1.3.5)

`.github/workflows/preview-setup.yml` baut das x64-Setup, danach mit `installer_combo.iss` das gemeinsame `…-Windows-Setup.exe` (die ARM64-Programme fehlen, das Skript nimmt sie nur auf, wenn sie da sind), führt den Selbsttest des Setup-Fensters aus und lädt es als Artefakt `preview-windows-setup` hoch (7 Tage aufbewahrt). Ein neuerer Push auf denselben Pull Request bricht den älteren Bau ab.

## Eine Sprache hinzufügen (3.6.0)

Alle Texte der Desktop-App liegen in `languages/<code>.json`, eine Datei je Sprache, nach Themen sortiert. Eine neue Sprache braucht keinen Code:

1. `python packaging/languages.py new <code> <Name> <englischer Name>` legt die Datei mit den englischen Texten an. Ihre erste Zeile sagt, wie die Sprache heißt und wie die Systeme sie nennen; eine andere Liste gibt es nicht (3.6.5).
2. Übersetzen und alles in `{geschweiften Klammern}` lassen, wie es ist. `python packaging/languages.py open <code>` zeigt, was noch fehlt.
3. `python packaging/languages.py write` und danach `check`. Das trägt die Sprache auch in die Setups ein.
4. Auch die Handy-Apps, die Browser-Erweiterung, die Plugins, dieses Wiki, die README und die Änderungsprotokolle gehören dazu. `python packaging/language_complete.py <code>` zeigt, was fehlt; eine Sprache erscheint erst, wenn nichts mehr fehlt. Nur ein Dialekt (`dialect_of`) kommt ohne Wiki, Änderungsprotokolle und die Frage im Setup aus. Auch eine eigene README hat er nicht: Die README seiner Sprache stellt ihn in ein paar Zeilen vor, den Rest erzählt die Wiki-Seite `<Sprache>-Dialects`.

## Dieses Wiki aktuell halten

Das Wiki liegt in **`docs/wiki/`** im Repository. Der Workflow `wiki.yml` kopiert es bei jedem Push auf `main`, der `docs/wiki/` ändert, ins GitHub-Wiki. **Seiten nicht auf der Wiki-Website bearbeiten** – sie werden überschrieben.

- Englische Seiten: `docs/wiki/<Seite>.md`
- Übersetzungen: `docs/wiki/<lang>-<Seite>.md` (Wiki-Seitennamen müssen eindeutig sein)
- Jede Änderung an einer Funktion oder Einstellung → englische Seite **und** die 40 Übersetzungen im selben Pull Request aktualisieren.
- `tests/test_wiki.py` prüft, dass jede Seite in allen 41 Sprachen existiert und Wiki-Links auf vorhandene Seiten zeigen.
