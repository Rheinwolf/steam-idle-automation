# Príručka pre vývojárov

## Štruktúra repozitára

| Cesta | Obsah |
|---|---|
| `src/steam_idle/` | Program v Python/Qt (`app.py` okno, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = jedna hra, `library.py`, `freepackages.py`, nástroje …) |
| `mobile/` | aplikácia v telefóne (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | testy v Pythone (`unittest`), falošné knižnice Steamu v C |
| `packaging/` | skripty PyInstaller/Inno Setup, pomôcky na zostavenie |
| `docs/` | `REMOTE_API.md`, preklady v `docs/i18n/<lang>/`, **táto wiki v `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Spustenie a testy

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: okno programu
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI používa unittest – testy píšte ako unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Pomocný proces vypisuje `STATUS starting|achievements|running|finished|stopped|error`; návratové kódy `0` dokončené/zastavené, `2` problém s knižnicou, `3` zlyhalo spustenie Steamu.

## Pravidlá projektu

- Všetko po **anglicky** a k tomu 40 prekladov: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Jedno spoločné číslo verzie v `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nikdy dvojciferné časti (žiadne 2.10.0); malé veci = krok na konci.
- Každá verzia: záznamy v `CHANGELOG.md`, `CHANGELOG-Python.md` (a v `CHANGELOG-Mobile.md`, ak sa zmenila aplikácia v telefóne) a ich 40 prekladov.
- Repozitár používa **identifikátory objektov SHA-256**: `actions/checkout` nefunguje, postupy používajú `git init --object-format=sha256`.
- Súbory s údajmi ukladajte len cez **safe_store** (`src/steam_idle/safe_store.py`): jedinečný dočasný súbor, kontrola, `.bak`, zámok a zlúčenie, keď ukladá viac programov (okno, režim servera). Spoločné testovacie údaje: `tests/fixtures/shared/`.

## Vydanie

Každé odoslanie do `main` zostaví jedno vydanie `v<VERSION>`: Windows Setup/prenosná verzia, macOS `.dmg`/prenosná verzia, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, nepodpísaný iOS `.ipa`, ZIP so zdrojovým kódom a balík Docker v GHCR. Súbory pre Mac a iPhone nasledujú po vydaní (`mac-files.yml`).

Vydanie sa zostaví až po úspešnej úlohe `verify` (`python -m unittest`).

## SQLite (1.3.3)

Program používa SQLite pevne určené v `third_party/sqlite` (`VERSION.json` obsahuje verziu a SHA3-256 každého súboru zo sqlite.org). Zostavenie aplikácie v Pythone pre Windows berie oficiálny `sqlite3.dll` tejto verzie. Úloha CI *SQLite is the newest release* sčervenie, keď má sqlite.org novšiu: spustite `python packaging/sqlite_latest.py --update` a uložte `third_party/sqlite` do repozitára.

## Vyrovnávacia pamäť bezplatných balíkov podľa druhu (1.3.4)

Hľadanie v obchode beží raz pre každý druh obsahu (`stream_all_kinds` / `FreeScanOptions.onlyKind`), zobrazené druhy najprv; filter sa použije až pri zobrazení (`cached_kinds_view` / `filterAndSort`). `cache_store` po každom uložení spustí pasívny `wal_checkpoint` a pri zatvorení `TRUNCATE`; `info()` počíta časť `items` ako položky a každý riadok ako veľkosť.

## Skúšobný Setup pre každý pull request (1.3.5)

`.github/workflows/preview-setup.yml` zostaví Setup x64, potom kombinovaný `…-Windows-Setup.exe` cez `installer_combo.iss` (programy ARM64 sú vynechané, skript ich pridá, len keď sú prítomné), spustí samotest okna Setupu a nahrá ho ako artefakt `preview-windows-setup` (uchová sa 7 dní). Novšie odoslanie do toho istého pull requestu zruší staršie zostavenie.

## Pridanie jazyka (3.6.0)

Všetky texty aplikácie pre PC sú v `languages/<code>.json`, jeden súbor na jazyk, zoradené podľa témy. Nový jazyk nepotrebuje žiadny kód:

1. `python packaging/languages.py new <code> <name> <English name>` vytvorí súbor s anglickými textami. Jeho prvý riadok hovorí, ako sa jazyk volá a ako ho volajú systémy; žiadny iný zoznam neexistuje (3.6.5).
2. Preložte ho a všetko v `{curly brackets}` nechajte tak. `python packaging/languages.py open <code>` ukáže, čo ešte chýba.
3. `python packaging/languages.py write` a potom `check`. To jazyk pridá aj do inštalátorov.
4. Patria k nemu aj aplikácie v telefóne, rozšírenie prehliadača, pluginy, táto wiki, README a zoznamy zmien. `python packaging/language_complete.py <code>` ukáže, čo chýba; jazyk vyjde, až keď nechýba nič. Len nárečie (`dialect_of`) sa zaobíde bez wiki, zoznamov zmien a otázky v Setupe. Nemá ani vlastné README: predstaví ho v niekoľkých riadkoch README jeho jazyka a zvyšok povie stránka wiki `<language>-Dialects`.

## Udržiavanie tejto wiki

Wiki je v repozitári v **`docs/wiki/`**. Postup `wiki.yml` ju skopíruje do wiki na GitHube pri každom odoslaní do `main`, ktoré sa dotkne `docs/wiki/`. **Neupravujte stránky na webe wiki** – prepíšu sa.

- Anglické stránky: `docs/wiki/<Page>.md`
- Preklady: `docs/wiki/<lang>-<Page>.md` (názvy stránok wiki musia byť jedinečné)
- Každá zmena funkcie alebo nastavenia → upravte anglickú stránku **aj** 40 prekladov v tom istom pull requeste.
- `tests/test_wiki.py` kontroluje, či každá stránka existuje vo všetkých 41 jazykoch a či odkazy wiki vedú na existujúce stránky.
