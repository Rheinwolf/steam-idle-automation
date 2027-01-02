# Security Policy

> 🌍 **Translations:** [Deutsch](../docs/i18n/de/SECURITY.md) · [Français](../docs/i18n/fr/SECURITY.md) · [Español](../docs/i18n/es/SECURITY.md) · [Italiano](../docs/i18n/it/SECURITY.md) · [Português (BR)](../docs/i18n/pt-BR/SECURITY.md) · [Nederlands](../docs/i18n/nl/SECURITY.md) · [Polski](../docs/i18n/pl/SECURITY.md) · [Русский](../docs/i18n/ru/SECURITY.md) · [Українська](../docs/i18n/uk/SECURITY.md) · [Türkçe](../docs/i18n/tr/SECURITY.md) · [日本語](../docs/i18n/ja/SECURITY.md) · [简体中文](../docs/i18n/zh-CN/SECURITY.md) · [繁體中文](../docs/i18n/zh-TW/SECURITY.md) · [한국어](../docs/i18n/ko/SECURITY.md) · [العربية](../docs/i18n/ar/SECURITY.md) · [हिन्दी](../docs/i18n/hi/SECURITY.md) · [Bahasa Indonesia](../docs/i18n/id/SECURITY.md) · [Tiếng Việt](../docs/i18n/vi/SECURITY.md) · [ไทย](../docs/i18n/th/SECURITY.md) · [বাংলা](../docs/i18n/bn/SECURITY.md) · [اردو](../docs/i18n/ur/SECURITY.md) · [Español (Latinoamérica)](../docs/i18n/es-419/SECURITY.md) · [Português (Portugal)](../docs/i18n/pt-PT/SECURITY.md) · [Bahasa Melayu](../docs/i18n/ms/SECURITY.md) · [Čeština](../docs/i18n/cs/SECURITY.md) · [Magyar](../docs/i18n/hu/SECURITY.md) · [Română](../docs/i18n/ro/SECURITY.md) · [Svenska](../docs/i18n/sv/SECURITY.md) · [Ελληνικά](../docs/i18n/el/SECURITY.md) · [Български](../docs/i18n/bg/SECURITY.md) · [Dansk](../docs/i18n/da/SECURITY.md) · [Suomi](../docs/i18n/fi/SECURITY.md) · [Norsk bokmål](../docs/i18n/nb/SECURITY.md) · [Hrvatski](../docs/i18n/hr/SECURITY.md) · [Slovenčina](../docs/i18n/sk/SECURITY.md) · [Lietuvių](../docs/i18n/lt/SECURITY.md) · [Slovenščina](../docs/i18n/sl/SECURITY.md) · [Latviešu](../docs/i18n/lv/SECURITY.md) · [Eesti](../docs/i18n/et/SECURITY.md) · [Gaeilge](../docs/i18n/ga/SECURITY.md)

## Supported versions
Only the **latest release** gets security fixes. Please update before reporting – the PC program and the phone app check for updates by themselves.

| Version | Supported |
|---|---|
| Latest 3.x release | ✅ |
| Older releases | ❌ |

## Report a vulnerability
**Please do not open a public issue for security problems.**

1. Go to the [Security tab](https://github.com/Rheinwolf/steam-idle-automation/security) and click **Report a vulnerability** (private report, only the maintainer sees it).
2. Describe what is affected (program, version, system), how to reproduce it and what an attacker could do.
3. Never include your real API key, Steam cookies or passwords.

## What happens next
- You get a first answer within **7 days**.
- Confirmed problems are fixed in a new release as soon as possible; serious ones first.
- You are credited in the change log if you want.
- Please give us a reasonable time to fix the problem before you talk about it publicly.

## Especially sensitive areas
- **Steam login cookies** for Free Packages (stored in the Windows Credential Manager).
- **Steam Web API key** in `config.json`.
- **Phone remote:** local web server, pairing code, TLS certificate and pinning.
- **Worker processes** that load `steam_api64.dll` / `steamclient64.dll`.
- **Update check and installers.**

## Out of scope
- Problems that need someone who already controls your PC or Windows account.
- Steam's own rules or limits (for example the free-license limit).
- Bugs in Steam, Windows or other software we do not ship.
