# Tietoturvakäytäntö

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · **Suomi** · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Tämä on käännös. Englanninkielinen versio on ratkaiseva.

## Tuetut versiot
Vain **uusin julkaisu** saa tietoturvakorjauksia. Päivitä ennen ilmoittamista – tietokoneohjelma ja puhelinsovellus etsivät päivityksiä itsestään.

| Versio | Tuettu |
|---|---|
| Uusin 3.x-julkaisu | ✅ |
| Vanhemmat julkaisut | ❌ |

## Ilmoita haavoittuvuudesta
**Älä avaa julkista ilmoitusta tietoturvaongelmista.**

1. Siirry [Security-välilehdelle](https://github.com/Rheinwolf/steam-idle-automation/security) ja napsauta **Report a vulnerability** (yksityinen ilmoitus, vain ylläpitäjä näkee sen).
2. Kuvaile, mitä asia koskee (ohjelma, versio, järjestelmä), miten sen saa toistettua ja mitä hyökkääjä voisi tehdä.
3. Älä koskaan liitä mukaan oikeaa API-avaintasi, Steam-evästeitäsi tai salasanojasi.

## Mitä seuraavaksi tapahtuu
- Saat ensimmäisen vastauksen **7 päivän** kuluessa.
- Vahvistetut ongelmat korjataan uudessa julkaisussa mahdollisimman pian, vakavat ensin.
- Nimesi mainitaan muutoslokissa, jos haluat.
- Anna meille kohtuullinen aika korjata ongelma, ennen kuin puhut siitä julkisesti.

## Erityisen arkaluonteiset alueet
- Ilmaispakettien **Steam-kirjautumisevästeet** (säilytetään Windowsin tunnistetietojen hallinnassa).
- **Steam Web API -avain** tiedostossa `config.json`.
- **Puhelinkaukosäädin:** paikallinen verkkopalvelin, parikoodi, TLS-varmenne ja sen kiinnitys.
- **Taustaprosessit**, jotka lataavat tiedostot `steam_api64.dll` / `steamclient64.dll`.
- **Päivitystarkistus ja asennusohjelmat.**

## Rajauksen ulkopuolella
- Ongelmat, jotka vaativat jonkun, jolla on jo tietokoneesi tai Windows-tilisi hallinnassaan.
- Steamin omat säännöt tai rajat (esimerkiksi ilmaislisenssien raja).
- Virheet Steamissä, Windowsissa tai muissa ohjelmistoissa, joita emme toimita.
