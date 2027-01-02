# Code-Signatur-Richtlinie

> 🌍 [English](../../CODE_SIGNING.md) · **Deutsch** · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Stand:** Die Bewerbung bei der SignPath Foundation läuft. Bis zur Zusage sind die Windows-Dateien noch nicht signiert.

## Was signiert wird

Nur Windows-Dateien, die GitHub Actions aus dem eigenen Quellcode dieses Repositorys baut: die Portable-`.exe` und Setups von Python sowie das Kombi-Setup. Nichts, was auf einem privaten Rechner gebaut wurde, wird signiert, und Dateien von anderen signiert dieses Projekt nie.

## Rollen im Team

- **Committer und Prüfer:** [Rheinwolf](https://github.com/Rheinwolf) (Inhaber). Änderungen von anderen werden vor dem Zusammenführen geprüft.
- **Freigeber:** [Rheinwolf](https://github.com/Rheinwolf). Jede Signatur-Anfrage wird von Hand freigegeben.
- Alle mit Zugang nutzen Zwei-Faktor-Anmeldung bei GitHub und SignPath.

## Datenschutz

Dieses Programm überträgt keine Informationen an andere vernetzte Systeme, außer der Nutzer oder die Person, die es installiert oder bedient, verlangt das ausdrücklich. Es spricht mit Steam (Shop, Community, Web-API), weil das seine Aufgabe ist, und nur wenn du es einschaltest mit IsThereAnyDeal (Preise) und GitHub (Update-Prüfung). Keine Telemetrie.

## Problem melden

Eine signierte Datei tut etwas, das sie nicht soll? Bitte nach der [Sicherheitsrichtlinie](SECURITY.md) vorgehen.
