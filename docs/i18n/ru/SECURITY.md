# Политика безопасности

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · **Русский** · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Это перевод. Определяющей является английская версия.

## Поддерживаемые версии
Исправления безопасности получает только **последний релиз**. Обновитесь перед сообщением – программа для ПК и приложение для телефона сами проверяют обновления.

| Версия | Поддержка |
|---|---|
| Последний релиз 3.x | ✅ |
| Более старые релизы | ❌ |

## Сообщить об уязвимости
**Пожалуйста, не открывайте публичный issue для проблем безопасности.**

1. Откройте [вкладку Security](https://github.com/Rheinwolf/steam-idle-automation/security) и нажмите **Report a vulnerability** (закрытое сообщение, его видит только сопровождающий).
2. Опишите, что затронуто (программа, версия, система), как это воспроизвести и что может сделать злоумышленник.
3. Никогда не прикладывайте настоящий ключ API, cookie Steam или пароли.

## Что дальше
- Первый ответ вы получите в течение **7 дней**.
- Подтверждённые проблемы исправляются как можно скорее в новом релизе, серьёзные – в первую очередь.
- По желанию вас упомянут в журнале изменений.
- Дайте нам разумное время на исправление, прежде чем говорить о проблеме публично.

## Особо чувствительные области
- **Cookie входа в Steam** для Free Packages (хранятся в диспетчере учётных данных Windows).
- **Ключ Steam Web API** в `config.json`.
- **Пульт на телефоне:** локальный веб-сервер, код сопряжения, TLS-сертификат и пиннинг.
- **Процессы worker**, загружающие `steam_api64.dll` / `steamclient64.dll`.
- **Проверка обновлений и установщики.**

## Вне рамок
- Проблемы, для которых кто-то уже должен контролировать ваш ПК или учётную запись Windows.
- Собственные правила и ограничения Steam (например, лимит бесплатных лицензий).
- Ошибки в Steam, Windows или другом ПО, которое мы не поставляем.
