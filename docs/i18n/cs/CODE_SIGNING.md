# Zásady podepisování kódu

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · **Čeština** · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Toto je překlad. Závazná je anglická verze.

**Bezplatné podepisování kódu poskytuje [SignPath.io](https://about.signpath.io/), certifikát [SignPath Foundation](https://signpath.org/).**

**Stav:** žádost u SignPath Foundation čeká na vyřízení. Dokud nebude schválená, soubory pro Windows ještě nejsou podepsané.

## Co se podepisuje

Jen soubory pro Windows, které GitHub Actions sestaví z vlastního zdrojového kódu tohoto repozitáře: přenosné soubory `.exe` v Pythonu, instalátory a společný instalátor. Nic sestaveného na osobním počítači se nepodepisuje a soubory od jiných tento projekt nikdy nepodepisuje.

## Role v týmu

- **Autoři a kontroloři:** [Rheinwolf](https://github.com/Rheinwolf) (majitel). Změny od kohokoli jiného se před sloučením kontrolují.
- **Schvalovatelé:** [Rheinwolf](https://github.com/Rheinwolf). Každá žádost o podpis se schvaluje ručně.
- Každý, kdo má přístup, používá na GitHubu i SignPath vícefázové ověření.

## Soukromí

Tento program nepředává žádné informace jiným systémům v síti, pokud o to výslovně nepožádá uživatel nebo ten, kdo ho instaluje či provozuje. Mluví se Steamem (obchod, komunita, Web API), protože to je jeho práce, a jen pokud to zapnete, také s IsThereAnyDeal (ceny) a GitHubem (kontrola aktualizací). Žádná telemetrie.

## Nahlásit problém

Našli jste podepsaný soubor, který dělá něco, co by neměl? Řiďte se prosím [bezpečnostními zásadami](SECURITY.md).
