# Доступність

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · **Українська** · [Türkçe](../tr/ACCESSIBILITY.md) · [日本語](../ja/ACCESSIBILITY.md) · [简体中文](../zh-CN/ACCESSIBILITY.md) · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ Це переклад. Визначальною є англійська версія.

Ми хочемо, щоб Steam Idle Automation могли користуватися всі.

## Що ми робимо
- **Кольори:** темне оформлення з високим контрастом тексту; програма на Flutter пропонує три теми (Steam Neon, Arcade Trophy, Minimal Studio).
- **Клавіатура:** основні функції доступні з клавіатури (Tab, Enter, пробіл, стрілки в таблицях).
- **Зрозумілі тексти:** коротка проста мова та пояснення при наведенні миші.
- **Мови:** англійська та німецька в програмах; документація 17 мовами.
- **Масштабування:** програми дотримуються масштабу екрана Windows, macOS і Linux.
- **Застосунок для телефона:** дотримується системного розміру тексту Android та iPhone.

## Підтримувані середовища
- Windows 10/11, macOS 12+ (Apple Silicon), Linux (x86_64, arm64).
- Android 7+ та iPhone (iOS 15+) для застосунку.

## Відомі обмеження
- Програма на Python/Tkinter має лише одну темну тему і лише базову підтримку програм зчитування з екрана (NVDA, JAWS, Екранний диктор, VoiceOver), бо Tkinter дає мало відомостей про доступність.
- Великі таблиці незручні з програмою зчитування екрана; програма на Flutter працює краще.
- Деяким кольорам стану (зелений/червоний) потрібен текст поруч, щоб вони були зрозумілі людям з дальтонізмом.

## Повідомити про бар'єр
Відкрийте issue через форму **Bug report** і додайте слово `accessibility`. Вкажіть програму, допоміжну технологію і що пішло не так. Бар'єри ми вважаємо помилками.
