# Vodič za razvojne programere

## Raspored repozitorija

| Putanja | Sadržaj |
|---|---|
| `src/steam_idle/` | Python/Qt program (`app.py` sučelje, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = jedna igra, `library.py`, `freepackages.py`, alati …) |
| `mobile/` | telefonska aplikacija (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python testovi (`unittest`), lažne Steam biblioteke u C-u |
| `packaging/` | skripte za PyInstaller/Inno Setup, pomoćnici za izgradnju |
| `docs/` | `REMOTE_API.md`, prijevodi u `docs/i18n/<lang>/`, **ovaj wiki u `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Pokretanje i testiranje

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: sučelje
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI koristi unittest – testove piši kao unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Radni proces ispisuje `STATUS starting|achievements|running|finished|stopped|error`; izlazni kodovi `0` završeno/zaustavljeno, `2` problem s bibliotekom, `3` pokretanje Steama nije uspjelo.

## Pravila projekta

- Sve na **engleskom**, uz 40 prijevod: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Jedan zajednički broj verzije u `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nikad dvoznamenkasti dijelovi (nema 2.10.0); sitnice = zadnji broj.
- Svaka verzija: unosi u `CHANGELOG.md`, `CHANGELOG-Python.md` (i `CHANGELOG-Mobile.md` ako se promijenila telefonska aplikacija) uz njihov 40 prijevod.
- Repozitorij koristi **SHA-256 oznake objekata**: `actions/checkout` ne radi, radni tijekovi koriste `git init --object-format=sha256`.
- Datoteke s podacima spremaj samo putem **safe_store** (`src/steam_idle/safe_store.py`): privremena datoteka jedinstvenog naziva, provjera, `.bak`, zaključavanje i spajanje kad sprema više programa (prozor, način poslužitelja). Zajednički testni podaci: `tests/fixtures/shared/`.

## Izlazi

Svaki push na `main` gradi jedno izdanje `v<VERSION>`: Windows Setup/prenosivo, macOS `.dmg`/prenosivo, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, nepotpisani iOS `.ipa`, ZIP izvornog koda i GHCR Docker paket. Datoteke za Mac i iPhone stižu nakon izdanja (`mac-files.yml`).

Izdanje se gradi tek kad posao `verify` (`python -m unittest`) prođe.

## SQLite (1.3.3)

Program koristi SQLite pričvršćen u `third_party/sqlite` (`VERSION.json` drži verziju i SHA3-256 svake datoteke sa sqlite.org). Windows izgradnja Python aplikacije uzima službeni `sqlite3.dll` te verzije. CI posao *SQLite is the newest release* pocrveni kad sqlite.org ima noviju: pokreni `python packaging/sqlite_latest.py --update` i commitaj `third_party/sqlite`.

## Međuspremnik Besplatnih paketa po vrsti (1.3.4)

Pretraga trgovine ide jednom po vrsti sadržaja (`stream_all_kinds` / `FreeScanOptions.onlyKind`), najprije prikazane vrste; filtar se primjenjuje pri prikazu (`cached_kinds_view` / `filterAndSort`). `cache_store` nakon svakog spremanja izvodi pasivni `wal_checkpoint`, a pri zatvaranju `TRUNCATE`; `info()` dio `items` broji kao unose, a svaki redak kao veličinu.

## Pretpregled Setupa po pull requestu (1.3.5)

`.github/workflows/preview-setup.yml` gradi x64 Setup, zatim zajednički `…-Windows-Setup.exe` s `installer_combo.iss` (ARM64 programi se izostavljaju, skripta ih dodaje samo kad postoje), pokreće samoprovjeru prozora Setupa i prenosi ga kao artefakt `preview-windows-setup` (čuva se 7 dana). Noviji push na isti pull request prekida stariju izgradnju.

## Dodavanje jezika (3.6.0)

Svi tekstovi aplikacije za računalo nalaze se u `languages/<code>.json`, jedna datoteka po jeziku, poredano po temama. Novom jeziku ne treba kod:

1. `python packaging/languages.py new <code> <name> <English name>` izrađuje datoteku s engleskim tekstovima. Njezin prvi redak kaže kako se jezik zove i kako ga zovu sustavi; drugog popisa nema (3.6.5).
2. Prevedi je i ostavi sve u `{curly brackets}` kako jest. `python packaging/languages.py open <code>` pokazuje što još nedostaje.
3. `python packaging/languages.py write`, zatim `check`. To jezik dodaje i u Setupe.
4. Tome pripadaju i telefonske aplikacije, proširenje preglednika, dodaci, ovaj wiki, README i popisi promjena. `python packaging/language_complete.py <code>` pokazuje što nedostaje; jezik izlazi tek kad ne nedostaje ništa. Samo dijalekt (`dialect_of`) može bez wikija, popisa promjena i pitanja u Setupu. Nema ni vlastiti README: u nekoliko ga redaka predstavlja README njegova jezika, a ostalo govori wiki stranica `<language>-Dialects`.

## Održavanje ovog wikija

Wiki živi u **`docs/wiki/`** u repozitoriju. Radni tijek `wiki.yml` kopira ga na GitHub wiki pri svakom pushu na `main` koji dira `docs/wiki/`. **Ne uređuj stranice na web-stranici wikija** – bit će prepisane.

- Engleske stranice: `docs/wiki/<Page>.md`
- Prijevodi: `docs/wiki/<lang>-<Page>.md` (nazivi wiki stranica moraju biti jedinstveni)
- Svaka promjena funkcije ili postavke → ažuriraj englesku stranicu **i** 40 prijevod u istom pull requestu.
- `tests/test_wiki.py` provjerava postoji li svaka stranica na sva 41 jezika i vode li wiki poveznice na postojeće stranice.
