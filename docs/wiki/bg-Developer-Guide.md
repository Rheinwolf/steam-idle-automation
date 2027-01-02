# Ръководство за разработчици

## Подредба на хранилището

| Път | Съдържание |
|---|---|
| `src/steam_idle/` | Програмата с Python/Qt (`app.py` интерфейс, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = една игра, `library.py`, `freepackages.py`, инструменти …) |
| `mobile/` | приложение за телефон (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | тестове на Python (`unittest`), фалшиви библиотеки на Steam на C |
| `packaging/` | скриптове за PyInstaller/Inno Setup, помощни средства за изграждане |
| `docs/` | `REMOTE_API.md`, преводи в `docs/i18n/<lang>/`, **това уики в `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Пускане и тестване

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: интерфейсът
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI ползва unittest – пишете тестовете като unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Помощният процес извежда `STATUS starting|achievements|running|finished|stopped|error`; кодове за изход `0` приключил/спрян, `2` проблем с библиотеката, `3` неуспешно стартиране на Steam.

## Правила на проекта

- Всичко на **английски**, плюс 40 превода: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Един общ номер на версията във `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Никога двуцифрени части (без 2.10.0); малки неща = стъпка в последната част.
- Всяка версия: записи в `CHANGELOG.md`, `CHANGELOG-Python.md` (и `CHANGELOG-Mobile.md`, ако приложението за телефон се е променило) плюс техните 40 превода.
- Хранилището ползва **SHA-256 идентификатори на обектите**: `actions/checkout` не работи, работните процеси ползват `git init --object-format=sha256`.
- Записвайте файлове с данни само чрез **safe_store** (`src/steam_idle/safe_store.py`): временен файл с уникално име, проверка, `.bak`, заключване и сливане, когато записват няколко програми (прозорец, сървърен режим). Общи тестови данни: `tests/fixtures/shared/`.

## Премиера

Всяко качване в `main` изгражда едно издание `v<VERSION>`: за Windows Setup/Portable, за macOS `.dmg`/Portable, за Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), за Android `.apk`, неподписан `.ipa` за iOS, ZIP с изходния код и пакет за Docker в GHCR. Файловете за Mac и iPhone следват след изданието (`mac-files.yml`).

Издание се изгражда едва след като мине задачата `verify` (`python -m unittest`).

## SQLite (1.3.3)

Програмата ползва версията на SQLite, закрепена в `third_party/sqlite` (`VERSION.json` пази версията и SHA3-256 на всеки файл от sqlite.org). Версията за Windows на програмата с Python взема официалната `sqlite3.dll` от тази версия. Задачата *SQLite is the newest release* в CI светва червено, когато sqlite.org има по-нова: изпълнете `python packaging/sqlite_latest.py --update` и добавете `third_party/sqlite` в commit.

## Кеш на безплатните пакети по вид (1.3.4)

Търсенето в магазина се изпълнява по веднъж за всеки вид съдържание (`stream_all_kinds` / `FreeScanOptions.onlyKind`), първо показаните видове; филтърът се прилага при показване (`cached_kinds_view` / `filterAndSort`). `cache_store` прави пасивен `wal_checkpoint` след всяко запазване и `TRUNCATE` при затваряне; `info()` брои частта `items` като записи и всеки ред като размер.

## Пробна програма за инсталиране за всяка заявка за промяна (1.3.5)

`.github/workflows/preview-setup.yml` изгражда програмата за инсталиране за x64, после общата `…-Windows-Setup.exe` с `installer_combo.iss` (програмите за ARM64 се пропускат, скриптът ги добавя само когато ги има), пуска самопроверката на прозореца на програмата за инсталиране и я качва като артефакт `preview-windows-setup` (пази се 7 дни). По-ново качване в същата заявка за промяна отменя по-старото изграждане.

## Добавяне на език (3.6.0)

Всички текстове на програмата за компютър са в `languages/<code>.json`, по един файл на език, подредени по теми. Новият език не иска код:

1. `python packaging/languages.py new <code> <name> <English name>` създава файла с английските текстове. Първият му ред казва как се нарича езикът и как го наричат системите; друг списък няма (3.6.5).
2. Преведете го и оставете всичко във `{фигурни скоби}` така, както е. `python packaging/languages.py open <code>` показва какво още липсва.
3. `python packaging/languages.py write` и после `check`. Това добавя езика и към програмите за инсталиране.
4. Приложенията за телефон, разширението за браузър, плъгините, това уики, README и списъците с промените също са част от него. `python packaging/language_complete.py <code>` показва какво липсва; език излиза едва когато не липсва нищо. Само диалект (`dialect_of`) минава без уики, списъци с промените и въпроса в програмата за инсталиране. И собствено README няма: README на неговия език го представя с няколко реда, а страницата в уикито `<language>-Dialects` разказва останалото.

## Поддържане на това уики актуално

Уикито живее в **`docs/wiki/`** в хранилището. Работният процес `wiki.yml` го копира в уикито на GitHub при всяко качване в `main`, което засяга `docs/wiki/`. **Не редактирайте страници в уебсайта на уикито** – те се презаписват.

- Английски страници: `docs/wiki/<Page>.md`
- Преводи: `docs/wiki/<lang>-<Page>.md` (имената на страниците в уикито трябва да са уникални)
- Всяка промяна на функция или настройка → обновете английската страница **и** 40-те превода в същата заявка за промяна.
- `tests/test_wiki.py` проверява дали всяка страница съществува на всичките 41 езика и дали връзките в уикито водят към съществуващи страници.
