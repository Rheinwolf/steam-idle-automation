# Як долучитися

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · **Українська** · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Це переклад. Визначальною є англійська версія.

Дякуємо, що хочете допомогти! Ми раді кожному повідомленню про помилку, ідеї, перекладу та pull request.

## Повідомити про помилку чи запропонувати функцію
1. Спершу пошукайте серед [наявних issues](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Відкрийте новий issue через форму **Bug report** або **Feature request**.
3. Вкажіть програму (Python або застосунок для телефона), версію та вашу систему.
4. Якщо можете, додайте `steam_idle.log` з `Документи/Steam Idle Automation` – **спершу видаліть ключі API, cookie та паролі.**

Проблеми безпеки ніколи не публікуються у відкритому issue: див. [SECURITY.md](SECURITY.md).

## Внести зміну
1. Зробіть форк репозиторію та створіть гілку від `main`.
2. Запустіть тести:
   - Python: `python -m unittest discover -s tests` (нові тести як `unittest.TestCase`).
   - Застосунок для телефона: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Додайте запис до `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md`.
4. Відкрийте pull request і заповніть шаблон.

## Правила проєкту
- **Мова:** код, коментарі та документація англійською. Тексти й документація є також у 16 перекладах (`docs/i18n/<мова>/`); оновіть їх або напишіть у pull request, що вони ще потрібні.
- **Номери версій:** один спільний номер для всіх програм, без двоцифрових частин (після 3.2.9 іде 3.3.0). Дрібні виправлення збільшують лише останню частину.
- **Лише власний акаунт:** жодних функцій для чужих акаунтів, шахрайства в мультиплеєрі чи обходу античиту.
- **Досягнення типово залишаються вимкненими.**
- **Жодних секретів у репозиторії:** ніколи не комітьте ключі, cookie, паролі чи файли підпису.

## Кодекс поведінки
Беручи участь, ви приймаєте [Кодекс поведінки](CODE_OF_CONDUCT.md).
