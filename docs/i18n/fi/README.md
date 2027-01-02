<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 peliä yhtä aikaa. Nolla vaivaa." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · **Suomi** · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Kerää peliaikaa pelaamatta

Tämä ohjelma kerää peliaikaa Steam-peleillesi, **jopa 32 pelille yhtä aikaa ja käynnistämättä niistä yhtäkään**. Napsautat Käynnistä, haet kahvin, ja kirjastosi käy itse itsensä läpi.

Sen päälle tulevat saavutukset, ilmaiset pelit, keräilykortit, tilastot ja sovellus puhelimeesi. Kaikki asuu oikeassa ikkunassa: ei komentoriviä, ei asetustiedostoja, ei tietojenkäsittelytieteen tutkintoa.

**[⬇️ Lataa](#lataa)** · **[🚀 Alkuun pääseminen](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Lue tämä kerran ennen kuin aloitat**
>
> **Kuka tämän rakensi.** Tekoäly (Claude) kirjoittaa kaiken koodin, yksikään rivi ei ole minun. Ideat, ominaisuudet, ulkoasu ja testaaminen tulevat minulta. En osaa ohjelmoida, ja nautin tästä silti valtavasti. Sanon sen avoimesti, jotta voit itse päättää, luotatko ohjelmaan. Koko lähdekoodi on täällä, ja kuka tahansa saa tarkistaa sen.
>
> **Miksi se on olemassa.** Monet samanlaiset työkalut ovat lähinnä tekstiä, komentoriviä ja asetustiedostoja. Halusin käyttöliittymän, jonka jokainen ymmärtää heti, sekä puhelimen kaukosäätimen ja kaiken, mitä siihen kuuluu.
>
> **Mitä Steam siitä ajattelee.** Ei mitään hyvää. [Steamin tilaajasopimuksen](https://store.steampowered.com/subscriber_agreement/) kohta 4 kieltää automatisoidut ohjelmat ja mainitsee väärennetyn peliajan esimerkkinä. Valve voi siis rajoittaa tiliä tai sulkea sen, jopa ilman varoitusta. Yksittäisillä peleillä voi lisäksi olla omia sääntöjään. Käytä ohjelmaa siksi vain **omalla** tililläsi ja **älä koskaan peleissä, joissa on huijauksenesto**: niissä se voi johtaa porttikieltoon. Saavutusten avaaminen on oletuksena pois käytöstä.
>
> **Vastuu ja lisenssi.** Käytät ohjelmaa omalla vastuullasi, takuuta ei ole. Lähdekoodi on [MIT-lisenssin](../../../LICENSE) alainen: saat käyttää, muuttaa ja jakaa sitä, kunhan lisenssiteksti pysyy mukana. Valmis tietokoneohjelma on GPLv3-lisenssin alainen sen sisältämän ikkunakirjaston vuoksi. Tällä projektilla ei ole yhteyttä Valve Corporationiin. Steam ja Steam-logo ovat Valve Corporationin tavaramerkkejä.
>
> **Apu on erittäin tervetullutta.** Koska en osaa ohjelmoida, jokainen vihje on kaksin verroin arvokas: virhe, idea tai kömpelö lause, sillä tekoäly kirjoittaa myös käännökset. Kaikki tavat löytyvät kohdasta [Yhteisö](#yhteisö).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Lataa

| Laitteesi | Tämä tiedosto [julkaisusivulta](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Käynnistä sitten Steam, avaa ohjelma ja napsauta **Testaa (2 min)**. Jos Steam näyttää pelin olevan käynnissä, kaikki toimii, ja **▶ Käynnistä** hoitaa loput. Ohjelma ei koskaan kysy Steam-salasanaasi.

📖 [Asennus](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Installation)

# Mihin se pystyy

<sub>Kaikkien kuvien pelit, nimet ja luvut ovat keksittyjä.</sub>

## ⏱ Peliaika

Sinä asetat tavoitteen, ohjelma käy luettelon läpi: kiinteä tuntimäärä, pelin tavallinen läpipeluuaika tai siihen asti, että peli oli hintansa arvoinen. Jos käynnistät itse pelin, se väistyy.

<img src="../../screenshots/fi/playtime.webp" alt="Peliaika" width="100%">

📖 [Peliaika](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Playtime)

## 🏆 Saavutukset

Katso, mitä kustakin pelistä vielä puuttuu, ja avaa se, jos haluat. Sinä päätät tahdin ja järjestyksen, halutessasi yhtä verkkaisesti kuin oikeat pelaajat eikä kaikkea yhdessä sekunnissa.

<img src="../../screenshots/fi/achievements.webp" alt="Saavutukset" width="100%">

📖 [Saavutukset](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Achievements)

## 🎁 Ilmaiset pelit ja keräilykortit

Löytää ilmaiset Steam-paketit ja lunastaa ne taustalla Steamin rajan puitteissa. Se kertoo ilmaisista peleistä Epicissä, GOGissa ja Primessa ja kerää halutessasi siinä sivussa keräilykortteja.

<img src="../../screenshots/fi/free-packages.webp" alt="Ilmaiset pelit ja keräilykortit" width="100%">

📖 [Ilmaispaketit](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Free-Packages)

## 📚 Häpeäpino

Kaikki, minkä ostit ja mihin et koskaan koskenut, sekä aika, jonka tarvitsisit pelataksesi ne läpi. Vain oikeat tunnit lasketaan, idlaus vähennetään. Itsensä huijaaminen olisikin aika hölmöä.

<img src="../../screenshots/fi/library.webp" alt="Häpeäpino" width="100%">

## 🎲 Peli-ilta

Rastita, ketkä pelaavat tänään, niin näet, mitkä pelit teillä kaikilla on, keneltä puuttuu mikin ja mitä se maksaa. Jos ette pääse sopuun, ohjelma arpoo.

<img src="../../screenshots/fi/friends.webp" alt="Peli-ilta" width="100%">

## 📊 Tilastot

Koko peliaikasi, sijoituksesi ja päivä, jona saavutat seuraavan rajapyykin. Täältä avaat myös vuosikatsauksen, pelipäiväkirjan, puuttuvat DLC:t ja yli tusinan muita työkaluja.

<img src="../../screenshots/fi/statistics.webp" alt="Tilastot" width="100%">

📖 [Lisätyökalut](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Extra-Tools)

## 📱 Android-sovellus

Näe ja ohjaa kaikkea sohvalta, kotona ja liikkeellä, salattuna ja ilman tiliä. Mukana widget, ilmoitukset ja vuosikatsaus; se osaa päivittää itsensä.

<img src="../../screenshots/fi/android.webp" alt="Android-sovellus" width="100%">

📖 [Puhelinkaukosäädin](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Phone-Remote)

## 🍏 iPhone, iPad ja Mac

**iPhone ja iPad:** oma sovellus Applen lasiulkoasussa, ja siinä on kaikki, mitä Android-sovellus näyttää, sekä lisäksi Siri ja live-aktiviteetit. Se ei ole App Storessa. Asennat sen [Sideloadlyllä](https://sideloadly.io/) ja ilmaisella Apple ID:lläsi; Apple antaa sen silloin toimia 7 päivää kerrallaan, ja Sideloadly uusii sen tietokoneelta. Widgetit ja oikeat push-ilmoitukset jäävät ilmaisella Apple ID:llä yleensä pois.

<img src="../../screenshots/fi/iphone.webp" alt="iPhone, iPad ja Mac" width="100%">

**Mac:** sama ohjelma kuin Windowsissa, Apple Siliconilla varustetuille Maceille. Napsauta sitä ensimmäisellä käynnistyskerralla kerran oikealla ja valitse **Avaa**, koska Apple ei tunne sovellusta. Macissa Steam ei paljasta, mitä peliä pelaat itse, joten sitä odottavat toiminnot puuttuvat sieltä.

## 🧭 Selainlaajennus

Näyttää suoraan Steamin sivuilla, kuinka pitkällä peli on, minkä arvoinen se on ja onko se käynnissä. Voit myös käynnistää ja pysäyttää sieltä.

<img src="../../screenshots/fi/browser.webp" alt="Selainlaajennus" width="100%">

## 🤖 Tekoälyavustajat

Kysy Claudelta, ChatGPT:ltä tai muilta: ”Kuinka pitkällä kirjastoni on?” Ne saavat lukea vasta, kun otat sen käyttöön, ja ohjata vasta toisen kyllän jälkeen.

<img src="../../screenshots/fi/assistants.webp" alt="Tekoälyavustajat" width="100%">

📖 [Tekoälyavustajat (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-AI-Assistants) · [Komentorivi ja palvelintila](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Command-Line-and-Server)

## 🎨 Ulkoasu

Kymmenen teemaa tai omat värisi, yli 1 800 kirjasinta, 41 kieltä ja 3 murretta. Mukana alasaksa, koska pystyimme siihen.

<img src="../../screenshots/fi/designs.webp" alt="Ulkoasu" width="100%">

## 🔑 Tarvitsenko API-avaimen?

Et. Ilman avainta ohjelma lukee kirjastosi suoraan Steamistä. [Ilmaisella avaimella](https://steamcommunity.com/dev/apikey) se tietää myös muiden laitteidesi tunnit, jos pelitietosi ovat julkisia.

📖 [API-avaimella vai ilman?](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Getting-Started#api-avaimella-vai-ilman) · [Tiedot ja yksityisyys](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Data-and-Privacy)

# Kuinka kaikki alkoi

Ensimmäinen versio oli tasan yksi rivi tekstiä. Se oli 13. joulukuuta 2026.

**0.0.6 · Ensimmäinen oikea ikkuna** · 13. joulukuuta 2026

<img src="../../history/v0.0.6.webp" alt="Ensimmäinen oikea ikkuna" width="100%">

**0.6.5 · Puhelinsovellus** · 19. joulukuuta 2026

<img src="../../history/v0.6.5.webp" alt="Puhelinsovellus" width="100%">

**1.5.8 · Uusi ikkuna** · 22. joulukuuta 2026

<img src="../../history/v1.5.8.webp" alt="Uusi ikkuna" width="100%">

**3.6.8 · Discord-palvelin tulee mukaan** · 31. joulukuuta 2026

<img src="../../history/v3.6.8.webp" alt="Discord-palvelin tulee mukaan" width="100%">

**📜 [Koko tarina kaikkine suurine päivityksineen ja kuvineen](HISTORY.md)** · [Tiekartta](ROADMAP.md) · [Muutosloki](CHANGELOG.md)

# Yhteisö

**[💬 Liity Discord-palvelimelle](https://discord.gg/tMVYPW7TgJ)**: foorumit kysymyksille, virheille ja toiveille sekä jokainen päivitys omalla kielelläsi.

| 🐞 [Ilmoita virheestä](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Ehdota ideaa](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Korjaa käännöstä](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Aloita keskustelu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Usein kysyttyä ja vianetsintä](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-FAQ) | 🆘 [Apu ja yhteystiedot](SUPPORT.md) |

[Käytössäännöt](CODE_OF_CONDUCT.md) ovat voimassa. Lyhyt versio: ole mukava.

# Kehittäjille

| 🛠️ [Osallistuminen](CONTRIBUTING.md) | 📘 [Kehittäjän opas](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Developer-Guide) | 🔌 [Etäohjaus-API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Selain-API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Tietoturvakäytäntö](SECURITY.md) |
| ✍️ [Koodin allekirjoituskäytäntö](CODE_SIGNING.md) | ♿ [Saavutettavuus](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/fi-Home) |

# Lisenssi

[MIT](../../../LICENSE) – tämän sivun käännökset ovat avuksi; englanninkielinen versio on ratkaiseva.

Paketoitu Python-ohjelma sisältää myös PySide6:n (LGPLv3) ja PySide6-Fluent-Widgetsin (GPLv3), ja siksi se luovutetaan eteenpäin GPLv3:n ehdoilla. Tämän tietovaraston lähdekoodi pysyy MIT-lisenssin alaisena. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
