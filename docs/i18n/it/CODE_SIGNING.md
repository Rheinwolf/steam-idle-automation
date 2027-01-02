# Politica di firma del codice

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · **Italiano** · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Stato:** la richiesta alla SignPath Foundation è in corso. Finché non viene approvata, i file Windows non sono ancora firmati.

## Cosa viene firmato

Solo i file Windows che GitHub Actions compila dal codice sorgente di questo repository: gli `.exe` Portable e i Setup di Python e il Setup combinato. Nulla di compilato su un computer personale viene firmato, e questo progetto non firma mai file di altri.

## Ruoli del team

- **Autori e revisori:** [Rheinwolf](https://github.com/Rheinwolf) (proprietario). Le modifiche di altri vengono riviste prima dell'unione.
- **Approvatori:** [Rheinwolf](https://github.com/Rheinwolf). Ogni richiesta di firma viene approvata a mano.
- Chiunque abbia accesso usa l'autenticazione a più fattori su GitHub e SignPath.

## Privacy

Questo programma non trasferisce informazioni ad altri sistemi in rete se non su richiesta esplicita dell'utente o di chi lo installa o lo usa. Comunica con Steam (negozio, community, Web API) perché è il suo compito e, solo se li attivi, con IsThereAnyDeal (prezzi) e GitHub (aggiornamenti). Nessuna telemetria.

## Segnalare un problema

Un file firmato fa qualcosa che non dovrebbe? Segui la [politica di sicurezza](SECURITY.md).
