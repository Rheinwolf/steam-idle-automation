# Guida per sviluppatori

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `src/steam_idle/` | programma Python/Tkinter (`app.py` interfaccia, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un gioco, `library.py`, `freepackages.py`, strumenti …) |
| `flutter_preview/` | programma Flutter/Dart (`lib/main.dart`, `lib/core/*`, worker Dart `bin/steam_worker.dart`) |
| `mobile/` | app per telefono (Flutter, Android + iOS) |
| `tests/` | test Python (`unittest`), finte librerie Steam in C |
| `packaging/` | script PyInstaller/Inno Setup, aiuti per la build |
| `docs/` | `REMOTE_API.md`, traduzioni in `docs/i18n/<lang>/`, **questa wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `release.yml`, `wiki.yml` |

## Avviare e testare

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: l'interfaccia
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI usa unittest – scrivi i test come unittest.TestCase
cd flutter_preview && flutter test
```

Il worker stampa `STATUS starting|achievements|running|finished|stopped|error`; codici di uscita `0` finito/fermato, `2` problema di libreria, `3` init di Steam fallito.

## Regole del progetto

- Tutto in **inglese**, più 16 traduzioni: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Entrambi i programmi** ricevono ogni funzione (parità).
- Un numero di versione comune in `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` in `flutter_preview/lib/main.dart` e `mobile/lib/version.dart`. Mai parti a due cifre (niente 2.10.0); piccole cose = passo di patch.
- Ogni versione: voci in `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (e `CHANGELOG-Mobile.md` se cambia l'app) più le loro 16 traduzioni.
- Il repository usa **ID oggetto SHA-256**: `actions/checkout` non funziona, i workflow usano `git init --object-format=sha256`.

## Release

Ogni push su `main` crea una release `v<VERSION>`: Setup/Portable Windows per entrambi i programmi + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS non firmato, ZIP dei sorgenti e un pacchetto Docker GHCR.

## Tenere aggiornata questa wiki

La wiki si trova in **`docs/wiki/`** nel repository. Il workflow `wiki.yml` la copia nella wiki di GitHub a ogni push su `main` che modifica `docs/wiki/`. **Non modificare le pagine sul sito della wiki** – vengono sovrascritte.

- Pagine in inglese: `docs/wiki/<Pagina>.md`
- Traduzioni: `docs/wiki/<lang>/<lang>-<Pagina>.md` (i nomi delle pagine devono essere unici)
- Ogni modifica a una funzione o impostazione → aggiorna la pagina inglese **e** le 16 traduzioni nella stessa pull request.
- `tests/test_wiki.py` verifica che ogni pagina esista in tutte le 17 lingue e che i link della wiki puntino a pagine esistenti.
