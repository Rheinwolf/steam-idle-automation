# Fejlesztői útmutató

## A tárhely felépítése

| Útvonal | Tartalom |
|---|---|
| `src/steam_idle/` | Python/Qt-program (`app.py` felület, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = egy játék, `library.py`, `freepackages.py`, eszközök …) |
| `mobile/` | telefonos alkalmazás (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-tesztek (`unittest`), hamis Steam-könyvtárak C-ben |
| `packaging/` | PyInstaller-/Inno Setup-szkriptek, építési segédek |
| `docs/` | `REMOTE_API.md`, fordítások a `docs/i18n/<lang>/` mappában, **ez a wiki a `docs/wiki/` mappában** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Futtatás és tesztelés

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: a felület
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: a CI unittestet használ, a teszteket unittest.TestCase-ként írd
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

A háttérfolyamat ezt írja ki: `STATUS starting|achievements|running|finished|stopped|error`; kilépési kódok: `0` kész/leállítva, `2` könyvtárprobléma, `3` a Steam indítása nem sikerült.

## A projekt szabályai

- Minden **angolul**, plusz 40 fordítás: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Egy közös verziószám a `VERSION`, a `src/steam_idle/__init__.py` és a `mobile/ios-native/project.yml` fájlban. Soha nincs kétjegyű rész (nincs 2.10.0); apróságoknál az utolsó szám lép.
- Minden verzió: bejegyzések a `CHANGELOG.md`, a `CHANGELOG-Python.md` (és ha a telefonos alkalmazás változott, a `CHANGELOG-Mobile.md`) fájlban, plusz a 40 fordításuk.
- A tárhely **SHA-256-os objektumazonosítókat** használ: az `actions/checkout` nem működik, a munkafolyamatok ezt használják: `git init --object-format=sha256`.
- Adatfájlokat csak a **safe_store** (`src/steam_idle/safe_store.py`) segítségével ments: egyedi ideiglenes fájl, ellenőrzés, `.bak`, zárolás és összefésülés, ha több program ment (ablak, kiszolgálómód). Közös tesztadatok: `tests/fixtures/shared/`.

## Megjelenés

Minden feltöltés a `main` ágra egy `v<VERSION>` kiadást épít: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, aláíratlan iOS `.ipa`, forráskód-ZIP és egy GHCR Docker-csomag. A Mac- és iPhone-fájlok a kiadás után következnek (`mac-files.yml`).

Kiadás csak azután készül, hogy a `verify` feladat (`python -m unittest`) sikerült.

## SQLite (1.3.3)

A program a `third_party/sqlite` mappában rögzített SQLite-ot használja (a `VERSION.json` tartalmazza a verziót és az sqlite.org minden fájljának SHA3-256-értékét). A Python alkalmazás windowsos változata ennek a verziónak a hivatalos `sqlite3.dll` fájlját kapja. Az *SQLite is the newest release* CI-feladat pirosra vált, ha az sqlite.org oldalon van újabb: futtasd a `python packaging/sqlite_latest.py --update` parancsot, és commitold a `third_party/sqlite` mappát.

## Free Packages-gyorsítótár fajtánként (1.3.4)

Az áruházi keresés tartalomfajtánként egyszer fut le (`stream_all_kinds` / `FreeScanOptions.onlyKind`), elöl a látható fajtákkal; a szűrő megjelenítéskor érvényes (`cached_kinds_view` / `filterAndSort`). A `cache_store` minden mentés után passzív `wal_checkpoint`, bezáráskor `TRUNCATE` műveletet futtat; az `info()` az `items` részt számolja bejegyzésként, a mérethez pedig minden sort.

## Előnézeti Setup pull requestenként (1.3.5)

A `.github/workflows/preview-setup.yml` megépíti az x64-es Setupot, aztán az `installer_combo.iss` segítségével az egyesített `…-Windows-Setup.exe` fájlt (az ARM64-programok kimaradnak, a szkript csak akkor adja hozzá őket, ha jelen vannak), lefuttatja a Setup ablakának önellenőrzését, és `preview-windows-setup` néven feltölti (7 napig marad meg). Ha ugyanabba a pull requestbe újabb feltöltés érkezik, a régebbi építés leáll.

## Nyelv hozzáadása (3.6.0)

Az asztali alkalmazás minden szövege a `languages/<code>.json` fájlban van, nyelvenként egy fájlban, témák szerint rendezve. Egy új nyelvhez nem kell kód:

1. A `python packaging/languages.py new <code> <name> <English name>` elkészíti a fájlt az angol szövegekkel. Az első sora megmondja, hogyan hívják a nyelvet, és hogyan nevezik a rendszerek; nincs más lista (3.6.5).
2. Fordítsd le, és mindent, ami `{kapcsos zárójelben}` van, hagyj úgy, ahogy van. A `python packaging/languages.py open <code>` megmutatja, mi hiányzik még.
3. `python packaging/languages.py write`, majd `check`. Ez a Setupokba is beteszi a nyelvet.
4. A telefonos alkalmazások, a böngészőbővítmény, a bővítmények, ez a wiki, a README és a változásnaplók is hozzátartoznak. A `python packaging/language_complete.py <code>` megmutatja, mi hiányzik; egy nyelv csak akkor jelenik meg, ha semmi. Csak egy nyelvjárás (`dialect_of`) van wiki, változásnaplók és a Setupban feltett kérdés nélkül. Saját README-je sincs: a nyelve README-je néhány sorban bemutatja, a többit a wiki `<language>-Dialects` oldala mondja el.

## A wiki naprakészen tartása

A wiki a tárhely **`docs/wiki/`** mappájában él. A `wiki.yml` munkafolyamat minden olyan, a `main` ágra érkező feltöltéskor, amely érinti a `docs/wiki/` mappát, átmásolja a GitHub-wikibe. **Ne szerkessz oldalakat a wiki webhelyén**, mert felülíródnak.

- Angol oldalak: `docs/wiki/<Page>.md`
- Fordítások: `docs/wiki/<lang>-<Page>.md` (a wikioldalak nevének egyedinek kell lennie)
- Ha egy funkció vagy beállítás változik → frissítsd az angol oldalt **és** a 40 fordítást ugyanabban a pull requestben.
- A `tests/test_wiki.py` ellenőrzi, hogy minden oldal mind a 41 nyelven megvan-e, és hogy a wikihivatkozások létező oldalakra mutatnak-e.
