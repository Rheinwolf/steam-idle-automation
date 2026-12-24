# Как помочь проекту

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · **Русский** · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Это перевод. Определяющей является английская версия.

Спасибо, что хотите помочь! Мы рады каждому сообщению об ошибке, идее, переводу и pull request.

## Сообщить об ошибке или предложить функцию
1. Сначала поищите среди [существующих issues](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Откройте новый issue через форму **Bug report** или **Feature request**.
3. Укажите программу (Python/Tkinter, Flutter/Dart или приложение для телефона), версию и вашу систему.
4. Если можете, приложите `steam_idle.log` из `Документы/Steam Idle Automation` – **сначала удалите ключи API, cookie и пароли.**

Проблемы безопасности никогда не публикуются в открытом issue: см. [SECURITY.md](SECURITY.md).

## Внести изменение
1. Сделайте форк репозитория и создайте ветку от `main`.
2. Держите обе настольные программы одинаковыми: функция в `src/steam_idle/` обычно нужна и в `flutter_preview/lib/`.
3. Запустите тесты:
   - Python: `python -m unittest discover -s tests` (новые тесты как `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - Приложение для телефона: `cd mobile && flutter test`.
4. Добавьте запись в `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Откройте pull request и заполните шаблон.

## Правила проекта
- **Язык:** код, комментарии и документация на английском. Тексты и документация есть также в 16 переводах (`docs/i18n/<язык>/`); обновите их или напишите в pull request, что они ещё нужны.
- **Номера версий:** один общий номер для всех программ, без двузначных частей (после 3.2.9 идёт 3.3.0). Мелкие исправления увеличивают только последнюю часть.
- **Только свой аккаунт:** никаких функций для чужих аккаунтов, жульничества в мультиплеере или обхода античита.
- **Достижения по умолчанию остаются выключенными.**
- **Никаких секретов в репозитории:** никогда не коммитьте ключи, cookie, пароли или файлы подписи.

## Кодекс поведения
Участвуя, вы принимаете [Кодекс поведения](CODE_OF_CONDUCT.md).
