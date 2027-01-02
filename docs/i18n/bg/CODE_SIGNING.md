# Политика за подписване на кода

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · **Български** · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Това е превод. Меродавна е английската версия.

**Безплатно подписване на кода, предоставено от [SignPath.io](https://about.signpath.io/), сертификат от [SignPath Foundation](https://signpath.org/).**

**Състояние:** заявлението до SignPath Foundation се разглежда. Докато не бъде одобрено, файловете за Windows още не са подписани.

## Какво се подписва

Само файлове за Windows, които GitHub Actions изгражда от собствения изходен код на това хранилище: преносимите `.exe` файлове и програмите за инсталиране с Python и общото инсталиране. Нищо, изградено на личен компютър, не се подписва, а файлове, направени от други, този проект никога не подписва.

## Роли в екипа

- **Автори и рецензенти:** [Rheinwolf](https://github.com/Rheinwolf) (собственик). Промените от всеки друг се преглеждат, преди да бъдат приети.
- **Одобряващи:** [Rheinwolf](https://github.com/Rheinwolf). Всяка заявка за подписване се одобрява ръчно.
- Всеки с достъп ползва многофакторно удостоверяване в GitHub и SignPath.

## Поверителност

Тази програма няма да прехвърля никаква информация към други системи в мрежата, освен ако това не е изрично поискано от потребителя или от лицето, което я инсталира или обслужва. Тя говори със Steam (магазин, общност, Web API), защото това ѝ е работата, и само ако ги включите, с IsThereAnyDeal (цени) и GitHub (проверка за обновления). Без телеметрия.

## Съобщаване за проблем

Намерихте подписан файл, който прави нещо, което не бива? Моля, следвайте [политиката за сигурност](SECURITY.md).
