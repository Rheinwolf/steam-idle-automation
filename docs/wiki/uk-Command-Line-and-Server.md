# Командний рядок і режим сервера ⌨️

Запускайте, зупиняйте й відстежуйте все текстовими командами або залиште програму працювати без вікна, наприклад на домашньому сервері. Steam має бути там запущений, а вхід виконано. Користуватися цим може лише цей комп'ютер і ваш обліковий запис.

Уявіть вікно як приладову панель автомобіля. Командний рядок – це брелок, а режим сервера – той самий двигун без панелі.

> Лише програма на Python (з 1.5.5), Windows, macOS і Linux. Налаштування та поступ ті самі, що й у вікні.

## Де ця команда?

*Налаштування → Командний рядок і режим сервера* показує точний рядок для вашого комп'ютера. Загалом:

| | Команда |
|---|---|
| Windows (у папці програми) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (з вихідного коду) | `python -m steam_idle.cli status` |

## Команди

| Команда | Що робить |
|---|---|
| `steam-idle status` | показує, що працює, скільки зроблено і коли закінчиться |
| `steam-idle start playtime` | запускає накопичення часу гри |
| `steam-idle start achievements --yes` | запускає відкриття досягнень, лише з `--yes` |
| `steam-idle stop` | зупиняє одну функцію або все |
| `steam-idle game 220` | запускає одну гру або зупиняє її, якщо вона працює |
| `steam-idle slots 10` | 10 ігор одночасно |
| `steam-idle list` | список ігор; також `running`, `open`, `done`, `checked` |
| `steam-idle log` | показує останні рядки журналу |
| `steam-idle remote on` | вмикає пульт на телефоні, показує адресу, код і QR-код |
| `steam-idle relay show` | пульт поза домом: також `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-код, який під'єднує телефон звідки завгодно (`--no-qr`: лише посилання) |
| `steam-idle notify-test` | перевірочне повідомлення в Discord, Telegram, Home Assistant або на власну адресу (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | показує спарені телефони; для одного також `role`, `rename` і `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | показує налаштування або змінює одне |
| `steam-idle check` | перевіряє Steam, вхід і папку даних |
| `steam-idle quit` | завершує режим сервера й акуратно закриває його ігри |

`--json` дає відповідь для скриптів, `--help` пояснює кожну команду.

## Коди повернення для скриптів

| Код | Значення |
|---|---|
| 0 | готово |
| 1 | відмова або сталася помилка |
| 2 | неправильна команда |
| 3 | не працює ні вікно, ні режим сервера |
| 4 | Steam не запущено або ніхто не ввійшов |
| 5 | програма вже працює |

## Режим сервера: зовсім без вікна

Steam має бути відкритий на цьому комп'ютері, і вхід має бути виконано. Далі:

```bash
steam-idle serve playtime
```

Усе інше береться з налаштувань; `steam-idle serve --help` показує параметри для одного запуску. Якщо Steam закриється або вийде з облікового запису, сервер стане на паузу, а потім продовжить сам. *Ctrl+C* або `steam-idle quit` акуратно завершує його.

`steam-idle serve playtime --playlist "Name"` запускає плейлист за назвою. `paid` бере лише платні ігри, `library` усю бібліотеку. (2.0.8) `free` бере лише безкоштовні ігри, `free-first` і `paid-first` — один вид за іншим. `touch` запускає кожну гру на кілька хвилин. (3.0.3)

Автозапуск у Linux: збережіть це як `~/.config/systemd/user/steam-idle.service` і виконайте `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Завантажте [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) і запустіть `docker compose up -d`.
2. `docker compose logs` показує пароль для вікна в браузері.
3. Відкрийте `http://localhost:6080/vnc.html`, погодьтеся на встановлення Steam і ввійдіть самі, з пунктом «Запам'ятати мене». Програма ніколи не робить цих кроків за вас і ніколи не бачить ваш пароль.
4. Далі все працює саме. Подивитися: `docker compose exec steam-idle steam-idle status`.
5. Оновлення: `docker compose pull && docker compose up -d`. Steam, вхід і поступ лишаються у томі.

## Що не працює

- **Не перевірено зі справжнім обліковим записом:** запуск, вікно Steam, сторінка входу й акуратне завершення перевірені в контейнері. Вхід і накопичення часу там – ні, бо на тестовій машині розробників немає облікового запису Steam.
- Без Steam нічого не працює: він має бути запущений, і вхід має бути виконано, на сервері теж. Іноді Steam просить увійти знову; тоді повторіть крок 3.
- Free Packages і карткам потрібне вікно, бо вони використовують вхід у браузері.
- Образу потрібен процесор x86-64. На Raspberry Pi він не працює.
- Steam будує власну пісочницю, тому контейнеру потрібен `seccomp=unconfined` (в Ubuntu 24.04 також `apparmor=unconfined`). Стінки контейнера від цього стають трохи тоншими.

## Безпека

- Командним рядком можуть користуватися лише цей комп'ютер і ваш обліковий запис.
- Відкриття досягнень щоразу потребує `--yes`, і його можна повністю заборонити в налаштуваннях.
- Ніколи не відкривайте порт 6080 в інтернет: хто ввійде, опиниться перед вашим обліковим записом Steam. З іншого комп'ютера використовуйте `ssh -L 6080:localhost:6080 user@server`.
- Ключі та паролі ніколи не показуються. Вводьте їх через `steam-idle config set KEY --stdin`, тоді вони не потраплять в історію команд.
