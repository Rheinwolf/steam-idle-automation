# Koodi allkirjastamise põhimõtted

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · **Eesti** · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ See on tõlge. Määrav on ingliskeelne versioon.

**Tasuta koodi allkirjastamist pakub [SignPath.io](https://about.signpath.io/), sertifikaat on [SignPath Foundationilt](https://signpath.org/).**

**Olek:** taotlus SignPath Foundationile on ootel. Kuni seda pole heaks kiidetud, on Windowsi failid veel allkirjastamata.

## Mida allkirjastatakse

Ainult Windowsi failid, mille GitHub Actions ehitab selle hoidla enda lähtekoodist: Pythoni kaasaskantavad `.exe`-failid ja Setupid ning ühine Setup. Midagi isiklikus arvutis ehitatut ei allkirjastata ja teiste tehtud faile see projekt ei allkirjasta kunagi.

## Rollid meeskonnas

- **Koodi lisajad ja ülevaatajad:** [Rheinwolf](https://github.com/Rheinwolf) (omanik). Kõigi teiste muudatused vaadatakse enne ühendamist üle.
- **Heakskiitjad:** [Rheinwolf](https://github.com/Rheinwolf). Iga allkirjastamistaotlus kiidetakse heaks käsitsi.
- Kõik, kellel on ligipääs, kasutavad GitHubis ja SignPathis mitmikautentimist.

## Privaatsus

See programm ei edasta teistesse võrku ühendatud süsteemidesse mingit teavet, kui kasutaja või selle installija või käitaja pole seda otseselt soovinud. See suhtleb Steamiga (pood, kogukond, Web API), sest see on tema töö, ja ainult siis, kui te need sisse lülitate, ka IsThereAnyDealiga (hinnad) ja GitHubiga (värskenduste otsimine). Telemeetriat pole.

## Teatage probleemist

Leidsite allkirjastatud faili, mis teeb midagi, mida ei tohiks? Palun järgige [turvapoliitikat](SECURITY.md).
