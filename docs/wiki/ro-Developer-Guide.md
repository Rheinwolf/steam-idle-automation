# Ghidul dezvoltatorului

## Structura depozitului

| Cale | Conținut |
|---|---|
| `src/steam_idle/` | programul Python/Qt (`app.py` interfața, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = un joc, `library.py`, `freepackages.py`, unelte …) |
| `mobile/` | aplicația de telefon (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | teste Python (`unittest`), biblioteci Steam false în C |
| `packaging/` | scripturi PyInstaller/Inno Setup, unelte de construire |
| `docs/` | `REMOTE_API.md`, traduceri în `docs/i18n/<lang>/`, **acest wiki în `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Pornire și testare

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: interfața
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI folosește unittest – scrie testele ca unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Procesul de lucru scrie `STATUS starting|achievements|running|finished|stopped|error`; coduri de ieșire `0` terminat/oprit, `2` problemă cu biblioteca, `3` inițializarea Steam a eșuat.

## Regulile proiectului

- Totul în **engleză**, plus 40 de traduceri: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Un singur număr de versiune comun în `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Niciodată părți cu două cifre (fără 2.10.0); lucrurile mici = ultimul număr.
- Fiecare versiune: intrări în `CHANGELOG.md`, `CHANGELOG-Python.md` (și `CHANGELOG-Mobile.md` dacă s-a schimbat aplicația de telefon), plus cele 40 de traduceri ale lor.
- Depozitul folosește **ID-uri de obiecte SHA-256**: `actions/checkout` nu funcționează, fluxurile de lucru folosesc `git init --object-format=sha256`.
- Salvează fișierele de date doar prin **safe_store** (`src/steam_idle/safe_store.py`): fișier temporar unic, verificare, `.bak`, blocare și îmbinare când salvează mai multe programe (fereastră, mod server). Date de test comune: `tests/fixtures/shared/`.

## Lansare

Fiecare push pe `main` construiește o lansare `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, iOS `.ipa` nesemnat, ZIP cu codul sursă și un pachet Docker GHCR. Fișierele pentru Mac și iPhone urmează după lansare (`mac-files.yml`).

O lansare este construită abia după ce a trecut sarcina `verify` (`python -m unittest`).

## SQLite (1.3.3)

Programul folosește SQLite-ul fixat în `third_party/sqlite` (`VERSION.json` ține versiunea și SHA3-256 pentru fiecare fișier de la sqlite.org). Varianta Windows a aplicației Python ia `sqlite3.dll` oficial al acelei versiuni. Sarcina CI *SQLite is the newest release* se face roșie când sqlite.org are una mai nouă: rulează `python packaging/sqlite_latest.py --update` și fă commit la `third_party/sqlite`.

## Cache-ul Pachetelor gratuite pe feluri (1.3.4)

Căutarea în magazin rulează câte o dată pentru fiecare fel de conținut (`stream_all_kinds` / `FreeScanOptions.onlyKind`), întâi felurile afișate; filtrul este aplicat la afișare (`cached_kinds_view` / `filterAndSort`). `cache_store` rulează un `wal_checkpoint` pasiv după fiecare salvare și `TRUNCATE` la închidere; `info()` numără partea `items` ca intrări și fiecare rând ca mărime.

## Setup de probă pentru fiecare pull request (1.3.5)

`.github/workflows/preview-setup.yml` construiește Setup-ul x64, apoi `…-Windows-Setup.exe` combinat cu `installer_combo.iss` (programele ARM64 sunt lăsate deoparte, scriptul le adaugă doar când există), rulează autotestul ferestrei Setup-ului și îl încarcă drept artefactul `preview-windows-setup` (păstrat 7 zile). Un push mai nou pe același pull request anulează construirea mai veche.

## Adaugă o limbă (3.6.0)

Toate textele aplicației pentru PC sunt în `languages/<code>.json`, un fișier pe limbă, sortat pe teme. O limbă nouă nu are nevoie de cod:

1. `python packaging/languages.py new <code> <name> <English name>` face fișierul cu textele în engleză. Primul lui rând spune cum se numește limba și cum o numesc sistemele; altă listă nu există (3.6.5).
2. Traduce-l și lasă neatins tot ce este între `{curly brackets}`. `python packaging/languages.py open <code>` arată ce mai lipsește.
3. `python packaging/languages.py write` și apoi `check`. Asta adaugă limba și în Setup-uri.
4. Tot de ea țin și aplicațiile de telefon, extensia de browser, pluginurile, acest wiki, README-ul și jurnalele modificărilor. `python packaging/language_complete.py <code>` arată ce lipsește; o limbă apare abia când nu lipsește nimic. Doar un dialect (`dialect_of`) se descurcă fără wiki, fără jurnale ale modificărilor și fără întrebarea din Setup. Nici README propriu nu are: README-ul limbii lui îl prezintă în câteva rânduri, iar pagina wiki `<language>-Dialects` spune restul.

## Cum ținem acest wiki la zi

Wiki-ul stă în **`docs/wiki/`** din depozit. Fluxul de lucru `wiki.yml` îl copiază în wiki-ul GitHub la fiecare push pe `main` care atinge `docs/wiki/`. **Nu edita paginile pe site-ul wiki** – sunt suprascrise.

- Pagini în engleză: `docs/wiki/<Page>.md`
- Traduceri: `docs/wiki/<lang>-<Page>.md` (numele paginilor wiki trebuie să fie unice)
- Orice schimbare a unei funcții sau setări → actualizează pagina în engleză **și** cele 40 de traduceri în același pull request.
- `tests/test_wiki.py` verifică dacă fiecare pagină există în toate cele 41 de limbi și dacă linkurile wiki duc spre pagini existente.
