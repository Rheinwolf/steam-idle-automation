# Політика безпеки

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · **Українська** · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Це переклад. Визначальною є англійська версія.

## Підтримувані версії
Виправлення безпеки отримує лише **останній реліз**. Оновіться перед повідомленням – програма для ПК та застосунок для телефона самі перевіряють оновлення.

| Версія | Підтримка |
|---|---|
| Останній реліз 3.x | ✅ |
| Старіші релізи | ❌ |

## Повідомити про вразливість
**Будь ласка, не відкривайте публічний issue для проблем безпеки.**

1. Відкрийте [вкладку Security](https://github.com/Rheinwolf/steam-idle-automation/security) і натисніть **Report a vulnerability** (закрите повідомлення, його бачить лише супровідник).
2. Опишіть, що зачеплено (програма, версія, система), як це відтворити і що може зробити зловмисник.
3. Ніколи не додавайте справжній ключ API, cookie Steam або паролі.

## Що далі
- Першу відповідь ви отримаєте протягом **7 днів**.
- Підтверджені проблеми виправляються якнайшвидше в новому релізі, серйозні – першими.
- За бажанням вас згадають у журналі змін.
- Дайте нам розумний час на виправлення, перш ніж говорити про проблему публічно.

## Особливо чутливі області
- **Cookie входу в Steam** для Free Packages (зберігаються в диспетчері облікових даних Windows).
- **Ключ Steam Web API** у `config.json`.
- **Пульт на телефоні:** локальний вебсервер, код спарювання, TLS-сертифікат і пінінг.
- **Процеси worker**, що завантажують `steam_api64.dll` / `steamclient64.dll`.
- **Перевірка оновлень та інсталятори.**

## Поза межами
- Проблеми, для яких хтось уже має контролювати ваш ПК або обліковий запис Windows.
- Власні правила й обмеження Steam (наприклад, ліміт безкоштовних ліцензій).
- Помилки в Steam, Windows або іншому ПЗ, яке ми не постачаємо.
