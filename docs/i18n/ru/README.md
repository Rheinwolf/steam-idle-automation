<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 игры одновременно. Ноль усилий." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · **Русский** · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Копите игровое время, не играя

Эта программа копит игровое время в ваших играх Steam, **до 32 сразу и не запуская ни одной из них**. Вы нажимаете «Старт», идёте за кофе, а библиотека отрабатывает себя сама.

К этому добавляются достижения, бесплатные игры, карточки, статистика и приложение для телефона. Всё в настоящем окне: без терминала, без файлов настроек и без диплома программиста.

**[⬇️ Скачать](#скачать)** · **[🚀 Первые шаги](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Прочитайте один раз, прежде чем начать**
>
> **Кто это сделал.** Весь код пишет ИИ (Claude), ни одной строки моей там нет. От меня идеи, функции, дизайн и проверка. Программировать я не умею, но удовольствие получаю огромное. Говорю об этом открыто, чтобы вы сами решили, доверять ли программе. Весь исходный код лежит здесь, проверить его может каждый.
>
> **Зачем это нужно.** Многие похожие инструменты состоят в основном из текста, терминала и файлов настроек. Мне хотелось интерфейса, который сразу понятен каждому, с управлением с телефона и всем, что к этому полагается.
>
> **Что об этом думает Steam.** Ничего хорошего. Раздел 4 [соглашения подписчика Steam](https://store.steampowered.com/subscriber_agreement/) запрещает автоматические программы и приводит имитацию игрового времени как пример. Поэтому Valve может ограничить или закрыть аккаунт, даже без предупреждения. У отдельных игр могут быть и свои правила. Пользуйтесь программой только со **своим** аккаунтом и **никогда с играми, где есть античит**: там это может закончиться баном. Открытие достижений по умолчанию выключено.
>
> **Ответственность и лицензия.** Вы пользуетесь программой на свой страх и риск, гарантий нет. Исходный код под [лицензией MIT](../../../LICENSE): его можно использовать, менять и передавать, пока рядом остаётся текст лицензии. Готовая программа для ПК распространяется по GPLv3 из-за оконной библиотеки внутри. Проект не связан с Valve Corporation. Steam и логотип Steam являются товарными знаками Valve Corporation.
>
> **Помощь очень приветствуется.** Раз я не умею программировать, каждая подсказка ценна вдвойне: ошибка, идея или корявая фраза, ведь переводы тоже пишет ИИ. Все способы собраны в разделе [Сообщество](#сообщество).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Скачать

| Ваше устройство | Этот файл со [страницы выпусков](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Затем запустите Steam, откройте программу и нажмите **Тест (2 мин)**. Если Steam показывает запущенную игру, всё работает, а **▶ Старт** сделает остальное. Пароль от Steam программа никогда не спрашивает.

📖 [Установка](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Installation)

# Что она умеет

<sub>Игры, имена и числа на всех картинках выдуманы.</sub>

## ⏱ Игровое время

Вы задаёте цель, программа проходит по списку: фиксированные часы, обычное время прохождения или пока игра не окупит свою цену. Если вы сами запускаете игру, программа уступает место.

<img src="../../../docs/screenshots/ru/playtime.webp" alt="Игровое время" width="100%">

📖 [Игровое время](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Playtime)

## 🏆 Достижения

Посмотрите, чего не хватает в каждой игре, и откройте это, если хотите. Темп и порядок выбираете вы, при желании так же неспешно, как живые игроки, а не всё за секунду.

<img src="../../../docs/screenshots/ru/achievements.webp" alt="Достижения" width="100%">

📖 [Достижения](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Achievements)

## 🎁 Бесплатные игры и карточки

Находит бесплатные пакеты Steam и забирает их в фоне, в пределах лимита Steam. О бесплатных играх в Epic, GOG и Prime сообщает, а карточки при желании собирает заодно.

<img src="../../../docs/screenshots/ru/free-packages.webp" alt="Бесплатные игры и карточки" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Free-Packages)

## 📚 Гора позора

Всё, что вы купили и ни разу не тронули, и сколько времени нужно на прохождение. Считаются только настоящие часы, накрутка вычтена. Обманывать самого себя было бы глупо.

<img src="../../../docs/screenshots/ru/library.webp" alt="Гора позора" width="100%">

## 🎲 Игровой вечер

Отметьте, кто сегодня играет, и увидите, какие игры есть у всех, кому чего не хватает и сколько это стоит. Не можете договориться? Программа бросит жребий.

<img src="../../../docs/screenshots/ru/friends.webp" alt="Игровой вечер" width="100%">

## 📊 Статистика

Общее игровое время, ваше место и день, когда вы дойдёте до следующего рубежа. Отсюда открываются и итоги года, игровой дневник, недостающие DLC и ещё больше дюжины инструментов.

<img src="../../../docs/screenshots/ru/statistics.webp" alt="Статистика" width="100%">

📖 [Дополнительные инструменты](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Extra-Tools)

## 📱 Приложение для Android

Всё видно и всем можно управлять с дивана, дома и в дороге, с шифрованием и без аккаунта. С виджетом, уведомлениями и итогами года; обновляться умеет само.

<img src="../../../docs/screenshots/ru/android.webp" alt="Приложение для Android" width="100%">

📖 [Пульт с телефона](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Phone-Remote)

## 🍏 iPhone, iPad и Mac

**iPhone и iPad:** отдельное приложение в стеклянном стиле Apple со всем, что показывает версия для Android, плюс Siri и «Эфир активности». В App Store его нет. Вы ставите его через [Sideloadly](https://sideloadly.io/) со своим бесплатным Apple ID; тогда Apple даёт ему работать по 7 дней, а Sideloadly продлевает его с ПК. Виджеты и настоящие push-уведомления с бесплатным Apple ID чаще всего не работают.

<img src="../../../docs/screenshots/ru/iphone.webp" alt="iPhone, iPad и Mac" width="100%">

**Mac:** та же программа, что и в Windows, для Mac с Apple Silicon. При первом запуске один раз щёлкните правой кнопкой и выберите **Открыть**, потому что Apple не знает это приложение. На Mac Steam не сообщает, во что вы играете сами, поэтому функций, которым это нужно, там нет.

## 🧭 Расширение для браузера

Прямо на страницах Steam показывает, как далеко игра, сколько она стоит и запущена ли сейчас. Запустить и остановить можно оттуда же.

<img src="../../../docs/screenshots/ru/browser.webp" alt="Расширение для браузера" width="100%">

## 🤖 ИИ-ассистенты

Спросите Claude, ChatGPT или другого: «Как дела у моей библиотеки?» Читать они могут, только когда вы это включите, а управлять только после второго «да».

<img src="../../../docs/screenshots/ru/assistants.webp" alt="ИИ-ассистенты" width="100%">

📖 [ИИ-ассистенты (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-AI-Assistants) · [Командная строка и режим сервера](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Command-Line-and-Server)

## 🎨 Внешний вид

Десять тем или свои цвета, больше 1800 шрифтов, 41 языка и 3 диалекта. Включая нижненемецкий, просто потому что можно.

<img src="../../../docs/screenshots/ru/designs.webp" alt="Внешний вид" width="100%">

## 🔑 Нужен ли мне ключ API?

Нет. Без ключа программа читает библиотеку прямо из Steam. С [бесплатным ключом](https://steamcommunity.com/dev/apikey) она знает и часы с других ваших устройств, если сведения об играх открыты.

📖 [С ключом API или без?](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Getting-Started#с-ключом-api-или-без) · [Данные и конфиденциальность](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Data-and-Privacy)

# Как всё начиналось

Первая версия состояла ровно из одной строки текста. Это было 13 декабря 2026 года.

**0.0.6 · Первое настоящее окно** · 13 декабря 2026 г.

<img src="../../../docs/history/v0.0.6.webp" alt="Первое настоящее окно" width="100%">

**0.6.5 · Приложение для телефона** · 19 декабря 2026 г.

<img src="../../../docs/history/v0.6.5.webp" alt="Приложение для телефона" width="100%">

**1.5.8 · Новое окно** · 22 декабря 2026 г.

<img src="../../../docs/history/v1.5.8.webp" alt="Новое окно" width="100%">

**3.6.8 · Сервер Discord тоже рассказывает** · 31 декабря 2026 г.

<img src="../../../docs/history/v3.6.8.webp" alt="Сервер Discord тоже рассказывает" width="100%">

**📜 [Вся история со всеми большими обновлениями и картинками](HISTORY.md)** · [План развития](ROADMAP.md) · [Журнал изменений](CHANGELOG.md)

# Сообщество

**[💬 Заходите на сервер Discord](https://discord.gg/tMVYPW7TgJ)**: форумы для вопросов, ошибок и пожеланий, а ещё каждое обновление на вашем языке.

| 🐞 [Сообщить об ошибке](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Предложить идею](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Исправить перевод](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Начать обсуждение](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ и устранение неполадок](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-FAQ) | 🆘 [Помощь и контакты](SUPPORT.md) |

Действует [кодекс поведения](CODE_OF_CONDUCT.md). Если коротко: будьте добры друг к другу.

# Для разработчиков

| 🛠️ [Как помочь проекту](CONTRIBUTING.md) | 📘 [Руководство разработчика](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Политика безопасности](SECURITY.md) |
| ✍️ [Политика подписи кода](CODE_SIGNING.md) | ♿ [Доступность](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ru-Home) |

# Лицензия

[MIT](../../../LICENSE) — юридическую силу имеет только английский текст лицензии.

Готовая программа на Python содержит также PySide6 (LGPLv3) и PySide6-Fluent-Widgets (GPLv3), поэтому распространяется на условиях GPLv3. Исходный код в этом репозитории остаётся под MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Это перевод. Основной считается английская версия.</sub>
