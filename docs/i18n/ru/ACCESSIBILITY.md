# Доступность

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · **Русский** · [Українська](../uk/ACCESSIBILITY.md) · [Türkçe](../tr/ACCESSIBILITY.md) · [日本語](../ja/ACCESSIBILITY.md) · [简体中文](../zh-CN/ACCESSIBILITY.md) · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ Это перевод. Определяющей является английская версия.

Мы хотим, чтобы Steam Idle Automation могли пользоваться все.

## Что мы делаем
- **Цвета:** тёмное оформление с высоким контрастом текста; программа на Flutter предлагает три темы (Steam Neon, Arcade Trophy, Minimal Studio).
- **Клавиатура:** основные функции доступны с клавиатуры (Tab, Enter, пробел, стрелки в таблицах).
- **Понятные тексты:** короткий простой язык и пояснения при наведении мыши.
- **Языки:** английский и немецкий в программах; документация на 17 языках.
- **Масштабирование:** программы следуют масштабу экрана Windows, macOS и Linux.
- **Приложение для телефона:** следует системному размеру текста Android и iPhone.

## Поддерживаемые среды
- Windows 10/11, macOS 12+ (Apple Silicon), Linux (x86_64, arm64).
- Android 7+ и iPhone (iOS 15+) для приложения.

## Известные ограничения
- В программе на Python/Tkinter только одна тёмная тема и лишь базовая поддержка программ чтения с экрана (NVDA, JAWS, Экранный диктор, VoiceOver), потому что Tkinter даёт мало сведений о доступности.
- Большие таблицы неудобны с программой чтения экрана; программа на Flutter справляется лучше.
- Некоторым цветам статуса (зелёный/красный) нужен текст рядом, чтобы они были понятны людям с дальтонизмом.

## Сообщить о барьере
Откройте issue через форму **Bug report** и добавьте слово `accessibility`. Укажите программу, вспомогательную технологию и что пошло не так. Барьеры мы считаем ошибками.
