# Політика підпису коду

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · **Українська** · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Це переклад. Чинною є англійська версія.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Стан:** заявка до SignPath Foundation розглядається. До схвалення файли для Windows ще не підписані.

## Що підписується

Лише файли для Windows, які GitHub Actions збирає з власного вихідного коду цього репозиторію: Portable `.exe` та інсталятори Python, а також комбінований інсталятор. Нічого, зібраного на особистому комп'ютері, не підписується, і проєкт ніколи не підписує чужі файли.

## Ролі в команді

- **Автори й рецензенти:** [Rheinwolf](https://github.com/Rheinwolf) (власник). Зміни інших людей перевіряються перед злиттям.
- **Затверджувачі:** [Rheinwolf](https://github.com/Rheinwolf). Кожен запит на підпис затверджується вручну.
- Усі, хто має доступ, використовують багатофакторну автентифікацію в GitHub і SignPath.

## Конфіденційність

Ця програма не передає жодної інформації іншим мережевим системам, якщо про це прямо не попросить користувач або той, хто її встановлює чи використовує. Вона звертається до Steam (крамниця, спільнота, Web API), бо це її завдання, і лише якщо ви їх увімкнете — до IsThereAnyDeal (ціни) та GitHub (перевірка оновлень). Без телеметрії.

## Повідомити про проблему

Підписаний файл робить те, чого не повинен? Дотримуйтесь [політики безпеки](SECURITY.md).
