# Посібник розробника

## Структура репозиторію

| Шлях | Вміст |
|---|---|
| `src/steam_idle/` | програма Python/Qt (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = одна гра, `library.py`, `freepackages.py`, інструменти …) |
| `mobile/` | застосунок для телефона (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | тести Python (`unittest`), фальшиві бібліотеки Steam на C |
| `packaging/` | скрипти PyInstaller/Inno Setup, помічники збірки |
| `docs/` | `REMOTE_API.md`, переклади в `docs/i18n/<lang>/`, **ця вікі в `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Запуск і тести

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI використовує unittest – пишіть тести як unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Воркер виводить `STATUS starting|achievements|running|finished|stopped|error`; коди виходу `0` завершено/зупинено, `2` проблема з бібліотекою, `3` Steam init failed.

## Правила проєкту

- Усе **англійською**, плюс 40 перекладів: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Один спільний номер версії в `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Ніколи двозначних частин (жодної 2.10.0); дрібниці = крок патча.
- Кожна версія: записи в `CHANGELOG.md`, `CHANGELOG-Python.md` (і `CHANGELOG-Mobile.md`, якщо змінювався застосунок для телефона) плюс їхні 40 перекладів.
- Репозиторій використовує **ідентифікатори об'єктів SHA-256**: `actions/checkout` не працює, workflows використовують `git init --object-format=sha256`.
- Зберігайте файли даних лише через **safe_store** (`src/steam_idle/safe_store.py`): унікальний тимчасовий файл, перевірка, `.bak`, блокування та злиття, коли зберігають кілька програм (вікно, режим сервера). Спільні тестові дані: `tests/fixtures/shared/`.

## Реліз

Кожен push у `main` збирає один реліз `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, непідписаний iOS `.ipa`, ZIP з вихідним кодом і Docker-пакет у GHCR. Файли для Mac та iPhone з'являються після випуску (`mac-files.yml`).

Реліз збирається лише після успішного завдання `verify` (`python -m unittest`).

## SQLite (1.3.3)

Програма використовує SQLite, закріплений у `third_party/sqlite` (`VERSION.json` містить версію та SHA3-256 кожного файлу з sqlite.org). Збірка застосунку Python для Windows бере офіційну `sqlite3.dll` цієї версії. Завдання CI *SQLite is the newest release* стає червоним, коли на sqlite.org з’являється новіша: виконайте `python packaging/sqlite_latest.py --update` і закомітьте `third_party/sqlite`.

## Кеш Free Packages за видами (1.3.4)

Пошук у крамниці виконується один раз для кожного виду вмісту (`stream_all_kinds` / `FreeScanOptions.onlyKind`), спершу показувані; фільтр застосовується під час показу (`cached_kinds_view` / `filterAndSort`). `cache_store` робить пасивний `wal_checkpoint` після кожного збереження і `TRUNCATE` під час закриття; `info()` рахує частину `items` записами, а всі рядки – розміром.

## Попередній інсталятор для pull request (1.3.5)

`.github/workflows/preview-setup.yml` збирає x64-інсталятор, потім спільний `…-Windows-Setup.exe` через `installer_combo.iss` (без програм ARM64; скрипт додає їх, лише якщо вони є), запускає самоперевірку вікна інсталятора й завантажує його як артефакт `preview-windows-setup` (зберігається 7 днів). Новіший push у той самий pull request скасовує старішу збірку.

## Додати мову (3.6.0)

Усі тексти програми для ПК лежать у `languages/<code>.json`, по файлу на мову, за темами. Новій мові не потрібен код:

1. `python packaging/languages.py new <code> <назва> <англійська назва>` створює файл з англійськими текстами. Його перший рядок каже, як називається мова і як її називають системи; іншого списку немає (3.6.5).
2. Перекладіть, а все у `{фігурних дужках}` залиште як є. `python packaging/languages.py open <code>` показує, чого ще бракує.
3. `python packaging/languages.py write`, потім `check`. Так мова потрапить і до програм встановлення.
4. Сюди належать і мобільні застосунки, розширення браузера, плагіни, ця вікі, README та журнали змін. `python packaging/language_complete.py <code>` показує, чого бракує; мова виходить лише тоді, коли не бракує нічого. Тільки діалект (`dialect_of`) обходиться без вікі, журналів змін і запитання в інсталяторі. Власного README він теж не має: у кількох рядках його представляє README його мови, а решту розповідає сторінка вікі `<мова>-Dialects`.

## Як підтримувати цю вікі актуальною

Вікі живе в **`docs/wiki/`** у репозиторії. Workflow `wiki.yml` копіює її у вікі GitHub при кожному push у `main`, що зачіпає `docs/wiki/`. **Не редагуйте сторінки на сайті вікі** – вони перезаписуються.

- Англійські сторінки: `docs/wiki/<Page>.md`
- Переклади: `docs/wiki/<lang>-<Page>.md` (назви сторінок вікі мають бути унікальними)
- Кожна зміна функції чи налаштування → оновити англійську сторінку **й** 40 перекладів у тому самому pull request.
- `tests/test_wiki.py` перевіряє, що кожна сторінка є всіма 41 мовами і що посилання вікі ведуть на наявні сторінки.
