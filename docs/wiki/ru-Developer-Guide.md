# Руководство разработчика

## Структура репозитория

| Путь | Содержимое |
|---|---|
| `src/steam_idle/` | программа Python/Tkinter (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = одна игра, `library.py`, `freepackages.py`, инструменты …) |
| `flutter_preview/` | программа Flutter/Dart (`lib/main.dart`, `lib/core/*`, Dart-воркер `bin/steam_worker.dart`) |
| `mobile/` | приложение для телефона (Flutter, Android + iOS) |
| `tests/` | тесты Python (`unittest`), поддельные библиотеки Steam на C |
| `packaging/` | скрипты PyInstaller/Inno Setup, помощники сборки |
| `docs/` | `REMOTE_API.md`, переводы в `docs/i18n/<lang>/`, **эта вики в `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Запуск и тесты

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI использует unittest – пишите тесты как unittest.TestCase
cd flutter_preview && flutter test
```

Воркер выводит `STATUS starting|achievements|running|finished|stopped|error`; коды выхода `0` завершено/остановлено, `2` проблема с библиотекой, `3` Steam init failed.

## Правила проекта

- Всё на **английском**, плюс 16 переводов: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- **Обе программы** получают каждую функцию (равенство функций).
- Один общий номер версии в `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `kAppVersion` в `flutter_preview/lib/main.dart` и `mobile/lib/version.dart`. Никогда двузначных частей (никакой 2.10.0); мелочи = шаг патча.
- Каждая версия: записи в `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (и `CHANGELOG-Mobile.md`, если менялось приложение для телефона) плюс их 16 переводов.
- Репозиторий использует **идентификаторы объектов SHA-256**: `actions/checkout` не работает, workflows используют `git init --object-format=sha256`.
- Сохраняйте файлы данных только через **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`): уникальный временный файл, проверка, `.bak`, блокировка и слияние, когда сохраняют обе программы. Общие тестовые данные обоих приложений: `tests/fixtures/shared/`.

## Релиз

Каждый push в `main` собирает один релиз `v<VERSION>`: Windows Setup/Portable для обеих программ + комбинированный установщик, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, неподписанный iOS `.ipa`, ZIP с исходниками и Docker-пакет в GHCR. Файлы для Mac и iPhone появляются после выпуска (`mac-files.yml`).

Релиз собирается только после успешного задания `verify` (все тесты Python и Flutter плюс `flutter analyze`).

## SQLite (3.7.6)

Обе программы используют SQLite, закреплённый в `third_party/sqlite` (`VERSION.json` хранит версию и SHA3-256 каждого файла с sqlite.org). Приложение Flutter компилирует `sqlite3.c` через раздел `hooks` в `flutter_preview/pubspec.yaml`; сборка приложения Python для Windows берёт официальную `sqlite3.dll` этой версии. Задание CI *SQLite is the newest release* становится красным, когда на sqlite.org выходит новая версия: выполните `python packaging/sqlite_latest.py --update` и закоммитьте `third_party/sqlite`. `sqlite3.c` и `sqlite3.h` не хранятся в git (сканеры кода сочли бы код SQLite нашим): `python packaging/sqlite_latest.py --fetch` скачивает их с проверкой закреплённого SHA3-256 перед каждой сборкой Flutter – локально тоже выполните его один раз.

## Кэш Free Packages по видам (3.7.7)

Поиск в магазине выполняется один раз для каждого вида содержимого (`stream_all_kinds` / `FreeScanOptions.onlyKind`), сначала показываемые; фильтр применяется при показе (`cached_kinds_view` / `filterAndSort`). `cache_store` делает пассивный `wal_checkpoint` после каждого сохранения и `TRUNCATE` при закрытии; `info()` считает часть `items` записями, а все строки – размером.

## Предварительный установщик для pull request (3.7.8)

`.github/workflows/preview-setup.yml` параллельно собирает x64-установщики Python и Flutter, затем общий `…-Windows-Setup.exe` через `installer_combo.iss` (без программ ARM64; скрипт добавляет их, только если они есть), запускает самопроверку окна установщика и загружает его как артефакт `preview-windows-setup` (хранится 7 дней). Более новый push в тот же pull request отменяет старую сборку.

## Поддержка этой вики в актуальном состоянии

Вики живёт в **`docs/wiki/`** в репозитории. Workflow `wiki.yml` копирует её в вики GitHub при каждом push в `main`, который затрагивает `docs/wiki/`. **Не редактируйте страницы на сайте вики** – они перезаписываются.

- Английские страницы: `docs/wiki/<Page>.md`
- Переводы: `docs/wiki/<lang>-<Page>.md` (имена страниц вики должны быть уникальными)
- Каждое изменение функции или настройки → обновить английскую страницу **и** 16 переводов в том же pull request.
- `tests/test_wiki.py` проверяет, что каждая страница есть на всех 17 языках и что ссылки вики ведут на существующие страницы.
