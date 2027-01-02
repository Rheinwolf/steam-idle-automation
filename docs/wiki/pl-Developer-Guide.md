# Przewodnik dla programistów

## Struktura repozytorium

| Ścieżka | Zawartość |
|---|---|
| `src/steam_idle/` | program Python/Qt (`app.py` interfejs, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = jedna gra, `library.py`, `freepackages.py`, narzędzia …) |
| `mobile/` | aplikacja na telefon (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | testy Pythona (`unittest`), fałszywe biblioteki Steam w C |
| `packaging/` | skrypty PyInstaller/Inno Setup, pomocniki budowania |
| `docs/` | `REMOTE_API.md`, tłumaczenia w `docs/i18n/<lang>/`, **to wiki w `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Uruchamianie i testy

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: interfejs
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI używa unittest – pisz testy jako unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Worker wypisuje `STATUS starting|achievements|running|finished|stopped|error`; kody wyjścia `0` ukończono/zatrzymano, `2` problem z biblioteką, `3` nieudana inicjalizacja Steam.

## Zasady projektu

- Wszystko po **angielsku**, plus 40 tłumaczeń: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Jeden wspólny numer wersji w `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Nigdy dwucyfrowych części (bez 2.10.0); drobiazgi = krok poprawki.
- Każda wersja: wpisy w `CHANGELOG.md`, `CHANGELOG-Python.md` (i `CHANGELOG-Mobile.md`, jeśli zmienia się aplikacja) plus ich 40 tłumaczeń.
- Repozytorium używa **identyfikatorów obiektów SHA-256**: `actions/checkout` nie działa, workflowy używają `git init --object-format=sha256`.
- Pliki danych zapisuj wyłącznie przez **safe_store** (`src/steam_idle/safe_store.py`): unikalny plik tymczasowy, sprawdzenie, `.bak`, blokada i scalanie, gdy zapisuje kilka programów (okno, tryb serwera). Wspólne dane testowe: `tests/fixtures/shared/`.

## Wydanie

Każdy push do `main` buduje wydanie `v<VERSION>`: Setup/Portable Windows, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, niepodpisane `.ipa` iOS, ZIP źródeł i pakiet Docker w GHCR. Pliki dla Maca i iPhone'a pojawiają się po wydaniu (`mac-files.yml`).

Wydanie powstaje dopiero wtedy, gdy zadanie `verify` (`python -m unittest`) zakończy się sukcesem.

## SQLite (1.3.3)

Program używa SQLite przypiętego w `third_party/sqlite` (`VERSION.json` zawiera wersję i SHA3-256 każdego pliku z sqlite.org). Kompilacja aplikacji Python dla Windows bierze oficjalny `sqlite3.dll` tej wersji. Zadanie CI *SQLite is the newest release* robi się czerwone, gdy sqlite.org ma nowszą wersję: uruchom `python packaging/sqlite_latest.py --update` i zatwierdź `third_party/sqlite`.

## Pamięć Free Packages według rodzaju (1.3.4)

Wyszukiwanie w Sklepie działa raz na rodzaj treści (`stream_all_kinds` / `FreeScanOptions.onlyKind`), najpierw wyświetlane rodzaje; filtr działa przy wyświetlaniu (`cached_kinds_view` / `filterAndSort`). `cache_store` wykonuje pasywny `wal_checkpoint` po każdym zapisie i `TRUNCATE` przy zamknięciu; `info()` liczy część `items` jako wpisy, a każdy wiersz jako rozmiar.

## Instalator podglądowy na pull request (1.3.5)

`.github/workflows/preview-setup.yml` buduje instalator x64, potem wspólny `…-Windows-Setup.exe` przez `installer_combo.iss` (bez programów ARM64; skrypt dodaje je tylko, gdy istnieją), uruchamia autotest okna instalatora i wysyła go jako artefakt `preview-windows-setup` (przechowywany 7 dni). Nowszy push do tego samego pull requesta anuluje starszą kompilację.

## Dodawanie języka (3.6.0)

Wszystkie teksty aplikacji na komputer leżą w `languages/<code>.json`, jeden plik na język, ułożone tematami. Nowy język nie wymaga kodu:

1. `python packaging/languages.py new <code> <nazwa> <nazwa angielska>` tworzy plik z angielskimi tekstami. Pierwszy wiersz mówi, jak nazywa się język i jak nazywają go systemy; innej listy nie ma (3.6.5).
2. Przetłumacz i zostaw bez zmian wszystko w `{nawiasach klamrowych}`. `python packaging/languages.py open <code>` pokazuje, czego jeszcze brakuje.
3. `python packaging/languages.py write`, a potem `check`. To dodaje język także do Setupów.
4. Należą do tego też aplikacje na telefon, rozszerzenie przeglądarki, wtyczki, ta wiki, README i dzienniki zmian. `python packaging/language_complete.py <code>` pokazuje, czego brakuje; język ukazuje się dopiero, gdy nie brakuje niczego. Tylko dialekt (`dialect_of`) obywa się bez wiki, dzienników zmian i pytania w instalatorze. Nie ma też własnego README: przedstawia go w kilku wierszach README jego języka, a resztę opowiada strona wiki `<język>-Dialects`.

## Aktualizowanie tego wiki

Wiki jest w **`docs/wiki/`** w repozytorium. Workflow `wiki.yml` kopiuje je do wiki GitHub przy każdym pushu do `main`, który zmienia `docs/wiki/`. **Nie edytuj stron na stronie wiki** – zostaną nadpisane.

- Strony angielskie: `docs/wiki/<Strona>.md`
- Tłumaczenia: `docs/wiki/<lang>-<Strona>.md` (nazwy stron muszą być unikalne)
- Każda zmiana funkcji lub ustawienia → zaktualizuj stronę angielską **i** 40 tłumaczeń w tym samym pull requeście.
- `tests/test_wiki.py` sprawdza, czy każda strona istnieje we wszystkich 41 językach i czy linki wiki wskazują na istniejące strony.
