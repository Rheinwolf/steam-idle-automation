# Как да допринесете

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · **Български** · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Това е превод. Меродавна е английската версия.

Благодарим, че искате да помогнете! Всяко съобщение за грешка, идея и превод е добре дошло.

## Съобщаване за грешка или молба за функция
1. Попълнете формуляра: [Съобщаване за грешка](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) или [Предлагане на идея](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Нямате акаунт в GitHub? Пишете на [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Кажете ни коя програма (Python или приложение за телефон), версията и системата си.
3. Прикачете `steam_idle.log` от `Documents/Steam Idle Automation`, ако можете – **първо премахнете ключовете за API, бисквитките и паролите.**

Проблемите със сигурността никога не отиват в обикновено съобщение или публична публикация: вижте [SECURITY.md](SECURITY.md).

## Правене на промяна
Заявките за промяна в това хранилище са отворени само за поддържащия, защото всеки номер на заявка е номер на версия. Все пак можете да промените кода в собствено копие и да го покажете:
1. Направете разклонение (fork) на хранилището и създайте клон от `main`.
2. Изпълнете тестовете:
   - Python: `python -m unittest discover -s tests` (новите тестове пишете като `unittest.TestCase`).
   - Приложение за телефон: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Публикувайте връзката към клона си: [Започване на дискусия](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Правила на проекта
- **Език:** кодът, коментарите и документите са на английски. Текстовете за потребителите и документите съществуват и в 40 превода (`docs/i18n/<lang>/`); моля, обновете и тях или кажете в публикацията си, че още имат нужда от това.
- **Номера на версиите:** всяка промяна в `main` е една версия, а номерът ѝ е поредният брой: 306-ата е 3.0.6, 1648-ата е 16.4.8. Заявката за промяна има същия номер, затова поддържащият я отваря едва когато е следваща по ред.
- **Само собственият Ви акаунт:** без функции за чужди акаунти, за измами в мултиплейър или за заобикаляне на защитата срещу измами.
- **Постиженията остават изключени по подразбиране.**
- **Без тайни в хранилището:** никога не качвайте ключове, бисквитки, пароли или файлове за подписване.

## Кодекс за поведение
С участието си приемате [Кодекса за поведение](CODE_OF_CONDUCT.md).
