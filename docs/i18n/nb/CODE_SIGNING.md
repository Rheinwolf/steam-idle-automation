# Regler for kodesignering

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · **Norsk bokmål** · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Dette er en oversettelse. Den engelske versjonen er den gjeldende.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Status:** søknaden hos SignPath Foundation er til behandling. Til den er godkjent, er Windows-filene ikke signert ennå.

## Hva som signeres

Bare Windows-filer som GitHub Actions bygger fra kildekoden i dette repositoriet: de flyttbare Python-`.exe`-filene, installasjonsprogrammene og det felles installasjonsprogrammet. Ingenting som er bygd på en privat datamaskin, signeres, og filer laget av andre signeres aldri av dette prosjektet.

## Roller i teamet

- **Utviklere og kontrollører:** [Rheinwolf](https://github.com/Rheinwolf) (eier). Endringer fra alle andre kontrolleres før de tas inn.
- **Godkjennere:** [Rheinwolf](https://github.com/Rheinwolf). Hver signeringsforespørsel godkjennes for hånd.
- Alle med tilgang bruker flerfaktorautentisering på GitHub og SignPath.

## Personvern

Dette programmet overfører ingen opplysninger til andre systemer i nettverk, hvis ikke brukeren eller den som installerer eller betjener det, uttrykkelig ber om det. Det snakker med Steam (butikk, fellesskap, Web API) fordi det er jobben, og bare hvis du slår dem på, med IsThereAnyDeal (priser) og GitHub (oppdateringskontroll). Ingen telemetri.

## Meld et problem

Funnet en signert fil som gjør noe den ikke skal? Følg [sikkerhetsreglene](SECURITY.md).
