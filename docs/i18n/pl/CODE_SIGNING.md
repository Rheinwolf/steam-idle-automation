# Zasady podpisywania kodu

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · **Polski** · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ To jest tłumaczenie. Obowiązuje wersja angielska.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Stan:** wniosek do SignPath Foundation jest w toku. Do czasu zatwierdzenia pliki dla Windows nie są jeszcze podpisane.

## Co jest podpisywane

Tylko pliki dla Windows, które GitHub Actions buduje z własnego kodu źródłowego tego repozytorium: pliki Portable `.exe` i instalatory Python oraz instalator Combo. Nic zbudowanego na prywatnym komputerze nie jest podpisywane, a projekt nigdy nie podpisuje cudzych plików.

## Role w zespole

- **Autorzy i recenzenci:** [Rheinwolf](https://github.com/Rheinwolf) (właściciel). Zmiany innych osób są sprawdzane przed scaleniem.
- **Zatwierdzający:** [Rheinwolf](https://github.com/Rheinwolf). Każde żądanie podpisu jest zatwierdzane ręcznie.
- Każdy z dostępem używa uwierzytelniania wieloskładnikowego w GitHub i SignPath.

## Prywatność

Ten program nie przesyła żadnych informacji do innych systemów sieciowych, chyba że wyraźnie zażąda tego użytkownik lub osoba, która go instaluje lub obsługuje. Łączy się ze Steam (sklep, społeczność, Web API), bo to jego zadanie, a tylko po włączeniu z IsThereAnyDeal (ceny) i GitHub (aktualizacje). Bez telemetrii.

## Zgłoś problem

Podpisany plik robi coś, czego nie powinien? Postępuj według [polityki bezpieczeństwa](SECURITY.md).
