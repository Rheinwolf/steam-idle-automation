# Accessibility

> 🌍 **Translations:** [Deutsch](docs/i18n/de/ACCESSIBILITY.md) · [Français](docs/i18n/fr/ACCESSIBILITY.md) · [Español](docs/i18n/es/ACCESSIBILITY.md) · [Italiano](docs/i18n/it/ACCESSIBILITY.md) · [Português (BR)](docs/i18n/pt-BR/ACCESSIBILITY.md) · [Nederlands](docs/i18n/nl/ACCESSIBILITY.md) · [Polski](docs/i18n/pl/ACCESSIBILITY.md) · [Русский](docs/i18n/ru/ACCESSIBILITY.md) · [Українська](docs/i18n/uk/ACCESSIBILITY.md) · [Türkçe](docs/i18n/tr/ACCESSIBILITY.md) · [日本語](docs/i18n/ja/ACCESSIBILITY.md) · [简体中文](docs/i18n/zh-CN/ACCESSIBILITY.md) · [繁體中文](docs/i18n/zh-TW/ACCESSIBILITY.md) · [한국어](docs/i18n/ko/ACCESSIBILITY.md) · [العربية](docs/i18n/ar/ACCESSIBILITY.md) · [हिन्दी](docs/i18n/hi/ACCESSIBILITY.md)

We want everyone to be able to use Steam Idle Automation.

## What we do
- **Colours:** dark designs with strong text contrast; the Flutter program offers three themes (Steam Neon, Arcade Trophy, Minimal Studio).
- **Keyboard:** the main functions can be reached with the keyboard (Tab, Enter, Space, arrow keys in tables).
- **Clear texts:** short, plain language and explanations on hover.
- **Languages:** English and German in the programs; documentation in 17 languages.
- **Scaling:** the programs follow the display scaling of Windows, macOS and Linux.
- **Phone app:** follows the system text size of Android and iPhone.

## Supported environments
- Windows 10/11, macOS 14+ (Apple Silicon), Linux (x86_64, arm64).
- Android 7+ and iPhone (iOS 15+) for the phone app.

## Known limitations
- The Python program has several light and dark designs and an adjustable text size. How well it works with screen readers (NVDA, JAWS, Narrator, VoiceOver) has not been tested systematically yet.
- Large tables can be hard to use with a screen reader; the Flutter program works better here.
- Some status colours (green/red) also need the text next to them to be clear for colour-blind people.

## Report a barrier
Open an issue with the **Bug report** form and add the word `accessibility`. Tell us which program, which assistive technology and what went wrong. We treat barriers like bugs.
