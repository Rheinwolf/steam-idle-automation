# Beleid voor codeondertekening

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · **Nederlands** · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Dit is een vertaling. De Engelse versie is leidend.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Status:** de aanvraag bij de SignPath Foundation loopt. Tot die is goedgekeurd, zijn de Windows-bestanden nog niet ondertekend.

## Wat wordt ondertekend

Alleen Windows-bestanden die GitHub Actions bouwt uit de eigen broncode van deze repository: de Portable-`.exe`'s en Setups van Python en de Combo-Setup. Niets wat op een eigen computer is gebouwd wordt ondertekend, en dit project ondertekent nooit bestanden van anderen.

## Rollen in het team

- **Committers en reviewers:** [Rheinwolf](https://github.com/Rheinwolf) (eigenaar). Wijzigingen van anderen worden vóór het samenvoegen beoordeeld.
- **Goedkeurders:** [Rheinwolf](https://github.com/Rheinwolf). Elk ondertekeningsverzoek wordt met de hand goedgekeurd.
- Iedereen met toegang gebruikt meervoudige verificatie op GitHub en SignPath.

## Privacy

Dit programma stuurt geen informatie naar andere netwerksystemen, tenzij de gebruiker of degene die het installeert of bedient daar uitdrukkelijk om vraagt. Het praat met Steam (winkel, community, Web API) omdat dat zijn taak is, en alleen als je ze aanzet met IsThereAnyDeal (prijzen) en GitHub (updatecontrole). Geen telemetrie.

## Een probleem melden

Doet een ondertekend bestand iets wat het niet hoort te doen? Volg het [beveiligingsbeleid](SECURITY.md).
