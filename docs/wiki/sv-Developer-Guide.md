# Utvecklarguide

## Arkivets uppbyggnad

| Sökväg | Innehåll |
|---|---|
| `src/steam_idle/` | Python/Qt-program (`app.py` gränssnitt, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ett spel, `library.py`, `freepackages.py`, verktyg …) |
| `mobile/` | telefonapp (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python-tester (`unittest`), låtsade Steam-bibliotek i C |
| `packaging/` | skript för PyInstaller/Inno Setup, bygghjälp |
| `docs/` | `REMOTE_API.md`, översättningar i `docs/i18n/<lang>/`, **den här wikin i `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Köra och testa

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: gränssnittet
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI använder unittest – skriv tester som unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Processen skriver ut `STATUS starting|achievements|running|finished|stopped|error`; slutkoder `0` klar/stoppad, `2` problem med biblioteket, `3` Steam-starten misslyckades.

## Projektets regler

- Allt på **engelska**, plus 40 översättningar: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Ett gemensamt versionsnummer i `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Aldrig tvåsiffriga delar (ingen 2.10.0); små saker = ett steg på sista siffran.
- Varje version: poster i `CHANGELOG.md`, `CHANGELOG-Python.md` (och `CHANGELOG-Mobile.md` om telefonappen ändrats) plus deras 40 översättningar.
- Arkivet använder **SHA-256-objekt-ID**: `actions/checkout` fungerar inte, arbetsflödena använder `git init --object-format=sha256`.
- Spara datafiler bara genom **safe_store** (`src/steam_idle/safe_store.py`): unik tillfällig fil, kontroll, `.bak`, lås och sammanslagning när flera program sparar (fönster, serverläge). Gemensamma testdata: `tests/fixtures/shared/`.

## Släpps

Varje push till `main` bygger en release `v<VERSION>`: Windows Setup/portabel, macOS `.dmg`/portabel, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, osignerad iOS `.ipa`, käll-ZIP och ett Docker-paket på GHCR. Mac- och iPhone-filer följer efter releasen (`mac-files.yml`).

En release byggs först när jobbet `verify` (`python -m unittest`) har gått igenom.

## SQLite (1.3.3)

Programmet använder den SQLite som är låst i `third_party/sqlite` (`VERSION.json` innehåller versionen och SHA3-256 för varje fil från sqlite.org). Windows-bygget av Python-appen tar den officiella `sqlite3.dll` i den versionen. CI-jobbet *SQLite is the newest release* blir rött när sqlite.org har en nyare: kör `python packaging/sqlite_latest.py --update` och checka in `third_party/sqlite`.

## Free Packages-cache per typ (1.3.4)

Butikssökningen körs en gång per innehållstyp (`stream_all_kinds` / `FreeScanOptions.onlyKind`), visade typer först; filtret tillämpas vid visningen (`cached_kinds_view` / `filterAndSort`). `cache_store` kör en passiv `wal_checkpoint` efter varje sparning och `TRUNCATE` vid stängning; `info()` räknar delen `items` som poster och varje rad som storlek.

## Förhandsversion av Setup för varje pull request (1.3.5)

`.github/workflows/preview-setup.yml` bygger x64-Setup, sedan den kombinerade `…-Windows-Setup.exe` med `installer_combo.iss` (ARM64-programmen utelämnas, skriptet lägger bara till dem när de finns), kör Setup-fönstrets självtest och laddar upp det som artefakten `preview-windows-setup` (sparas i 7 dagar). En nyare push till samma pull request avbryter det äldre bygget.

## Lägg till ett språk (3.6.0)

Alla datorappens texter finns i `languages/<code>.json`, en fil per språk, sorterade efter ämne. Ett nytt språk kräver ingen kod:

1. `python packaging/languages.py new <code> <name> <English name>` skapar filen med de engelska texterna. Dess första rad säger vad språket heter och vad systemen kallar det; det finns ingen annan lista (3.6.5).
2. Översätt den och lämna allt inom `{curly brackets}` som det är. `python packaging/languages.py open <code>` visar vad som ännu saknas.
3. `python packaging/languages.py write` och sedan `check`. Det lägger också till språket i båda Setup.
4. Telefonapparna, webbläsartillägget, insticksprogrammen, den här wikin, README och ändringsloggarna hör också dit. `python packaging/language_complete.py <code>` visar vad som saknas; ett språk kommer ut först när inget saknas. Bara en dialekt (`dialect_of`) klarar sig utan wiki, ändringsloggar och frågan i Setup. Den har inte heller någon egen README: README för dess språk presenterar den på några rader, och wikisidan `<language>-Dialects` berättar resten.

## Hålla den här wikin aktuell

Wikin finns i **`docs/wiki/`** i arkivet. Arbetsflödet `wiki.yml` kopierar den till GitHub-wikin vid varje push till `main` som rör `docs/wiki/`. **Ändra inte sidor på wikins webbplats** – de skrivs över.

- Engelska sidor: `docs/wiki/<Page>.md`
- Översättningar: `docs/wiki/<lang>-<Page>.md` (wikisidornas namn måste vara unika)
- Varje ändring av en funktion eller inställning → uppdatera den engelska sidan **och** de 40 översättningarna i samma pull request.
- `tests/test_wiki.py` kontrollerar att varje sida finns på alla 41 språk och att wikilänkar pekar på sidor som finns.
