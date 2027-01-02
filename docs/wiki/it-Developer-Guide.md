# Guida per sviluppatori

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `src/steam_idle/` | programma Python/Qt (`app.py` interfaccia, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un gioco, `library.py`, `freepackages.py`, strumenti …) |
| `mobile/` | app per telefono (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | test Python (`unittest`), finte librerie Steam in C |
| `packaging/` | script PyInstaller/Inno Setup, aiuti per la build |
| `docs/` | `REMOTE_API.md`, traduzioni in `docs/i18n/<lang>/`, **questa wiki in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Avviare e testare

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: l'interfaccia
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: la CI usa unittest – scrivi i test come unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Il worker stampa `STATUS starting|achievements|running|finished|stopped|error`; codici di uscita `0` finito/fermato, `2` problema di libreria, `3` init di Steam fallito.

## Regole del progetto

- Tutto in **inglese**, più 40 traduzioni: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Un numero di versione comune in `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Mai parti a due cifre (niente 2.10.0); piccole cose = passo di patch.
- Ogni versione: voci in `CHANGELOG.md`, `CHANGELOG-Python.md` (e `CHANGELOG-Mobile.md` se cambia l'app) più le loro 40 traduzioni.
- Il repository usa **ID oggetto SHA-256**: `actions/checkout` non funziona, i workflow usano `git init --object-format=sha256`.
- Salva i file di dati solo tramite **safe_store** (`src/steam_idle/safe_store.py`): file temporaneo univoco, verifica, `.bak`, blocco e unione quando salvano più programmi (finestra, modalità server). Dati di test comuni: `tests/fixtures/shared/`.

## Release

Ogni push su `main` crea una release `v<VERSION>`: Setup/Portable Windows, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, `.ipa` iOS non firmato, ZIP dei sorgenti e un pacchetto Docker GHCR. I file per Mac e iPhone seguono dopo il rilascio (`mac-files.yml`).

Una release viene costruita solo dopo che il job `verify` (`python -m unittest`) è stato superato.

## SQLite (1.3.3)

Il programma usa lo SQLite fissato in `third_party/sqlite` (`VERSION.json` contiene la versione e lo SHA3-256 di ogni file di sqlite.org). La build Windows dell’app Python prende il `sqlite3.dll` ufficiale di quella versione. Il job CI *SQLite is the newest release* diventa rosso quando sqlite.org ne ha uno più recente: esegui `python packaging/sqlite_latest.py --update` e fai il commit di `third_party/sqlite`.

## Cache Free Packages per tipo (1.3.4)

La ricerca nello Store viene eseguita una volta per tipo di contenuto (`stream_all_kinds` / `FreeScanOptions.onlyKind`), prima i tipi mostrati; il filtro si applica alla visualizzazione (`cached_kinds_view` / `filterAndSort`). `cache_store` esegue un `wal_checkpoint` passivo dopo ogni salvataggio e `TRUNCATE` alla chiusura; `info()` conta la parte `items` come voci e ogni riga come dimensione.

## Setup di anteprima per pull request (1.3.5)

`.github/workflows/preview-setup.yml` crea il Setup x64, poi il `…-Windows-Setup.exe` combinato con `installer_combo.iss` (senza i programmi ARM64; lo script li aggiunge solo se presenti), esegue l'autotest della finestra di installazione e lo carica come artefatto `preview-windows-setup` (conservato 7 giorni). Un push più recente sulla stessa pull request annulla la build precedente.

## Aggiungere una lingua (3.6.0)

Tutti i testi dell'app desktop sono in `languages/<code>.json`, un file per lingua, ordinati per tema. Una nuova lingua non richiede codice:

1. `python packaging/languages.py new <code> <nome> <nome inglese>` crea il file con i testi inglesi. La sua prima riga dice come si chiama la lingua e come la chiamano i sistemi; non c'è nessun altro elenco (3.6.5).
2. Traduci e lascia com'è tutto ciò che sta tra `{parentesi graffe}`. `python packaging/languages.py open <code>` mostra che cosa manca ancora.
3. `python packaging/languages.py write` e poi `check`. Così la lingua entra anche nei Setup.
4. Ne fanno parte anche le app per telefono, l'estensione del browser, i plugin, questo wiki, il README e i registri delle modifiche. `python packaging/language_complete.py <code>` mostra che cosa manca; una lingua esce solo quando non manca nulla. Solo un dialetto (`dialect_of`) fa a meno di wiki, registri delle modifiche e domanda nel Setup. Non ha nemmeno un README proprio: quello della sua lingua lo presenta in poche righe, e la pagina del wiki `<lingua>-Dialects` racconta il resto.

## Tenere aggiornata questa wiki

La wiki si trova in **`docs/wiki/`** nel repository. Il workflow `wiki.yml` la copia nella wiki di GitHub a ogni push su `main` che modifica `docs/wiki/`. **Non modificare le pagine sul sito della wiki** – vengono sovrascritte.

- Pagine in inglese: `docs/wiki/<Pagina>.md`
- Traduzioni: `docs/wiki/<lang>-<Pagina>.md` (i nomi delle pagine devono essere unici)
- Ogni modifica a una funzione o impostazione → aggiorna la pagina inglese **e** le 40 traduzioni nella stessa pull request.
- `tests/test_wiki.py` verifica che ogni pagina esista in tutte le 41 lingue e che i link della wiki puntino a pagine esistenti.
