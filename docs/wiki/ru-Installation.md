# Установка

## 1. Выберите нужный файл

Откройте [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) и скачайте файл для своей системы (`X.Y.Z` – версия):

| Система | Файл | Что это |
|---|---|---|
| Windows – обе программы | `SteamIdleAutomation-vX.Y.Z-Combo-Setup.exe` | один установщик для обеих, снимите галочку с ненужной |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | установщик / один файл без установки |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | установщик / один файл без установки |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | перетащить в *Программы* / распаковать и запустить |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | пакет / архив с `install.sh` / один файл |
| Linux arm64 | то же с `arm64` | |
| Android | `…-Android.apk` | приложение для телефона, см. [Пульт на телефоне](ru-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | установить через Sideloadly |
| Исходный код | `steam-idle-automation-….zip` | запуск через `start.bat` / `./start.sh` |

**Setup или Portable?** Setup = устанавливается как обычная программа, с пунктом в меню «Пуск» и деинсталлятором. Portable = один файл, который можно положить куда угодно (и на флешку); удалили – и его нет.

## 2. Установка

- **Setup для Windows:** дважды щёлкните, подтвердите вопрос Windows (UAC), нажимайте *Далее* до *Готово*. Более новый Setup потом просто обновляет – пропускает страницы лицензии, папки и ярлыков.
- **Portable для Windows:** дважды щёлкните `.exe`. SmartScreen может предупредить («неизвестный издатель») – *Подробнее → Выполнить в любом случае*.
- **macOS:** откройте `.dmg`, перетащите приложение в *Программы*. Первый запуск: правый клик → **Открыть** (приложение не подписано Apple). Или в Терминале: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** распакуйте, затем `./install.sh` (без `sudo`).
- **Linux AppImage:** сделайте файл исполняемым через `chmod +x` (или *Свойства → Разрешить выполнение*), затем дважды щёлкните.

## 3. Что ещё нужно

- **Клиент Steam**, запущенный и с выполненным входом (для игрового времени и достижений).
- По желанию: **ключ Steam Web API** для точного облачного времени – см. [Первые шаги](ru-Getting-Started).
- Библиотека Steam (`steam_api64.dll` / `libsteam_api.dylib` / `libsteam_api.so`) находится **автоматически** в установленных играх. Если её нет, программа использует `steamclient64.dll` от Steam.

## Обновления

Каждая программа при запуске ищет новый релиз (можно отключить: `check_updates`). Показывает только свои изменения и скачивает только свой Setup.

## Удаление

Windows: *Параметры → Приложения → Steam Idle Automation (…) → Удалить*. Настройки и прогресс в `Документы/Steam Idle Automation` остаются; удалите эту папку вручную, если хотите убрать всё.
