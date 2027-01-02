# Kūrėjo vadovas

## Saugyklos sandara

| Kelias | Turinys |
|---|---|
| `src/steam_idle/` | Python/Qt programa (`app.py` – sąsaja, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = vienas žaidimas, `library.py`, `freepackages.py`, įrankiai …) |
| `mobile/` | telefono programėlė (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python testai (`unittest`), netikros Steam bibliotekos C kalba |
| `packaging/` | PyInstaller ir Inno Setup scenarijai, surinkimo pagalbininkai |
| `docs/` | `REMOTE_API.md`, vertimai aplanke `docs/i18n/<lang>/`, **šis vikis aplanke `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Paleidimas ir testai

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: sąsaja
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI naudoja unittest – testus rašykite kaip unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Procesas išveda `STATUS starting|achievements|running|finished|stopped|error`; užbaigimo kodai: `0` baigta ar sustabdyta, `2` bibliotekos bėda, `3` Steam paleidimas nepavyko.

## Projekto taisyklės

- Viskas **angliškai** ir dar 40 vertimas: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Vienas bendras versijos numeris failuose `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Niekada jokių dviženklių dalių (ne 2.10.0); smulkmenos = pataisos žingsnis.
- Kiekviena versija: įrašai failuose `CHANGELOG.md`, `CHANGELOG-Python.md` (ir `CHANGELOG-Mobile.md`, jei pasikeitė telefono programėlė) bei jų 40 vertimas.
- Saugykla naudoja **SHA-256 objektų identifikatorius**: `actions/checkout` neveikia, darbo eigos naudoja `git init --object-format=sha256`.
- Duomenų failus rašykite tik per **safe_store** (`src/steam_idle/safe_store.py`): unikalus laikinas failas, patikra, `.bak`, užraktas ir sujungimas, kai rašo kelios programos (langas, serverio režimas). Bendri testų duomenys: `tests/fixtures/shared/`.

## Išleidimas

Kiekvienas įkėlimas į `main` surenka vieną leidimą `v<VERSION>`: Windows Setup ir nešiojamą versiją, macOS `.dmg` ir nešiojamą, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, nepasirašytą iOS `.ipa`, pirminio kodo ZIP ir GHCR Docker paketą. Mac ir iPhone failai atkeliauja po leidimo (`mac-files.yml`).

Leidimas surenkamas tik sėkmingai praėjus užduočiai `verify` (`python -m unittest`).

## SQLite (1.3.3)

Programa naudoja SQLite, nustatytą aplanke `third_party/sqlite` (`VERSION.json` laiko versiją ir kiekvieno failo iš sqlite.org SHA3-256). Python programos Windows versija ima oficialų tos versijos `sqlite3.dll`. CI užduotis *SQLite is the newest release* parausta, kai sqlite.org turi naujesnę: paleiskite `python packaging/sqlite_latest.py --update` ir įrašykite `third_party/sqlite`.

## Nemokamų paketų podėlis pagal rūšį (1.3.4)

Parduotuvės paieška vyksta po kartą kiekvienai turinio rūšiai (`stream_all_kinds` / `FreeScanOptions.onlyKind`), pirma rodomoms rūšims; filtras taikomas rodant (`cached_kinds_view` / `filterAndSort`). `cache_store` po kiekvieno įrašymo paleidžia pasyvų `wal_checkpoint`, o uždarydamas – `TRUNCATE`; `info()` įrašais laiko `items` dalį, o dydžiu – kiekvieną eilutę.

## Bandomasis Setup kiekvienam pakeitimų prašymui (1.3.5)

`.github/workflows/preview-setup.yml` surenka x64 Setup, tada su `installer_combo.iss` – bendrą `…-Windows-Setup.exe` (be ARM64 programų, scenarijus jas prideda tik tada, kai jos yra), paleidžia Setup lango savipatikrą ir įkelia jį kaip artefaktą `preview-windows-setup` (laikomas 7 dienas). Naujesnis įkėlimas į tą patį prašymą senesnį surinkimą nutraukia.

## Pridėti kalbą (3.6.0)

Visi kompiuterio programos tekstai yra failuose `languages/<code>.json`, po vieną failą kalbai, surikiuoti pagal temas. Naujai kalbai kodo nereikia:

1. `python packaging/languages.py new <code> <name> <English name>` sukuria failą su angliškais tekstais. Jo pirmoji eilutė pasako, kaip kalba vadinasi ir kaip ją vadina sistemos; jokio kito sąrašo nėra (3.6.5).
2. Išverskite jį, o viską `{curly brackets}` palikite kaip yra. `python packaging/languages.py open <code>` rodo, ko dar trūksta.
3. `python packaging/languages.py write`, o paskui `check`. Tai prideda kalbą ir į Setup.
4. Jai priklauso ir telefono programėlės, naršyklės plėtinys, įskiepiai, šis vikis, README ir pakeitimų sąrašai. `python packaging/language_complete.py <code>` rodo, ko trūksta; kalba išleidžiama tik tada, kai netrūksta nieko. Tik tarmė (`dialect_of`) apsieina be vikio, pakeitimų sąrašų ir klausimo Setup lange. Atskiro README ji taip pat neturi: jos kalbos README pristato ją keliomis eilutėmis, o visa kita papasakoja vikio puslapis `<language>-Dialects`.

## Kad vikis nepasentų

Vikis gyvena saugyklos aplanke **`docs/wiki/`**. Darbo eiga `wiki.yml` jį nukopijuoja į GitHub vikį kiekvieną kartą, kai įkėlimas į `main` paliečia `docs/wiki/`. **Nekeiskite puslapių vikio svetainėje** – jie perrašomi.

- Angliški puslapiai: `docs/wiki/<Page>.md`
- Vertimai: `docs/wiki/<lang>-<Page>.md` (vikio puslapių pavadinimai turi nesikartoti)
- Kiekvienas funkcijos ar nustatymo pakeitimas → tame pačiame pakeitimų prašyme atnaujinkite anglišką puslapį **ir** 40 vertimą.
- `tests/test_wiki.py` tikrina, ar kiekvienas puslapis yra visomis 41 kalbomis ir ar vikio nuorodos veda į esamus puslapius.
