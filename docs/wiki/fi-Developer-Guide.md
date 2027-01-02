# Kehittäjän opas

## Tietovaraston rakenne

| Polku | Sisältö |
|---|---|
| `src/steam_idle/` | Python/Qt-ohjelma (`app.py` käyttöliittymä, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = yksi peli, `library.py`, `freepackages.py`, työkalut …) |
| `mobile/` | puhelinsovellus (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-testit (`unittest`), väärennetyt Steam-kirjastot C:llä |
| `packaging/` | PyInstaller-/Inno Setup -skriptit, koontiapurit |
| `docs/` | `REMOTE_API.md`, käännökset kansiossa `docs/i18n/<lang>/`, **tämä wiki kansiossa `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Suorita ja testaa

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: käyttöliittymä
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI käyttää unittestia – kirjoita testit muotoon unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Apuprosessi tulostaa `STATUS starting|achievements|running|finished|stopped|error`; poistumiskoodit: `0` valmis/pysäytetty, `2` kirjasto-ongelma, `3` Steamin alustus epäonnistui.

## Projektin säännöt

- Kaikki **englanniksi** ja lisäksi 40 käännöstä: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Yksi yhteinen versionumero tiedostoissa `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Ei koskaan kaksinumeroisia osia (ei 2.10.0); pienet asiat = patch-askel.
- Jokainen versio: merkinnät tiedostoihin `CHANGELOG.md`, `CHANGELOG-Python.md` (ja `CHANGELOG-Mobile.md`, jos puhelinsovellus muuttui) sekä niiden 40 käännökseen.
- Tietovarasto käyttää **SHA-256-objektitunnisteita**: `actions/checkout` ei toimi, työnkulut käyttävät komentoa `git init --object-format=sha256`.
- Tallenna datatiedostot vain **safe_store**-moduulin kautta (`src/steam_idle/safe_store.py`): yksilöllinen väliaikaistiedosto, tarkistus, `.bak`, lukitus ja yhdistäminen, kun useampi ohjelma tallentaa (ikkuna, palvelintila). Yhteinen testidata: `tests/fixtures/shared/`.

## Julkaisu

Jokainen push haaraan `main` koostaa yhden julkaisun `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, allekirjoittamaton iOS `.ipa`, lähdekoodin ZIP ja GHCR-Docker-paketti. Macin ja iPhonen tiedostot seuraavat julkaisun jälkeen (`mac-files.yml`).

Julkaisu koostetaan vasta, kun työ `verify` (`python -m unittest`) on mennyt läpi.

## SQLite (1.3.3)

Ohjelma käyttää kansioon `third_party/sqlite` kiinnitettyä SQLiteä (`VERSION.json` sisältää version ja jokaisen sqlite.org-tiedoston SHA3-256:n). Python-sovelluksen Windows-koontiversio ottaa kyseisen version virallisen `sqlite3.dll`:n. CI-työ *SQLite is the newest release* muuttuu punaiseksi, kun sqlite.orgissa on uudempi: suorita `python packaging/sqlite_latest.py --update` ja commitoi `third_party/sqlite`.

## Ilmaispakettien välimuisti lajeittain (1.3.4)

Kauppahaku suoritetaan kerran sisältölajia kohti (`stream_all_kinds` / `FreeScanOptions.onlyKind`), näytettävät lajit ensin; suodatin otetaan käyttöön näytettäessä (`cached_kinds_view` / `filterAndSort`). `cache_store` suorittaa passiivisen `wal_checkpoint`-toiminnon jokaisen tallennuksen jälkeen ja `TRUNCATE`-toiminnon suljettaessa; `info()` laskee `items`-osan merkintöinä ja jokaisen rivin kokona.

## Esikatselu-asennusohjelma jokaiselle pull requestille (1.3.5)

`.github/workflows/preview-setup.yml` koostaa x64-asennusohjelman ja sitten yhdistetyn `…-Windows-Setup.exe`-tiedoston `installer_combo.iss`-skriptillä (ARM64-ohjelmat jätetään pois, skripti lisää ne vain, jos ne ovat paikalla), suorittaa asennusikkunan itsetestin ja lataa sen artefaktina `preview-windows-setup` (säilyy 7 päivää). Uudempi push samaan pull requestiin peruu vanhemman koonnin.

## Lisää kieli (3.6.0)

Kaikki työpöytäsovelluksen tekstit ovat tiedostoissa `languages/<code>.json`, yksi tiedosto kieltä kohti, aiheittain järjestettynä. Uusi kieli ei vaadi koodia:

1. `python packaging/languages.py new <code> <name> <English name>` luo tiedoston englanninkielisin tekstein. Sen ensimmäinen rivi kertoo, mikä kielen nimi on ja miksi järjestelmät sitä kutsuvat; muuta luetteloa ei ole (3.6.5).
2. Käännä se ja jätä kaikki `{curly brackets}`-merkintöjen sisällä ennalleen. `python packaging/languages.py open <code>` näyttää, mitä vielä puuttuu.
3. `python packaging/languages.py write` ja sitten `check`. Tämä lisää kielen myös asennusohjelmiin.
4. Myös puhelinsovellukset, selainlaajennus, liitännäiset, tämä wiki, README ja muutoslokit kuuluvat mukaan. `python packaging/language_complete.py <code>` näyttää, mitä puuttuu; kieli julkaistaan vasta, kun mitään ei puutu. Vain murre (`dialect_of`) pärjää ilman wikiä, muutoslokeja ja asennusohjelman kysymystä. Sillä ei ole myöskään omaa README-tiedostoa: sen kielen README esittelee sen muutamalla rivillä, ja wikisivu `<language>-Dialects` kertoo loput.

## Tämän wikin pitäminen ajan tasalla

Wiki on tietovaraston kansiossa **`docs/wiki/`**. Työnkulku `wiki.yml` kopioi sen GitHub-wikiin jokaisella pushilla haaraan `main`, joka koskee kansiota `docs/wiki/`. **Älä muokkaa sivuja wikin verkkosivulla** – ne korvataan.

- Englanninkieliset sivut: `docs/wiki/<Page>.md`
- Käännökset: `docs/wiki/<lang>-<Page>.md` (wikisivujen nimien on oltava yksilöllisiä)
- Jokainen muutos toimintoon tai asetukseen → päivitä englanninkielinen sivu **ja** 40 käännöstä samassa pull requestissa.
- `tests/test_wiki.py` tarkistaa, että jokainen sivu on olemassa kaikilla 41 kielellä ja että wikilinkit osoittavat olemassa oleville sivuille.
