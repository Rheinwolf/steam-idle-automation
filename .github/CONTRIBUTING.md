# Contributing

> 🌍 **Translations:** [Deutsch](../docs/i18n/de/CONTRIBUTING.md) · [Français](../docs/i18n/fr/CONTRIBUTING.md) · [Español](../docs/i18n/es/CONTRIBUTING.md) · [Italiano](../docs/i18n/it/CONTRIBUTING.md) · [Português (BR)](../docs/i18n/pt-BR/CONTRIBUTING.md) · [Nederlands](../docs/i18n/nl/CONTRIBUTING.md) · [Polski](../docs/i18n/pl/CONTRIBUTING.md) · [Русский](../docs/i18n/ru/CONTRIBUTING.md) · [Українська](../docs/i18n/uk/CONTRIBUTING.md) · [Türkçe](../docs/i18n/tr/CONTRIBUTING.md) · [日本語](../docs/i18n/ja/CONTRIBUTING.md) · [简体中文](../docs/i18n/zh-CN/CONTRIBUTING.md) · [繁體中文](../docs/i18n/zh-TW/CONTRIBUTING.md) · [한국어](../docs/i18n/ko/CONTRIBUTING.md) · [العربية](../docs/i18n/ar/CONTRIBUTING.md) · [हिन्दी](../docs/i18n/hi/CONTRIBUTING.md) · [Bahasa Indonesia](../docs/i18n/id/CONTRIBUTING.md) · [Tiếng Việt](../docs/i18n/vi/CONTRIBUTING.md) · [ไทย](../docs/i18n/th/CONTRIBUTING.md) · [বাংলা](../docs/i18n/bn/CONTRIBUTING.md) · [اردو](../docs/i18n/ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../docs/i18n/es-419/CONTRIBUTING.md) · [Português (Portugal)](../docs/i18n/pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../docs/i18n/ms/CONTRIBUTING.md) · [Čeština](../docs/i18n/cs/CONTRIBUTING.md) · [Magyar](../docs/i18n/hu/CONTRIBUTING.md) · [Română](../docs/i18n/ro/CONTRIBUTING.md) · [Svenska](../docs/i18n/sv/CONTRIBUTING.md) · [Ελληνικά](../docs/i18n/el/CONTRIBUTING.md) · [Български](../docs/i18n/bg/CONTRIBUTING.md) · [Dansk](../docs/i18n/da/CONTRIBUTING.md) · [Suomi](../docs/i18n/fi/CONTRIBUTING.md) · [Norsk bokmål](../docs/i18n/nb/CONTRIBUTING.md) · [Hrvatski](../docs/i18n/hr/CONTRIBUTING.md) · [Slovenčina](../docs/i18n/sk/CONTRIBUTING.md) · [Lietuvių](../docs/i18n/lt/CONTRIBUTING.md) · [Slovenščina](../docs/i18n/sl/CONTRIBUTING.md) · [Latviešu](../docs/i18n/lv/CONTRIBUTING.md) · [Eesti](../docs/i18n/et/CONTRIBUTING.md) · [Gaeilge](../docs/i18n/ga/CONTRIBUTING.md)

Thanks for wanting to help! Every bug report, idea and translation is welcome.

## Report a bug or ask for a feature
1. Fill in the form: [Report a bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) or [Suggest an idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). No GitHub account? Write to [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Tell us which program (Python or phone app), the version and your system.
3. Attach `steam_idle.log` from `Documents/Steam Idle Automation` if you can – **remove API keys, cookies and passwords first.**

Security problems never go into a normal message or a public post: see [SECURITY.md](SECURITY.md).

## Make a change
Pull requests in this repository are open to the maintainer only, because each pull request number is a version number. You can still change the code in your own copy and show it:
1. Fork the repository and create a branch from `main`.
2. Run the tests:
   - Python: `python -m unittest discover -s tests` (write new tests as `unittest.TestCase`).
   - Phone app: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Post the link to your branch: [Start a discussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Rules of the project
- **Language:** code, comments and docs in English. User-facing texts and docs also exist in 40 translations (`docs/i18n/<lang>/`); please update them or say in your post that they still need it.
- **Version numbers:** every change on `main` is one version, and its number is the count: the 306th is 3.0.6, the 1648th is 16.4.8. The pull request has the same number, so the maintainer opens it only when it is the next one.
- **Your own account only:** no features for other people's accounts, multiplayer cheating or getting around anti-cheat.
- **Achievements stay off by default.**
- **No secrets in the repository:** never commit keys, cookies, passwords or signing files.

## Code of Conduct
By taking part you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
