# Руководство разработчика

## Структура репозитория

| Путь | Содержимое |
|---|---|
| `src/steam_idle/` | программа Python/Qt (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = одна игра, `library.py`, `freepackages.py`, инструменты …) |
| `mobile/` | приложение для телефона (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | тесты Python (`unittest`), поддельные библиотеки Steam на C |
| `packaging/` | скрипты PyInstaller/Inno Setup, помощники сборки |
| `docs/` | `REMOTE_API.md`, переводы в `docs/i18n/<lang>/`, **эта вики в `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Запуск и тесты

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI использует unittest – пишите тесты как unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Воркер выводит `STATUS starting|achievements|running|finished|stopped|error`; коды выхода `0` завершено/остановлено, `2` проблема с библиотекой, `3` Steam init failed.

## Правила проекта

- Всё на **английском**, плюс 40 переводов: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Один общий номер версии в `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Никогда двузначных частей (никакой 2.10.0); мелочи = шаг патча.
- Каждая версия: записи в `CHANGELOG.md`, `CHANGELOG-Python.md` (и `CHANGELOG-Mobile.md`, если менялось приложение для телефона) плюс их 40 переводов.
- Репозиторий использует **идентификаторы объектов SHA-256**: `actions/checkout` не работает, workflows используют `git init --object-format=sha256`.
- Сохраняйте файлы данных только через **safe_store** (`src/steam_idle/safe_store.py`): уникальный временный файл, проверка, `.bak`, блокировка и слияние, когда сохраняют несколько программ (окно, режим сервера). Общие тестовые данные: `tests/fixtures/shared/`.

## Релиз

Каждый push в `main` собирает один релиз `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, неподписанный iOS `.ipa`, ZIP с исходниками и Docker-пакет в GHCR. Файлы для Mac и iPhone появляются после выпуска (`mac-files.yml`).

Релиз собирается только после успешного задания `verify` (`python -m unittest`).

## SQLite (1.3.3)

Программа использует SQLite, закреплённый в `third_party/sqlite` (`VERSION.json` хранит версию и SHA3-256 каждого файла с sqlite.org). Сборка приложения Python для Windows берёт официальную `sqlite3.dll` этой версии. Задание CI *SQLite is the newest release* становится красным, когда на sqlite.org выходит новая версия: выполните `python packaging/sqlite_latest.py --update` и закоммитьте `third_party/sqlite`.

## Кэш Free Packages по видам (1.3.4)

Поиск в магазине выполняется один раз для каждого вида содержимого (`stream_all_kinds` / `FreeScanOptions.onlyKind`), сначала показываемые; фильтр применяется при показе (`cached_kinds_view` / `filterAndSort`). `cache_store` делает пассивный `wal_checkpoint` после каждого сохранения и `TRUNCATE` при закрытии; `info()` считает часть `items` записями, а все строки – размером.

## Предварительный установщик для pull request (1.3.5)

`.github/workflows/preview-setup.yml` собирает x64-установщик, затем общий `…-Windows-Setup.exe` через `installer_combo.iss` (без программ ARM64; скрипт добавляет их, только если они есть), запускает самопроверку окна установщика и загружает его как артефакт `preview-windows-setup` (хранится 7 дней). Более новый push в тот же pull request отменяет старую сборку.

## Добавить язык (3.6.0)

Все тексты программы для ПК лежат в `languages/<code>.json`, по файлу на язык, по темам. Новому языку не нужен код:

1. `python packaging/languages.py new <code> <название> <английское название>` создаёт файл с английскими текстами. Его первая строка говорит, как называется язык и как его называют системы; другого списка нет (3.6.5).
2. Переведите, а всё в `{фигурных скобках}` оставьте как есть. `python packaging/languages.py open <code>` показывает, чего ещё не хватает.
3. `python packaging/languages.py write`, затем `check`. Так язык попадёт и в программы установки.
4. Сюда же относятся мобильные приложения, расширение браузера, плагины, эта вики, README и журналы изменений. `python packaging/language_complete.py <code>` показывает, чего не хватает; язык выходит, только когда всё на месте. Лишь диалект (`dialect_of`) обходится без вики, журналов изменений и вопроса в установщике. Собственного README у него тоже нет: его в нескольких строках представляет README его языка, а остальное рассказывает страница вики `<язык>-Dialects`.

## Поддержка этой вики в актуальном состоянии

Вики живёт в **`docs/wiki/`** в репозитории. Workflow `wiki.yml` копирует её в вики GitHub при каждом push в `main`, который затрагивает `docs/wiki/`. **Не редактируйте страницы на сайте вики** – они перезаписываются.

- Английские страницы: `docs/wiki/<Page>.md`
- Переводы: `docs/wiki/<lang>-<Page>.md` (имена страниц вики должны быть уникальными)
- Каждое изменение функции или настройки → обновить английскую страницу **и** 40 переводов в том же pull request.
- `tests/test_wiki.py` проверяет, что каждая страница есть на всех 41 языках и что ссылки вики ведут на существующие страницы.
