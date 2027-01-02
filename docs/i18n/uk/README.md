<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 гри одночасно. Нуль зусиль." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · **Українська** · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Збирайте ігровий час, не граючи

Ця програма збирає ігровий час у ваших іграх Steam, **до 32 одночасно й не запускаючи жодної з них**. Ви натискаєте «Старт», ідете по каву, а бібліотека відпрацьовує себе сама.

До цього додаються досягнення, безкоштовні ігри, картки, статистика й застосунок для телефона. Усе в справжньому вікні: без термінала, без файлів налаштувань і без диплома програміста.

**[⬇️ Завантажити](#завантажити)** · **[🚀 Перші кроки](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Прочитайте один раз, перш ніж почати**
>
> **Хто це зробив.** Увесь код пише ШІ (Claude), жодного мого рядка там немає. Від мене ідеї, функції, дизайн і перевірка. Програмувати я не вмію, але задоволення отримую величезне. Кажу про це відкрито, щоб ви самі вирішили, чи довіряти програмі. Увесь вихідний код лежить тут, перевірити його може кожен.
>
> **Навіщо це потрібно.** Багато схожих інструментів складаються переважно з тексту, термінала й файлів налаштувань. Мені хотілося інтерфейсу, який одразу зрозумілий кожному, з керуванням із телефона й усім, що до цього належить.
>
> **Що про це думає Steam.** Нічого доброго. Розділ 4 [угоди передплатника Steam](https://store.steampowered.com/subscriber_agreement/) забороняє автоматичні програми й наводить імітацію ігрового часу як приклад. Тому Valve може обмежити або закрити акаунт, навіть без попередження. Окремі ігри теж можуть мати власні правила. Користуйтеся програмою лише зі **своїм** акаунтом і **ніколи з іграми, що мають античит**: там це може закінчитися баном. Відкривання досягнень типово вимкнено.
>
> **Відповідальність і ліцензія.** Ви користуєтеся програмою на власний ризик, гарантій немає. Вихідний код під [ліцензією MIT](../../../LICENSE): його можна використовувати, змінювати й передавати, поки поруч лишається текст ліцензії. Готова програма для ПК поширюється за GPLv3 через віконну бібліотеку всередині. Проєкт не пов'язаний із Valve Corporation. Steam і логотип Steam є торговельними марками Valve Corporation.
>
> **Допомога дуже вітається.** Оскільки я не вмію програмувати, кожна підказка цінна вдвічі: помилка, ідея чи незграбне речення, адже переклади теж пише ШІ. Усі способи зібрано в розділі [Спільнота](#спільнота).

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

## Завантажити

| Ваш пристрій | Цей файл зі [сторінки випусків](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Потім запустіть Steam, відкрийте програму й натисніть **Тест (2 хв)**. Якщо Steam показує запущену гру, усе працює, а **▶ Старт** зробить решту. Пароль від Steam програма ніколи не питає.

📖 [Встановлення](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Installation)

# Що вона вміє

<sub>Ігри, імена й числа на всіх зображеннях вигадані.</sub>

## ⏱ Ігровий час

Ви задаєте ціль, програма проходить список: фіксовані години, звичайний час проходження або доки гра не окупить свою ціну. Якщо ви самі запускаєте гру, програма звільняє місце.

<img src="../../../docs/screenshots/uk/playtime.webp" alt="Ігровий час" width="100%">

📖 [Ігровий час](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Playtime)

## 🏆 Досягнення

Подивіться, чого бракує в кожній грі, і відкрийте це, якщо хочете. Темп і порядок обираєте ви, за бажанням так само неквапно, як живі гравці, а не все за секунду.

<img src="../../../docs/screenshots/uk/achievements.webp" alt="Досягнення" width="100%">

📖 [Досягнення](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Achievements)

## 🎁 Безкоштовні ігри та картки

Знаходить безкоштовні пакети Steam і забирає їх у фоні, у межах ліміту Steam. Про безкоштовні ігри в Epic, GOG і Prime повідомляє, а картки за бажанням збирає заразом.

<img src="../../../docs/screenshots/uk/free-packages.webp" alt="Безкоштовні ігри та картки" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Free-Packages)

## 📚 Гора сорому

Усе, що ви купили й жодного разу не торкнулися, і скільки часу треба на проходження. Рахуються лише справжні години, накрутку віднято. Дурити самого себе було б смішно.

<img src="../../../docs/screenshots/uk/library.webp" alt="Гора сорому" width="100%">

## 🎲 Ігровий вечір

Позначте, хто сьогодні грає, і побачите, які ігри є в усіх, кому чого бракує і скільки це коштує. Не можете домовитися? Програма кине жереб.

<img src="../../../docs/screenshots/uk/friends.webp" alt="Ігровий вечір" width="100%">

## 📊 Статистика

Загальний ігровий час, ваше місце й день, коли ви дійдете до наступного рубежу. Звідси відкриваються й підсумки року, ігровий щоденник, відсутні DLC і ще понад дюжину інструментів.

<img src="../../../docs/screenshots/uk/statistics.webp" alt="Статистика" width="100%">

📖 [Додаткові інструменти](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Extra-Tools)

## 📱 Застосунок для Android

Усе видно й усім можна керувати з дивана, удома й у дорозі, з шифруванням і без акаунта. З віджетом, сповіщеннями та підсумками року; оновлюватися вміє сам.

<img src="../../../docs/screenshots/uk/android.webp" alt="Застосунок для Android" width="100%">

📖 [Пульт з телефона](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Phone-Remote)

## 🍏 iPhone, iPad і Mac

**iPhone та iPad:** окремий застосунок у скляному стилі Apple з усім, що показує версія для Android, плюс Siri та «Наживо». В App Store його немає. Ви встановлюєте його через [Sideloadly](https://sideloadly.io/) зі своїм безкоштовним Apple ID; тоді Apple дає йому працювати по 7 днів, а Sideloadly подовжує його з ПК. Віджети й справжні push-сповіщення з безкоштовним Apple ID здебільшого не працюють.

<img src="../../../docs/screenshots/uk/iphone.webp" alt="iPhone, iPad і Mac" width="100%">

**Mac:** та сама програма, що й у Windows, для Mac з Apple Silicon. Під час першого запуску один раз клацніть правою кнопкою й виберіть **Відкрити**, бо Apple не знає цього застосунку. На Mac Steam не повідомляє, у що ви граєте самі, тому функцій, яким це потрібно, там немає.

## 🧭 Розширення для браузера

Просто на сторінках Steam показує, як далеко гра, скільки вона коштує і чи запущена зараз. Запустити й зупинити можна звідти ж.

<img src="../../../docs/screenshots/uk/browser.webp" alt="Розширення для браузера" width="100%">

## 🤖 ШІ-асистенти

Запитайте Claude, ChatGPT чи іншого: «Як справи в моєї бібліотеки?» Читати вони можуть, лише коли ви це ввімкнете, а керувати лише після другого «так».

<img src="../../../docs/screenshots/uk/assistants.webp" alt="ШІ-асистенти" width="100%">

📖 [ШІ-асистенти (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-AI-Assistants) · [Командний рядок і режим сервера](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Command-Line-and-Server)

## 🎨 Вигляд

Десять тем або власні кольори, понад 1800 шрифтів, 41 мови й 3 діалекти. Разом із нижньонімецькою, просто тому, що можна.

<img src="../../../docs/screenshots/uk/designs.webp" alt="Вигляд" width="100%">

## 🔑 Чи потрібен мені ключ API?

Ні. Без ключа програма читає бібліотеку прямо зі Steam. З [безкоштовним ключем](https://steamcommunity.com/dev/apikey) вона знає й години з інших ваших пристроїв, якщо відомості про ігри відкриті.

📖 [З ключем API чи без?](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Getting-Started#з-ключем-api-чи-без) · [Дані й конфіденційність](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Data-and-Privacy)

# Як усе починалося

Перша версія складалася рівно з одного рядка тексту. Це було 13 грудня 2026 року.

**0.0.6 · Перше справжнє вікно** · 13 грудня 2026 р.

<img src="../../../docs/history/v0.0.6.webp" alt="Перше справжнє вікно" width="100%">

**0.6.5 · Застосунок для телефона** · 19 грудня 2026 р.

<img src="../../../docs/history/v0.6.5.webp" alt="Застосунок для телефона" width="100%">

**1.5.8 · Нове вікно** · 22 грудня 2026 р.

<img src="../../../docs/history/v1.5.8.webp" alt="Нове вікно" width="100%">

**3.6.8 · Сервер Discord теж розповідає** · 31 грудня 2026 р.

<img src="../../../docs/history/v3.6.8.webp" alt="Сервер Discord теж розповідає" width="100%">

**📜 [Уся історія з усіма великими оновленнями й зображеннями](HISTORY.md)** · [План розвитку](ROADMAP.md) · [Журнал змін](CHANGELOG.md)

# Спільнота

**[💬 Заходьте на сервер Discord](https://discord.gg/tMVYPW7TgJ)**: форуми для запитань, помилок і побажань, а ще кожне оновлення вашою мовою.

| 🐞 [Повідомити про помилку](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Запропонувати ідею](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Виправити переклад](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Почати обговорення](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ і усунення несправностей](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-FAQ) | 🆘 [Допомога та контакти](SUPPORT.md) |

Діє [кодекс поведінки](CODE_OF_CONDUCT.md). Якщо коротко: будьте добрі одне до одного.

# Для розробників

| 🛠️ [Як долучитися](CONTRIBUTING.md) | 📘 [Посібник розробника](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Політика безпеки](SECURITY.md) |
| ✍️ [Політика підпису коду](CODE_SIGNING.md) | ♿ [Доступність](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/uk-Home) |

# Ліцензія

[MIT](../../../LICENSE) — юридичну силу має лише англійський текст ліцензії.

Готова програма на Python містить також PySide6 (LGPLv3) і PySide6-Fluent-Widgets (GPLv3), тому поширюється на умовах GPLv3. Вихідний код у цьому репозиторії лишається під MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Це переклад. Основною є англійська версія.</sub>
