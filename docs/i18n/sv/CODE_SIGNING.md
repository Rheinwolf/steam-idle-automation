# Policy för kodsignering

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · **Svenska** · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Det här är en översättning. Den engelska versionen gäller.

**Kostnadsfri kodsignering från [SignPath.io](https://about.signpath.io/), certifikat från [SignPath Foundation](https://signpath.org/).**

**Läge:** ansökan hos SignPath Foundation väntar på besked. Tills den är godkänd är Windows-filerna ännu inte signerade.

## Vad som signeras

Bara Windows-filer som GitHub Actions bygger av det här arkivets egen källkod: Pythons portabla `.exe`-filer och Setups samt det kombinerade Setup. Inget som byggts på en privat dator signeras, och filer från andra signeras aldrig av det här projektet.

## Roller i teamet

- **Commits och granskning:** [Rheinwolf](https://github.com/Rheinwolf) (ägare). Ändringar från alla andra granskas innan de tas in.
- **Godkännande:** [Rheinwolf](https://github.com/Rheinwolf). Varje begäran om signering godkänns för hand.
- Alla med åtkomst använder flerfaktorsautentisering på GitHub och SignPath.

## Integritet

Det här programmet överför ingen information till andra nätverksanslutna system om inte användaren eller den som installerar eller driver det uttryckligen begär det. Det talar med Steam (butik, gemenskap, Web API) eftersom det är dess uppgift, och bara om du slår på dem med IsThereAnyDeal (priser) och GitHub (uppdateringskontroll). Ingen telemetri.

## Rapportera ett problem

Har du hittat en signerad fil som gör något den inte borde? Följ [säkerhetspolicyn](SECURITY.md).
