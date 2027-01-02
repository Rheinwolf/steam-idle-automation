# Politik for kodesignering

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · **Dansk** · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Dette er en oversættelse. Den engelske version er den gældende.

**Gratis kodesignering leveres af [SignPath.io](https://about.signpath.io/), certifikat fra [SignPath Foundation](https://signpath.org/).**

**Status:** Ansøgningen hos SignPath Foundation afventer svar. Indtil den er godkendt, er Windows-filerne ikke signeret endnu.

## Hvad der signeres

Kun Windows-filer, som GitHub Actions bygger af dette repositorys egen kildekode: Python-programmets Portable-`.exe`-filer og installationsprogrammer samt det kombinerede installationsprogram. Intet, der er bygget på en privat computer, signeres, og filer lavet af andre signeres aldrig af dette projekt.

## Roller i teamet

- **Committere og reviewere:** [Rheinwolf](https://github.com/Rheinwolf) (ejer). Ændringer fra alle andre gennemgås, før de merges.
- **Godkendere:** [Rheinwolf](https://github.com/Rheinwolf). Hver signeringsanmodning godkendes manuelt.
- Alle med adgang bruger multifaktorgodkendelse på GitHub og SignPath.

## Privatliv

Dette program overfører ingen oplysninger til andre netværksforbundne systemer, medmindre brugeren eller den person, der installerer eller driver det, udtrykkeligt beder om det. Det taler med Steam (butik, fællesskab, Web API), fordi det er dets opgave, og kun hvis du slår dem til, med IsThereAnyDeal (priser) og GitHub (opdateringstjek). Ingen telemetri.

## Meld et problem

Har du fundet en signeret fil, der gør noget, den ikke burde? Følg venligst [sikkerhedspolitikken](SECURITY.md).
