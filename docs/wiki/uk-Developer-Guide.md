# Посібник розробника

## Структура репозиторію

| Шлях | Вміст |
|---|---|
| `src/steam_idle/` | програма Python/Tkinter (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = одна гра, `library.py`, `freepackages.py`, інструменти …) |
| `flutter_preview/` | програма Flutter/Dart (`lib/main.dart`, `lib/core/*`, Dart-воркер `bin/steam_worker.dart`) |
| `mobile/` | застосунок для телефона (Flutter, Android + iOS) |
| `tests/` | тести Python (`unittest`), фальшиві бібліотеки Steam на C |
| `packaging/` | скрипти PyInstaller/Inno Setup, помічники збірки |
| `docs/` | `REMOTE_API.md`, переклади в `docs/i18n/<lang>/`, **ця вікі в `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Запуск і тести

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI використовує unittest – пишіть тести як unittest.TestCase
cd flutter_preview && flutter test
```

Воркер виводить `STATUS starting|achievements|running|finished|stopped|error`; коди виходу `0` завершено/зупинено, `2` проблема з бібліотекою, `3` Steam init failed.

## Правила проєкту

- Усе **англійською**, плюс 16 перекладів: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Обидві програми** отримують кожну функцію (рівність функцій).
- Один спільний номер версії в `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` у `flutter_preview/lib/main.dart` і `mobile/lib/version.dart`. Ніколи двозначних частин (жодної 2.10.0); дрібниці = крок патча.
- Кожна версія: записи в `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (і `CHANGELOG-Mobile.md`, якщо змінювався застосунок для телефона) плюс їхні 16 перекладів.
- Репозиторій використовує **ідентифікатори об'єктів SHA-256**: `actions/checkout` не працює, workflows використовують `git init --object-format=sha256`.
- Зберігайте файли даних лише через **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): унікальний тимчасовий файл, перевірка, `.bak`, блокування та злиття, коли зберігають обидві програми. Спільні тестові дані обох застосунків: `tests/fixtures/shared/`.

## Реліз

Кожен push у `main` збирає один реліз `v<VERSION>`: Windows Setup/Portable для обох програм + комбінований інсталятор, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, непідписаний iOS `.ipa`, ZIP з вихідним кодом і Docker-пакет у GHCR. Файли для Mac та iPhone з'являються після випуску (`mac-files.yml`).

Реліз збирається лише після успішного завдання `verify` (усі тести Python і Flutter плюс `flutter analyze`).

## SQLite (3.7.6)

Обидві програми використовують SQLite, закріплений у `third_party/sqlite` (`VERSION.json` містить версію та SHA3-256 кожного файлу з sqlite.org). Застосунок Flutter компілює `sqlite3.c` через розділ `hooks` у `flutter_preview/pubspec.yaml`; збірка застосунку Python для Windows бере офіційну `sqlite3.dll` цієї версії. Завдання CI *SQLite is the newest release* стає червоним, коли на sqlite.org з’являється новіша: виконайте `python packaging/sqlite_latest.py --update` і закомітьте `third_party/sqlite`. `sqlite3.c` і `sqlite3.h` не зберігаються в git (сканери коду вважали б код SQLite нашим): `python packaging/sqlite_latest.py --fetch` завантажує їх із перевіркою закріпленого SHA3-256 перед кожною збіркою Flutter – локально теж виконайте його один раз.

## Кеш Free Packages за видами (3.7.7)

Пошук у крамниці виконується один раз для кожного виду вмісту (`stream_all_kinds` / `FreeScanOptions.onlyKind`), спершу показувані; фільтр застосовується під час показу (`cached_kinds_view` / `filterAndSort`). `cache_store` робить пасивний `wal_checkpoint` після кожного збереження і `TRUNCATE` під час закриття; `info()` рахує частину `items` записами, а всі рядки – розміром.

## Попередній інсталятор для pull request (3.7.8)

`.github/workflows/preview-setup.yml` паралельно збирає x64-інсталятори Python і Flutter, потім спільний `…-Windows-Setup.exe` через `installer_combo.iss` (без програм ARM64; скрипт додає їх, лише якщо вони є), запускає самоперевірку вікна інсталятора й завантажує його як артефакт `preview-windows-setup` (зберігається 7 днів). Новіший push у той самий pull request скасовує старішу збірку.

## Як підтримувати цю вікі актуальною

Вікі живе в **`docs/wiki/`** у репозиторії. Workflow `wiki.yml` копіює її у вікі GitHub при кожному push у `main`, що зачіпає `docs/wiki/`. **Не редагуйте сторінки на сайті вікі** – вони перезаписуються.

- Англійські сторінки: `docs/wiki/<Page>.md`
- Переклади: `docs/wiki/<lang>-<Page>.md` (назви сторінок вікі мають бути унікальними)
- Кожна зміна функції чи налаштування → оновити англійську сторінку **й** 16 перекладів у тому самому pull request.
- `tests/test_wiki.py` перевіряє, що кожна сторінка є всіма 17 мовами і що посилання вікі ведуть на наявні сторінки.
