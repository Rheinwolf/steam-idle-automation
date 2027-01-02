# Priročnik za razvijalce

## Zgradba repozitorija

| Pot | Vsebina |
|---|---|
| `src/steam_idle/` | Program Python/Qt (`app.py` vmesnik, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ena igra, `library.py`, `freepackages.py`, orodja …) |
| `mobile/` | aplikacija za telefon (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | testi Python (`unittest`), lažne knjižnice Steam v jeziku C |
| `packaging/` | skripti PyInstaller/Inno Setup, pomočniki za gradnjo |
| `docs/` | `REMOTE_API.md`, prevodi v `docs/i18n/<lang>/`, **ta wiki v `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Zagon in testiranje

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: vmesnik
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI uporablja unittest – teste pišite kot unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Proces izpisuje `STATUS starting|achievements|running|finished|stopped|error`; izhodne kode `0` končano/ustavljeno, `2` težava s knjižnico, `3` zagon Steama ni uspel.

## Pravila projekta

- Vse v **angleščini** in še 40 prevodov: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Ena skupna številka različice v `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nikoli dvomestni deli (nič 2.10.0); majhne stvari = zadnja številka.
- Vsaka različica: vnosi v `CHANGELOG.md`, `CHANGELOG-Python.md` (in `CHANGELOG-Mobile.md`, če se je aplikacija za telefon spremenila) ter njihovih 40 prevodov.
- Repozitorij uporablja **ID-je objektov SHA-256**: `actions/checkout` ne deluje, poteki dela uporabljajo `git init --object-format=sha256`.
- Podatkovne datoteke shranjujte samo prek **safe_store** (`src/steam_idle/safe_store.py`): enolična začasna datoteka, preverjanje, `.bak`, zaklep in združevanje, kadar shranjuje več programov (okno, strežniški način). Skupni testni podatki: `tests/fixtures/shared/`.

## Izid

Vsak push v `main` zgradi eno izdajo `v<VERSION>`: Windows namestitev/prenosno, macOS `.dmg`/prenosno, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, nepodpisani iOS `.ipa`, ZIP izvorne kode in paket Docker na GHCR. Datoteke za Mac in iPhone pridejo po izdaji (`mac-files.yml`).

Izdaja se zgradi šele, ko opravilo `verify` (`python -m unittest`) uspe.

## SQLite (1.3.3)

Program uporablja SQLite, pripet v `third_party/sqlite` (`VERSION.json` hrani različico in SHA3-256 vsake datoteke s sqlite.org). Gradnja programa Python za Windows vzame uradni `sqlite3.dll` te različice. Opravilo CI *SQLite is the newest release* postane rdeče, ko ima sqlite.org novejšo: zaženite `python packaging/sqlite_latest.py --update` in potrdite `third_party/sqlite` v repozitorij.

## Predpomnilnik brezplačnih paketov po vrstah (1.3.4)

Iskanje po trgovini teče enkrat za vsako vrsto vsebine (`stream_all_kinds` / `FreeScanOptions.onlyKind`), prikazane vrste najprej; filter se uporabi ob prikazu (`cached_kinds_view` / `filterAndSort`). `cache_store` po vsakem shranjevanju izvede pasivni `wal_checkpoint`, ob zaprtju pa `TRUNCATE`; `info()` del `items` šteje kot vnose, vsako vrstico pa kot velikost.

## Predogledna namestitev za vsak pull request (1.3.5)

`.github/workflows/preview-setup.yml` zgradi namestitev x64, nato skupno `…-Windows-Setup.exe` z `installer_combo.iss` (programi ARM64 so izpuščeni, skript jih doda samo, če so), zažene samopreizkus namestitvenega okna in jo naloži kot artefakt `preview-windows-setup` (hrani se 7 dni). Novejši push v isti pull request prekliče starejšo gradnjo.

## Dodajanje jezika (3.6.0)

Vsa besedila programa za računalnik so v `languages/<code>.json`, ena datoteka na jezik, razvrščena po temah. Nov jezik ne potrebuje kode:

1. `python packaging/languages.py new <code> <name> <English name>` naredi datoteko z angleškimi besedili. Njena prva vrstica pove, kako se jezik imenuje in kako ga imenujejo sistemi; drugega seznama ni (3.6.5).
2. Prevedite jo in vse v `{curly brackets}` pustite, kot je. `python packaging/languages.py open <code>` pokaže, kaj še manjka.
3. `python packaging/languages.py write` in nato `check`. To jezik doda tudi v namestitve.
4. K jeziku spadajo tudi aplikaciji za telefon, razširitev brskalnika, vtičniki, ta wiki, README in seznami sprememb. `python packaging/language_complete.py <code>` pokaže, kaj manjka; jezik izide šele, ko ne manjka nič. Samo narečje (`dialect_of`) je brez wikija, seznamov sprememb in vprašanja v namestitvi. Tudi lastnega README-ja nima: v nekaj vrsticah ga predstavi README njegovega jezika, vse drugo pa pove stran wikija `<language>-Dialects`.

## Kako wiki ostane aktualen

Wiki je v **`docs/wiki/`** v repozitoriju. Potek dela `wiki.yml` ga kopira v wiki na GitHubu ob vsakem pushu v `main`, ki se dotakne `docs/wiki/`. **Strani ne urejajte na spletni strani wikija** – prepisane bodo.

- Angleške strani: `docs/wiki/<Page>.md`
- Prevodi: `docs/wiki/<lang>-<Page>.md` (imena strani wikija morajo biti enolična)
- Vsaka sprememba funkcije ali nastavitve → v istem pull requestu posodobite angleško stran **in** 40 prevodov.
- `tests/test_wiki.py` preveri, ali vsaka stran obstaja v vseh 41 jezikih in ali povezave wikija kažejo na obstoječe strani.
