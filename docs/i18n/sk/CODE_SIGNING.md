# Zásady podpisovania kódu

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · **Slovenčina** · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Toto je preklad. Záväzná je anglická verzia.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Stav:** žiadosť u SignPath Foundation čaká na vybavenie. Kým nebude schválená, súbory pre Windows ešte nie sú podpísané.

## Čo sa podpisuje

Len súbory pre Windows, ktoré GitHub Actions zostaví z vlastného zdrojového kódu tohto repozitára: súbory `.exe` Python Portable, Setupy a spoločný Setup. Nič zostavené na osobnom počítači sa nepodpisuje a súbory od iných tento projekt nikdy nepodpisuje.

## Úlohy v tíme

- **Commity a kontrola:** [Rheinwolf](https://github.com/Rheinwolf) (vlastník). Zmeny od kohokoľvek iného sa pred začlenením skontrolujú.
- **Schvaľovanie:** [Rheinwolf](https://github.com/Rheinwolf). Každá žiadosť o podpis sa schvaľuje ručne.
- Každý, kto má prístup, používa na GitHube a SignPath viacfaktorové overenie.

## Súkromie

Tento program neprenáša žiadne informácie do iných sieťových systémov, pokiaľ si to výslovne nevyžiada používateľ alebo osoba, ktorá ho inštaluje alebo obsluhuje. So Steamom (obchod, komunita, Web API) hovorí, lebo je to jeho práca, a s IsThereAnyDeal (ceny) a GitHubom (hľadanie aktualizácií) len vtedy, keď to zapnete. Žiadna telemetria.

## Nahlásiť problém

Našli ste podpísaný súbor, ktorý robí niečo, čo nemá? Postupujte, prosím, podľa [bezpečnostných zásad](SECURITY.md).
