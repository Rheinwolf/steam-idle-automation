# Przewodnik dla programistów

## Struktura repozytorium

| Ścieżka | Zawartość |
|---|---|
| `src/steam_idle/` | program Python/Tkinter (`app.py` interfejs, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = jedna gra, `library.py`, `freepackages.py`, narzędzia …) |
| `flutter_preview/` | program Flutter/Dart (`lib/main.dart`, `lib/core/*`, worker Dart `bin/steam_worker.dart`) |
| `mobile/` | aplikacja na telefon (Flutter, Android + iOS) |
| `tests/` | testy Pythona (`unittest`), fałszywe biblioteki Steam w C |
| `packaging/` | skrypty PyInstaller/Inno Setup, pomocniki budowania |
| `docs/` | `REMOTE_API.md`, tłumaczenia w `docs/i18n/<lang>/`, **to wiki w `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Uruchamianie i testy

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: interfejs
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI używa unittest – pisz testy jako unittest.TestCase
cd flutter_preview && flutter test
```

Worker wypisuje `STATUS starting|achievements|running|finished|stopped|error`; kody wyjścia `0` ukończono/zatrzymano, `2` problem z biblioteką, `3` nieudana inicjalizacja Steam.

## Zasady projektu

- Wszystko po **angielsku**, plus 16 tłumaczeń: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Oba programy** dostają każdą funkcję (parytet).
- Jeden wspólny numer wersji w `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` w `flutter_preview/lib/main.dart` i `mobile/lib/version.dart`. Nigdy dwucyfrowych części (bez 2.10.0); drobiazgi = krok poprawki.
- Każda wersja: wpisy w `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (i `CHANGELOG-Mobile.md`, jeśli zmienia się aplikacja) plus ich 16 tłumaczeń.
- Repozytorium używa **identyfikatorów obiektów SHA-256**: `actions/checkout` nie działa, workflowy używają `git init --object-format=sha256`.
- Pliki danych zapisuj wyłącznie przez **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): unikalny plik tymczasowy, sprawdzenie, `.bak`, blokada i scalanie, gdy zapisują oba programy. Wspólne dane testowe obu aplikacji: `tests/fixtures/shared/`.

## Wydanie

Każdy push do `main` buduje wydanie `v<VERSION>`: Setup/Portable Windows dla obu programów + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), `.apk` Android, niepodpisane `.ipa` iOS, ZIP źródeł i pakiet Docker w GHCR. Pliki dla Maca i iPhone'a pojawiają się po wydaniu (`mac-files.yml`).

Wydanie powstaje dopiero wtedy, gdy zadanie `verify` (wszystkie testy Pythona i Fluttera oraz `flutter analyze`) zakończy się sukcesem.

## SQLite (3.7.6)

Oba programy używają SQLite przypiętego w `third_party/sqlite` (`VERSION.json` zawiera wersję i SHA3-256 każdego pliku z sqlite.org). Aplikacja Flutter kompiluje `sqlite3.c` przez sekcję `hooks` w `flutter_preview/pubspec.yaml`; kompilacja aplikacji Python dla Windows bierze oficjalny `sqlite3.dll` tej wersji. Zadanie CI *SQLite is the newest release* robi się czerwone, gdy sqlite.org ma nowszą wersję: uruchom `python packaging/sqlite_latest.py --update` i zatwierdź `third_party/sqlite`. `sqlite3.c` i `sqlite3.h` nie są w git (skanery kodu zgłaszałyby kod SQLite jako nasz): `python packaging/sqlite_latest.py --fetch` pobiera je, sprawdzone względem przypiętego SHA3-256, przed każdą kompilacją Fluttera – uruchom to też raz lokalnie.

## Pamięć Free Packages według rodzaju (3.7.7)

Wyszukiwanie w Sklepie działa raz na rodzaj treści (`stream_all_kinds` / `FreeScanOptions.onlyKind`), najpierw wyświetlane rodzaje; filtr działa przy wyświetlaniu (`cached_kinds_view` / `filterAndSort`). `cache_store` wykonuje pasywny `wal_checkpoint` po każdym zapisie i `TRUNCATE` przy zamknięciu; `info()` liczy część `items` jako wpisy, a każdy wiersz jako rozmiar.

## Instalator podglądowy na pull request (3.7.8)

`.github/workflows/preview-setup.yml` buduje równolegle instalatory x64 Pythona i Fluttera, potem wspólny `…-Windows-Setup.exe` przez `installer_combo.iss` (bez programów ARM64; skrypt dodaje je tylko, gdy istnieją), uruchamia autotest okna instalatora i wysyła go jako artefakt `preview-windows-setup` (przechowywany 7 dni). Nowszy push do tego samego pull requesta anuluje starszą kompilację.

## Aktualizowanie tego wiki

Wiki jest w **`docs/wiki/`** w repozytorium. Workflow `wiki.yml` kopiuje je do wiki GitHub przy każdym pushu do `main`, który zmienia `docs/wiki/`. **Nie edytuj stron na stronie wiki** – zostaną nadpisane.

- Strony angielskie: `docs/wiki/<Strona>.md`
- Tłumaczenia: `docs/wiki/<lang>-<Strona>.md` (nazwy stron muszą być unikalne)
- Każda zmiana funkcji lub ustawienia → zaktualizuj stronę angielską **i** 16 tłumaczeń w tym samym pull requeście.
- `tests/test_wiki.py` sprawdza, czy każda strona istnieje we wszystkich 17 językach i czy linki wiki wskazują na istniejące strony.
