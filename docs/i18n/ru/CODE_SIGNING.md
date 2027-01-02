# Политика подписи кода

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · **Русский** · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Это перевод. Действует английская версия.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Статус:** заявка в SignPath Foundation рассматривается. До одобрения файлы для Windows ещё не подписаны.

## Что подписывается

Только файлы для Windows, которые GitHub Actions собирает из собственного исходного кода этого репозитория: Portable `.exe` и установщики Python, а также комбинированный установщик. Ничего, собранного на личном компьютере, не подписывается, и проект никогда не подписывает чужие файлы.

## Роли в команде

- **Авторы и рецензенты:** [Rheinwolf](https://github.com/Rheinwolf) (владелец). Изменения других людей проверяются перед слиянием.
- **Утверждающие:** [Rheinwolf](https://github.com/Rheinwolf). Каждый запрос на подпись утверждается вручную.
- Все, у кого есть доступ, используют многофакторную аутентификацию в GitHub и SignPath.

## Конфиденциальность

Эта программа не передаёт информацию другим сетевым системам, если об этом явно не попросит пользователь или тот, кто её устанавливает или использует. Она обращается к Steam (магазин, сообщество, Web API), потому что это её задача, и только если вы их включите — к IsThereAnyDeal (цены) и GitHub (проверка обновлений). Без телеметрии.

## Сообщить о проблеме

Подписанный файл делает то, чего не должен? Следуйте [политике безопасности](SECURITY.md).
