# Příručka pro vývojáře

## Uspořádání repozitáře

| Cesta | Obsah |
|---|---|
| `src/steam_idle/` | Program v Pythonu/Qt (`app.py` rozhraní, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = jedna hra, `library.py`, `freepackages.py`, nástroje …) |
| `mobile/` | aplikace do telefonu (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | testy v Pythonu (`unittest`), napodobené knihovny Steamu v C |
| `packaging/` | skripty pro PyInstaller a Inno Setup, pomůcky pro sestavení |
| `docs/` | `REMOTE_API.md`, překlady v `docs/i18n/<lang>/`, **tato wiki v `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Spuštění a testy

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: rozhraní
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI používá unittest – testy pište jako unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Pracovní proces vypisuje `STATUS starting|achievements|running|finished|stopped|error`; návratové kódy `0` hotovo/zastaveno, `2` potíž s knihovnou, `3` start přes Steam selhal.

## Pravidla projektu

- Všechno **anglicky** a k tomu 40 překladů: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Jedno společné číslo verze ve `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nikdy dvojciferné části (žádná 2.10.0); drobnosti = krok v posledním čísle.
- Každá verze: záznamy v `CHANGELOG.md`, `CHANGELOG-Python.md` (a `CHANGELOG-Mobile.md`, pokud se změnila aplikace do telefonu) a jejich 40 překladů.
- Repozitář používá **identifikátory objektů SHA-256**: `actions/checkout` nefunguje, postupy používají `git init --object-format=sha256`.
- Datové soubory ukládejte jen přes **safe_store** (`src/steam_idle/safe_store.py`): jedinečný dočasný soubor, kontrola, `.bak`, zámek a slučování, když ukládá víc programů (okno, serverový režim). Společná testovací data: `tests/fixtures/shared/`.

## Vydání

Každé nahrání do `main` sestaví jedno vydání `v<VERSION>`: pro Windows instalátor a přenosnou verzi, pro macOS `.dmg` a přenosnou verzi, pro Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), pro Android `.apk`, nepodepsaný `.ipa` pro iOS, ZIP se zdrojovým kódem a balíček GHCR pro Docker. Soubory pro Mac a iPhone přijdou po vydání (`mac-files.yml`).

Vydání se sestaví, až když projde úloha `verify` (`python -m unittest`).

## SQLite (1.3.3)

Program používá SQLite napevno určenou v `third_party/sqlite` (`VERSION.json` obsahuje verzi a SHA3-256 každého souboru ze sqlite.org). Sestavení aplikace v Pythonu pro Windows bere oficiální `sqlite3.dll` té verze. Úloha CI *SQLite is the newest release* zčervená, když má sqlite.org novější: spusťte `python packaging/sqlite_latest.py --update` a zapište `third_party/sqlite` do gitu.

## Mezipaměť Free Packages podle druhu (1.3.4)

Hledání v obchodě běží jednou pro každý druh obsahu (`stream_all_kinds` / `FreeScanOptions.onlyKind`), nejdřív zobrazené druhy; filtr se použije až při zobrazení (`cached_kinds_view` / `filterAndSort`). `cache_store` po každém uložení spustí pasivní `wal_checkpoint` a při zavření `TRUNCATE`; `info()` počítá část `items` jako záznamy a každý řádek do velikosti.

## Zkušební instalátor pro každý pull request (1.3.5)

`.github/workflows/preview-setup.yml` sestaví instalátor x64, potom společný `…-Windows-Setup.exe` pomocí `installer_combo.iss` (programy ARM64 se vynechají, skript je přidá, jen když tu jsou), spustí vlastní zkoušku okna instalátoru a nahraje ho jako artefakt `preview-windows-setup` (drží se 7 dní). Novější nahrání do stejného pull requestu starší sestavení zruší.

## Přidat jazyk (3.6.0)

Všechny texty programu pro PC jsou v `languages/<code>.json`, jeden soubor na jazyk, seřazené podle témat. Nový jazyk nepotřebuje žádný kód:

1. `python packaging/languages.py new <code> <name> <English name>` vytvoří soubor s anglickými texty. Jeho první řádek říká, jak se jazyk jmenuje a jak mu říkají systémy; žádný další seznam není (3.6.5).
2. Přeložte ho a všechno ve `{curly brackets}` nechte, jak je. `python packaging/languages.py open <code>` ukáže, co ještě chybí.
3. `python packaging/languages.py write` a potom `check`. Tím se jazyk přidá i do instalátorů.
4. Patří k tomu i aplikace pro telefon, rozšíření prohlížeče, zásuvné moduly, tato wiki, README a seznamy změn. `python packaging/language_complete.py <code>` ukáže, co chybí; jazyk vyjde, až když nechybí nic. Jen nářečí (`dialect_of`) se obejde bez wiki, seznamů změn a otázky v instalátoru. Nemá ani vlastní README: v několika řádcích ho představí README jeho jazyka a zbytek vypráví stránka wiki `<language>-Dialects`.

## Udržovat tuto wiki aktuální

Wiki bydlí v repozitáři v **`docs/wiki/`**. Postup `wiki.yml` ji kopíruje do wiki na GitHubu při každém nahrání do `main`, které se dotkne `docs/wiki/`. **Neupravujte stránky na webu wiki** – přepíšou se.

- Anglické stránky: `docs/wiki/<Page>.md`
- Překlady: `docs/wiki/<lang>-<Page>.md` (názvy stránek wiki musí být jedinečné)
- Každá změna funkce nebo nastavení → ve stejném pull requestu upravte anglickou stránku **i** 40 překladů.
- `tests/test_wiki.py` kontroluje, že každá stránka existuje ve všech 41 jazycích a že odkazy ve wiki vedou na existující stránky.
