# Як долучитися

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · **Українська** · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Це переклад. Визначальною є англійська версія.

Дякуємо, що хочете допомогти! Ми раді кожному повідомленню про помилку, ідеї та перекладу.

## Повідомити про помилку чи запропонувати функцію
1. Заповніть форму: [Повідомити про помилку](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) або [Запропонувати ідею](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Немає акаунта GitHub? Напишіть на [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Вкажіть програму (Python або застосунок для телефона), версію та вашу систему.
3. Якщо можете, додайте `steam_idle.log` з `Документи/Steam Idle Automation` – **спершу видаліть ключі API, cookie та паролі.**

Проблеми безпеки ніколи не надсилають звичайним повідомленням чи у відкритому дописі: див. [SECURITY.md](SECURITY.md).

## Внести зміну
У цьому репозиторії pull request може відкривати лише супровідник, бо кожен номер pull request — це номер версії. Але ви можете змінити код у власній копії та показати його:
1. Зробіть форк репозиторію та створіть гілку від `main`.
2. Запустіть тести:
   - Python: `python -m unittest discover -s tests` (нові тести як `unittest.TestCase`).
   - Застосунок для телефона: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Опублікуйте посилання на свою гілку: [Почати обговорення](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Правила проєкту
- **Мова:** код, коментарі та документація англійською. Тексти й документація є також у 40 перекладах (`docs/i18n/<мова>/`); оновіть їх або напишіть у своєму дописі, що вони ще потрібні.
- **Номери версій:** кожна зміна в `main` — одна версія, а її номер — порядковий: 306-та це 3.0.6, 1648-ма це 16.4.8. Pull request має той самий номер, тож супровідник відкриває його, лише коли він наступний.
- **Лише власний акаунт:** жодних функцій для чужих акаунтів, шахрайства в мультиплеєрі чи обходу античиту.
- **Досягнення типово залишаються вимкненими.**
- **Жодних секретів у репозиторії:** ніколи не комітьте ключі, cookie, паролі чи файли підпису.

## Кодекс поведінки
Беручи участь, ви приймаєте [Кодекс поведінки](CODE_OF_CONDUCT.md).
