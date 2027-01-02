# Как помочь проекту

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · **Русский** · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Это перевод. Определяющей является английская версия.

Спасибо, что хотите помочь! Мы рады каждому сообщению об ошибке, идее и переводу.

## Сообщить об ошибке или предложить функцию
1. Заполните форму: [Сообщить об ошибке](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) или [Предложить идею](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Нет аккаунта GitHub? Напишите на [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Укажите программу (Python или приложение для телефона), версию и вашу систему.
3. Если можете, приложите `steam_idle.log` из `Документы/Steam Idle Automation` – **сначала удалите ключи API, cookie и пароли.**

Проблемы безопасности никогда не отправляют обычным сообщением или в открытой публикации: см. [SECURITY.md](SECURITY.md).

## Внести изменение
В этом репозитории pull request может открывать только сопровождающий, потому что каждый номер pull request — это номер версии. Но вы можете изменить код в собственной копии и показать его:
1. Сделайте форк репозитория и создайте ветку от `main`.
2. Запустите тесты:
   - Python: `python -m unittest discover -s tests` (новые тесты как `unittest.TestCase`).
   - Приложение для телефона: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Опубликуйте ссылку на свою ветку: [Начать обсуждение](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Правила проекта
- **Язык:** код, комментарии и документация на английском. Тексты и документация есть также в 40 переводах (`docs/i18n/<язык>/`); обновите их или напишите в своей публикации, что они ещё нужны.
- **Номера версий:** каждое изменение в `main` — одна версия, а её номер — порядковый: 306-я это 3.0.6, 1648-я это 16.4.8. У pull request тот же номер, поэтому сопровождающий открывает его, только когда он следующий.
- **Только свой аккаунт:** никаких функций для чужих аккаунтов, жульничества в мультиплеере или обхода античита.
- **Достижения по умолчанию остаются выключенными.**
- **Никаких секретов в репозитории:** никогда не коммитьте ключи, cookie, пароли или файлы подписи.

## Кодекс поведения
Участвуя, вы принимаете [Кодекс поведения](CODE_OF_CONDUCT.md).
