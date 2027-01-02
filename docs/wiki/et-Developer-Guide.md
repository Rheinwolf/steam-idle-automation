# Arendaja juhend

## Hoidla ülesehitus

| Tee | Sisu |
|---|---|
| `src/steam_idle/` | Pythoni/Qt programm (`app.py` kasutajaliides, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = üks mäng, `library.py`, `freepackages.py`, tööriistad …) |
| `mobile/` | telefonirakendus (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Pythoni testid (`unittest`), jäljendatud Steami teegid C-s |
| `packaging/` | PyInstalleri/Inno Setupi skriptid, ehitamise abivahendid |
| `docs/` | `REMOTE_API.md`, tõlked kaustas `docs/i18n/<lang>/`, **see viki kaustas `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Käivitamine ja testimine

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: kasutajaliides
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI kasutab unittesti – kirjutage testid unittest.TestCase klassidena
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Tööprotsess väljastab `STATUS starting|achievements|running|finished|stopped|error`; väljumiskoodid `0` lõpetatud/peatatud, `2` teegi probleem, `3` Steami käivitamine ebaõnnestus.

## Projekti reeglid

- Kõik **inglise keeles**, lisaks 40 tõlget: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Üks ühine versiooninumber failides `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Mitte kunagi kahekohalisi osi (2.10.0 pole); väikesed asjad = viimase numbri samm.
- Iga versioon: kirjed failides `CHANGELOG.md`, `CHANGELOG-Python.md` (ja `CHANGELOG-Mobile.md`, kui telefonirakendus muutus), lisaks nende 40 tõlget.
- Hoidla kasutab **SHA-256 objekti-ID-sid**: `actions/checkout` ei tööta, töövood kasutavad käsku `git init --object-format=sha256`.
- Salvestage andmefaile ainult mooduli **safe_store** kaudu (`src/steam_idle/safe_store.py`): ainulaadne ajutine fail, kontroll, `.bak`, lukk ja liitmine, kui salvestab mitu programmi (aken, serverirežiim). Ühised testiandmed: `tests/fixtures/shared/`.

## Ilmub

Iga push harusse `main` ehitab ühe väljalaske `v<VERSION>`: Windowsi Setup/kaasaskantav, macOS-i `.dmg`/kaasaskantav, Linuxi `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Androidi `.apk`, allkirjastamata iOS-i `.ipa`, lähtekoodi ZIP ja GHCR-i Dockeri pakett. Maci ja iPhone’i failid tulevad pärast väljalaset (`mac-files.yml`).

Väljalase ehitatakse alles pärast seda, kui töö `verify` (`python -m unittest`) on läbitud.

## SQLite (1.3.3)

Programm kasutab kaustas `third_party/sqlite` kinnistatud SQLite’i (`VERSION.json` hoiab versiooni ja iga sqlite.org-i faili SHA3-256 summat). Pythoni rakenduse Windowsi ehitus võtab selle versiooni ametliku `sqlite3.dll` faili. CI-töö *SQLite is the newest release* läheb punaseks, kui sqlite.org-is on uuem: käivitage `python packaging/sqlite_latest.py --update` ja tehke `third_party/sqlite` kohta commit.

## Tasuta pakettide vahemälu liigiti (1.3.4)

Poeotsing käib üks kord sisu liigi kohta (`stream_all_kinds` / `FreeScanOptions.onlyKind`), kuvatud liigid enne; filter rakendub kuvamisel (`cached_kinds_view` / `filterAndSort`). `cache_store` teeb pärast iga salvestamist passiivse `wal_checkpoint` ja sulgemisel `TRUNCATE`; `info()` loeb osa `items` kirjeteks ja iga rida suuruseks.

## Eelvaate Setup iga pull requesti kohta (1.3.5)

`.github/workflows/preview-setup.yml` ehitab x64 Setupi, siis ühise `…-Windows-Setup.exe` failiga `installer_combo.iss` (ARM64-programmid jäetakse välja, skript lisab need ainult siis, kui need on olemas), teeb Setupi akna enesekontrolli ja laadib selle üles artefaktina `preview-windows-setup` (hoitakse 7 päeva). Uuem push samasse pull requesti tühistab vanema ehituse.

## Keele lisamine (3.6.0)

Kõik arvutirakenduse tekstid on failides `languages/<code>.json`, üks fail keele kohta, teemade järgi sorditud. Uus keel ei vaja koodi:

1. `python packaging/languages.py new <code> <name> <English name>` loob faili ingliskeelsete tekstidega. Selle esimene rida ütleb, kuidas keel end nimetab ja kuidas süsteemid seda nimetavad; muud loendit pole (3.6.5).
2. Tõlkige see ja jätke kõik, mis on `{curly brackets}` sees, nii nagu on. `python packaging/languages.py open <code>` näitab, mis veel puudub.
3. `python packaging/languages.py write` ja siis `check`. See lisab keele ka Setupidesse.
4. Keele juurde kuuluvad ka telefonirakendused, brauserilaiendus, pluginad, see viki, README ja muudatuste logid. `python packaging/language_complete.py <code>` näitab, mis puudub; keel ilmub alles siis, kui midagi ei puudu. Ainult murre (`dialect_of`) saab hakkama ilma viki, muudatuste logide ja Setupi küsimuseta. Sellel pole ka oma README-d: seda tutvustab mõne reaga selle keele README ja ülejäänu räägib vikileht `<language>-Dialects`.

## Selle viki ajakohasena hoidmine

Viki elab hoidlas kaustas **`docs/wiki/`**. Töövoog `wiki.yml` kopeerib selle GitHubi vikisse iga push’iga harusse `main`, mis puudutab kausta `docs/wiki/`. **Ärge muutke lehti viki veebisaidil** – need kirjutatakse üle.

- Ingliskeelsed lehed: `docs/wiki/<Page>.md`
- Tõlked: `docs/wiki/<lang>-<Page>.md` (viki lehtede nimed peavad olema ainulaadsed)
- Iga funktsiooni või sätte muudatus → uuendage samas pull requestis ingliskeelset lehte **ja** 40 tõlget.
- `tests/test_wiki.py` kontrollib, et iga leht on olemas kõigis 41 keeles ja et viki lingid viivad olemasolevatele lehtedele.
