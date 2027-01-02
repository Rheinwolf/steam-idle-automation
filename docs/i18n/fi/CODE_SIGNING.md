# Koodin allekirjoituskäytäntö

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · **Suomi** · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Tämä on käännös. Englanninkielinen versio on ratkaiseva.

**Ilmaisen koodin allekirjoituksen tarjoaa [SignPath.io](https://about.signpath.io/), varmenteen [SignPath Foundation](https://signpath.org/).**

**Tila:** hakemus SignPath Foundationille on käsittelyssä. Hyväksyntään asti Windows-tiedostoja ei vielä allekirjoiteta.

## Mitä allekirjoitetaan

Vain Windows-tiedostot, jotka GitHub Actions rakentaa tämän tietovaraston omasta lähdekoodista: Pythonin Portable-`.exe`-tiedostot ja asennusohjelmat sekä yhdistelmäasennusohjelma. Mitään henkilökohtaisella tietokoneella rakennettua ei allekirjoiteta, eikä tämä projekti koskaan allekirjoita muiden tekemiä tiedostoja.

## Tiimin roolit

- **Koodin lisääjät ja tarkastajat:** [Rheinwolf](https://github.com/Rheinwolf) (omistaja). Kaikkien muiden muutokset tarkastetaan ennen yhdistämistä.
- **Hyväksyjät:** [Rheinwolf](https://github.com/Rheinwolf). Jokainen allekirjoituspyyntö hyväksytään käsin.
- Kaikki, joilla on pääsy, käyttävät monivaiheista tunnistautumista GitHubissa ja SignPathissa.

## Tietosuoja

Tämä ohjelma ei siirrä mitään tietoja muihin verkotettuihin järjestelmiin, ellei käyttäjä tai ohjelman asentaja tai ylläpitäjä sitä nimenomaisesti pyydä. Se puhuu Steamille (kauppa, yhteisö, Web API), koska se on sen tehtävä, ja vain jos otat ne käyttöön, IsThereAnyDealille (hinnat) ja GitHubille (päivitystarkistus). Ei telemetriaa.

## Ilmoita ongelmasta

Löysitkö allekirjoitetun tiedoston, joka tekee jotakin, mitä sen ei pitäisi? Noudata [tietoturvakäytäntöä](SECURITY.md).
