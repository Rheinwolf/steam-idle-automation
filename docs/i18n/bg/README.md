<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 игри наведнъж. Нула усилия." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · **Български** · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Игрово време, без да играете

Тази програма събира игрово време за игрите Ви в Steam, **до 32 наведнъж и без да пуска нито една от тях**. Щракате върху „Пускане“, отивате за кафе и библиотеката Ви се отработва сама.

Отгоре идват постижения, безплатни игри, карти за размяна, статистика и приложение за телефона Ви. Всичко това живее в истински прозорец: без терминал, без конфигурационни файлове, без диплома по информатика.

**[⬇️ Изтегляне](#изтегляне)** · **[🚀 Първи стъпки](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Getting-Started)** · **[📖 Уики](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Моля, прочетете това веднъж, преди да започнете**
>
> **Кой е направил това.** ИИ (Claude) пише целия код, нито един ред не е мой. Идеите, функциите, дизайнът и тестването са от мен. Аз не мога да програмирам и въпреки това ми е страшно приятно. Казвам го открито, за да решите сами дали се доверявате на програмата. Целият изходен код е тук и всеки може да го провери.
>
> **Защо съществува.** Много подобни инструменти са предимно текст, терминал и конфигурационни файлове. Исках интерфейс, който всеки разбира веднага, с дистанционно на телефона и всичко, което върви с него.
>
> **Какво мисли Steam за това.** Нищо добро. Раздел 4 от [Абонаментното споразумение на Steam](https://store.steampowered.com/subscriber_agreement/) забранява автоматизирани програми и посочва фалшивото игрово време като пример. Затова Valve може да ограничи или да закрие акаунт, дори без предупреждение. Отделни игри също могат да имат свои правила. Затова използвайте програмата само със **собствения си** акаунт и **никога с игри със защита срещу измами**: там тя може да доведе до забрана. Отключването на постижения е изключено по подразбиране.
>
> **Отговорност и лиценз.** Използвате програмата на свой риск, няма гаранция. Изходният код е под [лиценза MIT](../../../LICENSE): можете да го ползвате, променяте и споделяте, стига текстът на лиценза да остава с него. Готовата програма за компютър е под GPLv3 заради библиотеката за прозорци вътре. Този проект не е свързан с Valve Corporation. Steam и логото на Steam са търговски марки на Valve Corporation.
>
> **Помощта е много добре дошла.** Тъй като не мога да програмирам, всяка подсказка се брои двойно: грешка, идея или тромаво изречение, защото ИИ пише и преводите. Всички пътища са в [Общност](#общност).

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

## Изтегляне

| Вашето устройство | Този файл от [страницата с изданията](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

После пуснете Steam, отворете програмата и щракнете върху **Тест (2 мин)**. Ако Steam показва работеща игра, всичко е наред и **▶ Пускане** върши останалото. Програмата никога не пита за паролата Ви за Steam.

📖 [Инсталиране](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Installation)

# Какво може

<sub>Игрите, имената и числата на всички картинки са измислени.</sub>

## ⏱ Игрово време

Вие задавате целта, програмата отработва списъка: определени часове, обичайното време за завършване на игра или докато си заслужи цената. Ако сами пуснете игра, тя прави място.

<img src="../../screenshots/bg/playtime.webp" alt="Игрово време" width="100%">

📖 [Игрово време](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Playtime)

## 🏆 Постижения

Вижте какво още липсва на всяка игра и го отключете, ако искате. Вие решавате за темпото и реда, ако желаете, толкова спокойно, колкото при истински играчи, вместо всичко в рамките на една секунда.

<img src="../../screenshots/bg/achievements.webp" alt="Постижения" width="100%">

📖 [Постижения](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Achievements)

## 🎁 Безплатни игри и карти за размяна

Намира безплатни пакети в Steam и ги заявява на заден план, в рамките на границата на Steam. Казва Ви за безплатни игри в Epic, GOG и Prime и по желание междувременно събира карти за размяна.

<img src="../../screenshots/bg/free-packages.webp" alt="Безплатни игри и карти за размяна" width="100%">

📖 [Безплатни пакети](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Free-Packages)

## 📚 Купчина на срама

Всичко, което сте купили и никога не сте докоснали, с времето, което би Ви трябвало да го завършите. Броят се само истинските часове, трупането се изважда. Да мамите сами себе си и без това би било глупаво.

<img src="../../screenshots/bg/library.webp" alt="Купчина на срама" width="100%">

## 🎲 Вечер на игрите

Отметнете кой играе тази вечер и виждате кои игри имате всички, на кого какво липсва и колко струва. Ако не можете да се разберете, програмата тегли жребий.

<img src="../../screenshots/bg/friends.webp" alt="Вечер на игрите" width="100%">

## 📊 Статистика

Общото Ви игрово време, мястото Ви и денят, в който стигате следващата кръгла цел. Оттук отваряте и равносметката за годината, игровия дневник, липсващите DLC и още над дузина инструменти.

<img src="../../screenshots/bg/statistics.webp" alt="Статистика" width="100%">

📖 [Допълнителни инструменти](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Extra-Tools)

## 📱 Приложение за Android

Вижте и управлявайте всичко от дивана, вкъщи и навън, шифровано и без акаунт. С уиджет, известия и равносметката за годината; може да се обновява само.

<img src="../../screenshots/bg/android.webp" alt="Приложение за Android" width="100%">

📖 [Дистанционно за телефона](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Phone-Remote)

## 🍏 iPhone, iPad и Mac

**iPhone и iPad:** собствено приложение в стъкления облик на Apple с всичко, което показва приложението за Android, плюс Siri и Live Activities. Няма го в App Store. Инсталирате го със [Sideloadly](https://sideloadly.io/) и безплатния си Apple ID; тогава Apple го пуска да работи по 7 дни, а Sideloadly го подновява от компютъра. Уиджетите и истинските push известия най-често остават изключени с безплатен Apple ID.

<img src="../../screenshots/bg/iphone.webp" alt="iPhone, iPad и Mac" width="100%">

**Mac:** същата програма като на Windows, за Mac с Apple Silicon. При първото пускане щракнете веднъж върху нея с десния бутон и изберете **Open**, защото Apple не познава приложението. На Mac Steam не издава коя игра играете сами, затова функциите, които чакат това, липсват там.

## 🧭 Разширение за браузър

Показва направо в страниците на Steam докъде е стигнала една игра, колко струва и дали работи. Можете и да пускате и спирате оттам.

<img src="../../screenshots/bg/browser.webp" alt="Разширение за браузър" width="100%">

## 🤖 ИИ асистенти

Попитайте Claude, ChatGPT или други: „Докъде е библиотеката ми?“ Могат да четат едва когато го включите, а да управляват – едва след второ „да“.

<img src="../../screenshots/bg/assistants.webp" alt="ИИ асистенти" width="100%">

📖 [ИИ асистенти (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-AI-Assistants) · [Команден ред и сървърен режим](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Command-Line-and-Server)

## 🎨 Външен вид

Десет дизайна или собствени цветове, над 1800 шрифта, 41 езика и 3 диалекта. Включително долнонемски, защото можехме.

<img src="../../screenshots/bg/designs.webp" alt="Външен вид" width="100%">

## 🔑 Трябва ли ми ключ за API?

Не. Без ключ програмата чете библиотеката Ви направо от Steam. С [безплатния ключ](https://steamcommunity.com/dev/apikey) тя знае и часовете от другите Ви устройства, ако подробностите за игрите Ви са публични.

📖 [Със или без ключ за API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Getting-Started#със-или-без-ключ-за-api) · [Данни и поверителност](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Data-and-Privacy)

# Как започна всичко

Първата версия беше точно един ред текст. Това беше на 13 декември 2026 г.

**0.0.6 · Първият истински прозорец** · 13 декември 2026 г.

<img src="../../history/v0.0.6.webp" alt="Първият истински прозорец" width="100%">

**0.6.5 · Приложението за телефон** · 19 декември 2026 г.

<img src="../../history/v0.6.5.webp" alt="Приложението за телефон" width="100%">

**1.5.8 · Новият прозорец** · 22 декември 2026 г.

<img src="../../history/v1.5.8.webp" alt="Новият прозорец" width="100%">

**3.6.8 · Discord сървърът се включва** · 31 декември 2026 г.

<img src="../../history/v3.6.8.webp" alt="Discord сървърът се включва" width="100%">

**📜 [Цялата история с всички големи обновления и картинки](HISTORY.md)** · [Пътна карта](ROADMAP.md) · [Списък с промените](CHANGELOG.md)

# Общност

**[💬 Влезте в Discord сървъра](https://discord.gg/tMVYPW7TgJ)**: форуми за въпроси, грешки и желания, плюс всяко обновление на Вашия език.

| 🐞 [Съобщаване за грешка](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Предлагане на идея](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Поправяне на превод](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Започване на дискусия](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Чести въпроси и отстраняване на проблеми](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-FAQ) | 🆘 [Помощ и контакт](SUPPORT.md) |

Важи [кодексът за поведение](CODE_OF_CONDUCT.md). Накратко: бъдете мили.

# За разработчици

| 🛠️ [Как да допринесете](CONTRIBUTING.md) | 📘 [Ръководство за разработчици](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Developer-Guide) | 🔌 [API на дистанционното](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API за браузъра](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Политика за сигурност](SECURITY.md) |
| ✍️ [Политика за подписване на кода](CODE_SIGNING.md) | ♿ [Достъпност](ACCESSIBILITY.md) | 📖 [Уики](https://github.com/Rheinwolf/steam-idle-automation/wiki/bg-Home) |

# Лиценз

[MIT](../../../LICENSE) – преводите на тази страница са за удобство; меродавна е английската версия.

Пакетираната програма на Python съдържа и PySide6 (LGPLv3) и PySide6-Fluent-Widgets (GPLv3) и затова се разпространява при условията на GPLv3. Изходният код в това хранилище остава MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
