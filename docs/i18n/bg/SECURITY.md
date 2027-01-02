# Политика за сигурност

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · **Български** · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Това е превод. Меродавна е английската версия.

## Поддържани версии
Само **най-новото издание** получава поправки за сигурност. Моля, обновете, преди да съобщите за проблем – програмата за компютър и приложението за телефон сами проверяват за обновления.

| Версия | Поддържа се |
|---|---|
| Най-новото издание 3.x | ✅ |
| По-стари издания | ❌ |

## Съобщаване за уязвимост
**Моля, не отваряйте публичен запис за проблеми със сигурността.**

1. Отидете в [раздела „Security“](https://github.com/Rheinwolf/steam-idle-automation/security) и щракнете върху **Report a vulnerability** (лично съобщение, вижда го само поддържащият).
2. Опишете какво е засегнато (програма, версия, система), как се възпроизвежда и какво би могъл да направи нападател.
3. Никога не включвайте истинския си ключ за API, бисквитки от Steam или пароли.

## Какво следва
- Получавате първи отговор до **7 дни**.
- Потвърдените проблеми се поправят в ново издание възможно най-скоро; първо сериозните.
- Ако желаете, името Ви се споменава в списъка с промените.
- Моля, дайте ни разумно време да поправим проблема, преди да говорите за него публично.

## Особено чувствителни места
- **Бисквитки от вписването в Steam** за безплатните пакети (пазят се в Диспечера на идентификационни данни на Windows).
- **Ключ за Steam Web API** в `config.json`.
- **Дистанционно за телефона:** локален уеб сървър, код за сдвояване, сертификат за TLS и закрепването му.
- **Работни процеси**, които зареждат `steam_api64.dll` / `steamclient64.dll`.
- **Проверка за обновления и програми за инсталиране.**

## Извън обхвата
- Проблеми, за които някой вече трябва да управлява компютъра или акаунта Ви в Windows.
- Собствените правила или граници на Steam (например границата за безплатни лицензи).
- Грешки в Steam, Windows или друг софтуер, който не предоставяме.
