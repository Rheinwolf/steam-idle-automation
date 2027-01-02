# Code signing policy

> 🌍 **Translations:** [Deutsch](i18n/de/CODE_SIGNING.md) · [Français](i18n/fr/CODE_SIGNING.md) · [Español](i18n/es/CODE_SIGNING.md) · [Italiano](i18n/it/CODE_SIGNING.md) · [Português (BR)](i18n/pt-BR/CODE_SIGNING.md) · [Nederlands](i18n/nl/CODE_SIGNING.md) · [Polski](i18n/pl/CODE_SIGNING.md) · [Русский](i18n/ru/CODE_SIGNING.md) · [Українська](i18n/uk/CODE_SIGNING.md) · [Türkçe](i18n/tr/CODE_SIGNING.md) · [日本語](i18n/ja/CODE_SIGNING.md) · [简体中文](i18n/zh-CN/CODE_SIGNING.md) · [繁體中文](i18n/zh-TW/CODE_SIGNING.md) · [한국어](i18n/ko/CODE_SIGNING.md) · [العربية](i18n/ar/CODE_SIGNING.md) · [हिन्दी](i18n/hi/CODE_SIGNING.md) · [Bahasa Indonesia](i18n/id/CODE_SIGNING.md) · [Tiếng Việt](i18n/vi/CODE_SIGNING.md) · [ไทย](i18n/th/CODE_SIGNING.md) · [বাংলা](i18n/bn/CODE_SIGNING.md) · [اردو](i18n/ur/CODE_SIGNING.md) · [Español (Latinoamérica)](i18n/es-419/CODE_SIGNING.md) · [Português (Portugal)](i18n/pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](i18n/ms/CODE_SIGNING.md) · [Čeština](i18n/cs/CODE_SIGNING.md) · [Magyar](i18n/hu/CODE_SIGNING.md) · [Română](i18n/ro/CODE_SIGNING.md) · [Svenska](i18n/sv/CODE_SIGNING.md) · [Ελληνικά](i18n/el/CODE_SIGNING.md) · [Български](i18n/bg/CODE_SIGNING.md) · [Dansk](i18n/da/CODE_SIGNING.md) · [Suomi](i18n/fi/CODE_SIGNING.md) · [Norsk bokmål](i18n/nb/CODE_SIGNING.md) · [Hrvatski](i18n/hr/CODE_SIGNING.md) · [Slovenčina](i18n/sk/CODE_SIGNING.md) · [Lietuvių](i18n/lt/CODE_SIGNING.md) · [Slovenščina](i18n/sl/CODE_SIGNING.md) · [Latviešu](i18n/lv/CODE_SIGNING.md) · [Eesti](i18n/et/CODE_SIGNING.md) · [Gaeilge](i18n/ga/CODE_SIGNING.md)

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

Found a signed file that does something it should not? Please follow the [security policy](../.github/SECURITY.md).
