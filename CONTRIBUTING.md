# Contributing

> 🌍 **Translations:** [Deutsch](docs/i18n/de/CONTRIBUTING.md) · [Français](docs/i18n/fr/CONTRIBUTING.md) · [Español](docs/i18n/es/CONTRIBUTING.md) · [Italiano](docs/i18n/it/CONTRIBUTING.md) · [Português (BR)](docs/i18n/pt-BR/CONTRIBUTING.md) · [Nederlands](docs/i18n/nl/CONTRIBUTING.md) · [Polski](docs/i18n/pl/CONTRIBUTING.md) · [Русский](docs/i18n/ru/CONTRIBUTING.md) · [Українська](docs/i18n/uk/CONTRIBUTING.md) · [Türkçe](docs/i18n/tr/CONTRIBUTING.md) · [日本語](docs/i18n/ja/CONTRIBUTING.md) · [简体中文](docs/i18n/zh-CN/CONTRIBUTING.md) · [繁體中文](docs/i18n/zh-TW/CONTRIBUTING.md) · [한국어](docs/i18n/ko/CONTRIBUTING.md) · [العربية](docs/i18n/ar/CONTRIBUTING.md) · [हिन्दी](docs/i18n/hi/CONTRIBUTING.md)

Thanks for wanting to help! Every bug report, idea, translation and pull request is welcome.

## Report a bug or ask for a feature
1. Search the [existing issues](https://github.com/Rheinwolf/steam-idle-automation/issues) first.
2. Open a new issue with the **Bug report** or **Feature request** form.
3. Tell us which program (Python/Tkinter, Flutter/Dart or phone app), the version and your system.
4. Attach `steam_idle.log` from `Documents/Steam Idle Automation` if you can – **remove API keys, cookies and passwords first.**

Security problems never go into a public issue: see [SECURITY.md](SECURITY.md).

## Make a change
1. Fork the repository and create a branch from `main`.
2. Keep the two desktop programs in step: a feature in `src/steam_idle/` usually needs the same feature in `flutter_preview/lib/`.
3. Run the tests:
   - Python: `python -m unittest discover -s tests` (write new tests as `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - Phone app: `cd mobile && flutter test`.
4. Add an entry to `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Open a pull request and fill in the template.

## Rules of the project
- **Language:** code, comments and docs in English. User-facing texts and docs also exist in 16 translations (`docs/i18n/<lang>/`); please update them or say in the pull request that they still need it.
- **Version numbers:** one shared number for all programs, no two-digit parts (3.2.9 is followed by 3.3.0). Small fixes raise only the last part.
- **Your own account only:** no features for other people's accounts, multiplayer cheating or getting around anti-cheat.
- **Achievements stay off by default.**
- **No secrets in the repository:** never commit keys, cookies, passwords or signing files.

## Code of Conduct
By taking part you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
