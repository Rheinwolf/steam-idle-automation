# Code signing policy

> 🌍 **Translations:** [Deutsch](docs/i18n/de/CODE_SIGNING.md) · [Français](docs/i18n/fr/CODE_SIGNING.md) · [Español](docs/i18n/es/CODE_SIGNING.md) · [Italiano](docs/i18n/it/CODE_SIGNING.md) · [Português (BR)](docs/i18n/pt-BR/CODE_SIGNING.md) · [Nederlands](docs/i18n/nl/CODE_SIGNING.md) · [Polski](docs/i18n/pl/CODE_SIGNING.md) · [Русский](docs/i18n/ru/CODE_SIGNING.md) · [Українська](docs/i18n/uk/CODE_SIGNING.md) · [Türkçe](docs/i18n/tr/CODE_SIGNING.md) · [日本語](docs/i18n/ja/CODE_SIGNING.md) · [简体中文](docs/i18n/zh-CN/CODE_SIGNING.md) · [繁體中文](docs/i18n/zh-TW/CODE_SIGNING.md) · [한국어](docs/i18n/ko/CODE_SIGNING.md) · [العربية](docs/i18n/ar/CODE_SIGNING.md) · [हिन्दी](docs/i18n/hi/CODE_SIGNING.md) · [Bahasa Indonesia](docs/i18n/id/CODE_SIGNING.md) · [Tiếng Việt](docs/i18n/vi/CODE_SIGNING.md) · [ไทย](docs/i18n/th/CODE_SIGNING.md) · [বাংলা](docs/i18n/bn/CODE_SIGNING.md) · [اردو](docs/i18n/ur/CODE_SIGNING.md)

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Status:** application with the SignPath Foundation is pending. Until it is approved, the Windows files are not signed yet.

## What gets signed

Only Windows files that GitHub Actions builds from this repository's own source code: the Python Portable `.exe` files and Setups and the Combo Setup. Nothing built on a personal computer is signed, and files made by others are never signed by this project.

## Team roles

- **Committers and reviewers:** [Rheinwolf](https://github.com/Rheinwolf) (owner). Changes from anyone else are reviewed before they are merged.
- **Approvers:** [Rheinwolf](https://github.com/Rheinwolf). Every signing request is approved by hand.
- Everyone with access uses multi-factor authentication on GitHub and SignPath.

## Privacy

This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it. It talks to Steam (store, community, Web API) because that is its job, and only if you turn them on to IsThereAnyDeal (prices) and GitHub (update check). No telemetry.

## Report a problem

Found a signed file that does something it should not? Please follow the [security policy](SECURITY.md).
