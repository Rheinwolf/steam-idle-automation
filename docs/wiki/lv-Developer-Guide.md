# Izstrādātāju ceļvedis

## Repozitorija uzbūve

| Ceļš | Saturs |
|---|---|
| `src/steam_idle/` | Python/Qt programma (`app.py` saskarne, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = viena spēle, `library.py`, `freepackages.py`, rīki …) |
| `mobile/` | tālruņa lietotne (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python testi (`unittest`), simulētas Steam bibliotēkas valodā C |
| `packaging/` | PyInstaller/Inno Setup skripti, būvēšanas palīgi |
| `docs/` | `REMOTE_API.md`, tulkojumi mapē `docs/i18n/<lang>/`, **šī viki mapē `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Palaist un testēt

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: saskarne
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI lieto unittest – rakstiet testus kā unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Fona process izvada `STATUS starting|achievements|running|finished|stopped|error`; izejas kodi: `0` pabeigts/apturēts, `2` bibliotēkas problēma, `3` Steam inicializācija neizdevās.

## Projekta noteikumi

- Viss **angliski** un 40 tulkojumā: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Viens kopīgs versijas numurs failos `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nekad divciparu daļas (ne 2.10.0); sīkumi = pēdējais cipars.
- Katra versija: ieraksti failos `CHANGELOG.md`, `CHANGELOG-Python.md` (un `CHANGELOG-Mobile.md`, ja mainījusies tālruņa lietotne), kā arī to 40 tulkojums.
- Repozitorijs lieto **SHA-256 objektu ID**: `actions/checkout` nedarbojas, darbplūsmas lieto `git init --object-format=sha256`.
- Datu failus saglabājiet tikai caur **safe_store** (`src/steam_idle/safe_store.py`): unikāls pagaidu fails, pārbaude, `.bak`, slēdzene un apvienošana, ja saglabā vairākas programmas (logs, servera režīms). Kopīgie testa dati: `tests/fixtures/shared/`.

## Iznāk

Katrs push uz `main` uzbūvē vienu laidienu `v<VERSION>`: Windows instalētājs/pārnēsājamā versija, macOS `.dmg`/pārnēsājamā versija, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, neparakstīts iOS `.ipa`, pirmkoda ZIP un GHCR Docker pakotne. Mac un iPhone faili seko pēc laidiena (`mac-files.yml`).

Laidiens tiek būvēts tikai pēc tam, kad darbs `verify` (`python -m unittest`) ir izdevies.

## SQLite (1.3.3)

Programma lieto SQLite, kas piesprausts mapē `third_party/sqlite` (`VERSION.json` glabā versiju un katra sqlite.org faila SHA3-256). Python programmas Windows būve ņem šīs versijas oficiālo `sqlite3.dll`. CI darbs *SQLite is the newest release* kļūst sarkans, kad vietnē sqlite.org ir jaunāks: izpildiet `python packaging/sqlite_latest.py --update` un iesniedziet `third_party/sqlite`.

## Bezmaksas pakotņu kešatmiņa katram veidam (1.3.4)

Veikala meklēšana iet vienreiz katram satura veidam (`stream_all_kinds` / `FreeScanOptions.onlyKind`), vispirms rādītie veidi; filtrs tiek lietots rādot (`cached_kinds_view` / `filterAndSort`). `cache_store` pēc katras saglabāšanas izpilda pasīvu `wal_checkpoint` un aizverot `TRUNCATE`; `info()` daļu `items` skaita kā ierakstus un katru rindu kā lielumu.

## Priekšskatījuma instalētājs katram izmaiņu pieprasījumam (1.3.5)

`.github/workflows/preview-setup.yml` uzbūvē x64 instalētāju, tad ar `installer_combo.iss` kopīgo `…-Windows-Setup.exe` (ARM64 programmas ir izlaistas, skripts tās pievieno tikai tad, ja tās ir), izpilda instalētāja loga paštestu un augšupielādē to kā artefaktu `preview-windows-setup` (glabājas 7 dienas). Jaunāks push tajā pašā izmaiņu pieprasījumā vecāko būvi atceļ.

## Pievienot valodu (3.6.0)

Visi datora programmas teksti ir failos `languages/<code>.json`, viens fails katrai valodai, sakārtots pēc tēmām. Jaunai valodai kods nav vajadzīgs:

1. `python packaging/languages.py new <code> <name> <English name>` izveido failu ar angļu tekstiem. Tā pirmā rinda pasaka, kā valodu sauc un kā to sauc sistēmas; cita saraksta nav (3.6.5).
2. Iztulkojiet to un visu, kas ir `{curly brackets}`, atstājiet, kā ir. `python packaging/languages.py open <code>` parāda, kas vēl trūkst.
3. `python packaging/languages.py write` un tad `check`. Tas valodu pievieno arī instalētājiem.
4. Pie valodas pieder arī tālruņa lietotnes, pārlūka paplašinājums, spraudņi, šī viki, README un izmaiņu žurnāli. `python packaging/language_complete.py <code>` parāda, kas trūkst; valoda iznāk tikai tad, kad netrūkst nekā. Tikai dialekts (`dialect_of`) iztiek bez viki, izmaiņu žurnāliem un jautājuma instalētājā. Tam arī nav sava README: to dažās rindās iepazīstina tā valodas README, bet pārējo pastāsta viki lapa `<language>-Dialects`.

## Kā uzturēt šo viki aktuālu

Viki dzīvo repozitorija mapē **`docs/wiki/`**. Darbplūsma `wiki.yml` to kopē uz GitHub viki pie katra push uz `main`, kas skar `docs/wiki/`. **Nerediģējiet lapas viki vietnē** – tās tiek pārrakstītas.

- Angļu lapas: `docs/wiki/<Page>.md`
- Tulkojumi: `docs/wiki/<lang>-<Page>.md` (viki lapu nosaukumiem jābūt unikāliem)
- Katra funkcijas vai iestatījuma izmaiņa → tajā pašā izmaiņu pieprasījumā atjauniniet angļu lapu **un** 40 tulkojumu.
- `tests/test_wiki.py` pārbauda, vai katra lapa ir visās 41 valodās un vai viki saites ved uz esošām lapām.
