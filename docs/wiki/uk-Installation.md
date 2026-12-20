# Встановлення

## 1. Оберіть потрібний файл

Відкрийте [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) і завантажте файл для своєї системи (`X.Y.Z` – версія):

| Система | Файл | Що це |
|---|---|---|
| Windows – обидві програми | `SteamIdleAutomation-vX.Y.Z-Combo-Setup.exe` | один інсталятор для обох, зніміть позначку з непотрібного |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | інсталятор / один файл без встановлення |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | інсталятор / один файл без встановлення |
| Windows ARM64 (напр. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | вікно нативно ARM64; частина Steam працює в емуляції x64 Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | перетягніть у *Програми* / розпакуйте й запустіть |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | пакет / архів з `install.sh` / один файл |
| Linux arm64 | те саме з `arm64` | |
| Android | `…-Android.apk` | застосунок для телефона, див. [Пульт з телефона](uk-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | встановлення через Sideloadly |
| Вихідний код | `steam-idle-automation-….zip` | запуск через `start.bat` / `./start.sh` |

**Setup чи Portable?** Setup = встановлюється як будь-яка програма, з пунктом у меню «Пуск» і деінсталятором. Portable = один файл, який можна покласти куди завгодно (і на флешку); видалили – і його немає.

## 2. Встановити

- **Windows Setup:** двічі клацніть, підтвердьте запит Windows (UAC), натискайте *Далі* до *Завершити*. Новіший Setup пізніше просто оновлює програму: пропускає сторінки ліцензії й теки і показує лише *Зберегти ярлик на робочому столі* (позначено, якщо ярлик зараз на робочому столі; зніміть, щоб видалити його). Якщо програма запущена, Setup спершу питає й закриває її (м'яко, через 6 секунд – примусово).
- **Design Alpha (тест):** `…-Setup-Design-Alpha.exe` – той самий Setup у новому темному оформленні (фонове зображення, сторінка привітання, список скопійованих файлів у реальному часі). Він встановлює точно ту саму програму.
- **Windows Portable:** подвійний клік по `.exe`. SmartScreen може попередити («невідомий видавець») – *Докладніше → Усе одно запустити*.
- **macOS:** відкрийте `.dmg`, перетягніть програму в *Програми*. Перший запуск: правий клік → **Відкрити** (програма не підписана Apple). Або в Терміналі: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** розпакуйте, потім `./install.sh` (`sudo` не потрібен).
- **Linux AppImage:** `chmod +x` для файлу (або *Властивості → Дозволити виконання*), потім подвійний клік.

## 3. Що ще потрібно

- **Клієнт Steam**, запущений і з виконаним входом (для айдлу й досягнень).
- За бажанням: **ключ Steam Web API** для точного хмарного ігрового часу – див. [Перші кроки](uk-Getting-Started).
- Бібліотека Steam (`steam_api64.dll` / `libsteam_api.dylib` / `libsteam_api.so`) знаходиться **автоматично** серед ваших встановлених ігор. Якщо жодної немає, програма використовує власний `steamclient64.dll` від Steam.

## Оновлення

Кожна програма під час запуску шукає новіший реліз (можна вимкнути: `check_updates`). Вона показує лише власні зміни й завантажує лише власний Setup.

## Видалення

Windows: *Параметри → Програми → Steam Idle Automation (…) → Видалити*. Ваші налаштування й прогрес у `Документи/Steam Idle Automation` залишаються; видаліть цю папку вручну, якщо хочете прибрати все.
